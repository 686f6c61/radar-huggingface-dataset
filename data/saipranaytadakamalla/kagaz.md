# SaiPranayTadakamalla/kagaz

## Resumen

Kagaz es un sistema multiagente de codigo abierto, publicado por SaiPranayTadakamalla bajo licencia MIT, disenado para decodificar documentos oficiales indios (facturas de electricidad, notificaciones fiscales, multas de trafico) y mensajes SMS potencialmente fraudulentos en ingles, telugu e hindi. No es un modelo de lenguaje en sentido estricto, sino una aplicacion compuesta por seis agentes especializados (Intake, Extractor, Verifier, Sentinel, Explainer y Planner) que orquestan herramientas deterministas y, opcionalmente, un LLM externo.

El problema que resuelve es la brecha de comprension de documentos oficiales en India: facturas solo en ingles, notificaciones con jerga legal y mensajes que imitan comunicaciones oficiales para cometer fraude de pago o KYC. Kagaz extrae importes, fechas y numeros de referencia, verifica cada dato contra el texto original, detecta patrones de estafa y genera una lista de tareas con archivo de calendario `.ics`.

Su relevancia radica en el diseno de "verificacion por span": cada hecho extraido debe poder senalarse en el texto original, y cualquier sugerencia de un LLM se descarta si no coincide con una cita literal del documento. Esto lo hace util en un dominio donde un error en un importe o una fecha tiene consecuencias economicas directas. Funciona completamente offline y expone una API HTTP con FastAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multiagente (6 agentes) con herramientas deterministas y LLM externo opcional |
| Parametros totales | no disponible (no es un modelo de pesos publicados) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles, telugu, hindi |
| Licencia | MIT |
| Formato de pesos | no disponible (aplicacion Python; no distribuye pesos) |

## Arquitectura y entrenamiento

Kagaz no entrena un modelo propio. Es un pipeline de seis agentes que se ejecutan en secuencia sobre el texto de entrada:

- **Intake**: detecta el sistema de escritura (telugu, devanagari, latin) y el tipo de documento sin modificar el texto, para preservar las posiciones de caracter.
- **Extractor**: invoca herramientas para localizar importes (simbolos ₹, Rs., రూ., रु.), fechas en cinco formatos, numeros de referencia, enlaces, telefonos y UPI. Cada coincidencia lleva su span de caracteres. Opcionalmente consulta a un LLM para hechos adicionales.
- **Verifier**: conserva un hecho solo si puede senalarse en el texto; contrasta fechas entre si y con la fecha actual. Los hechos propuestos por el LLM deben citar el documento y coincidir con la cita.
- **Sentinel**: busca patrones de estafa (solicitudes de OTP, enlaces cortos, instalacion de apps, urgencia, enlaces no gubernamentales, UPI personales, apps de acceso remoto). Cada alerta muestra las palabras exactas que la dispararon.
- **Explainer**: redacta la explicacion en ingles, telugu o hindi; solo usa la redaccion del LLM si todos los numeros coinciden con hechos verificados.
- **Planner**: construye pasos ordenados con fechas y un archivo `.ics` con recordatorio dos dias antes. Si el mensaje se clasifica como de alto riesgo, genera pasos de seguridad y nunca "pagar".

El LLM es opcional y se conecta mediante variables de entorno (`KAGAZ_LLM`, `KAGAZ_API_KEY`, `KAGAZ_MODEL`, `KAGAZ_BASE_URL`) a cualquier servidor compatible con OpenAI o Anthropic. Si la llamada falla o expira, el sistema continua con sus herramientas propias y lo registra en la traza de agentes.

## Capacidades

