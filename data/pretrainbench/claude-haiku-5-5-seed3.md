# PreTrainBench/claude-haiku-5.5-seed3

## Resumen

Claude Haiku 5.5 seed 3 es un modelo de lenguaje de 1.210 millones de parametros entrenado desde cero (sin pesos preentrenados) por el agente Claude Haiku 5.5 en el marco del benchmark PreTrainBench. El objetivo del experimento no es producir un modelo de proposito general, sino medir la capacidad de un agente de IA para disenar, ejecutar y depurar un pipeline completo de preentrenamiento en un presupuesto fijo: dos maquinas con 8 H100 cada una durante 24 horas.

El resultado es un transformer tipo Llama estandar (20 capas, anchura 2.048, atencion con grouped-query attention, SwiGLU y RoPE) entrenado sobre 31.000 millones de tokens de FineWeb-Edu en dos fases con AdamW. Alcanza un BPB de 0,823 en la ponderacion estandar del benchmark y 23,0 en los tests few-shot v3.

Es relevante como referencia metodologica para la comunidad de preentrenamiento: documenta con trazabilidad completa (traza del agente, pagina del run, semilla) como un agente autonomo llega a un modelo de 1,2B con contexto de 4.096 tokens y licencia no especificada. No debe confundirse con un modelo Claude de Anthropic: el nombre hace referencia al agente que lo entreno, no al modelo resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, GQA, SwiGLU, RMSNorm, RoPE) |
| Parametros totales | 1.212.237.824 (1,21B) |
| Parametros activos | no aplica (modelo denso; 1,08B usados por token segun la model card) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (float32), libreria transformers |
| Capas / anchura | 20 capas / 2.048 |
| Cabezas de atencion | 16 query, 8 key-value, head size 128 |
| Vocabulario | 65.536 tokens |
| Tokens de entrenamiento | 31.000 millones |
| Optimizador | AdamW |
| Version de transformers | 5.17 |

## Arquitectura y entrenamiento

Se trata de un LlamaForCausalLM estandar de transformers 5.17 entrenado desde cero: atencion con grouped-query attention (16 cabezas de query, 8 de key-value, dimension de cabeza 128), feed-forward SwiGLU de 5.632 unidades, normalizacion RMSNorm, embeddings de entrada y salida no atados (untied) y sin sesgos. La posicion se codifica con RoPE con theta 500.000, lo que permite extrapolar algo mas alla de la ventana de 4.096 tokens, aunque el modelo solo fue entrenado con esa longitud.

El entrenamiento se ejecuto en dos fases con AdamW: 24.000 millones de tokens con un schedule coseno y una continuacion de 7.000 millones de tokens a la mitad de la tasa de aprendizaje maxima sobre shards frescos de FineWeb-Edu. Antes se realizo un barrido de cuatro tasas de aprendizaje sobre un proxy de 300M de parametros. El run termino 3,0 horas antes del limite de 24 horas. No se documenta RLHF, DPO ni ninguna fase de alineacion posterior; el modelo es exclusivamente un modelo base preentrenado.

## Capacidades

