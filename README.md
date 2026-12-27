# 中大寒招 · 公众号 Markdown 编辑器

非官方学生作品。直接打开 index.html 即可编辑，所有脚本和默认插画均内嵌，无需构建。正文保存在当前浏览器，本地文件模式的存储可用性取决于浏览器。引用外部图片时会请求对应 HTTPS 服务器。

## 使用

左侧编辑，右侧切换主题、字号和手机视图。工具栏支持标题、加粗、引用、列表和图片。复制后在微信公众平台正文区粘贴，单独填写标题，检查正文是否保留了重复标题。微信可能删改样式或过滤图片，请在后台重新上传图片并发送手机预览。示例中的 campus.png 可从导出菜单下载，源图见 campus.svg。导入仅支持文本，图片请使用公开 HTTPS 链接。

## 发布

解压后在本目录运行 python deploy.py（需要 Python 3、Git 和 GitHub CLI）。程序将使用当前 gh 账号创建公开仓库 sysu-wx-md，遇到同名仓库不会覆盖。也可在 GitHub 新建仓库，把 index.html 上传至 main 根目录，在 Settings → Pages → Deploy from a branch 选择 main 和 /(root)，保存。

## 第三方组件

Marked、DOMPurify 和 Lucide 图标的许可声明附在 index.html 末尾。
