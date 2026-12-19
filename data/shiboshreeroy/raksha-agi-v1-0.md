# shiboshreeroy/raksha-agi-v1.0

## Resumen

Raksha-AGI v1.0 es un modelo de lenguaje especializado en ciberseguridad defensiva, desarrollado por Shiboshree Roy y publicado bajo licencia Apache-2.0. Se construye mediante QLoRA sobre el modelo base Qwen2.5-Coder-7B-Instruct (7.600 millones de parámetros), por lo que hereda su arquitectura transformer y su ventana de contexto nativa. El modelo está orientado a equipos de ingeniería, centros de operaciones de seguridad (SOC) y cumplimiento normativo, y cubre tareas como revisión segura de código, hardening, ingeniería de detección, soporte a respuesta a incidentes, análisis de phishing, triaje de vulnerabilidades y redacción de evidencias de cumplimiento.

Su relevancia radica en que ofrece una alternativa autoalojada y privada para asistencia en seguridad, con soporte para inglés, bengalí y banglish (bengalí romanizado), y se distribuye en formato GGUF cuantizado Q4_K_M (4,68 GB) listo para Ollama y llama.cpp. El entrenamiento se realizó con 12.628 filas SFT sintéticas de seguridad defensiva, generadas a partir de 136 hallazgos redactados manualmente, sin payloads de explotación ni instrucciones de malware. El autor no reclama resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.600 millones (según model card del autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el ejemplo de llama.cpp usa -c 8192; el entrenamiento usó max length 2048) |
| Tipos de cuantizacion | Q4_K_M (GGUF); el adaptador LoRA se entrenó en NF4 4-bit |
| Idiomas soportados | Inglés (en), bengalí (bn) y banglish |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (raksha-agi-v1.0-q4_k_m.gguf), safetensors (adaptador LoRA en adapter/) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de 7.600 millones de parámetros con licencia Apache-2.0. Sobre esa base se aplicó QLoRA con cuantización NF4 de 4 bits, rango r=64 y alpha=128, en precisión fp16 y con longitud máxima de secuencia de 2048 tokens. El entrenamiento se ejecutó en Kaggle con 2 GPU T4 y alcanzó el paso 1400 de 1452 (época 1,926 de 2) antes de agotar el límite de 12 horas de la plataforma; la pérdida de entrenamiento final fue 0,0415 y la de evaluación 0,0427. El GGUF publicado se generó fusionando el checkpoint-1400.

El conjunto de datos consta de 12.628 filas SFT de seguridad defensiva (11.623 de entrenamiento y 1.005 de validación), con 8.964 filas en inglés, 2.270 en bengalí y 1.394 en banglish, repartidas en 17 dominios de seguridad más filas de identidad y de rechazo seguro. Los datos son sintéticos, generados mediante plantillas y escenarios a partir de 136 hallazgos defensivos redactados a mano, y se etiquetan como tales en el DATASET_CARD. No se incluyen payloads de explotación, malware ni instrucciones de bypass. Antes de la fusión se ejecutaron comprobaciones de humo de identidad, respuesta defensiva y rechazo/redirección de peticiones de ataque.

## Capacidades

