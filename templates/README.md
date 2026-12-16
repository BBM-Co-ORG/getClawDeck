# ClawDeck Templates · คลังต้นแบบและคำสั่งตัวอย่าง

เลือกจุดเริ่มต้นที่เหมาะกับงาน ดาวน์โหลดไฟล์จากลิงก์ Raw หรือใช้ GitHub **Code → Download ZIP** เพื่อรับทั้งคลัง ไม่มีคีย์หรือบัญชีผู้ใช้ ต้นแบบทีมเดิมมีข้อมูลสมมติ ส่วนต้นแบบ Workflow ใหม่เริ่มจากข้อมูลจริงที่ผู้ใช้ให้หรือเครื่องมือค้นได้

| หมวด | ใช้เมื่อ | วิธีใช้ |
| --- | --- | --- |
| [Workspace templates](workspaces/) | ต้องการทีม บทบาท และพื้นที่พร้อมเริ่ม | เลือกต้นแบบใน New workspace ของ ClawDeck |
| [Prompt templates](prompts/) | มีบอตอยู่แล้วและต้องการคำสั่งสำหรับงาน | คัดลอกข้อความ เติมข้อมูล แล้วส่งใน Bots หรือ Rooms |

Workspace templates มีข้อมูลทีม/บริบทและตัวอย่างงาน ส่วน Prompt templates ใช้แยกได้ ไม่ต้องสร้าง workspace ใหม่ คลังนี้เปิดทางให้เพิ่มต้นแบบประเภทอื่นภายหลังโดยไม่รวมทุกอย่างไว้ในหน้าสร้าง workspace

การดาวน์โหลด JSON ไว้อ่านหรือแก้ไม่ได้หมายความว่าแอปมีปุ่มอัปโหลด JSON อิสระ หน้า New workspace อ่านเฉพาะ catalog ที่เผยแพร่ไว้ การเพิ่มต้นแบบใหม่ให้ส่งการเปลี่ยนแปลงเข้าคลังแล้วสร้าง catalog ตามคู่มือแต่ละหมวด

การนำเข้าต้นแบบไม่เริ่ม Agent อัตโนมัติ การส่งคำสั่งให้บอตจริงต้องเตรียม thClaws และโมเดลก่อน และอาจมีค่าใช้จ่ายตามผู้ให้บริการ ห้ามใส่ข้อมูลลับใน GitHub Issues หรือไฟล์ที่ส่งเข้าคลังสาธารณะ

## จุดเริ่มต้นสำหรับแอปและเครื่องมือ

เริ่มที่ [index.json](index.json) (`version: 1`) แล้วอ่าน `collections[].index` เพื่อเปิดรายการของแต่ละหมวด:

- [workspaces/index.json](workspaces/index.json) — ข้อมูลทีม/ตัวอย่างงาน พร้อม `file` ชี้ไป template.json และ `readme` ของแต่ละต้นแบบ
- [prompts/index.json](prompts/index.json) — รายการคำสั่ง พร้อม `file` ชี้ไปไฟล์ Markdown ที่คัดลอกได้

ทุก path อ้างอิงจากโฟลเดอร์ของ index ที่บรรจุมัน ไฟล์ Markdown และ JSON เป็นเนื้อหาสำหรับอ่านหรือนำเข้า ไม่มีคำสั่งติดตั้งหรือ execution hook ใน index แอป ClawDeck อ่านเฉพาะ collection/workspace schema ที่รองรับ ส่วน prompt เปิดอ่านและคัดลอกเอง

ต้นแบบพื้นที่พร้อม Workflow: [Newsroom รวม AI News](workspaces/newsroom-workflows/) และ [Reports](workspaces/report-workflows/) ต้องใช้ dev.78+ ดู [รายการและความเข้ากันได้](workspaces/workflow-index.json) ทั้งสองอยู่ใน public repo แอปโหลดผ่านตัวอ่านกลาง ไม่ฝังใน distribution และไม่ส่งให้แอปเก่าผ่าน catalog เดิม
