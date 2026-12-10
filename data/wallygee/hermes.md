# Wallygee/Hermes

## Resumen

Vektor es un agente de IA personal distribuido como repositorio de Hugging Face bajo el identificador Wallygee/Hermes, desarrollado por Wallace J. Thomas III (VektorFlow Software Systems). No se trata de un modelo de pesos abiertos, sino de una aplicación Python que orquesta llamadas a modelos de terceros (Groq, Gemini, OpenRouter y modelos locales) mediante una cascada de proveedores gratuitos. Su tesis central es evitar el pago por inferencia: enruta cada petición al primer proveedor gratuito disponible y registra el coste de cada llamada en un libro contable que siempre marca 0,00 dólares.

El proyecto se inspira en conceptos de diseño del agente Hermes de Nous Research (licencia MIT), aunque el autor declara que Vektor es un diseño original con arquitectura propia. La ficha del repositorio no incluye información sobre arquitectura de red neuronal, número de parámetros ni longitud de contexto, porque el artefacto publicado es el código del agente, no los pesos de un modelo. La licencia declarada es Apache 2.0.

Su relevancia actual reside en la propuesta de un agente que funciona sobre hardware ya existente (incluido un teléfono Android con Termux) y que prioriza la transparencia de costes y la degradación honesta frente al fallo silencioso. La versión documentada en la model card llega a la 0.5.0 e incorpora identidad persistente, herramientas web securizadas, control del teléfono, integración con Composio y modo de voz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el artefacto es un agente en Python, no un modelo de pesos) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (depende del proveedor seleccionado en cada llamada) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (código Python; no se publican pesos) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado. Vektor es una capa de orquestación que selecciona un modelo de lenguaje subyacente en cada turno según una cascada de proveedores: primero local, después Groq gratuito, Gemini gratuito y OpenRouter gratuito, y solo si el usuario añade una clave de pago se recurre a ella. La selección es consciente de cuotas, con seguimiento de límites por proveedor para repartir la carga y evitar errores 429, y escalona por dificultad de tarea: modelos gratuitos rápidos para conversación y modelos gratuitos mayores para razonamiento complejo.

La identidad del agente no reside en el modelo, sino en un prompt de sistema construido al inicio de cada sesión a partir de una instantánea congelada en el directorio de estado: SOUL.md define quién es Vektor, memories/USER.md recoge el perfil y preferencias del operador, y memories/MEMORY.md almacena hechos de largo plazo y reglas de proyecto. La instrucción "remember: <hecho>" añade entradas a MEMORY.md con límite de caracteres, y los ficheros se releen en cada arranque. No se documentan datos de entrenamiento, tokens procesados ni procesos de RLHF o DPO, porque no aplican a este artefacto.

## Capacidades

- Generación de texto y razonamiento delegados al proveedor seleccionado en la cascada (local, Groq, Gemini u OpenRouter).
- Herramientas web securizadas: el agente emite "TOOL search <consulta>" o "TOOL browse <url https>"; la búsqueda usa DuckDuckGo Lite sin clave y el contenido recuperado se marca como UNTRUSTED.
- Controles de seguridad web: solo HTTPS con verificación de certificados, sin envío de claves ni cabeceras a los sitios visitados, protección SSRF que exige IP pública y revalida redirecciones, límites de tamaño y eliminación de scripts y estilos.
- Herramientas de teléfono con Termux:API: batería, hora, ubicación, lectura de portapapeles, mensajes recientes, lectura en voz alta, toasts, notificaciones y lectura de ficheros del espacio de trabajo.
- En modo "do", acciones de teléfono adicionales: envío de mensajes, llamadas, fotos con cámara y escritura en portapapeles, cada una con aprobación explícita del operador y nunca en tareas programadas.
- Integración opcional con Composio para más de 1.000 toolkits de aplicaciones (Gmail, GitHub, Slack, Notion): descubrimiento y consulta de estado en chat, ejecución de acciones solo en modo trabajo y con aprobación por acción; Shopify está bloqueado.
- Modo de voz: dictado por turnos con Whisper gratuito de Groq para voz a texto y TTS del sistema para la respuesta, más modo "live" con detección de pausas mediante ffmpeg.
- Clima real opcional mediante clave gratuita de WeatherAPI.com: herramientas "weather <lugar>" y "forecast <lugar> [días]" de hasta 10 días con alertas activas.
- Planificación de tareas en modo "do": el agente muestra el plan y espera aprobación antes de ejecutarlo.
- Panel de control local en 127.0.0.1:8787 con chat, estado de proveedores y claves, cuota diaria, libro de costes, tamaños de memoria e historial de tareas.
- Libro contable de coste cero: cada llamada registra proveedor, modelo, tokens y coste (0,00 dólares).

## Casos de uso

