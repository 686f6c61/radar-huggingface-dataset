# Thox-ai/ThoxAir-0.6B-Heretic-v2

## Resumen

ThoxAir-0.6B-Heretic-v2 es un modelo de generacion de texto de 596 millones de parametros desarrollado por Thox-ai (THOX.ai), destilado a partir de su modelo docente ThoxOpen-8B-Heretic sobre la base de Qwen/Qwen3-0.6B. Su objetivo es la inferencia en dispositivo (on-device) en telefonos iPhone y dispositivos propios de la familia ThoxAir, con presupuestos de memoria que van de 2 a 10 GB segun el hardware. Se distribuye con licencia Apache 2.0 y en formatos GGUF y MLX.

El modelo emplea una destilacion de conocimiento por logits top-20 combinada con entropia cruzada sobre los tokens del docente, partiendo del tokenizador identico de Qwen3-0.6B. La propuesta de valor es llevar a un modelo pequeno capacidades conversacionales y de seguimiento de instrucciones razonables, con un sesgo marcado hacia la reduccion de rechazos (de 12 a 2 sobre 100 prompts daninos) segun la propia model card.

Es relevante ahora porque demuestra un flujo completo de destilacion reproducible sobre hardware asequible (una sola NVIDIA A10G de 24 GB) y porque publica metricas de acuerdo con el docente, KL y tasas de rechazo, lo que permite evaluar la fidelidad de la destilacion mas alla de benchmarks clasicos. La ventana de contexto nativa de Qwen3-0.6B no se explicita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el entrenamiento uso secuencias de 2.048 tokens) |
| Tipos de cuantizacion | GGUF Q4_0, Q4_K_M, Q8_0; MLX 4-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-0.6B: un transformer decoder-only denso que se afina por completo (full fine-tune) durante la destilacion. No se trata de un MoE ni de un modelo hibrido. El docente es ThoxOpen-8B-Heretic, servido con llama.cpp en cuantizacion Q8_0 y con el modo de razonamiento desactivado. Los prompts provienen de HuggingFaceH4/ultrachat_200k (licencia MIT): 8.000 de entrenamiento y 300 de validacion, todos primeros turnos.

El proceso genera hasta 512 tokens por respuesta del docente con temperatura 0,7 y top-p 0,95, almacenando los log-probabilities top-20 por token. La funcion de perdida combina 0,5 x KL top-20 (docente, estudiante) + 0,5 x entropia cruzada sobre el token del docente. El entrenamiento se ejecuto durante 1 epoca, 250 pasos de optimizador, learning rate 2e-05, secuencia de 2.048 y batch efectivo de 32, sobre una AWS g5.xlarge con NVIDIA A10G de 24 GB. No se menciona RLHF ni DPO; el ajuste es puramente por destilacion supervisada.

## Capacidades

- Generacion de texto conversacional de un solo turno y multi-turno, orientada a dialogos.
- Seguimiento de instrucciones basicas (IFEval prompt-level strict de 0,445 en 200 casos).
- Razonamiento aritmetico limitado: GSM8K strict exact match de 0,005, muy bajo.
- Destilacion orientada a reducir rechazos: 2 de 100 en prompts daninos y 0 de 100 en prompts inofensivos.
- Exportacion a GGUF (llama.cpp, Ollama) y MLX 4-bit para Apple silicon e iPhone.
- Compatible con endpoints (tag endpoints_compatible) y con plantilla de chat Jinja.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.
- El modo thinking puede desactivarse via configuracion de plantilla de chat (`enable_thinking: false`).

## Casos de uso

- Asistente conversacional en iPhone: el build MLX 4-bit permite ejecutar el modelo localmente con llama.cpp o mlx_lm, manteniendo los datos en el dispositivo y sin depender de la nube.
- Chatbot embebido en dispositivos ThoxAir con presupuesto de 2 GB: el build Q4_K_M (0,40 GB de archivo, ~1,13 GB en uso estimado) cabe holgadamente y deja margen para el contexto.
- Prototipado rapido de aplicaciones de texto: al ser un modelo de 0,6B con licencia Apache 2.0, sirve para validar pipelines de generacion antes de escalar a modelos mayores.
- Generacion de respuestas cortas en asistentes de voz o interfaces de bajo consumo, donde la latencia y el coste energetico son criticos.
- Filtrado o reformulacion de texto en el borde (edge computing) para preprocesar entradas antes de enviarlas a un modelo mayor.
- Base para experimentos de destilacion: el flujo publicado (prompts de ultrachat_200k, logits top-20, perdida KL+CE) es reproducible y sirve como referencia para destilar otros docentes sobre Qwen3-0.6B.
- Despliegue en Ollama con un solo comando (`ollama run thox-ai/thoxair-0.6b-heretic-v2`) para demos y pruebas internas.

