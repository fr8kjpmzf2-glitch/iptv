# Apple TV 多语言直播

## JamRun

选 **M3U URL** 添加以下地址。已订阅的设备刷新原列表即可。

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/AppleTV.m3u
```

主列表含 42 个频道。需要降低带宽时，可单独添加 [ThaiLite.m3u](https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/ThaiLite.m3u)，收录 14 个泰语频道，部分使用与主列表相同的低码率源。先试 Thai PBS、TOP NEWS、TV5 或 NBT 2HD，这几台与 One31 使用不同的主机。学习外语可另加 [CC.m3u](https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/CC.m3u)，内含抽样发现字幕的频道。无需重复导入主列表。

英语组为美国频道。ABC News Live 和 CNN Headlines 是各自独立的新闻流，播出内容和美国 ABC 综合台、CNN 有线主台会有不同。第三方直播源会随时间、地区和节目授权而变化。

**[CC]** 表示抽样时检测到字幕内容。直播各时段的字幕可用性和播放器解码能力会影响显示。Apple TV 可启用 **Settings → Accessibility → Subtitles and Captioning → Closed Captions + SDH**。播放时在字幕菜单选择 English、CC1 或 Español。节目单不提供字幕。

M3U 首行包含 [XMLTV 节目单](https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/guide.xml)。每天 09:21 UTC 计划更新，按频道 ID 匹配。数据来源为 [EPGShare](https://epgshare01.online/epgshare01/)、[epg.pw](https://epg.pw/xmltv.html)、[FreeEPG](https://free-epg.de/) 和 [MJH](https://i.mjh.nz/)。[查看最近运行记录](https://github.com/fr8kjpmzf2-glitch/iptv/actions/workflows/guide.yml)。未匹配的频道可正常尝试播放，节目时间可能与区域版本有差异。

## 自动维护

[查看最近的检测报告](STATUS.md) · [运行记录](https://github.com/fr8kjpmzf2-glitch/iptv/actions/workflows/streams.yml) · [可切换的备用地址](fallbacks.json)

计划每天 03:43 和 15:43 UTC 抽查主列表及备用源，检查 HLS 清单、媒体分片和字幕。GitHub 运行环境的网络出口和电视端不同。收到分片不能保证长时间播放流畅，云端失败也不代表电视端不可用。

目前 13 个泰语频道可自动切换。连续两轮检测失败、当轮未遇到 401、403 或 429、备用分片正常且与上轮样本不同，同时全表至少六成能取到媒体时，才更新主播放列表中的地址。不删除频道。部分备用源是同一站点的不同清晰度，主机整体故障时可能同时失效。切换后在 JamRun 刷新主列表即可。流畅版与字幕精选为独立订阅，不随主表自动切换。

## Shadowrocket · Optional module

在 iPhone 上保留已选配置文件，**Home → Global Routing → Config**。在 **Config → Modules → +** 中粘贴下方模块链接并下载，启用 **IPTV Regional Routes**。已经导入过此模块时，检查 **Update Modules**，确认电视端也已获取最新版本。不要把模块作为新的主配置导入。已有自定义 IPTV 规则时先检查重复策略。

```text
https://raw.githubusercontent.com/fr8kjpmzf2-glitch/iptv/main/IPTV.sgmodule
```

模块只含精确域名规则，依赖两端现有节点的 **Remarks** 与 [模块](IPTV.sgmodule) 完全一致。它优先处理所列域名，也可能影响其他应用对相同主机的请求。网站、跳转服务、未列出的分片域名及拉美频道继续走原配置。未修改 DNS、证书、默认策略或订阅。停用此模块即可撤销它的分流。

两端使用同一 Apple Account 时，在 **Data → iCloud** 查看自动同步选项。开启前留意，其他配置和节点数据也可能同步。到 Apple TV 检查模块、服务器和路由模式，再播放并检查连接记录。若模块未同步，可在支持 Modules 的版本手动添加同一链接。勿公开服务器 JSON、订阅网址、UUID 或二维码。

[JamRun EPG 帮助](https://jamrun.app/guides/add-epg-xmltv) · [Shadowrocket 手册](https://lowertop.github.io/Shadowrocket/) · [频道及台标索引](https://iptv-org.github.io/)