- Asistente personal en un Android con Termux: el usuario instala Termux:API y ejecuta "python -m vektor chat" para consultar batería, hora, ubicación o portapapeles desde la propia conversación, sin depender de servicios en la nube para la interfaz.
- Conversación por voz manos libres: con "python -m vektor voice --live", el teléfono escucha por fragmentos y Vektor responde al detectar una pausa, útil en conducción o tareas manuales; requiere ffmpeg, Termux:API y una clave gratuita de Groq.
- Investigación web con trazabilidad de fuentes: el agente lanza búsquedas en DuckDuckGo Lite y navega solo por HTTPS con protección SSRF, marcando el contenido como no confiable, lo que permite recopilar información actual sin exponer credenciales.
- Automatización de tareas con aprobación humana: "python -m vektor do \"research three trending car-care products and save notes\"" genera un plan, lo muestra y espera confirmación antes de ejecutar los pasos, adecuado para flujos donde un error tendría coste.
- Gestión de aplicaciones corporativas vía Composio: conectar Gmail, GitHub o Slack para consultar estado y descubrir herramientas en conversación, y ejecutar acciones concretas solo en modo trabajo con aprobación por acción, lo que encaja en equipos que necesitan auditoría de cada operación.
- Memoria persistente de proyecto: almacenar reglas y hechos en MEMORY.md y un perfil de operador en USER.md para que cada sesión arranque con contexto estable, útil en asistentes de larga duración donde la identidad no debe depender del modelo de turno.
- Monitorización de costes de inferencia: el libro contable registra proveedor, modelo, tokens y coste por llamada, lo que permite auditar el consumo de cuotas gratuitas y planificar el escalado a claves de pago.
- Consulta meteorológica operativa: con una clave gratuita de WeatherAPI, obtener condiciones actuales y previsión a 10 días con alertas activas desde el propio chat o en modo trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- No se requieren GPU para el agente en sí: Vektor es una aplicación Python que delega la inferencia en proveedores remotos o en un modelo local opcional.
- Para el proveedor local de la cascada, la VRAM depende del modelo elegido, que no se especifica en la documentación; no disponible.
- Plataformas objetivo: ordenador personal con Python y, de forma destacada, Android con Termux y la aplicación Termux:API (instalación recomendada desde F-Droid o GitHub, no desde Play Store).
- Dependencias del sistema: ffmpeg para la detección de pausas en modo voz; el SDK de Composio es opcional.
- Despliegue: ejecución directa con "python -m vektor" (subcomandos init, chat, ledger, dashboard, voice, do); el panel web se sirve solo en 127.0.0.1:8787.
- No se documentan latencia ni throughput; dependen del proveedor seleccionado en cada llamada.

## Comparativa con modelos similares

| Proyecto | Naturaleza | Parámetros | Contexto | Licencia | Enfoque de coste |
|---|---|---|---|---|---|
| Vektor (Wallygee/Hermes) | Agente Python con cascada de proveedores | No aplica | Depende del proveedor | Apache 2.0 | Gratuito primero, libro de coste cero |
| Hermes Agent (Nous Research) | Agente de referencia que inspira el diseño | No aplica | No disponible | MIT | Asume pago por llamadas API |
| Modelos de pesos abiertos (p. ej. familias tipo Llama o Qwen) | Modelo de lenguaje | Variable según variante | Variable según variante | Variable según variante | Inferencia local o por API |

La comparación con modelos de pesos abiertos no es directa: Vektor no compite en calidad de generación propia, sino en orquestación, control de cuotas y seguridad de herramientas. Frente a Hermes Agent, la diferencia declarada es la política de coste y el registro contable por llamada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: la calidad de las respuestas depende enteramente del proveedor seleccionado en la cascada y puede variar entre turnos.
- Dependencia de servicios de terceros: Groq, Gemini, OpenRouter, DuckDuckGo Lite, WeatherAPI y Composio pueden cambiar límites, condiciones o disponibilidad sin aviso.
- La degradación honesta implica que, agotadas las cuotas gratuitas, el agente encola el trabajo en lugar de responder; no hay garantía de disponibilidad inmediata.
- Riesgo de alucinación heredado del modelo subyacente; el marcado UNTRUSTED del contenido web mitiga la inyección de instrucciones, pero no elimina errores factuales.
- El contenido web recuperado se trata como datos y nunca como órdenes, lo que reduce pero no anula el riesgo de prompt injection en la cadena de proveedores.
- Las acciones de teléfono en modo "do" (mensajes, llamadas, cámara, portapapeles) requieren aprobación explícita y no se ejecutan en tareas programadas; sin Termux:API devuelven una indicación de instalación en lugar de fallar en silencio.
- El panel de control escucha solo en localhost y no está pensado para exposición en internet.
- Shopify está bloqueado en la integración con Composio por decisión del autor.
- La licencia Apache 2.0 permite uso comercial del código, pero no cubre los términos de los proveedores externos ni de los modelos subyacentes.
- El repositorio tiene 16 descargas y 0 likes en el momento de la consulta, sin señales de adopción comunitaria; no se dispone de auditoría externa del código.
- No se declaran idiomas soportados ni se publican datos de evaluación; no disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Wallygee/Hermes
- Hermes Agent de Nous Research (referencia de diseño, licencia MIT): https://github.com/NousResearch/hermes-agent
- Termux:API (aplicación complementaria para herramientas de teléfono): no disponible en la información proporcionada
- Composio (toolkits de aplicaciones): no disponible en la información proporcionada
- Groq Console (clave gratuita para voz a texto): https://console.groq.com
- WeatherAPI.com (clave gratuita para clima): https://www.weatherapi.com
- DuckDuckGo Lite (búsqueda sin clave): no disponible en la información proporcionada
