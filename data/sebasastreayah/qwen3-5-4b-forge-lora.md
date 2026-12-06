# SebasAstreaYah/qwen3.5-4b-forge-lora

## Resumen

Forge30XX Qwen3.5-4B tool-calling LoRA (perfil A) es un adaptador QLoRA de bajo rango diseñado para especializar el modelo base Qwen3.5-4B en la emisión de llamadas a herramientas en formato JSON estricto. Lo desarrolla SebasAstreaYah como parte del proyecto Forge30XX, un esfuerzo de ajuste fino orientado a hardware de consumo, concretamente una RTX 3060 de 12 GB. El adaptador no es un modelo completo: pesa 21,2 millones de parámetros (82 MB en safetensors, 41 MB en GGUF f16) y se aplica sobre el modelo base mediante PEFT.

El problema que resuelve es concreto: el modelo base, sin gramática restringida, acierta el 57% de los tool-calls en el test RF-08; con este adaptador alcanza el 100% sin necesidad de gramática. Esto lo hace relevante para pipelines de agentes donde se exige salida JSON válida de forma fiable y con recursos limitados.

La relevancia actual radica en su enfoque de entrenamiento eficiente: QLoRA 4-bit con Unsloth, 1069 pasos en 43 minutos y un pico de VRAM de 4130 MiB, lo que demuestra que es posible especializar un modelo de 4B en tool-calling con una sola GPU de consumo. El adaptador se distribuye bajo licencia Apache-2.0 y está pensado exclusivamente para texto, aunque el modelo base sea multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (QLoRA 4-bit) sobre transformer Qwen3.5-4B; r=16, alpha=32 |
| Parametros totales | 21.233.664 (adaptador); modelo base Qwen3.5-4B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32768 tokens (usado en evaluacion); contexto nativo del base no disponible |
| Tipos de cuantizacion | QLoRA 4-bit en entrenamiento; adaptador en f16 (safetensors y GGUF); base Q4_K_M en evaluacion |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF f16 (adaptador para llama.cpp) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre Qwen3.5-4B, un transformer denso de 4B parámetros del equipo Qwen (Alibaba). El entrenamiento se realizó con QLoRA 4-bit usando Unsloth en bf16, con un learning rate de 2e-4 y scheduler coseno, batch efectivo de 8 (2 × acumulación 4) y secuencia de 2048 tokens. Se completó una sola época en 1069 pasos, con semilla 42, en 43 minutos y 9 segundos, alcanzando un pico de VRAM de 4130 MiB. La pérdida final fue de 0.036 en entrenamiento y 0.025 en evaluación.

El dataset es `forge-tool-calling-dataset-v1` (8550 ejemplos de entrenamiento y 450 de evaluación), compuesto por Glaive Function Calling v2 más datos sintéticos, todo en inglés. El adaptador se entrenó exclusivamente sobre turnos de asistente que son tool-calls en formato `{"name": "<tool>", "arguments": {...}}`, por lo que no aprende a generar respuestas finales en prosa. No se menciona RLHF ni DPO. La innovación principal es la eficiencia del pipeline (Unsloth + QLoRA en una RTX 3060) y la conversión del adaptador a GGUF para su uso con `llama-server --lora`.

## Capacidades

- Generación de tool-calls JSON válidos con el esquema `{"name": ..., "arguments": ...}`.
- Function calling y tool calling en el contexto de agentes.
- Salida estructurada fiable sin necesidad de gramática restringida (100% en el test RF-08).
- Especialización en un único formato de salida; no genera respuestas finales en prosa.
- Multilingüe: no, solo inglés.
- Capacidades multimodales: no evaluadas ni entrenadas, aunque el base sea VL.
- Modo thinking del modelo base: debe desactivarse (`--reasoning off`) para el uso previsto.

## Casos de uso

