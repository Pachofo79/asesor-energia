from flask import Flask, render_template, jsonify, request, session, redirect, url_for
from datetime import datetime, timedelta
import random
import json
import os
from functools import wraps

app = Flask(__name__)
app.secret_key = 'energetica_secret_key_2025'

# Credenciales de prueba
ADMIN_CREDENTIALS = {
    'usuario': 'admin',
    'contraseña': 'admin123'
}

# Decorador para requerir login
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if not session.get('logged_in'):
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Función para cargar usuarios desde JSON
def load_users():
    """Cargar usuarios desde users.json"""
    if os.path.exists('users.json'):
        with open('users.json', 'r', encoding='utf-8') as f:
            return json.load(f)
    return {}

# Función para guardar usuarios en JSON
def save_users():
    """Guardar usuarios en users.json"""
    with open('users.json', 'w', encoding='utf-8') as f:
        json.dump(USERS_DATA, f, indent=2, ensure_ascii=False)

# Cargar usuarios al iniciar
USERS_DATA = load_users()

# Si no hay usuarios, cargar datos de ejemplo
if not USERS_DATA:
    USERS_DATA = {
    "demo1": {
        "nombre": "María González García",
        "factura": "00012345678",
        "direccion": "Calle Mayor 15, Madrid",
        "tipo_vivienda": "Piso",
        "metros_cuadrados": 85,
        "habitantes": 3,
        "consumo_mensual": [
            {"mes": "Enero", "kwh": 1200, "euros": 220.50},
            {"mes": "Febrero", "kwh": 1350, "euros": 245.80},
            {"mes": "Marzo", "kwh": 1100, "euros": 198.30},
            {"mes": "Abril", "kwh": 950, "euros": 170.20},
            {"mes": "Mayo", "kwh": 850, "euros": 152.40},
            {"mes": "Junio", "kwh": 1000, "euros": 180.10},
        ],
        "comentarios": "Consumo alto por calefacción eléctrica antigua"
    },
    "demo2": {
        "nombre": "Juan Pérez López",
        "factura": "00098765432",
        "direccion": "Avenida Libertad 42, Barcelona",
        "tipo_vivienda": "Casa",
        "metros_cuadrados": 140,
        "habitantes": 4,
        "consumo_mensual": [
            {"mes": "Enero", "kwh": 1800, "euros": 330.00},
            {"mes": "Febrero", "kwh": 1950, "euros": 355.50},
            {"mes": "Marzo", "kwh": 1650, "euros": 298.20},
            {"mes": "Abril", "kwh": 1200, "euros": 215.40},
            {"mes": "Mayo", "kwh": 1100, "euros": 197.30},
            {"mes": "Junio", "kwh": 1350, "euros": 242.10},
        ],
        "comentarios": "Vivienda grande con piscina, consumo elevado"
    },
    "demo3": {
        "nombre": "Ana Martínez Ruiz",
        "factura": "00055555555",
        "direccion": "Plaza de la Constitución 8, Valencia",
        "tipo_vivienda": "Ático",
        "metros_cuadrados": 105,
        "habitantes": 2,
        "consumo_mensual": [
            {"mes": "Enero", "kwh": 800, "euros": 145.00},
            {"mes": "Febrero", "kwh": 750, "euros": 135.50},
            {"mes": "Marzo", "kwh": 650, "euros": 117.20},
            {"mes": "Abril", "kwh": 550, "euros": 98.60},
            {"mes": "Mayo", "kwh": 500, "euros": 89.80},
            {"mes": "Junio", "kwh": 600, "euros": 108.00},
        ],
        "comentarios": "Vivienda eficiente con buenas instalaciones"
    },
    "demo4": {
        "nombre": "Carlos Sánchez Herrera",
        "factura": "00033333333",
        "direccion": "Calle Esperanza 25, Sevilla",
        "tipo_vivienda": "Casa adosada",
        "metros_cuadrados": 120,
        "habitantes": 5,
        "consumo_mensual": [
            {"mes": "Enero", "kwh": 1500, "euros": 275.00},
            {"mes": "Febrero", "kwh": 1650, "euros": 300.20},
            {"mes": "Marzo", "kwh": 1400, "euros": 252.80},
            {"mes": "Abril", "kwh": 1100, "euros": 197.30},
            {"mes": "Mayo", "kwh": 950, "euros": 170.50},
            {"mes": "Junio", "kwh": 1200, "euros": 215.40},
        ],
        "comentarios": "Familia numerosa, necesidad de optimización"
    }
    }
    save_users()  # Guardar datos de ejemplo si no existían usuarios