- Revisión segura de código con salida estructurada (severidad, evidencia, corrección y verificación), como se muestra en los ejemplos de la model card.
- Guías de hardening de sistemas y servicios (por ejemplo, checklist de hardening de SSH).
- Ingeniería de detección y triaje de vulnerabilidades.
- Soporte a respuesta a incidentes, incluidos pasos de primera hora tras un clic en enlace de phishing.
- Análisis de phishing y redacción de informes de seguridad estructurados.
- Redacción de evidencias de cumplimiento normativo.
- Multilingüe en inglés, bengalí y banglish.
- Rechazo y redirección de peticiones ofensivas mediante datos de entrenamiento, prompt de sistema y guardrail de API.
- Generación de texto conversacional (pipeline text-generation, endpoints compatibles).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Revisión de código en pipelines de CI/CD: el modelo puede analizar fragmentos de código (por ejemplo, consultas SQL en PHP) y devolver severidad, evidencia, corrección y verificación, integrándose como paso de revisión antes del despliegue.
- Asistencia a analistas SOC: generación de guías de hardening y checklists operativos (como el hardening de SSH) en inglés o bengalí, reduciendo el tiempo de consulta de procedimientos internos.
- Respuesta a incidentes de phishing: ante el reporte de un usuario que hizo clic en un enlace sospechoso, el modelo produce pasos de contención y triaje de primera hora.
- Triaje de vulnerabilidades: clasificación y priorización de hallazgos con informes estructurados que facilitan la asignación a equipos de remediación.
- Redacción de evidencias de cumplimiento: generación de borradores de documentación y evidencias para auditorías, con estructura repetible.
- Despliegue privado en entornos empresariales: al ejecutarse localmente con Ollama o llama.cpp sobre GGUF Q4_K_M, permite procesar código y datos sensibles sin salida a servicios externos.
- Atención multilingüe en bengalí y banglish: soporte a equipos y usuarios de Bangladesh o comunidades bengalíes con consultas de seguridad en su idioma o en transliteración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que los resultados de la evaluación held-out (200 tareas) se añadirán solo después de evaluar el modelo servido y que no se reclaman puntuaciones todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF Q4_K_M ocupa 4,68 GB, por lo que se necesita aproximadamente esa cifra más overhead de contexto y runtime; el repositorio completo ocupa 5,3 GB.
- GPU recomendadas: no se especifican en la información disponible; por tamaño, el Q4_K_M es apto para GPU de consumo con 8 GB o más de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 8 GB o más (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), aunque el autor no lo confirma.
- Opciones de despliegue: Ollama (incluye Modelfile), llama.cpp (llama-cli), y servicio FastAPI empresarial en el repositorio de GitHub.
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- Entrenamiento: se realizó en Kaggle con 2 GPU T4, con límite de 12 horas por sesión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raksha-AGI v1.0 | 7,6 B | no disponible | Seguridad defensiva (en/bn/banglish) | Apache-2.0 | GGUF + adaptador LoRA en Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7,6 B | no disponible en esta ficha | Código generalista | Apache-2.0 | Hugging Face |
| Modelos especializados en ciberseguridad de 7 B | no disponible | no disponible | Seguridad | variable | no disponible |

La comparación directa con otros especialistas en seguridad de tamaño similar no está disponible en la información proporcionada. Frente a su modelo base, Raksha-AGI añade ajuste fino en 17 dominios de seguridad defensiva y soporte de bengalí y banglish, a costa de un posible deterioro en capacidades generales de razonamiento y código fuera del dominio de seguridad.

## Limitaciones y advertencias

- Un especialista de 7 B no iguala a modelos propietarios frontera en razonamiento general, análisis de contexto largo ni resolución de problemas novedosos, según reconoce el propio autor.
- Los datos de entrenamiento son sintéticos; el autor recomienda validar en casos propios antes de confiar en el modelo.
- Las salidas pueden ser incorrectas: las decisiones de seguridad requieren verificación humana y el modelo es un asistente, no un auditor de registro.
- No dispone de fuentes en vivo de CVE ni de inteligencia de amenazas; su conocimiento está acotado por el modelo base y el conjunto de datos.
- Los guardrails de rechazo de peticiones ofensivas no son absolutos; el autor recomienda desplegar con autenticación, registro y revisión humana en decisiones consecuentes.
- El entrenamiento se detuvo en el paso 1400 de 1452 por el límite de tiempo de Kaggle, por lo que no completó la segunda época.
- No hay benchmarks publicados que respalden el rendimiento.
- Licencia Apache-2.0 permite uso comercial con atribución a Raksha-AGI by Shiboshree Roy, basado en Qwen2.5-Coder-7B-Instruct del equipo Qwen.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de adopción pública.

## Enlaces

- Hugging Face: https://huggingface.co/shiboshreeroy/raksha-agi-v1.0
- Repositorio GitHub (código, generador de dataset, servicio FastAPI y evaluación): https://github.com/shiboshreeroydev/raksha-agi
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
