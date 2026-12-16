# ClawDeck · จัดทีม AI ให้ทำงานด้วยกัน

ClawDeck รวมแชตกับบอต กลุ่มทำงาน บอร์ด และการตรวจรับไว้ในพื้นที่เดียว ตั้งผู้ช่วยตามบทบาท ให้ Chief ช่วยประสานเมื่องานต้องใช้หลายคน แล้วตรวจร่างและไฟล์ก่อนอนุมัติ

[เปิดเว็บไซต์](https://bbm-co-org.github.io/getClawDeck/) · [คู่มือภาษาไทยพร้อมภาพ](https://bbm-co-org.github.io/getClawDeck/guide.html) · [เริ่มงานแรก](https://bbm-co-org.github.io/getClawDeck/start.html) · [ดาวน์โหลด](https://bbm-co-org.github.io/getClawDeck/download.html) · [ศูนย์ช่วยเหลือ](https://bbm-co-org.github.io/getClawDeck/help.html)

![หน้าแชต ClawDeck พร้อม Chief และทีมผู้เขียนกับผู้ตรวจ](assets/screens/01-bots.webp)

## สร้างพื้นที่จากงานที่ต้องการ

ในแอป กด **สร้างพื้นที่** บอกงาน ให้ AIร่างทีมเมื่อมีการเชื่อมต่อ แล้วตรวจชื่อ/บทบาท/คำสั่งก่อนสร้าง หากต้องการต้นแบบหรือสร้างเอง เปิด **ตัวเลือกเพิ่มเติม** แล้วเลือก **ทีมและบริบท** หรือ **ทีมพร้อมตัวอย่างงาน** ตามที่มีให้ ตรวจสถานะ Powerหลังสร้าง เพราะการสร้างเองอาจเริ่มพื้นที่ ต่างจากการนำเข้าร่าง AIที่ยังหยุดอยู่ การสร้างพื้นที่ไม่ยืนยันว่าบอตมีโมเดลและตอบได้แล้ว

- [ต้นแบบพื้นที่ทำงาน](templates/workspaces/) มีทีมคอนเทนต์ธุรกิจเล็ก ทีมเตรียมข้อเสนอขาย ทีมตอบลูกค้า ทีมสรุปประชุม และทีมสร้างบทเรียน
- [วงร่าง–ตรวจ–แก้ทั้งห้าเทมเพลต](templates/workspaces/WORKFLOWS.md) ใน Public Preview 0.1.0-dev.5: ปรับบรีฟและเกณฑ์ เลือกบอต แล้วส่งฉบับที่ตรวจผ่านขึ้น Board ให้คนรับงาน รวมอยู่ใน DMG Public Preview 0.1.0-dev.5 แล้ว
- [คลังคำสั่งตัวอย่าง](templates/prompts/) ใช้คัดลอกไปส่งให้บอตที่คุณมีอยู่แล้ว
- [เดโมการตรวจรับไฟล์](https://bbm-co-org.github.io/getClawDeck/#demo) บันทึกจาก UI รุ่น `998c269` ใช้ไฟล์และข้อมูล QA สมมติ

## ให้ AI ช่วย setup และปรับคำสั่ง · dev.30

[คู่มือ setup พร้อมภาพ dev.30](https://bbm-co-org.github.io/getClawDeck/setup.html): บอกงาน → AI ร่างทีม → ตรวจแก้ → สร้างพื้นที่ ใช้ Antigravity CLI หรือ AI ที่ตั้งไว้ให้อัตโนมัติ ภาพ dev.30 แสดงต้นแบบ/การเชื่อมต่อในตัวเลือกเพิ่มเติม; UI ปัจจุบันแสดง เริ่มจากต้นแบบ โดยตรง ส่วนตัวเลือกนำเข้า/การเชื่อมต่ออยู่ในตัวเลือกเพิ่มเติม การตั้งตัวช่วยกับการเปิดโมเดลให้บอต/Chief เป็นคนละขั้นและผูกแต่ละพื้นที่

คู่มือ/Academy ทั้ง8บทปรับขั้นตอนตามdev30 พร้อมภาพจากแอปที่ติดตั้งบนข้อมูล QA ร่างทีม Antigravityจริงหนึ่ง invocation แล้วตรวจและสร้างทีมที่ยังหยุดอยู่ ภาพอื่นเป็นข้อมูลเตรียมเพื่ออธิบายหน้าจอ ไม่รับรองผลทดลองของผู้เริ่มต้น ดู [ที่มาและผลตรวจ](docs/work/WORK-20261213-academy-dev30.md) ผล Codex/Claude รุ่นก่อนยังคงวันที่และ revision ในบันทึกเดิม

## รุ่น dev.24 · ใช้ runtime มาตรฐาน

ปรับ scope และการร่างตาม Chief/manual พร้อม optional history receipt ฝั่ง ClawDeck ใช้ official thClaws0.159.0 แยกตามเดิม ไม่บรรจุ fork และไม่อ้างว่าแก้ native lease/history durability แล้ว ดู [ขอบเขตรุ่น](docs/work/WORK-20261212-standard-preview-dev24.md)

## รุ่นรวมฐานสถาปัตยกรรม dev.23

รุ่นนี้รวมทั้ง ancestry จาก `codex/assistant-preview-deploy` และ main ที่เผยแพร่ public dev.8 แล้ว ครอบคลุม Agent Services/การทำงานต่อของ Chief, policy และขอบเขต Instructions, delegated tools พร้อมหลักฐาน, การตรวจรับฉบับปัจจุบัน, วันที่จากระบบ, คิวข้อความ/ยกเลิกก่อนเริ่ม/Stop/recovery, แนบไฟล์ข้อความได้สูงสุด 4 ไฟล์ และหน้าผลลัพธ์ที่แยกข้อมูลเทคนิคให้อ่านง่าย คงตัวช่วย setup/แก้คำสั่งและ API/CLI ไว้ครบ

เลข dev.23 ต่อจากทั้ง public dev.8 และ local experimental dev.22 การรวมนี้ไม่ได้เพิ่ม parallel native sessions, private-chat migration หรือแก้ข้อค้นพบ native lease/history-durability ที่ยังเป็นงานค้าง ดู [บันทึกขอบเขตรุ่นรวม](docs/work/WORK-20261212-unified-preview-dev23.md)

## Public Preview dev.30

สร้างพื้นที่ → บอกงาน → AI ร่างทีม → ตรวจแก้ → สร้าง ใช้ AI ที่ตั้งไว้ให้อัตโนมัติ ต้นแบบ/การเชื่อมต่อเป็นตัวเลือกเพิ่มเติม รองรับ Antigravity CLI สำหรับตัวช่วยและบอต/Chief ที่ Owner เปิดในแต่ละพื้นที่ แชตใหม่เลือกส่วนตัวได้; ประวัติเดิมยังแชร์ตามสิทธิ์เดิม

ดู [ขั้นตอนรุ่นปัจจุบัน](https://bbm-co-org.github.io/getClawDeck/download.html#create-workspace) และ [ขอบเขตการเผยแพร่](docs/work/WORK-20261213-public-dev30.md) คู่มือ/ภาพเดิมยังคงเลขรุ่นและวันที่เดิม

## Public Preview dev.78

เลือก Newsroom (AI/Hamster/Security) หรือ Reports ตอนสร้างพื้นที่ใหม่ ได้ทีม โครงการ กลุ่ม และนิยาม Workflow โดยไม่มี Run/กำหนดการ/คีย์/ประวัติติดไป สร้างได้โดยไม่ใช้ AI และยังเปิด AI เพื่อปรับคำสั่งก่อนสร้างได้

เพิ่ม Automations สำหรับ Workflow ใช้ซ้ำ กำหนดการแต่ละครั้ง/ทำซ้ำ รอบงานและเหตุการณ์ เชื่อม Project/Working Group กับ Board แต่ละรอบมี input/status/output แยกกัน นิยามกำหนด document/table/text-data/media bundle ได้ และเลือก assigned bot หรือ standard thClaws + private MCP พร้อมโมเดล/connection ในขั้นที่รองรับ ตรวจผลงาน ขอแก้เฉพาะส่วน ใช้ส่วนที่ผ่านต่อ และเทียบรุ่นเดิมได้

ตัวเลือกภาพ/ชุดภาพ/คลิปต่อแพลตฟอร์มอยู่ใน media bundle การเชื่อมต่ออยู่ Workspace settings การเรียกโมเดล/สร้างสื่ออาจใช้เครดิต ไม่มี publication connector, workflow loop หรือ arbitrary harness/provider selector การอนุมัติไม่ใช่การ publish และ Board Kanban column UX ยังมีข้อค้าง ภาพ/ผลทดลองเดิมยังคงวันที่และขอบเขตเดิม ดู [บันทึกรุ่น](docs/work/WORK-20261216-public-dev77.md)

## ดาวน์โหลดและติดตั้ง

- **Public repo นี้** มีเว็บ เดโม และต้นแบบ [ดาวน์โหลด ZIP](https://github.com/BBM-Co-ORG/getClawDeck/archive/refs/heads/main.zip)
- **แอป ClawDeck Public Preview 0.1.0-dev.78** สำหรับ Mac Apple Silicon และ macOS 13 ขึ้นไป: [ดาวน์โหลด DMG](https://github.com/BBM-Co-ORG/getClawDeck/releases/download/v0.1.0-dev.78/ClawDeck-0.1.0-dev.78-Apple-Silicon.dmg) · [รายละเอียดรุ่นและ SHA-256](https://github.com/BBM-Co-ORG/getClawDeck/releases/tag/v0.1.0-dev.78) แพ็กเกจรวม Python แล้ว เปิดแอปที่พอร์ต `18801` ส่วนซอร์สและรุ่นพัฒนาล่าสุดอยู่ใน [repo สำหรับผู้ได้รับสิทธิ์ทดลอง](https://github.com/BBM-Co-ORG/clawdeck)
- **thClaws** ใช้รันบอตและเครื่องมือ ดาวน์โหลด [thClaws 0.159.0 Universal สำหรับ macOS](https://github.com/thClaws/thClaws/releases/download/v0.159.0/thclaws-v0.159.0-universal-apple-darwin.dmg) และติดตั้งใน `/Applications`

[ดูขั้นตอนติดตั้งและตั้งค่าโมเดล](https://bbm-co-org.github.io/getClawDeck/download.html)

## Runtime และความพร้อมใช้งาน

Public Preview รุ่นแรกของ ClawDeck เริ่มให้ทดลองบน Mac และยังไม่ได้ทดสอบบน Windows แพ็กเกจ Preview รวม Python แล้ว ส่วนการรันจากซอร์สต้องใช้ Python 3.10 ขึ้นไป การรันบอตใช้ thClaws 0.159.0 และ Ollama พร้อมโมเดลหรือ OpenCode Go ที่ตั้งค่าแล้ว การเชื่อมต่อ Hermes อยู่ระหว่างทดลองและยังไม่มีตัวเลือกในหน้าแอป

## Built on Open Shoulders — Architecture Story & Credits

ClawDeck เริ่มจากคำถามของเจ้าของงานและทีมเล็ก: เมื่อมีผู้ช่วย AI หลายตัว จะจัดบทบาท คุยร่วมกัน และตามงานกับไฟล์ในที่เดียวได้อย่างไร? เราจึงสร้างพื้นที่เชื่อมแชต กลุ่มทำงาน บอร์ด และไฟล์อ้างอิงเข้าด้วยกัน วงร่าง–ตรวจ–แก้เป็นหนึ่งในรูปแบบการทำงานร่วมกันที่เลือกใช้ได้

สิ่งที่เราพัฒนาคือชั้นการจัดทีมและตรวจรับงาน ส่วนการรันบอต เครื่องมือ และโมเดลเกิดขึ้นได้จากผลงานของโครงการและผู้ให้บริการต่อไปนี้ เราขอบคุณผู้สร้างและผู้ร่วมพัฒนาที่ทำให้ ClawDeck ต่อยอดได้:

| ชั้น | โครงการ / ผู้สร้าง | หน้าที่ใน ClawDeck |
| :--- | :--- | :--- |
| การจัดทีมและตรวจรับ | ClawDeck | บรีฟ บทบาท Working Groups วงร่าง–ตรวจ–แก้ บอร์ด ประวัติ และไฟล์อ้างอิง โดยคนยังเป็นผู้รับงาน |
| Agent runtime — ติดตั้งแยก | [thClaws](https://thclaws.ai/) · [ซอร์สและผู้ร่วมพัฒนา](https://github.com/thClaws/thClaws) | รัน workspace บอตและเครื่องมือ ผ่าน Supervisor และ Agent HTTP API ในเส้นทางหลักของ Preview |
| โมเดลบนเครื่อง — ทางเลือก | [Ollama](https://ollama.com/) · [model library](https://ollama.com/library) | รันโมเดลที่ผู้ใช้ติดตั้ง โมเดลแต่ละตัวมีผู้สร้างและสัญญาอนุญาตของตนเอง |
| บริการและข้อมูลในเครื่อง | [Python / PSF](https://www.python.org/) · [SQLite](https://www.sqlite.org/about.html) · [Astral python-build-standalone](https://github.com/astral-sh/python-build-standalone) | บริการในเครื่องและฐานข้อมูล แพ็กเกจ Preview รวม Python แล้ว |
| การแสดงผลและตัวอักษร | [markdown-it](https://github.com/markdown-it/markdown-it) · [Anuphan](https://github.com/cadsondemak/Anuphan) · [Manrope](https://github.com/googlefonts/manrope) · [Noto Sans Thai](https://github.com/notofonts/thai) | Markdown ในแอปและฟอนต์ที่ใช้ในแอป/เว็บไซต์ พร้อมไฟล์สัญญาอนุญาตของแต่ละชุด |

ClawDeck ไม่ได้สร้างโมเดล AI เอง และการรันแอปบนเครื่องไม่ได้แปลว่าทุกขั้นตอนออฟไลน์ หากเลือก API ภายนอก ข้อความและบริบทจะถูกส่งไปยังบริการนั้น รุ่น Preview ไม่รวมเครดิตโมเดล ชื่อโครงการข้างต้นเป็นเครดิตของเทคโนโลยี ไม่ได้หมายถึงการรับรองหรือความร่วมมืออย่างเป็นทางการ

[อ่านเรื่องราวและเครดิตบนเว็บ](https://bbm-co-org.github.io/getClawDeck/credits.html) · [NOTICE: หน้าที่ แหล่งต้นทาง และสัญญาอนุญาต](NOTICE)

ที่เก็บนี้ใช้เผยแพร่เว็บไซต์ เดโม และต้นแบบ หากแจ้งปัญหาผ่าน [GitHub Issues](https://github.com/BBM-Co-ORG/getClawDeck/issues) ให้ใช้ข้อมูลตัวอย่างเพราะเป็นพื้นที่สาธารณะ

## สัญญาอนุญาต

โค้ด ClawDeck ใช้ [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) ฟอนต์ที่ใช้บนเว็บเผยแพร่พร้อมสัญญาอนุญาตของแต่ละชุดใน [assets/fonts](assets/fonts/)

## ClawDeck Academy ภาษาไทย

[Academy](academy.html) เป็นหลักสูตรเริ่มจากศูนย์ 8 บท มีตัวอย่างโจทย์คัดลอกได้ ผลที่ควรเห็น แบบฝึกหัดและเกณฑ์ตรวจสำเร็จ รวมโครงงานใช้ทีมสร้างคู่มือและเว็บ ภาพ QA ระบุวันที่/ข้อมูลสมมติ และระบุการแก้ Instructions ที่รวมใน dev.24 แล้ว พร้อมรักษาวันที่/ข้อจำกัดของภาพและตัวอย่างเดิม [บันทึกงาน](docs/work/WORK-20261212-academy-th.md) ระบุผลตรวจและสิ่งที่ยังต้องทดลองกับคนจริง

Newsroom/Reports templates are maintained in [templates/workspaces](templates/workspaces/README.md), downloaded as bounded data by dev.78+. They are not embedded in the app distribution. Existing workspaces are not overwritten by catalog refresh.