def calculate_energy_savings(user_data):
    """Calcula los ahorros energéticos basados en datos reales del usuario"""
    
    ultimo_mes = user_data["consumo_mensual"][-1]
    consumo_promedio_kwh = sum(m["kwh"] for m in user_data["consumo_mensual"]) / len(user_data["consumo_mensual"])
    consumo_promedio_euros = sum(m["euros"] for m in user_data["consumo_mensual"]) / len(user_data["consumo_mensual"])
    
    metros = user_data["metros_cuadrados"]
    habitantes = user_data["habitantes"]
    
    # Recomendaciones calculadas basadas en datos reales
    recomendaciones = []
    
    # 1. Paneles solares - cálculo basado en metros²
    ahorro_solar_mensual = (consumo_promedio_kwh * 0.55)
    # Precio entre 7,000 y 15,000€ según metros
    inversion_solar = 3000 + (metros * 100)  # Rango: 7,000€ (70m²) a 15,000€ (120m²)
    payback_años = (inversion_solar / (ahorro_solar_mensual * 0.15 * 12))
    
    recomendaciones.append({
        "titulo": "Instalación de paneles solares",
        "descripcion": f"Con {metros}m² de vivienda, puedes instalar paneles que generen hasta {int(metros/10*3.5)}kW de energía limpia",
        "ahorro_mensual": round(ahorro_solar_mensual * 0.15, 2),
        "ahorro_anual": round(ahorro_solar_mensual * 0.15 * 12, 2),
        "inversion_estimada": int(inversion_solar),
        "payback_años": round(payback_años, 1),
        "categoria": "Energía Solar",
        "prioridad": "Alta",
        "impacto_reduccion": "55%",
        "tarifa_asignada": "plan_solar"
    })
    
    # 2. Mejora electrodomésticos
    consumo_electrodomesticos = consumo_promedio_kwh * 0.35  # ~35% del consumo
    ahorro_electro = consumo_electrodomesticos * 0.40
    inversion_electro = (habitantes * 1500)
    
    recomendaciones.append({
        "titulo": "Renovación de electrodomésticos a eficiencia A+++",
        "descripcion": f"Los electrodomésticos representan ~35% de tu consumo. Renovarlos podría ahorrarte hasta 40% en esa parte",
        "ahorro_mensual": round(ahorro_electro * 0.15, 2),
        "ahorro_anual": round(ahorro_electro * 0.15 * 12, 2),
        "inversion_estimada": int(inversion_electro),
        "payback_años": round(inversion_electro / (ahorro_electro * 0.15 * 12), 1),
        "categoria": "Eficiencia Energética",
        "prioridad": "Media",
        "impacto_reduccion": "14%",
        "tarifa_asignada": "plan_integral"
    })
    
    # 3. Aislamiento térmico
    perdidas_energeticas = consumo_promedio_kwh * 0.50  # ~50% por calefacción/refrigeración
    ahorro_aislamiento = perdidas_energeticas * 0.45
    inversion_aislamiento = metros * 62.5  # €62.5/m² (precio actualizado)
    
    recomendaciones.append({
        "titulo": "Mejora del aislamiento térmico",
        "descripcion": f"Con {metros}m², mejorar ventanas, puertas y aislamiento podría reducir pérdidas energéticas en 45%",
        "ahorro_mensual": round(ahorro_aislamiento * 0.15, 2),
        "ahorro_anual": round(ahorro_aislamiento * 0.15 * 12, 2),
        "inversion_estimada": int(inversion_aislamiento),
        "payback_años": round(inversion_aislamiento / (ahorro_aislamiento * 0.15 * 12), 1),
        "categoria": "Aislamiento",
        "prioridad": "Alta",
        "impacto_reduccion": "22%",
        "tarifa_asignada": "plan_esencial"
    })
    
    # 4. Domótica inteligente
    ahorro_domotica = consumo_promedio_kwh * 0.25
    inversion_domotica = 1200
    
    recomendaciones.append({
        "titulo": "Sistema de domótica inteligente",
        "descripcion": "Control automático de iluminación, climatización y electrodomésticos según presencia y hábitos",
        "ahorro_mensual": round(ahorro_domotica * 0.15, 2),
        "ahorro_anual": round(ahorro_domotica * 0.15 * 12, 2),
        "inversion_estimada": inversion_domotica,
        "payback_años": round(inversion_domotica / (ahorro_domotica * 0.15 * 12), 1),
        "categoria": "Automatización",
        "prioridad": "Media",
        "impacto_reduccion": "12%",
        "tarifa_asignada": "todas"
    })
    
    # 5. Bomba de calor
    if metros > 100:  # Solo para viviendas grandes
        ahorro_bomba = consumo_promedio_kwh * 0.30
        inversion_bomba = 5000
        
        recomendaciones.append({
            "titulo": "Bomba de calor aire-agua",
            "descripcion": f"Para tu vivienda de {metros}m², una bomba de calor puede reducir el consumo de climatización hasta 60%",
            "ahorro_mensual": round(ahorro_bomba * 0.15, 2),
            "ahorro_anual": round(ahorro_bomba * 0.15 * 12, 2),
            "inversion_estimada": inversion_bomba,
            "payback_años": round(inversion_bomba / (ahorro_bomba * 0.15 * 12), 1),
            "categoria": "Climatización",
            "prioridad": "Alta",
            "impacto_reduccion": "30%"
        })
    
    # Calcular ahorro total potencial
    ahorro_mensual_total = sum(r["ahorro_mensual"] for r in recomendaciones)
    ahorro_anual_total = sum(r["ahorro_anual"] for r in recomendaciones)
    inversion_total = sum(r["inversion_estimada"] for r in recomendaciones)
    reduccion_percentual = min(75, (ahorro_mensual_total / consumo_promedio_euros) * 100)
    
    # Comparativa con otros
    comparativa = {
        "tu_consumo": round(consumo_promedio_euros, 2),
        "vecinos_similares": round(consumo_promedio_euros * 0.85, 2),
        "promedio_espana": round(consumo_promedio_euros * 0.75, 2),
        "casas_eficientes": round(consumo_promedio_euros * 0.55, 2),
        "tu_potencial": round(consumo_promedio_euros - ahorro_mensual_total, 2)
    }
    
    # Calcular payback: inversión total / ahorro anual
    payback_promedio = inversion_total / ahorro_anual_total if ahorro_anual_total > 0 else 0
    
    return {
        "recomendaciones": recomendaciones,
        "proyeccion": {
            "ahorro_anual_actual": round(consumo_promedio_euros * 12, 2),
            "ahorro_potencial_mensual": round(ahorro_mensual_total, 2),
            "ahorro_potencial_anual": round(ahorro_anual_total, 2),
            "reduccion_percentual": round(reduccion_percentual, 1),
            "inversion_total": int(inversion_total),
            "payback_promedio": round(payback_promedio, 1),
            "roi_5años": round((ahorro_anual_total * 5 - inversion_total) / inversion_total * 100, 1)
        },
        "comparativa": comparativa,
        "consumo_actual": {
            "promedio_mensual_kwh": round(consumo_promedio_kwh, 0),
            "promedio_mensual_euros": round(consumo_promedio_euros, 2),
            "ultimo_mes_kwh": ultimo_mes["kwh"],
            "ultimo_mes_euros": ultimo_mes["euros"]
        }
    }

