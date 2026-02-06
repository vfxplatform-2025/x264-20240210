# -*- coding: utf-8 -*-

import os
import sys
import shutil
import subprocess
import importlib.util

def run(cmd, cwd=None):
    print(f"[RUN] {cmd}")
    subprocess.run(cmd, shell=True, cwd=cwd, check=True)

def clean(path):
    if os.path.exists(path):
        print(f"[CLEAN] Removing {path}")
        shutil.rmtree(path, ignore_errors=True)

def get_package_info():
    # package.py 에서 name, version 을 읽어옵니다.
    pkg_path = os.path.join(os.path.dirname(__file__), "package.py")
    spec = importlib.util.spec_from_file_location("pkg", pkg_path)
    pkg = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pkg)
    return getattr(pkg, "name", "unknown"), getattr(pkg, "version", "unknown")

def build(source_path, build_path, targets):
    name, version = get_package_info()
    install_root = f"/core/Linux/APPZ/packages/{name}/{version}"
    # Git clone 형태의 소스 디렉토리: source/x264
    src_dir = os.path.join(source_path, "source", "x264")

    if not os.path.isdir(src_dir):
        print(f"❌ 소스 디렉토리가 없습니다: {src_dir}")
        sys.exit(1)

    # install 단계면 기존 설치 제거
    if "install" in targets:
        clean(install_root)

    # configure & make
    os.chdir(src_dir)
    run(f"./configure --prefix={install_root} --enable-shared --enable-pic")
    run("make -j$(nproc)")

    # install & package.py 복사
    if "install" in targets:
        run("make install")
        pkg_src = os.path.join(source_path, "package.py")
        pkg_dst = os.path.join(install_root, "package.py")
        if os.path.exists(pkg_src):
            print(f"📄 Copying package.py → {pkg_dst}")
            shutil.copy(pkg_src, pkg_dst)

    print(f"✅ {name} {version} build & install completed: {install_root}")

if __name__ == "__main__":
    build(
        source_path=os.environ["REZ_BUILD_SOURCE_PATH"],
        build_path =os.environ["REZ_BUILD_PATH"],
        targets     =sys.argv[1:]
    )

