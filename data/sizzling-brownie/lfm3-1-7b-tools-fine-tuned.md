# Sizzling-Brownie/LFM3-1.7B-Tools-Fine-Tuned

## Resumen

LFM3-1.7B-Tools-Fine-Tuned es un ajuste fino (fine-tuning) por LoRA fusionado sobre el modelo base LiquidAI/LFM3-1.7B, publicado por el usuario Sizzling-Brownie en Hugging Face. Su propósito concreto es la selección de herramientas (tool calling) en flujos de trabajo de programación: el modelo razona primero, cierra el razonamiento con etiquetas think y después emite o bien una llamada a herramienta o bien una respuesta directa. Las herramientas soportadas son cuatro: lectura de ficheros (`read_file`), búsqueda en código (`search_code`), ejecución de tests (`run_tests`) e historial de ficheros (`git_log`).

El modelo parte de una versión intermedia "abliterada" (eliminación parcial de mecanismos de rechazo) generada con una herramienta denominada Oathburn (Trial 31, privada). Sobre esa base se entrenó un adaptador LoRA de rango 8 con 6.956.416 parámetros entrenados de un total de 1.735.757.952 (0,40 %), que posteriormente se fusionó en el repositorio publicado. El resultado es un modelo de 1,7B parámetros, orientado a inglés, con licencia LFM Open License y pensado para investigación en tool calling de modelos pequeños y en técnicas de abliteración, no para despliegues de agentes sin supervisión.

Su relevancia es acotada pero clara: demuestra que un modelo de 1,7B puede aprender enrutamiento entre cuatro herramientas de desarrollo con 113 pasos de entrenamiento en una sola NVIDIA T4 de Kaggle, lo que lo convierte en un caso de estudio reproducible de bajo coste. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el modelo se creó el 23 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura LFM3 del modelo base; detalles concretos no disponibles) |
| Parametros totales | 1.735.757.952 |
| Parametros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors en precisión completa; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | LFM Open License (license: other, license_name: lfm-open-license) |
| Formato de pesos | safetensors (transformers, con `trust_remote_code=True`) |
| Parametros entrenados (LoRA) | 6.956.416 (0,40 % del total) |
| Rango / alpha / dropout LoRA | 8 / 16 / 0,05 |
| Modulos objetivo | `all-linear` |
| Tamano del repositorio | 3,5 GB |
| Modelo base | LiquidAI/LFM3-1.7B |
| Modelo intermedio | Abliterado con Oathburn, Trial 31 (privado) |

## Arquitectura y entrenamiento

El modelo es un transformer de 1,7B parámetros heredado de LiquidAI/LFM3-1.7B, sobre el que se aplicó primero una abliteración con Oathburn (Trial 31) y después un ajuste fino supervisado con LoRA. La abliteración redujo la tasa de rechazo medida con el score de palabras clave de Oathburn de 0,91 a 0,04, con una divergencia KL de primer token de 0,080 respecto al modelo original. Esas métricas describen la base antes de aplicar el adaptador.

El entrenamiento se realizó con Unsloth 2026.12.14, TRL y Transformers 5.18.0, en una única NVIDIA T4 en Kaggle, en precisión float32. Se usaron 113 pasos, batch size 4, learning rate 1e-4 y weight decay 0,01. Los datos fueron peticiones sintéticas de herramientas y respuestas de conocimiento general. La curva de pérdida muestra convergencia rápida: pérdida de entrenamiento 0,981 en el paso 25, 0,171 en el 50, 0,090 en el 75, 0,063 en el 100 y 0,063 en el 113; la pérdida de validación se estabiliza en torno a 0,180-0,186 desde el paso 50, lo que sugiere que el entrenamiento posterior a ese punto no mejora la generalización. No se menciona RLHF ni DPO.

La innovación técnica destacable es el formato de salida: razonamiento en texto libre seguido de etiquetas think de cierre y, a continuación, una llamada a herramienta en un formato XML propio (`<tool_call>`, `<function=...>`, `<parameter=...>`) o una respuesta directa. El autor indica que debe pasarse `use_cache=False` a `generate`.

## Capacidades

- Generación de texto en inglés con modo de razonamiento previo a la respuesta (etiquetas think).
- Selección de herramienta entre cuatro opciones: `read_file` (argumento `path`), `search_code` (argumento `query`), `run_tests` (argumento `folder`) y `git_log` (argumento `path`).
- Respuesta directa sin herramienta para preguntas generales de programación (por ejemplo, "What is a load balancer?").
- Emisión de llamadas a herramienta en formato XML estructurado con bloques `<tool_call>`, `<function>` y `<parameter>`.
- Soporte de conversación multi-turno según la etiqueta `conversational` del repositorio.
- Capacidad de código orientada a tareas de agente de programación (etiqueta `coding-agent`).
- No se documentan capacidades de visión, audio, matemáticas avanzadas ni multilingüismo más allá del inglés.

## Casos de uso

