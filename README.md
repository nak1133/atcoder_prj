# atcoder_prj
Atcoder関連の練習用リポジトリ

## 環境
- Windows + WSL2(Ubuntu24-04)
        ```
        WSL バージョン: 2.6.3.0
        カーネル バージョン: 6.6.87.2-1
        WSLg バージョン: 1.0.71
        MSRDC バージョン: 1.2.6353
        Direct3D バージョン: 1.611.1-81528511
        DXCore バージョン: 10.0.26100.1-240331-1435.ge-release
        Windows バージョン: 10.0.26200.7462
        ```
- VSCode
- Docker Desktop
- Python3.x

## セットアップ手順
1. wslの環境を作成し、必要な
```powershell
wsl --install Ubuntu24.04 --name AtcoderEnv
```
「ディストリビューションを選択してWSLに接続」でAtcoderEnvを選択して新しいVSCodeウィンドウを開く
```bash
sudo apt-get update
git clone https://github.com/nak1133/atcoder_prj.git
```
でリポジトリをクローンし、このリポジトリをファイルで開く

```bash
sudo apt-get update
sudo apt install -y nodejs npm python3-pip
sudo npm install -g atcoder-cli
pip3 install --user online-judge-tools --break-system-packages
echo 'export PATH=$PATH:$HOME/.local/bin' >> ~/.bashrc
source ~/.bashrc
```
で環境構築

以下コマンドでAtcoderにログインし、セッティング

```bash
acc login
acc config default-task-choice all
acc config default-test-dirname-format test
acc config default-template python
```

#### `acc login`ができないとき

[こちらのページ](https://kaiyou9.com/acc_and_oj_login_failed/)を参考にacc, ojのCookie情報を編集する

**ちょくちょく接続切れてしまう。**