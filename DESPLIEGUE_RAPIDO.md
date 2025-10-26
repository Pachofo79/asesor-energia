# 🚀 Despliegue Rápido - Listo para Mañana

## ✅ Ya está TODO preparado en tu proyecto

Los siguientes archivos están listos para producción:
- ✅ `Procfile` - Configuración para Render/Railway
- ✅ `requirements.txt` - Con gunicorn incluido
- ✅ `app.py` - Compatible con variable PORT
- ✅ `.gitignore` - Ignora archivos sensibles

---

## 📋 Pasos para desplegar (10 minutos)

### **Opción 1: Render.com (RECOMENDADO - Más fácil)**

1. **Crear cuenta en GitHub** (si no tienes):
   - Ve a https://github.com
   - Crea cuenta gratis
   - Instala GitHub Desktop (opcional pero más fácil)

2. **Subir código a GitHub:**
   ```bash
   cd /home/hector/PycharmProjects/endesa_v2
   git init
   git add .
   git commit -m "Initial commit - Asesor Energético"
   git branch -M main
   
   # Ve a github.com → New repository → Crea repo "asesor-energetico"
   # Luego ejecuta:
   git remote add origin https://github.com/TU_USUARIO/asesor-energetico.git
   git push -u origin main
   ```
   
   **O mejor: Usa GitHub Desktop:**
   - Abre GitHub Desktop
   - File → Add Local Repository
   - Selecciona `/home/hector/PycharmProjects/endesa_v2`
   - Publish repository
   - ✅ Listo

3. **Desplegar en Render:**
   - Ve a https://render.com
   - Sign up con GitHub (botón "Sign up")
   - Click en "New" → "Web Service"
   - Conecta tu repositorio de GitHub
   - Configura:
     - **Name:** asesor-energetico (o el que quieras)
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn app:app --host 0.0.0.0 --port $PORT`
     - **Plan:** Free
   - Click "Create Web Service"
   - ⏱️ Espera 3-5 minutos
   - 🎉 **¡Listo!** Tu app está en `asesor-energetico.onrender.com`

4. **Accede a tu app:**
   - Landing: `https://tu-app.onrender.com/`
   - Login: `https://tu-app.onrender.com/login` (admin/admin123)
   - Panel: `https://tu-app.onrender.com/asesor`

---

### **Opción 2: Railway.app (Alternativa rápida)**

1. **Sube a GitHub** (paso 1-2 de arriba)

2. **Despliega en Railway:**
   - Ve a https://railway.app
   - Login con GitHub
   - "New Project" → "Deploy from GitHub repo"
   - Selecciona tu repo
   - Railway hace todo automáticamente
   - Espera 2-3 minutos
   - 🎉 Listo en `tu-app.up.railway.app`

---

## ⚙️ Configuración Avanzada (Opcional)

### Si usas Render y quieres datos persistentes:

1. En el dashboard de Render:
   - "New" → "PostgreSQL"
   - Crear base de datos gratis
   - Copiar la "Internal Database URL"
   - En tu Web Service → Environment:
     - Add: `DATABASE_URL` = (la URL que copiaste)

2. Actualizar `app.py` para usar PostgreSQL (te lo preparo si lo necesitas)

---

## 📱 Acceso para mañana:

Una vez desplegado, tendrás URLs como:
- **Prueba pública:** `https://tu-app.onrender.com`
- **Login panel:** `https://tu-app.onrender.com/login`
  - Usuario: `admin`
  - Contraseña: `admin123`

---

## 🔧 Solución de problemas:

### "Se duerme después de 15 minutos"
- ✅ Es normal en el tier gratis de Render
- ✅ Se reactiva automáticamente al acceder (tarda ~30 seg)

### "No carga las imágenes"
- ✅ Verifica que `static/` esté en tu repo
- ✅ Render sirve archivos estáticos automáticamente

### "Error 500"
- ✅ Ve a Logs en Render dashboard
- ✅ Revisa los errores específicos

---

## 💡 Consejo Rápido:

**Para tener la app online PARA MAÑANA:**

1. **Ahora (5 min):** Sube a GitHub con GitHub Desktop
2. **Mañana (10 min):** Despliega en Render en 3 clicks
3. **Listo:** Tienes URL pública

**O mejor, despliega AHORA y mañana solo compartes el link.**

---

¿Necesitas ayuda en algún paso? Dímelo y te guío.