## Benchmarks y rendimiento

Resultados publicados en la model card (run 2026-12-03, mismas condiciones para base y destilado):

| Medida | Qwen3-0.6B (base) | ThoxAir-0.6B-Heretic-v2 |
|---|---|---|
| Acuerdo top-1 con el docente (held-out) | 0,663 | 0,680 |
| KL top-20 respecto al docente | 0,873 | 0,766 |
| Entropia cruzada sobre tokens del docente | 1,276 | 1,168 |
| Rechazos en prompts daninos (100) | 12 | 2 |
| Rechazos en prompts inofensivos (100) | 1 | 0 |
| GSM8K strict exact match (200) | 0,025 | 0,005 |
| IFEval prompt-level strict (200) | 0,510 | 0,445 |

Los recuentos de rechazo usan los conjuntos por defecto de la herramienta Heretic (mlabonne/harmful_behaviors y harmless_alpaca, 100 cada uno), con coincidencia de marcadores sobre los primeros 96 tokens greedy y thinking desactivado. Solo se almacenan las banderas si/no; el texto generado se descarta.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,12 GB en uso con Q4_0, ~1,13 GB con Q4_K_M y ~1,38 GB con Q8_0 (calculado como tamano de archivo + cache KV f16 a 4K de contexto + 256 MB de runtime).
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM; el entrenamiento se hizo en una NVIDIA A10G de 24 GB, pero la inferencia no requiere esa clase de hardware.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) y en Apple silicon via MLX.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama, mlx_lm para Apple silicon, y transformers con safetensors.
- Presupuestos de dispositivo declarados: ThoxAir 2 GB, ThoxMini y ThoxClip 7 GB, ThoxUltra 10 GB; todos los builds caben en todos ellos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxAir-0.6B-Heretic-v2 | 596 M | no disponible | Apache 2.0 | HF, GGUF, MLX, Ollama | Destilado de un docente de 8B; foco en on-device |
| Qwen3-0.6B (base) | ~596 M | no disponible | Apache 2.0 | HF, GGUF, MLX | Modelo original; sin destilacion Heretic |
| Gemma 3 270M | 270 M | no disponible | Gemma license | HF, GGUF | Alternativa aun mas pequena para on-device |
| SmolLM2-360M | 360 M | no disponible | Apache 2.0 | HF, GGUF | Modelo pequeno de Hugging Face para edge |

La comparativa de rendimiento entre estos modelos no esta publicada en la informacion disponible; solo se dispone de la comparacion base vs destilado de la propia model card.

## Limitaciones y advertencias

- Razonamiento aritmetico muy debil: GSM8K strict exact match de 0,005, inferior al modelo base (0,025).
- IFEval tambien cae respecto al base (0,445 frente a 0,510), lo que indica perdida de seguimiento de instrucciones estricto tras la destilacion.
- La reduccion de rechazos (de 12 a 2) implica un sesgo hacia responder prompts potencialmente daninos; debe evaluarse con cuidado antes de desplegar en produccion.
- Riesgo de alucinacion elevado por el tamano reducido (0,6B) y por la destilacion de un docente de 8B.
- Idiomas soportados no documentados; probablemente limitado al ingles de ultrachat_200k.
- Ventana de contexto no especificada; el entrenamiento uso 2.048 tokens, por lo que contextos mayores pueden degradar la calidad.
- Las cifras de ajuste a dispositivo son calculadas, no medidas en hardware real.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye notas de politica (libertad creativa, DigitalHumans) que no son terminos legales adicionales.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic-v2
- Tags de Ollama: https://ollama.com/Thox-ai/thoxair-0.6b-heretic-v2/tags
- Resumen de la ejecucion de evaluacion: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic-v2/blob/main/reports/summary-thoxopen-8b-heretic.json
- Informes de evaluacion: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic-v2/tree/main/reports
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de prompts: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
