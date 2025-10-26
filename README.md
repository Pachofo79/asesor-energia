# 🏠 Asesor Energético

Aplicación web inteligente para el análisis y optimización del consumo energético en hogares españoles.

## 📋 Características

- **Landing Page**: Presentación moderna y profesional del servicio
- **Panel de Asesor**: Dashboard completo con análisis de consumo
- **Datos de Test**: Información simulada para demostración
- **Diseño Responsive**: Adaptado a dispositivos móviles y escritorio
- **Colores Corporativos**: Azul claro, gris claro y blanco

## 🚀 Instalación y Uso

### En Windows

1. **Instalar dependencias** (primera vez):
   ```bash
   instalar_dependencias.bat
   ```

2. **Iniciar la aplicación**:
   ```bash
   inicio.bat
   ```

3. **Abrir en el navegador**:
   - http://localhost:7005

### En Linux/Mac

1. **Instalar dependencias**:
   ```bash
   pip3 install -r requirements.txt
   ```

2. **Dar permisos de ejecución**:
   ```bash
   chmod +x inicio.sh
   ```

3. **Iniciar la aplicación**:
   ```bash
   ./inicio.sh
   ```

4. **Abrir en el navegador**:
   - http://localhost:7005

## 📁 Estructura del Proyecto

```
endesa_v2/
├── app.py                      # Aplicación Flask principal
├── requirements.txt             # Dependencias del proyecto
├── inicio.bat                  # Script de inicio para Windows
├── inicio.sh                   # Script de inicio para Linux/Mac
├── instalar_dependencias.bat   # Instalación de dependencias
├── templates/
│   ├── landing.html            # Landing page
│   └── asesor.html             # Panel de asesor energético
└── static/
    └── css/
        ├── landing.css         # Estilos landing page
        └── asesor.css          # Estilos panel de asesor
```

## 🎨 Secciones de la Aplicación

### Landing Page (`/`)
- Hero section con call-to-action
- Presentación de servicios
- Ventajas y beneficios
- Estadísticas de impacto
- Diseño moderno y profesional

### Panel de Asesor (`/asesor`)
- **Dashboard de métricas**: Consumo actual, gasto mensual, ahorro potencial
- **Gráfico de evolución**: Visualización del consumo mensual
- **Recomendaciones**: 5 sugerencias personalizadas con estimaciones
- **Comparativa**: Análisis vs otros hogares
- **Sidebar de navegación**: Acceso rápido a secciones

## 📊 Datos de Test

La aplicación incluye datos de prueba realistas:
- Consumo mensual histórico (6 meses)
- 5 recomendaciones de ahorro energético
- Comparativas con hogares similares
- Proyecciones de ahorro potencial
- Datos actualizables en tiempo real

## 🎨 Paleta de Colores

- **Azul claro**: `#8EC5FC` - Énfasis y fondos suaves
- **Azul medio**: `#5BB5FC` - Elementos interactivos
- **Azul oscuro**: `#3B82F6` - Títulos y acciones principales
- **Gris claro**: `#F3F4F6` - Fondos alternativos
- **Gris medio**: `#E5E7EB` - Bordes y separadores
- **Gris oscuro**: `#9CA3AF` - Textos secundarios
- **Blanco**: `#FFFFFF` - Fondos principales

## 🛠️ Tecnologías Utilizadas

- **Backend**: Flask (Python)
- **Frontend**: HTML5, CSS3, JavaScript
- **Gráficos**: Chart.js
- **Diseño**: CSS Grid, Flexbox
- **Iconos**: Emojis nativos

## 📝 Notas

- La aplicación está configurada para ejecutarse en el puerto **7005**
- Compatible con Windows, Linux y Mac
- Navegadores recomendados: Chrome, Firefox, Edge, Safari
- Los datos se generan dinámicamente para cada sesión

## 🤝 Desarrollo

Este proyecto fue desarrollado para demostración con:
- Interfaz profesional y moderna
- Funcionalidades completas con datos de test
- Experiencia de usuario optimizada
- Diseño corporativo consistente

---

**© 2025 Asesor Energético Inteligente**

