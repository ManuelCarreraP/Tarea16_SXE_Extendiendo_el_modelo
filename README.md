# Tarea16 SXE - Extendiendo el modelo
Una vez tenemos el modo desarrollador activado e instalado el modulo de Contactos:
-------------------
Tendremos que ejecutar este comando para crear el modulo `partner_chinese_stats`:  
```bash
docker exec -it odoo18_web_chino odoo scaffold partner_chinese_stats /mnt/extra-addons
```
<br>
<img width="1146" height="23" alt="image" src="https://github.com/user-attachments/assets/ab543f7d-af96-4867-b74d-71fee6f624ad" />  

<br><br>  
Una vez ejecutado este comando modificaremos los siguientes archivos:  
· `/addons/partner_chinese_stats/__manifest__.py`
<br><br>   

· /addons/partner_chinese_stats/models/models.py  
<br><br>   


------------------------
Una vez hayamos modificado los archivos anteriores ejecutaremos el siguiente comando para reiniciar el contenedor:  
```bash
docker compose restart web
```
<img width="623" height="65" alt="image" src="https://github.com/user-attachments/assets/6d39fa9f-37d5-4189-87f2-c6f3306c875d" />


Ahora instalaremos el módulo `partner_chinese_stats`:  
<img width="957" height="746" alt="image" src="https://github.com/user-attachments/assets/5f4c0589-d251-4850-af59-c68ee22394ea" />

---------------------------
COMPROBACIÓNES
<img width="1916" height="728" alt="image" src="https://github.com/user-attachments/assets/2760935a-5438-4b23-aae7-a139d603ca6a" />  

<br><br>  
<img width="341" height="200" alt="image" src="https://github.com/user-attachments/assets/1e266a2b-1505-4064-b490-5b40ca628bd6" />