@app.route('/')
def landing():
    """Página de inicio/landing"""
    return render_template('landing.html')

@app.route('/detalle-consumo')
def detalle_consumo():
    """Página de detalle del consumo estimado"""
    # Obtener usuario de la sesión (el lead guardado)
    user_id = session.get('selected_user')
    
    if not user_id or user_id not in USERS_DATA:
        return render_template('landing.html')  # Redirigir si no hay usuario
    
    user_data = USERS_DATA[user_id]
    
    # Detectar si es cliente existente (demo o usuario real)
    es_cliente_existente = user_id.startswith('demo') or not user_id.startswith('lead')
    
    # Calcular ahorros según tipo de usuario
    if es_cliente_existente:
        # Ofertas especiales para clientes existentes
        savings_data = calculate_special_offers_for_client(user_data)
    else:
        savings_data = calculate_energy_savings(user_data)
    
    # Combinar datos
    data = {
        **user_data,
        **savings_data,
        "user_id": user_id,
        "es_cliente_existente": es_cliente_existente,
        "fecha_actualizacion": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    
    return render_template('detalle-consumo.html', data=data)

def calculate_special_offers_for_client(user_data):
    """Calcula ofertas especiales para clientes existentes con mayores descuentos"""
    ultimo_mes = user_data["consumo_mensual"][-1]
    consumo_promedio_kwh = sum(m["kwh"] for m in user_data["consumo_mensual"]) / len(user_data["consumo_mensual"])
    consumo_promedio_euros = sum(m["euros"] for m in user_data["consumo_mensual"]) / len(user_data["consumo_mensual"])
    
    metros = user_data["metros_cuadrados"]
    habitantes = user_data["habitantes"]
    
    recomendaciones = []
    
    # 1. Paneles solares - 40% descuento para clientes
    ahorro_solar_mensual = (consumo_promedio_kwh * 0.55)
    inversion_solar_base = 3000 + (metros * 100)
    inversion_solar = int(inversion_solar_base * 0.6)  # 40% descuento
    
    recomendaciones.append({
        "titulo": "Instalación de paneles solares - OFERTA CLIENTE",
        "descripcion": f"Instalación de paneles solares con 40% de descuento exclusivo. Con {metros}m² podrás generar hasta {int(metros/10*3.5)}kW",
        "ahorro_mensual": round(ahorro_solar_mensual * 0.15, 2),
        "ahorro_anual": round(ahorro_solar_mensual * 0.15 * 12, 2),
        "inversion_estimada": inversion_solar,
        "inversion_original": int(inversion_solar_base),
        "descuento": "40%",
        "categoria": "Energía Solar",
        "prioridad": "Alta",
        "impacto_reduccion": "55%"
    })
    
    # 2. Electrodomésticos - 25% descuento
    consumo_electrodomesticos = consumo_promedio_kwh * 0.35
    ahorro_electro = consumo_electrodomesticos * 0.40
    inversion_electro_base = habitantes * 1500
    inversion_electro = int(inversion_electro_base * 0.75)  # 25% descuento
    
    recomendaciones.append({
        "titulo": "Renovación de electrodomésticos - DESCUENTO CLIENTE",
        "descripcion": "Electrodomésticos eficiencia A+++ con 25% de descuento. Reduce hasta 40% el consumo de electrodomésticos",
        "ahorro_mensual": round(ahorro_electro * 0.15, 2),
        "ahorro_anual": round(ahorro_electro * 0.15 * 12, 2),
        "inversion_estimada": inversion_electro,
        "inversion_original": int(inversion_electro_base),
        "descuento": "25%",
        "categoria": "Eficiencia Energética",
        "prioridad": "Media",
        "impacto_reduccion": "14%"
    })
    
    # 3. Aislamiento - 30% descuento
    perdidas_energeticas = consumo_promedio_kwh * 0.50
    ahorro_aislamiento = perdidas_energeticas * 0.45
    inversion_aislamiento_base = metros * 62.5
    inversion_aislamiento = int(inversion_aislamiento_base * 0.7)  # 30% descuento
    
    recomendaciones.append({
        "titulo": "Aislamiento térmico completo - PREMIO CLIENTE",
        "descripcion": f"Aislamiento completo con 30% descuento. Para {metros}m², reduce pérdidas energéticas hasta 45%",
        "ahorro_mensual": round(ahorro_aislamiento * 0.15, 2),
        "ahorro_anual": round(ahorro_aislamiento * 0.15 * 12, 2),
        "inversion_estimada": inversion_aislamiento,
        "inversion_original": int(inversion_aislamiento_base),
        "descuento": "30%",
        "categoria": "Aislamiento",
        "prioridad": "Alta",
        "impacto_reduccion": "22%"
    })
    
    # 4. Pack Premium - 50% descuento total
    inversion_total_base = inversion_solar_base + inversion_electro_base + inversion_aislamiento_base
    inversion_total = int(inversion_total_base * 0.5)  # 50% descuento en pack
    
    ahorro_mensual_total = ahorro_solar_mensual + ahorro_electro + ahorro_aislamiento
    
    recomendaciones.append({
        "titulo": "PACK PREMIUM COMPLETO - MÁXIMO DESCUENTO",
        "descripcion": "Paneles + Electrodomésticos + Aislamiento en un solo pack con 50% de descuento total",
        "ahorro_mensual": round((ahorro_mensual_total * 0.15), 2),
        "ahorro_anual": round((ahorro_mensual_total * 0.15 * 12), 2),
        "inversion_estimada": inversion_total,
        "inversion_original": int(inversion_total_base),
        "descuento": "50%",
        "categoria": "Pack Integral",
        "prioridad": "Alta",
        "impacto_reduccion": "60%"
    })
    
    # Calcular ahorro total y proyección
    ahorro_mensual_total = sum(r["ahorro_mensual"] for r in recomendaciones)
    ahorro_anual_total = sum(r["ahorro_anual"] for r in recomendaciones)
    inversion_total = sum(r["inversion_estimada"] for r in recomendaciones)
    reduccion_percentual = min(75, (ahorro_mensual_total / consumo_promedio_euros) * 100)
    
    comparativa = {
        "tu_consumo": round(consumo_promedio_euros, 2),
        "tu_potencial": round(consumo_promedio_euros - ahorro_mensual_total, 2),
        "vecinos_similares": round(consumo_promedio_euros * 0.85, 2),
        "promedio_espana": round(consumo_promedio_euros * 0.75, 2),
        "casas_eficientes": round(consumo_promedio_euros * 0.55, 2)
    }
    
    # Calcular payback: inversión total / ahorro anual
    payback_promedio = inversion_total / ahorro_anual_total if ahorro_anual_total > 0 else 0
    
    return {
        "recomendaciones": recomendaciones,
        "proyeccion": {
            "ahorro_anual_actual": round(consumo_promedio_euros * 12, 2),
            "ahorro_potencial_mensual": round(ahorro_mensual_total, 2),
            "ahorro_potencial_anual": round(ahorro_anual_total, 2),
            "reduccion_percentual": round(reduccion_percentual, 1),
            "inversion_total": int(inversion_total),
            "payback_promedio": round(payback_promedio, 1),
            "roi_5años": round((ahorro_anual_total * 5 - inversion_total) / inversion_total * 100, 1)
        },
        "comparativa": comparativa,
        "consumo_actual": {
            "promedio_mensual_kwh": round(consumo_promedio_kwh, 0),
            "promedio_mensual_euros": round(consumo_promedio_euros, 2),
            "ultimo_mes_kwh": ultimo_mes["kwh"],
            "ultimo_mes_euros": ultimo_mes["euros"]
        }
    }

@app.route('/login', methods=['GET', 'POST'])
def login():
    """Página de login"""
    if request.method == 'POST':
        usuario = request.form.get('usuario')
        contraseña = request.form.get('contraseña')
        
        if usuario == ADMIN_CREDENTIALS['usuario'] and contraseña == ADMIN_CREDENTIALS['contraseña']:
            session['logged_in'] = True
            session['username'] = usuario
            return redirect(url_for('asesor'))
        else:
            return render_template('login.html', error='Credenciales incorrectas')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    """Cerrar sesión"""
    session.clear()
    return redirect(url_for('landing'))

@app.route('/asesor')
@login_required
def asesor():
    """Panel de asesor energético"""
    # Si no hay usuario seleccionado, usar el primero por defecto
    user_id = session.get('selected_user', 'demo1')
    
    if user_id not in USERS_DATA:
        user_id = 'demo1'
    
    user_data = USERS_DATA[user_id]
    savings_data = calculate_energy_savings(user_data)
    
    # Combinar datos
    data = {
        **user_data,
        **savings_data,
        "user_id": user_id,
        "fecha_actualizacion": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    
    return render_template('asesor.html', data=data, all_users=USERS_DATA)

@app.route('/api/users')
def api_users():
    """API para obtener lista de usuarios"""
    users_list = [
        {
            "id": user_id,
            "nombre": data["nombre"],
            "factura": data["factura"]
        }
        for user_id, data in USERS_DATA.items()
    ]
    return jsonify(users_list)

@app.route('/api/select-user', methods=['POST'])
def select_user():
    """Seleccionar usuario actual"""
    data = request.json
    user_id = data.get('user_id')
    
    if user_id in USERS_DATA:
        session['selected_user'] = user_id
        return jsonify({"success": True, "user_id": user_id})
    
    return jsonify({"success": False, "error": "Usuario no encontrado"}), 404

@app.route('/api/load-user-data')
def load_user_data():
    """Cargar datos de un usuario"""
    user_id = session.get('selected_user', 'demo1')
    
    if user_id not in USERS_DATA:
        return jsonify({"error": "Usuario no encontrado"}), 404
    
    user_data = USERS_DATA[user_id]
    savings_data = calculate_energy_savings(user_data)
    
    return jsonify({
        **user_data,
        **savings_data,
        "user_id": user_id
    })

@app.route('/api/add-custom-user', methods=['POST'])
def add_custom_user():
    """Añadir usuario personalizado con datos del formulario"""
    data = request.json
    
    # Validación básica
    required_fields = ['nombre', 'factura', 'tipo_vivienda', 'metros', 'habitantes', 'consumo_mensual']
    if not all(field in data for field in required_fields):
        return jsonify({"success": False, "error": "Faltan campos requeridos"}), 400
    
    # Generar ID único
    new_user_id = f"user_{len(USERS_DATA) + 1}_{int(datetime.now().timestamp())}"
    
    # Crear nuevo usuario
    tarifa_seleccionada = data.get('tarifa_seleccionada', 'No especificada')
    comentarios_base = data.get('comentarios', 'Usuario personalizado')
    comentarios_completo = f"{comentarios_base}. Tarifa de interés: {tarifa_seleccionada}"
    
    USERS_DATA[new_user_id] = {
        "nombre": data['nombre'],
        "factura": data['factura'],
        "cup": data.get('cup', ''),
        "direccion": data.get('direccion', ''),
        "tipo_vivienda": data['tipo_vivienda'],
        "metros_cuadrados": int(data['metros']),
        "habitantes": int(data['habitantes']),
        "consumo_mensual": data['consumo_mensual'],
        "comentarios": comentarios_completo,
        "tarifa_interes": tarifa_seleccionada
    }
    
    # Seleccionar nuevo usuario
    session['selected_user'] = new_user_id
    
    # Guardar en JSON
    save_users()
    
    return jsonify({"success": True, "user_id": new_user_id})

@app.route('/api/quick-calculate', methods=['POST'])
def quick_calculate():
    """Calculadora rápida para la landing page"""
    data = request.json
    
    # Crear datos de usuario simulados para el cálculo
    consumo_mensual_kwh = data.get('consumo_mensual', 1000)
    precio_kwh = 0.18  # €/kWh aproximado
    
    # Simular consumo mensual
    consumo_mensual = []
    meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"]
    for i, mes in enumerate(meses):
        # Variación estacional
        multiplicador = 1.1 if i < 2 else (0.8 if i < 4 else 0.9)
        kwh = int(consumo_mensual_kwh * multiplicador)
        consumo_mensual.append({
            "mes": mes,
            "kwh": kwh,
            "euros": round(kwh * precio_kwh, 2)
        })
    
    user_data = {
        "tipo_vivienda": data.get('tipo_vivienda', 'Piso'),
        "metros_cuadrados": data.get('metros', 85),
        "habitantes": data.get('habitantes', 3),
        "consumo_mensual": consumo_mensual
    }
    
    # Calcular recomendaciones
    consumo_promedio_kwh = sum(m["kwh"] for m in consumo_mensual) / len(consumo_mensual)
    metros = user_data["metros_cuadrados"]
    habitantes = user_data["habitantes"]
    
    recomendaciones = []
    
    # 1. Paneles solares
    ahorro_solar_mensual = (consumo_promedio_kwh * 0.55)
    # Precio entre 7,000 y 15,000€ según metros
    inversion_solar = 3000 + (metros * 100)  # Rango: 7,000€ (70m²) a 15,000€ (120m²)
    
    recomendaciones.append({
        "titulo": "Instalación de paneles solares",
        "categoria": "Energía Solar",
        "impacto_reduccion": "55%",
        "ahorro_mensual": round(ahorro_solar_mensual * 0.15, 2),
        "ahorro_anual": round(ahorro_solar_mensual * 0.15 * 12, 2),
        "inversion_estimada": int(inversion_solar),
        "prioridad": "Alta"
    })
    
    # 2. Electrodomésticos
    consumo_electrodomesticos = consumo_promedio_kwh * 0.35
    ahorro_electro = consumo_electrodomesticos * 0.40
    inversion_electro = (habitantes * 1500)
    
    recomendaciones.append({
        "titulo": "Renovación de electrodomésticos",
        "categoria": "Eficiencia Energética",
        "impacto_reduccion": "14%",
        "ahorro_mensual": round(ahorro_electro * 0.15, 2),
        "ahorro_anual": round(ahorro_electro * 0.15 * 12, 2),
        "inversion_estimada": int(inversion_electro),
        "prioridad": "Media"
    })
    
    # 3. Aislamiento
    perdidas_energeticas = consumo_promedio_kwh * 0.50
    ahorro_aislamiento = perdidas_energeticas * 0.45
    inversion_aislamiento = metros * 62.5  # 150% más caro
    
    recomendaciones.append({
        "titulo": "Mejora del aislamiento térmico",
        "categoria": "Aislamiento",
        "impacto_reduccion": "22%",
        "ahorro_mensual": round(ahorro_aislamiento * 0.15, 2),
        "ahorro_anual": round(ahorro_aislamiento * 0.15 * 12, 2),
        "inversion_estimada": int(inversion_aislamiento),
        "prioridad": "Alta"
    })
    
    # 4. Domótica
    ahorro_domotica = consumo_promedio_kwh * 0.25
    recomendaciones.append({
        "titulo": "Sistema de domótica inteligente",
        "categoria": "Automatización",
        "impacto_reduccion": "12%",
        "ahorro_mensual": round(ahorro_domotica * 0.15, 2),
        "ahorro_anual": round(ahorro_domotica * 0.15 * 12, 2),
        "inversion_estimada": 1200,
        "prioridad": "Media"
    })
    
    return jsonify({"recomendaciones": recomendaciones})

@app.route('/informe')
@login_required
def informe():
    """Generar informe PDF/HTML para el usuario actual"""
    # Si no hay usuario seleccionado, usar el primero por defecto
    user_id = session.get('selected_user', 'demo1')
    
    if user_id not in USERS_DATA:
        user_id = 'demo1'
    
    user_data = USERS_DATA[user_id]
    savings_data = calculate_energy_savings(user_data)
    
    # Combinar datos
    data = {
        **user_data,
        **savings_data,
        "user_id": user_id,
        "fecha_actualizacion": datetime.now().strftime("%d/%m/%Y %H:%M")
    }
    
    return render_template('informe.html', data=data)

@app.route('/api/contract', methods=['POST'])
def contract():
    """Procesar contratación y guardar usuario"""
    data = request.json
    
    # Extraer datos del contrato y de la calculadora
    contract_data = data.get('contract_data', {})
    calculator_data = data.get('calculator_data', {})
    selected_tariff = data.get('selected_tariff', {})
    
    # Validación
    if not all(key in contract_data for key in ['nombre', 'dni', 'domicilio', 'cuenta', 'email']):
        return jsonify({"success": False, "error": "Faltan campos requeridos"}), 400
    
    if not calculator_data:
        return jsonify({"success": False, "error": "Datos de cálculo no proporcionados"}), 400
    
    if not selected_tariff:
        return jsonify({"success": False, "error": "No se ha seleccionado un plan"}), 400
    
    # Simular consumo mensual basado en los datos de la calculadora
    consumo_mensual = []
    meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"]
    consumo_base = calculator_data.get('consumo_mensual', 1000)
    precio_kwh = 0.18
    
    for i, mes in enumerate(meses):
        # Variación estacional
        multiplicador = 1.1 if i < 2 else (0.8 if i < 4 else 0.9)
        kwh = int(consumo_base * multiplicador)
        consumo_mensual.append({
            "mes": mes,
            "kwh": kwh,
            "euros": round(kwh * precio_kwh, 2)
        })
    
    # Generar ID único
    user_id = f"contract_{len(USERS_DATA) + 1}_{int(datetime.now().timestamp())}"
    
    # Crear nuevo usuario con datos del contrato
    USERS_DATA[user_id] = {
        "nombre": contract_data['nombre'],
        "factura": f"CONTRACT-{user_id[:8].upper()}",
        "direccion": contract_data['domicilio'],
        "tipo_vivienda": calculator_data.get('tipo_vivienda', 'Piso'),
        "metros_cuadrados": calculator_data.get('metros', 85),
        "habitantes": calculator_data.get('habitantes', 3),
        "consumo_mensual": consumo_mensual,
        "comentarios": f"Contratado el {datetime.now().strftime('%d/%m/%Y')}. Plan: {selected_tariff.get('name', 'No especificado')}. Email: {contract_data.get('email', 'No proporcionado')}. DNI: {contract_data.get('dni', 'No proporcionado')}",
        "datos_contrato": {
            "dni": contract_data.get('dni'),
            "cuenta": contract_data.get('cuenta'),
            "email": contract_data.get('email'),
            "tarifa_seleccionada": selected_tariff.get('name', 'No especificada')
        }
    }
    
    # Seleccionar el nuevo usuario
    session['selected_user'] = user_id
    
    return jsonify({
        "success": True,
        "user_id": user_id,
        "message": "Usuario contratado y guardado correctamente"
    })

@app.route('/api/save-lead', methods=['POST'])
def save_lead():
    """Guardar lead desde landing como usuario temporal"""
    data = request.json
    
    lead_data = data.get('lead_data', {})
    calculator_data = data.get('calculator_data', {})
    selected_tariff = data.get('selected_tariff', {})
    
    # Validación
    if not all(key in lead_data for key in ['nombre', 'email', 'telefono', 'tipo_vivienda']):
        return jsonify({"success": False, "error": "Faltan campos requeridos"}), 400
    
    if not calculator_data:
        return jsonify({"success": False, "error": "Datos de cálculo no proporcionados"}), 400
    
    # Simular consumo mensual basado en los datos de la calculadora
    consumo_mensual = []
    meses = ["Enero", "Febrero", "Marzo", "Abril", "Mayo", "Junio"]
    consumo_base = calculator_data.get('consumo_mensual', 1000)
    precio_kwh = 0.18
    
    for i, mes in enumerate(meses):
        multiplicador = 1.1 if i < 2 else (0.8 if i < 4 else 0.9)
        kwh = int(consumo_base * multiplicador)
        consumo_mensual.append({
            "mes": mes,
            "kwh": kwh,
            "euros": round(kwh * precio_kwh, 2)
        })
    
    # Generar ID único para el lead
    user_id = f"lead_{len(USERS_DATA) + 1}_{int(datetime.now().timestamp())}"
    
    # Crear usuario temporal con los datos del lead
    USERS_DATA[user_id] = {
        "nombre": lead_data['nombre'],
        "factura": f"LEAD-{user_id[:8].upper()}",
        "direccion": "",  # Sin dirección aún
        "tipo_vivienda": lead_data['tipo_vivienda'],
        "metros_cuadrados": calculator_data.get('metros', 85),
        "habitantes": calculator_data.get('habitantes', 3),
        "consumo_mensual": consumo_mensual,
        "comentarios": f"Lead capturado el {datetime.now().strftime('%d/%m/%Y')}. Email: {lead_data['email']}. Tel: {lead_data['telefono']}. Plan de interés: {selected_tariff.get('name', 'No especificado')}",
        "datos_lead": {
            "email": lead_data['email'],
            "telefono": lead_data['telefono'],
            "plan_interes": selected_tariff.get('name', 'No especificado')
        }
    }
    
    # Seleccionar el nuevo usuario
    session['selected_user'] = user_id
    
    # Guardar en JSON
    save_users()
    
    return jsonify({
        "success": True,
        "user_id": user_id,
        "message": "Lead guardado correctamente"
    })

@app.route('/api/generate-contract', methods=['POST'])
def generate_contract():
    """Generar contrato completo desde el panel de asesor"""
    data = request.json
    
    user_id = data.get('user_id')
    contract_data = data.get('contract_data', {})
    
    # Validar
    if not user_id or user_id not in USERS_DATA:
        return jsonify({"success": False, "error": "Usuario no encontrado"}), 404
    
    if not all(key in contract_data for key in ['dni', 'cuenta', 'plan_seleccionado']):
        return jsonify({"success": False, "error": "Faltan campos requeridos"}), 400
    
    # Actualizar usuario con datos del contrato
    USERS_DATA[user_id]['datos_contrato'] = {
        'dni': contract_data.get('dni'),
        'cuenta': contract_data.get('cuenta'),
        'plan_seleccionado': contract_data.get('plan_seleccionado')
    }
    
    USERS_DATA[user_id]['comentarios'] = f"Contrato generado el {datetime.now().strftime('%d/%m/%Y')}. Plan: {contract_data.get('plan_seleccionado')}. DNI: {contract_data.get('dni')}"
    
    # Guardar en JSON
    save_users()
    
    return jsonify({
        "success": True,
        "message": "Contrato generado y guardado correctamente",
        "user_id": user_id
    })

@app.route('/api/find-client', methods=['POST'])
def find_client():
    """Buscar cliente existente por CUP/Número de factura"""
    data = request.json
    cup = data.get('cup')
    
    if not cup:
        return jsonify({"success": False, "error": "CUP no proporcionado"}), 400
    
    # Buscar cliente por factura/CUP
    client = None
    client_id = None
    
    for user_id, user_data in USERS_DATA.items():
        if user_data.get('factura') == cup or user_data.get('nombre') == cup:
            client = user_data
            client_id = user_id
            break
    
    if not client:
        return jsonify({"success": False, "error": "Cliente no encontrado"}), 404
    
    # Seleccionar cliente
    session['selected_user'] = client_id
    
    # Calcular recomendaciones con descuento especial para clientes
    savings_data = calculate_energy_savings(client)
    
    return jsonify({
        "success": True,
        "user_id": client_id,
        "user_data": client,
        "savings_data": savings_data,
        "message": "Cliente encontrado"
    })

@app.route('/api/client-special-offers', methods=['POST'])
def client_special_offers():
    """Obtener ofertas especiales para clientes existentes"""
    data = request.json
    user_id = data.get('user_id')
    
    if not user_id or user_id not in USERS_DATA:
        return jsonify({"success": False, "error": "Usuario no encontrado"}), 404
    
    user_data = USERS_DATA[user_id]
    
    # Calcular consumo promedio
    consumo_promedio_kwh = sum(m["kwh"] for m in user_data["consumo_mensual"]) / len(user_data["consumo_mensual"])
    metros = user_data["metros_cuadrados"]
    
    # Ofertas especiales con 30% de descuento para clientes
    ofertas = []
    
    # 1. Paneles solares con descuento cliente
    inversion_solar_cliente = int((3000 + (metros * 100)) * 0.7)  # 30% descuento
    ahorro_solar = (consumo_promedio_kwh * 0.55)
    
    ofertas.append({
        "titulo": "Paneles Solares - Descuento Cliente",
        "icon": "☀️",
        "precio": inversion_solar_cliente,
        "precio_original": int((3000 + (metros * 100))),
        "ahorro_anual": round(ahorro_solar * 0.15 * 12, 2),
        "descuento": "30%",
        "descripcion": "Instalación de paneles solares con descuento exclusivo para clientes"
    })
    
    # 2. Aislamiento completo
    inversion_aislamiento_cliente = int((metros * 62.5) * 0.8)  # 20% descuento
    ahorro_aislamiento = (consumo_promedio_kwh * 0.50 * 0.45)
    
    ofertas.append({
        "titulo": "Aislamiento Completo - Oferta Cliente",
        "icon": "🏠",
        "precio": inversion_aislamiento_cliente,
        "precio_original": int(metros * 62.5),
        "ahorro_anual": round(ahorro_aislamiento * 0.15 * 12, 2),
        "descuento": "20%",
        "descripcion": "Aislamiento térmico completo con descuento especial"
    })
    
    # 3. Renovación integral
    inversion_integral = int((inversion_solar_cliente + inversion_aislamiento_cliente) * 0.85)
    
    ofertas.append({
        "titulo": "Renovación Integral - Pack Cliente",
        "icon": "⚡",
        "precio": inversion_integral,
        "precio_original": int((3000 + metros * 100) * 0.7 + metros * 62.5),
        "ahorro_anual": round((ahorro_solar + ahorro_aislamiento) * 0.15 * 12, 2),
        "descuento": "15% adicional por pack completo",
        "descripcion": "Paneles + Aislamiento en un solo pack con máximo descuento"
    })
    
    return jsonify({
        "success": True,
        "ofertas": ofertas
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 7005))
    app.run(debug=True, host='0.0.0.0', port=port)
