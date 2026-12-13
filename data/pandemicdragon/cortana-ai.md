# PandemicDragon/CORTANA-AI

## Resumen

CORTANA-AI (publicado por el usuario PandemicDragon bajo el identificador `PandemicDragon/CORTANA-AI`) no es un modelo de lenguaje entrenado ni un conjunto de pesos publicados, sino un repositorio de Hugging Face que aloja la documentación de un proyecto personal de agente autónomo denominado "Cortana Tactical Construct". El repositorio no contiene pesos, tokenizador ni configuración de inferencia; la model card describe una aplicación orquestadora que se apoya en modelos de terceros servidos por la API de Groq: `llama-3.3-70b-versatile` para razonamiento y tool calling, `whisper-large-v3-turbo` para transcripción de voz y `llama-3.2-11b-vision` para OCR de imágenes.

El sistema se presenta como un asistente operativo 24/7 desplegado sobre Telegram con long polling, memoria episódica en Supabase PostgreSQL, un panel web alojado en Vercel con síntesis de voz del navegador y varios canales adicionales (SMS vía Africa's Talking y WhatsApp vía Meta Cloud API). Incorpora además componentes de reconocimiento de red Wi-Fi, un daemon CLI local con acceso a workspace y un motor de subagentes con arquitectura "queen-worker".

La relevancia de esta ficha es limitada desde el punto de vista de evaluación de modelos: no hay artefactos descargables, no hay licencia declarada, no hay idiomas declarados y no hay benchmarks. Se documenta aquí como caso de estudio de integración de LLMs de terceros en un agente multiherramienta, no como modelo evaluable de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: el repositorio no contiene un modelo propio; es un orquestador que consume modelos de Groq vía API |
| Parametros totales | No disponible (el modelo subyacente citado es `llama-3.3-70b-versatile`, de 70 mil millones, propiedad de Meta) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo servido por Groq) |
| Tipos de cuantizacion | No disponible: no se distribuyen pesos |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible: no se publican pesos (safetensors, GGUF ni otros) |

## Arquitectura y entrenamiento

No existe arquitectura de modelo que describir: el repositorio es un proyecto de software de orquestación. La model card detalla un grafo de componentes en el que un proceso `bot.py` actúa como motor cognitivo que recibe entradas por Telegram (notas de voz, fotos de recibos, texto), consulta fuentes externas sin clave (Open-Meteo para meteorología, el catálogo CISA KEV de vulnerabilidades explotadas y feeds de noticias) y delega el razonamiento en la nube de Groq siguiendo un patrón ReAct con tool calling. La memoria persistente reside en una base de datos Supabase PostgreSQL con tablas como `bot_memory`, `personal_ledger`, `idea_vault` y `command_queue`.

El proyecto menciona componentes adicionales como `evolution.py` (motor de automutación con validación AST), `intelligence.py` (matriz OSINT en cuatro capas), `swarm_engine.py` (subagentes con failover entre LLMs) y `halo_agent.py` (daemon local con Gemini y Groq). No se aporta información sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, porque el autor no entrena ningún modelo. Tampoco se documentan innovaciones de inferencia (decodificación especulativa, atención lineal u otras).

## Capacidades

- Razonamiento y generación de texto delegados en `llama-3.3-70b-versatile` con una persona definida como "táctica" (sin emojis, sin relleno).
- Tool calling y bucles ReAct para encadenar consultas a fuentes externas y escrituras en base de datos.
- Transcripción de voz mediante `whisper-large-v3-turbo` para directivas habladas enviadas por Telegram.
- OCR de recibos, facturas y tickets con `llama-3.2-11b-vision` para extraer importes, fechas y datos de M-Pesa.
- Memoria episódica persistente en PostgreSQL (órdenes permanentes, stack tecnológico del operador, tareas y plazos).
- Gestión de recordatorios y alertas programadas mediante un bucle `check_due_tasks`.
- Registro financiero personal indexado a partir de extractos y recibos.
- Panel web con síntesis de voz del navegador (`window.speechSynthesis`) para leer informes situacionales.
- Escáner de red Wi-Fi asíncrono con fingerprinting de banners en 20-35 servicios (Google Cast, Roku, ADB, HTTP, SSH).
- Pasarelas de mensajería: SMS bidireccional vía Africa's Talking, WhatsApp vía Meta Cloud y Twilio, y sincronización entre canales.
- Motor de subagentes "queen-worker" con validación AST y failover entre proveedores LLM.

## Casos de uso

