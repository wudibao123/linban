# 灵伴 · 网页版

`com.liquidmate` 的原始 Android 工程（Kotlin + Compose）编译成 **Kotlin/Wasm**，在浏览器里跑的就是原版界面和原版逻辑，不是照着截图重画的。

## 直接部署到 GitHub Pages

这个目录整个推上去就能用（纯静态，不需要任何服务器）：

```bash
git init
git add .
git commit -m "灵伴网页版"
git branch -M main
git remote add origin https://github.com/<你的用户名>/<仓库名>.git
git push -u origin main
```

然后在仓库 Settings → Pages 里把 Source 选成 `main` / `root`。

部署后的地址形如 `https://<用户名>.github.io/<仓库名>/`。应用会自己从这个域名反推出扩展仓库地址
（`xxx.github.io/repo` → `github.com/xxx/repo`），在需要扩展时把链接直接摆给你。

> `.nojekyll` 一定要留着，否则 GitHub 会吞掉 `composeResources/` 下的字体和图片。

## 浏览器扩展（装一次，之后都能用）

网页版有两件事浏览器自己做不到，靠扩展补：

1. **跨域转发** —— 有些 API 不出 `Access-Control-Allow-Origin`，页面直连会被 CORS 拦。扩展在 background 里带着 host 权限发，不受这条限制。
2. **免费模式** —— 驱动你自己登录的 DeepSeek 网页版收发消息（不花 API 额度）。扩展把原工程的 `dsx.js` 注入 `chat.deepseek.com` 的主世界，再把状态回传给灵伴页面。

安装：

1. 下载 `灵伴-网页增强扩展.zip` 并解压（或直接用本目录下的 `extension/liquidmate-bridge/`）
2. Chrome / Edge 打开 `chrome://extensions`（Edge 是 `edge://extensions`）
3. 打开右上角「开发者模式」→「加载已解压的扩展程序」→ 选解压出来的 `liquidmate-bridge` 文件夹
4. 回到灵伴页面刷新，页面右上角会检测到扩展

扩展会自己判断平台：Windows / macOS / Linux 全功能；安卓 / iOS 只开跨域转发（移动版浏览器本来就不支持扩展）。

## 哪些功能在网页上是怎么处理的

| 功能 | 网页版 |
| --- | --- |
| 聊天、角色、日记、朋友圈、相册 | 原版代码原样跑，真实请求 API |
| 液态玻璃调参台 | 原样跑（不依赖任何权限） |
| 换壁纸 / 导入背景图 | 浏览器文件选择器 + canvas 压缩成 data URL |
| 备份 / 导入 | 浏览器下载 + 文件选择，只存 API 配置、角色、聊天记录 |
| 语音合成（TTS） | 真实请求 OpenAI / DeepSeek / 自定义端点，`<audio>` 播放 |
| 联网搜索 / 网页抓取 | 真实 fetch（DeepSeek 的接口允许跨域） |
| 免费模式 | 扩展驱动 DeepSeek 网页登录态 |
| 终端引擎、内核安装、插件、Shizuku | 提示「请安装正式版 APK」 |
| 系统日历读写 | 提示「请安装正式版 APK」 |
| 本地模型（Ollama / llama.cpp） | 提示「无法加载模型」 |

## 本地预览

```bash
python3 serve.py 8231
# 打开 http://127.0.0.1:8231/
```

Wasm 必须走 http(s)，`file://` 双击打开是跑不起来的。