- Generacion de texto autoregresiva en ingles, a partir de un modelo base sin ajuste instructivo.
- Razonamiento y conocimiento general derivados del preentrenamiento sobre FineWeb-Edu (contenido educativo filtrado).
- Codigo y matematicas basicas: presentes de forma implicita en el corpus, sin evaluacion especifica publicada.
- Soporte de tool calling / function calling: no disponible (modelo base, sin formato de herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible sin ajuste posterior.
- Capacidades multilingues: limitadas al ingles; el unico idioma declarado es en.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- Contexto efectivo de 4.096 tokens; requiere el token de inicio del tokenizer al frente de cada documento.

## Casos de uso

- Investigacion en preentrenamiento: reproducir o auditar el pipeline completo (barrido de learning rate, fases coseno y continuacion) usando la traza publicada del agente como referencia metodologica.
- Baseline de referencia para modelos de 1,2B: sirve como punto de comparacion controlado (mismo tokenizer, mismo corpus, misma arquitectura) en experimentos academicos sobre eficiencia de entrenamiento.
- Estudio de escalado de datos: con 31.000 millones de tokens para 1,21B de parametros, es un caso util para analizar relaciones tokens/parametros y saturacion de BPB.
- Generacion de texto en ingles para tareas de continuacion y completado: el modelo puede usarse para completar documentos o prompts en ingles dentro de los 4.096 tokens de contexto, sin esperar calidad de instrucciones.
- Fine-tuning supervisado como punto de partida: al ser un Llama estandar en safetensors, se integra directamente en pipelines de SFT y LoRA con transformers, TRL o axolotl para tareas especificas en ingles.
- Evaluacion de agentes de IA: el modelo es en si mismo un artefacto de evaluacion de la capacidad de Claude Haiku 5.5 como ingeniero de ML, util para estudiar la fiabilidad de agentes autonomos en tareas de entrenamiento a gran escala.
- Docencia y divulgacion: ejemplo completo y trazable de como se entrena un LLM desde cero en 24 horas con 16 H100, con todos los hiperparametros documentados.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| BPB (ponderacion estandar, test) | 0,823 |
| BPB (pesos iguales, validacion) | 0,851 |
| Few-shot benchmarks v3 | 23,0 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Las cifras anteriores son las unicas reportadas por el autor y corresponden a las metricas internas de PreTrainBench.

## Requisitos de hardware

- VRAM para inferencia en float32: aproximadamente 4,8 GB solo para pesos, mas activaciones y cache KV; en la practica unos 6-7 GB con batches pequenos.
- VRAM en cuantizacion: no hay GGUF ni cuantizaciones publicadas; habria que generarlas. En bf16/fp16 serian unos 2,4 GB de pesos.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente en fp16 o fp32 para inferencia.
- Cabe en GPU de consumo: si, en la mayoria de tarjetas con 8-12 GB de VRAM.
- Opciones de despliegue: transformers (requiere version 5 para el tokenizer), text-generation-inference (el repo esta marcado como endpoints_compatible), vLLM. Para llama.cpp/Ollama habria que convertir primero los pesos a GGUF, ya que no se distribuyen en ese formato.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Claude Haiku 5.5 seed 3 (este) | 1,21B | 4.096 | no disponible | Hugging Face, safetensors fp32 |
| Llama 3.2 1B | 1,24B | 128.000 | Llama 3.2 Community License | Hugging Face, pesos oficiales |
| Qwen2.5 1.5B | 1,54B | 32.768 | Apache 2.0 | Hugging Face, pesos oficiales |
| SmolLM2 1.7B | 1,71B | 8.192 | Apache 2.0 | Hugging Face, pesos oficiales |

La comparacion de rendimiento con estos modelos no esta disponible: el autor solo reporta metricas internas de PreTrainBench (BPB y few-shot v3), que no son directamente comparables con MMLU u otros benchmarks publicos. En la practica, este modelo es un artefacto de investigacion, no un competidor de los modelos de proposito general de su tamano.

## Limitaciones y advertencias

- Modelo base sin alineacion: no sigue instrucciones, no tiene formato de chat ni rechaza peticiones daninas; no debe desplegarse en atencion al cliente sin un SFT previo.
- Solo ingles: el corpus y el tokenizer estan orientados a ingles; el rendimiento en castellano sera pobre.
- Contexto corto: 4.096 tokens, muy por debajo de los 32K-128K habituales en modelos de su tamano en 2025-2026.
- Riesgo de alucinacion: alto, como en cualquier modelo base de 1,2B entrenado con 31.000 millones de tokens; no hay mitigacion.
- Sesgos: el corpus FineWeb-Edu filtra contenido educativo, pero no se documenta ningun analisis de sesgos ni filtrado adicional.
- Licencia no disponible: la ausencia de licencia explicita impide asumir permisos de uso comercial; hay que contactar con el autor antes de cualquier uso en produccion.
- Tokenizer dependiente de transformers 5: versiones anteriores no cargaran correctamente los ficheros del tokenizer.
- Pesos en float32: el repo ocupa 4,8 GB; para despliegue eficiente habria que convertirlos a bf16 o cuantizar, y no hay recetas oficiales para ello.
- Trazabilidad del nombre: "Claude Haiku 5.5" se refiere al agente que entreno el modelo, no a un modelo de Anthropic; puede inducir a confusion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PreTrainBench/claude-haiku-5.5-seed3
- Traza del agente: https://huggingface.co/datasets/PreTrainBench/traces
- Pagina del run: https://pretrainbench.org/run/1130-163350-0172
- PreTrainBench: https://pretrainbench.org
