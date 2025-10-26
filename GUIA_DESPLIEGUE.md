# 🚀 Guía de Despliegue - Asesor Energético

## Opciones de Hosting Gratuito para Flask

### 🏆 **OPCIÓN RECOMENDADA: Render.com**

**✅ Ventajas:**
- ✅ Gratis para siempre con tier gratuito
- ✅ Dominio `.onrender.com` incluido
- ✅ Soporte completo para Flask/Python
- ✅ SSL/HTTPS automático
- ✅ Conexión a Git (GitHub)
- ✅ Se configura en 5 minutos
- ⚠️ Nota: Se duerme después de 15 min de inactividad (se despierta automáticamente al acceder)

**📋 Pasos para desplegar:**

1. **Preparar el código:**
   ```bash
   # Crea un archivo Procfile
   echo "web: gunicorn app:app --host 0.0.0.0 --port \$PORT" > Procfile
   ```

2. **Actualizar requirements.txt:**
   ```bash
   pip freeze > requirements.txt
   # O añade directamente:
   echo "gunicorn==21.2.0" >> requirements.txt
   ```

3. **Crear archivo runtime.txt (opcional):**
   ```bash
   echo "python-3.11.0" > runtime.txt
   ```

4. **Subir a GitHub:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/TU_USUARIO/nombre-repo.git
   git push -u origin main
   ```

5. **En Render.com:**
   - Ve a https://render.com
   - Crea cuenta gratuita (GitHub OAuth)
   - Click en "New" → "Web Service"
   - Conecta tu repositorio de GitHub
   - Configuración:
     - **Build Command:** `pip install -r requirements.txt`
     - **Start Command:** `gunicorn app:app --host 0.0.0.0 --port $PORT`
     - **Environment:** Python 3
   - Click "Create Web Service"
   - ⏱️ Espera 3-5 minutos para el build
   - 🎉 ¡Tu app está online en `tu-app.onrender.com`!

---

### 🚂 **OPCIÓN 2: Railway.app**

**✅ Ventajas:**
- ✅ $5 de crédito gratis/mes (suficiente para apps pequeñas)
- ✅ Dominio `.railway.app` incluido
- ✅ Soporte excelente para Flask
- ✅ HTTPS automático
- ✅ Se configura automáticamente

**📋 Pasos:**

1. **Sube código a GitHub** (igual que arriba)

2. **En Railway:**
   - Ve a https://railway.app
   - Login con GitHub
   - "New Project" → "Deploy from GitHub repo"
   - Selecciona tu repo
   - Railway detecta Flask automáticamente
   - ⏱️ Espera 2-3 minutos
   - 🎉 ¡Listo en `tu-app.up.railway.app`!

---

### ✈️ **OPCIÓN 3: Fly.io**

**✅ Ventajas:**
- ✅ Tier gratis generoso
- ✅ Dominio `.fly.dev`
- ✅ Muy rápido
- ✅ Global CDN

**📋 Setup rápido:**

```bash
# Instala flyctl
curl -L https://fly.io/install.sh | sh

# En tu proyecto
fly launch

# Sigue las instrucciones
# Fly generará fly.toml automáticamente

# Despliega
fly deploy
```

---

### 🐍 **OPCIÓN 4: PythonAnywhere**

**✅ Ventajas:**
- ✅ Específico para Python
- ✅ Dominio `.pythonanywhere.com`
- ✅ Terminal web incluida
- ✅ Perfecto para apps Flask

**📋 Pasos:**

1. Ve a https://www.pythonanywhere.com
2. Crea cuenta gratuita
3. Sube archivos vía web o Git
4. Configura WSGI en dashboard
5. ¡Desplegado!

---

## 📝 Configuración Recomendada Rápida (Render)

### 1. Crea estos archivos en tu proyecto:

**Procfile:**
```
web: gunicorn app:app --host 0.0.0.0 --port $PORT
```

**requirements.txt (actualizado):**
```
Flask==3.0.0
gunicorn==21.2.0
```

**runtime.txt (opcional):**
```
python-3.11.0
```

### 2. Verifica que tu app.py sea compatible:

```python
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 7005)))
```

### 3. Sube a GitHub y conecta con Render

### 4. En Render, configura:
- **Build Command:** `pip install -r requirements.txt`
- **Start Command:** `gunicorn app:app --host 0.0.0.0 --port $PORT`

---

## ⚠️ Notas Importantes:

1. **users.json** - Este archivo NO se guarda en Git por defecto. Para producción, considera usar una base de datos (SQLite sería suficiente).

2. **Limite de inactividad** - En el tier gratis de Render, la app se duerme después de 15 min. La primera petición puede tardar ~30 segundos mientras se reactiva.

3. **Variable de entorno** - Render usa la variable `$PORT` automáticamente, no configures un puerto fijo.

4. **Base de datos** - Para datos persistentes, Render ofrece PostgreSQL gratuito.

---

## 🎯 Recomendación para Mañana:

**Usa Render.com** - Es la opción más rápida y sencilla:
- ⏱️ Tiempo de setup: 10 minutos
- 💰 Costo: $0
- 🔒 HTTPS: Automático
- 📱 Accesible desde: URL pública con dominio gratuito

**Pasos rápidos:**
1. `echo "web: gunicorn app:app --host 0.0.0.0 --port \$PORT" > Procfile`
2. `echo "gunicorn==21.2.0" >> requirements.txt`
3. Git init, commit, push a GitHub
4. Render → Connect GitHub → Deploy
5. ¡Listo para mañana! 🎉

---

## 📞 ¿Necesitas ayuda rápida?

Si necesitas configurar algo específico antes de mañana, puedo ayudarte a:
- Preparar los archivos necesarios
- Actualizar el código para producción
- Configurar la base de datos
- Optimizar para el hosting elegido

 ¡Solo dímelo!