- Deteccion automatica de escritura (telugu, devanagari, latin) y de tipo de documento.
- Extraccion de importes en cuatro notaciones monetarias, fechas en cinco formatos, numeros de referencia, enlaces, telefonos y direcciones UPI.
- Verificacion de hechos contra el texto original mediante spans de caracteres.
- Deteccion de patrones de fraude: solicitudes de OTP, enlaces cortos, peticiones de instalacion de apps, mensajes de urgencia, enlaces no gubernamentales, UPI personales y apps de acceso remoto.
- Explicacion en lenguaje llano en ingles, telugu o hindi.
- Generacion de planes de accion ordenados y archivos de calendario `.ics` con recordatorio.
- Orquestacion multiagente con traza completa de decisiones.
- Integracion opcional con LLMs compatibles con OpenAI o Anthropic.
- API HTTP: `POST /api/decode`, `POST /api/ics`, `GET /api/samples`, `GET /healthz`.
- Ejecucion completamente offline (sin LLM) o con LLM externo.

## Casos de uso

- **Deteccion de estafas por SMS**: el agente Sentinel analiza mensajes entrantes y marca solicitudes de OTP, enlaces cortos o UPI personales, mostrando las palabras que dispararon la alerta. Es adecuado porque las comprobaciones son deterministas y no dependen de un LLM.
- **Lectura de facturas de electricidad**: el Extractor localiza el importe y la fecha de vencimiento en facturas en ingles, telugu o hindi, y el Planner genera un recordatorio en calendario dos dias antes. Util para hogares que reciben facturas solo en ingles.
- **Gestion de multas de trafico (challans)**: se extraen numero de referencia, importe y fechas, y se produce una lista de pasos para el pago o la reclamacion.
- **Triage de notificaciones fiscales**: el Verifier contrasta las fechas del documento entre si y con la fecha actual para detectar plazos vencidos o incoherencias antes de actuar.
- **Atencion al ciudadano en mostrador o telefono**: la API `/api/decode` permite integrar la decodificacion en una aplicacion web o movil que explique el documento en la lengua del usuario.
- **Generacion de recordatorios automaticos**: el endpoint `/api/ics` convierte los pasos en un archivo de calendario importable en Google Calendar, Outlook o Apple Calendar.
- **Auditoria de mensajes sospechosos en una organizacion**: el Sentinel y el Verifier dejan una traza de agentes con spans y citas, util para revisar por que un mensaje se marco como riesgo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio menciona una suite de 28 pruebas (`pytest -q`) que valida el comportamiento de los agentes, pero no se reportan metricas de precision, recall ni latencia.

## Requisitos de hardware

- No requiere GPU: el sistema es una aplicacion Python con herramientas deterministas y FastAPI.
- VRAM estimada: 0 GB en modo offline sin LLM.
- Si se conecta un LLM externo, los requisitos dependen del modelo elegido y del servidor que lo aloje (no especificados en la documentacion).
- Despliegue: entorno virtual con `pip install -r requirements-dev.txt` y `uvicorn app.main:app --port 8000`, o imagen Docker (`docker build -t kagaz . && docker run -p 8000:8000 kagaz`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. Kagaz no es un modelo de lenguaje con pesos publicados, sino una aplicacion multiagente; no se han identificado en la informacion proporcionada alternativas comparables de la misma categoria.

## Limitaciones y advertencias

- Solo procesa texto: las fotos de documentos en papel requieren un paso previo de OCR.
- Las comprobaciones de estafa son basadas en patrones; un resultado limpio significa que no se detectaron senales conocidas, no una garantia.
- Es una ayuda de lectura, no asesoramiento legal ni financiero; el autor recomienda confirmar siempre con la oficina en su sitio oficial.
- Los documentos de ejemplo son ficticios y no nombran empresas reales.
- No se especifican sesgos conocidos ni tasas de alucinacion; el diseno mitiga el riesgo de alucinacion del LLM mediante la verificacion por span, pero no lo elimina en la redaccion del Explainer.
- La cobertura linguistica se limita a ingles, telugu e hindi; otros idiomas o escrituras indias no estan soportados segun la documentacion.
- Licencia MIT: permite uso comercial con atribucion y sin garantia.
- El proyecto tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta; no hay evidencia publica de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SaiPranayTadakamalla/kagaz
- Documentacion de arquitectura (referenciada en la model card): docs/ARCHITECTURE.md dentro del repositorio del proyecto
- No se han encontrado otros enlaces (paper, blog, demo o repositorio independiente) en la informacion proporcionada.