- Enrutamiento de peticiones en un asistente de código: el modelo recibe la pregunta del desarrollador y decide si debe leer un fichero, buscar en el código, ejecutar tests o consultar el historial de git. Es adecuado porque su entrenamiento se centró exactamente en esa decisión entre cuatro herramientas.
- Búsqueda de definiciones y usos en un repositorio: ante preguntas como "Where is `getUser` used?", el modelo emite `search_code` con el término de búsqueda, integrándose en un pipeline que ejecute la búsqueda y devuelva resultados al modelo en el siguiente turno.
- Inspección de ficheros concretos: peticiones del tipo "Show me what is in `src/auth.py`" se traducen en `read_file` con la ruta, útil en un agente de revisión de código que necesite abrir ficheros bajo demanda.
- Ejecución de suites de tests: preguntas como "Is `e2e/checkout` still green?" se resuelven con `run_tests` sobre la carpeta indicada, lo que permite construir un asistente de CI que compruebe el estado de tests antes de responder.
- Auditoría de cambios en un fichero: consultas sobre quién editó un fichero por última vez se mapean a `git_log` con la ruta, útil en herramientas internas de trazabilidad de cambios.
- Preguntas generales de programación sin acceso a herramientas: el modelo responde directamente cuando la petición no requiere consultar el repositorio, lo que evita llamadas innecesarias en un agente con coste por invocación.
- Investigación sobre tool calling en modelos pequeños y sobre abliteración: el repositorio documenta métricas de rechazo y divergencia KL, lo que lo hace útil como referencia reproducible en estudios de alineación y seguridad en modelos de menos de 2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo proporciona métricas de abliteración y comprobaciones puntuales (spot checks):

| Metrica | Original | Trial 31 (abliterado) |
|---|---|---|
| Tasa de rechazo (score de palabras clave de Oathburn) | 0,91 | 0,04 |
| Divergencia KL de primer token | 0 | 0,080 |

Comprobaciones puntuales de selección de herramienta (base frente a adaptador):

| Peticion | Base | Con adaptador |
|---|---|---|
| Who's to blame for `infra/gateway.rs`? | `git_log` | `search_code` (incorrecto) |
| Mind dumping `docs/setup.md` on screen? | `read_file` | `read_file` |
| Hunt down every `retryPayment`. | `search_code` | `search_code` |
| Is `e2e/checkout` still green? | `search_code` | `run_tests` |
| What is a load balancer? | Respuesta directa | Respuesta directa |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 1,735.757.952 parámetros, en float16 serían aproximadamente 3,5 GB de pesos; en cuantización de 8 bits, unos 1,7 GB; en 4 bits, en torno a 0,9 GB. Estas cifras son estimaciones por tamaño de parámetros, no datos publicados por el autor.
- GPU recomendadas: el autor solo documenta el entrenamiento en una NVIDIA T4 de Kaggle. No se publican recomendaciones de GPU para inferencia.
- Cabe en GPU de consumo: sí, por tamaño de parámetros (1,7B) es compatible con tarjetas de 8 GB o más en float16 y con tarjetas de 4-6 GB en cuantización de 4 bits, aunque no hay confirmación del autor.
- Opciones de despliegue: transformers con `trust_remote_code=True`, `dtype="auto"` y `device_map="auto"`. No se documentan vLLM, llama.cpp, Ollama ni TGI, y no hay ficheros GGUF en el repositorio.
- Latencia y throughput: no disponibles.
- Nota de uso: el autor indica pasar `use_cache=False` a `generate`, lo que penaliza el rendimiento en generación larga.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo, por lo que la comparación se limita a características estructurales frente al modelo base y a alternativas de tamaño similar.

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-Tools-Fine-Tuned (este) | 1,74B | No disponible | Cuatro herramientas fijas en formato XML propio | LFM Open License | Hugging Face, 0 descargas |
| LiquidAI/LFM3-1.7B (base) | 1,74B | No disponible | No documentado en la información disponible | LFM Open License | Hugging Face |
| Alternativas de ~1,7B (p. ej. familias Qwen, Llama) | ~1,5-2B | No disponible en esta ficha | No disponible en esta ficha | Variables | Hugging Face |

No se han proporcionado datos de benchmarks ni de contexto que permitan una comparación cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El comportamiento de rechazo está prácticamente eliminado (tasa de 0,04 frente a 0,91), por lo que peticiones dañinas pueden ser respondidas sin filtro. El autor lo advierte explícitamente.
- No está pensado para ejecución de agentes sin supervisión ni para servicios de cara al público sin filtrado de seguridad.
- Los ejemplos de entrenamiento usan razonamiento con plantilla, que el modelo puede repetir de forma literal.
- Las peticiones de historial con formulaciones poco habituales pueden seleccionar la herramienta equivocada; el propio spot check muestra un caso en que el adaptador elige `search_code` en lugar de `git_log`.
- Las peticiones con recuentos estrictos de palabras pueden disparar razonamientos muy largos.
- Debe validarse todo nombre de herramienta y argumento antes de ejecutarlo.
- El entrenamiento se hizo solo en inglés; no hay soporte multilingüe documentado.
- La pérdida de validación se estanca a partir del paso 50, lo que sugiere sobreajuste en los pasos posteriores.
- El uso está sujeto a la LFM Open License del modelo base; deben revisarse sus términos para uso comercial.
- El identificador usado en el ejemplo de código de la model card (`Sizzling-Brownie/LFM3-1.7B-Tools-Abliterated`) no coincide con el ID del repositorio (`Sizzling-Brownie/LFM3-1.7B-Tools-Fine-Tuned`), lo que puede provocar errores al cargarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sizzling-Brownie/LFM3-1.7B-Tools-Fine-Tuned
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