- Asistente operativo personal por Telegram: el sistema recibe texto, voz o imágenes y responde con informes situacionales, apoyándose en la memoria episódica para mantener contexto entre sesiones.
- Automatización de tareas con recordatorios: el bucle `check_due_tasks` consulta plazos almacenados en PostgreSQL y empuja alertas al móvil del operador, útil para gestión de proyectos individuales.
- Digitalización de gastos: el OCR de `llama-3.2-11b-vision` extrae importes y fechas de recibos fotografiados, que se indexan en `personal_ledger` para conciliación posterior.
- Monitorización de vulnerabilidades: el sistema cruza el catálogo CISA KEV con el stack tecnológico declarado por el operador en `bot_memory` y genera avisos priorizados.
- Notas de voz a acciones: la transcripción con Whisper alimenta un "voice-to-action vault" que convierte ideas habladas (fragmentos de código, arquitecturas) en entradas consultables.
- Auditoría de red local: el escáner Wi-Fi enumera servicios expuestos en dispositivos de la red doméstica u oficina, útil para inventario y detección de superficies de ataque básicas.
- Notificaciones multicanal: el mismo agente entrega informes por SMS (sin requerir datos móviles) y WhatsApp, lo que resulta adecuado en entornos con conectividad limitada.
- Refactorización local asistida: el daemon `halo_agent.py` aplica parches con diffs unificados y rollback vía git stash sobre un workspace sandboxeado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye evaluaciones propias ni referencias a métricas del sistema; los modelos subyacentes (`llama-3.3-70b-versatile`, `whisper-large-v3-turbo`, `llama-3.2-11b-vision`) tienen sus propias evaluaciones publicadas por Meta y OpenAI, ajenas a este proyecto.

## Requisitos de hardware

- VRAM para inferencia local: no aplica. El razonamiento, la transcripción y el OCR se ejecutan en la infraestructura de Groq; el repositorio no distribuye pesos que puedan ejecutarse localmente.
- GPU recomendadas: ninguna para el modelo, ya que la inferencia es remota. El daemon local (`halo_agent.py`) y el escáner de red pueden ejecutarse en CPU.
- Cabe en GPU de consumo: sí, el orquestador en sí, porque no carga modelos; cualquier equipo capaz de ejecutar Python y un navegador sirve.
- Opciones de despliegue: contenedor Docker (la model card declara `sdk: docker` con `app_port: 5050`), despliegue serverless en Vercel para el panel web y funciones de API, y ejecución del bot con long polling de Telegram sin necesidad de VPS ni dominio propio según el autor.
- Latencia y throughput: no disponibles. Dependen de la latencia de la API de Groq y de la base de datos Supabase; el autor menciona "228x tiempo real" para Whisper, cifra que corresponde al modelo servido, no al sistema completo.

## Comparativa con modelos similares

No disponible. CORTANA-AI no es un modelo de lenguaje y no existe una categoría de comparación directa. Como referencia de los componentes que consume:

| Componente | Proveedor | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `llama-3.3-70b-versatile` | Meta (servido por Groq) | LLM denso, 70B | Licencia comunitaria de Llama 3.3 | API de Groq |
| `whisper-large-v3-turbo` | OpenAI (servido por Groq) | ASR | MIT (pesos originales) | API de Groq |
| `llama-3.2-11b-vision` | Meta (servido por Groq) | LLM multimodal | Licencia comunitaria de Llama 3.2 | API de Groq |
| CORTANA-AI | PandemicDragon | Orquestador de agente | No disponible | Repositorio de Hugging Face sin pesos |

## Limitaciones y advertencias

- No es un modelo evaluable: no hay pesos, tokenizador, configuración ni artefactos de inferencia en el repositorio, por lo que no puede replicarse ni auditarse localmente.
- Licencia no declarada: no se especifican condiciones de uso comercial, redistribución ni modificación. Cualquier uso en producción requiere contactar con el autor.
- Idiomas no declarados: aunque la model card está en inglés, no se documenta el soporte multilingüe del sistema ni de las pasarelas SMS/WhatsApp.
- Dependencia total de servicios de terceros: Groq, Supabase, Vercel, Telegram, Africa's Talking y Meta Cloud API. Una caída o cambio de precios de cualquiera de ellos inhabilita el sistema.
- Riesgo de alucinación heredado de los LLM subyacentes, especialmente en la síntesis de informes situacionales y en la extracción de datos de recibos vía OCR.
- El escáner de red Wi-Fi descrito puede vulnerar términos de servicio o legislación sobre acceso a redes ajenas si se usa fuera de dispositivos propios; requiere revisión legal antes de cualquier despliegue.
- El componente `evolution.py` con automutación de código mediante AST introduce riesgo de ejecución de código no revisado; debe aislarse en sandbox y con revisión humana.
- La model card incluye afirmaciones no verificables ("100% unconditional fidelity", "super-powerful specialized sub-agents") sin métricas que las respalden.
- Sin benchmarks, sin tests publicados de calidad y sin historial de descargas ni likes (0 y 0 en el momento de la consulta): madurez y mantenimiento del proyecto no verificables.
- Fecha de creación declarada en 2026, posterior a la fecha habitual de consulta; conviene verificar la integridad y procedencia del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PandemicDragon/CORTANA-AI
- Groq (proveedor de inferencia citado): https://groq.com
- Modelo `llama-3.3-70b-versatile` en Groq: https://console.groq.com/docs/models
- Modelo `whisper-large-v3-turbo` en Groq: https://console.groq.com/docs/speech-to-text
- Supabase (memoria persistente): https://supabase.com
- Vercel (panel web): https://vercel.com
- Africa's Talking (pasarela SMS): https://africastalking.com
- Meta Cloud API para WhatsApp: https://developers.facebook.com/docs/whatsapp/cloud-api
- Catálogo CISA KEV: https://www.cisa.gov/known-exploited-vulnerabilities-catalog
- Open-Meteo: https://open-meteo.com