- Orquestación de agentes con LLM: el adaptador garantiza que el modelo emita tool-calls JSON válidos en cada turno, lo que permite encadenar llamadas a APIs sin un parser tolerante a errores. Es adecuado porque su tasa de acierto sin gramática es del 100% en el test RF-08.
- Pipelines de function calling en producción con hardware de consumo: se puede desplegar sobre una RTX 3060 de 12 GB con llama.cpp y el adaptador GGUF f16, manteniendo el modelo base en Q4_K_M. El pico de VRAM de entrenamiento (4130 MiB) sugiere que la inferencia cabe holgadamente.
- Automatización de tareas internas con herramientas definidas: el adaptador selecciona la herramienta y rellena argumentos según el esquema, lo que sirve para flujos como consulta de bases de datos, envío de correos o gestión de tickets, siempre que la respuesta final la genere otro componente.
- Evaluación y benchmarking de fiabilidad de tool-calling: al ser un adaptador pequeño y reproducible (semilla 42, manifest.json con métricas), es útil para comparar estrategias de decodificación restringida frente a ajuste fino.
- Integración en CI/CD para pruebas de agentes: se puede cargar con PEFT/Transformers en tests automatizados que verifiquen que el modelo emite JSON válido ante distintos system prompts, ya que el test RF-08 usó un system prompt distinto del de entrenamiento.
- Prototipado rápido de asistentes con herramientas en inglés: al estar en formato GGUF, se puede probar con `llama-server --lora` sin reentrenar, lo que acelera la validación de ideas antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Test RF-08 sobre 30 prompts fuera del dataset, con system prompt distinto del de entrenamiento (contexto 32K, KV turbo2):

| Modelo | Sin gramática | Con gramática |
|---|---:|---:|
| Base Q4_K_M | 57% | 100% |
| + este adaptador | 100% | 100% |

Perplejidad sobre `eval.jsonl` (450 filas, 20 trozos de 4096): base 1.1912, con adaptador 1.1825.

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3.5-4B en Q4_K_M ocupa aproximadamente 2,5-3 GB; el adaptador f16 añade unos 41 MB. Con contexto de 32K y KV cache en q8_0 o turbo2, el total se mantiene por debajo de 8 GB en la mayoría de configuraciones.
- GPU recomendadas: RTX 3060 de 12 GB (hardware de referencia del proyecto), RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB y superiores; también en GPUs de 8 GB con cuantizaciones más agresivas y contexto reducido.
- Opciones de despliegue: PEFT/Transformers, llama.cpp (`llama-server --lora`), y potencialmente vLLM o TGI si se fusiona el adaptador con el base (no documentado).
- Latencia y throughput estimados: no disponibles. El entrenamiento tardó 43 min 9 s en una RTX 3060, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Forge30XX LoRA (este) | 21,2 M (adaptador) + 4B base | 32K (evaluado) | 100% sin gramática (RF-08) | Apache-2.0 | Hugging Face |
| Qwen3.5-4B base | 4B | no disponible | 57% sin gramática / 100% con gramática | Apache-2.0 | Hugging Face |
| Alternativas de tool-calling de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros adaptadores o modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo ha visto turnos de asistente que son tool-calls; no genera respuestas finales en prosa, por lo que debe combinarse con otro componente para la respuesta al usuario.
- Datos de entrenamiento exclusivamente en inglés (Glaive v2 + sintético en inglés); no soporta otros idiomas de forma fiable.
- No está alineado para seguridad ni evaluado fuera de tool-calling; no se recomienda su uso como asistente general.
- El modelo base es multimodal (VL), pero este adaptador se entrenó y evaluó solo en texto; no se debe asumir capacidad de visión.
- Riesgo de alucinación en los argumentos del tool-call: el adaptador garantiza el formato JSON, no la corrección semántica de los valores.
- Requiere desactivar el modo thinking del base (`--reasoning off`) para el uso previsto; de lo contrario, la salida puede incluir etiquetas think.
- En llama.cpp mainline, `-ctk/-ctv turbo2` no están disponibles; hay que usar `q8_0` o el fork TurboQuant.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar el NOTICE y la atribución a Qwen Team y Glaive.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/SebasAstreaYah/qwen3.5-4b-forge-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset: https://huggingface.co/datasets/SebasAstreaYah/forge-tool-calling-dataset-v1
- Repositorio del proyecto: https://github.com/SebasAstrea/Forge30XX
- Glaive Function Calling v2: no disponible enlace directo en la información proporcionada.
