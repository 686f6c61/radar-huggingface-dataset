# savysavy21/fieldatlas-reader

## Resumen
Field Atlas Reader es un ajuste fino (fine-tuning) del modelo Qwen3.5-2B de Alibaba, publicado por el usuario savysavy21 como submission al bounty #45 de la plataforma poidh. Su proposito es actuar como "lector" dentro de un pipeline de RAG offline: recibe una pregunta y un conjunto de pasajes recuperados y debe responder citando fuentes con marcadores `[S#]`, o abstenerse explicitamente cuando los pasajes no contienen la respuesta. El modelo base tiene 1.881.825.088 parametros y se distribuye exclusivamente en formato GGUF Q4_K_M (1,2 GB), pensado para ejecutarse con llama.cpp en hardware modesto.

La relevancia del modelo es acotada pero concreta: demuestra que un ajuste LoRA de 153 ejemplos sobre un modelo de ~2B puede mejorar en 20 puntos porcentuales la precision en una tarea de lectura extractiva con citas, pasando del 36,7% al 56,7% en el dev set oficial del benchmark. El entrenamiento se realizo en una unica RTX 3060 de 12 GB, lo que lo convierte en un ejemplo reproducible de adaptacion de bajo coste para tareas de RAG con requisitos estrictos de citacion y abstención.

No se trata de un modelo de proposito general: es un componente especializado para el benchmark Field Atlas, con un contrato de evaluacion muy especifico (keyFacts, citas validas, ausencia de numeros no soportados). Su utilidad fuera de ese contexto esta limitada por el tamano del modelo base y por el sesgo del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B); no se detalla en la model card |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento uso max_length 6144) |
| Tipos de cuantizacion | GGUF Q4_K_M (unico publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`reader-v4-q4km.gguf`); los pesos base se mergean y convierten, no se publican safetensors |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-2B, un transformer decoder-only de ~1,88 mil millones de parametros. Sobre esa base se aplico un ajuste LoRA con rango 16, alpha 32, aplicado a todos los modulos lineales, en bf16, durante 4 epocas, con learning rate 1e-4 y schedule cosine, batch efectivo 1 x grad-accum 8 y max_length 6144. La perdida se calculo solo sobre la completion (completion-only loss). Todo el entrenamiento cupo en una unica RTX 3060 de 12 GB.

El dataset SFT consta de 153 ejemplos construidos con `build_sft_v4.py` y divididos en cinco categorias: 60 items gold del dev set (pregunta, 8 pasajes y respuesta de referencia con citas `[S#]`), 20 ejemplos de abstención con solapamiento cero (preguntas heldout frente a pasajes no relacionados, objetivo "The saved sources don't say."), 8 ejemplos de abstención con solapamiento medio (0,05-0,25) para ensenar la frontera de abstención, 55 ejemplos anti-abstención con alta cobertura y respuesta extractiva completamente citada, y 10 ejemplos anti-abstención con pasajes medicos para corregir el colapso en la categoria de salud. Tras el entrenamiento, el LoRA se mergea en los pesos base, se convierte a GGUF con `convert_hf_to_gguf.py` y se cuantiza a Q4_K_M con `llama-quantize`. No se menciona RLHF ni DPO.

## Capacidades
- Generacion de respuestas extractivas a partir de pasajes proporcionados en el prompt, con citas obligatorias en formato `[S#]`.
- Abstención controlada: emite la frase "The saved sources don't say." cuando los pasajes no contienen la informacion requerida.
- Distincion entre preguntas respondibles y no respondibles, incluyendo casos con solapamiento parcial.
- Razonamiento multi-pasaje limitado (categoria "synthesis", 75% de acierto en el dev set).
- Respuesta a preguntas de tipo factual, comparativo, explicativo y de dominio especifico (cripto, viajes, biologia, salud).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles; el benchmark y el entrenamiento parecen monolingues en ingles.

## Casos de uso
- RAG offline sobre documentacion local: el modelo lee pasajes recuperados por un retriever y devuelve una respuesta con citas verificables, adecuado para entornos sin conectividad donde se ejecuta llama.cpp en local.
- Asistentes de consulta documental con trazabilidad: al exigir al menos una cita `[S#]` por respuesta y penalizar numeros no presentes en los pasajes, encaja en flujos donde el usuario necesita saber de que fuente sale cada afirmacion.
- Filtro de abstención en pipelines RAG: su capacidad de admitir lagunas (94,4% en el dev set) permite usarlo como capa que decide si el contexto recuperado es suficiente antes de invocar un modelo mayor.
- Despliegue en hardware de gama baja: con 1,2 GB en Q4_K_M y latencia mediana de 0,8 s por respuesta de 46 palabras, es viable en portatiles o mini-PC sin GPU dedicada mediante llama-server.
- Prototipado rapido de lectores especializados: el pipeline (build_sft, train_lora, export_merged, cuantizacion) es reproducible en una sola RTX 3060, util para equipos que quieran adaptar un lector a su propio corpus.
- Evaluacion comparativa de estrategias de abstención: el contrato de scoring del benchmark permite medir falsos rechazos y citas invalidas, util como banco de pruebas para disenos de prompts y datasets de entrenamiento.
- Extraccion de datos con control de numeros: la metrica de "unsupported numbers" (1,7% en v4) lo hace apto para tareas donde inventar cifras es costoso, como resumenes financieros o medicos de baja criticidad.

## Benchmarks y rendimiento
Resultados publicados por el autor en el dev set oficial de 60 items del benchmark Field Atlas, evaluados con `reader_bench.py`:

| Modelo | Correctas | Falsos rechazos (items "yes") | Citas invalidas | Numeros no soportados |
|---|---|---|---|---|
| Baseline Qwen3.5-2B | 22/60 (36,7%) | no disponible | no disponible | no disponible |
| Field Atlas Reader v4 | 34/60 (56,7%) | 33,3% | 0 | 1,7% |

Metricas adicionales del modelo v4: recall de keyFacts 60,0%, lagunas admitidas 94,4%, respuesta mediana de 46 palabras con latencia de 0,8 s.

Desglose por categoria (v4): fact 75%, synthesis 75%, insufficient 100%, crypto 66,7%, travel 60%, explain 50%, biology 40%, health 33,3%, compare 12,5%.

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~1,2 GB para el fichero GGUF Q4_K_M, mas overhead de contexto KV; con contexto de 6K tokens el consumo total ronda 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor entreno en una RTX 3060 de 12 GB, pero la inferencia es mucho mas ligera.
- Cabe en GPU de consumo: si, en GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU pura con llama.cpp.
- Opciones de despliegue: llama.cpp (`llama-server` en el puerto 8080 segun el ejemplo del autor), Ollama y cualquier runtime compatible con GGUF. No se menciona soporte de vLLM ni TGI (no aplican a GGUF directamente).
- Latencia y throughput: mediana de 0,8 s por respuesta de 46 palabras en la configuracion del autor; no se especifica hardware exacto de esa medicion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Field Atlas dev | Licencia | Formato |
|---|---|---|---|---|---|
| Field Atlas Reader (este) | 1,88B | no disponible | 56,7% (34/60) | Apache-2.0 | GGUF Q4_K_M |
| Qwen3.5-2B (base) | 1,88B | no disponible | 36,7% (22/60) | Apache-2.0 | safetensors, GGUF |
| Otros submissions del bounty #45 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos comparables en la misma tarea (lectores RAG con citas y abstención) dentro de la informacion proporcionada.

## Limitaciones y advertencias
- Modelo especializado: su rendimiento fuera del contrato del benchmark Field Atlas no esta validado; no es un asistente general.
- Falsos rechazos elevados: 33,3% de los items respondibles se rechazan incorrectamente, lo que limita su uso en produccion sin una capa de verificacion posterior.
- Categoria "compare" muy debil (12,5%) y "health" baja (33,3%), pese al refuerzo especifico en el dataset.
- Recall de keyFacts del 60,0%: pierde informacion relevante en cuatro de cada diez respuestas.
- Dataset de entrenamiento muy pequeno (153 ejemplos) y derivado del propio dev set del benchmark (60 de los 153 ejemplos son gold del dev), lo que puede inflar los resultados publicados por sobreajuste al conjunto de evaluacion.
- Riesgo de alucinacion mitigado pero no eliminado: 1,7% de numeros no soportados por los pasajes.
- Idiomas soportados no documentados; probablemente limitado al ingles del benchmark.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B impone sus propios terminos (tambien Apache-2.0 segun la model card).
- Solo se publica GGUF Q4_K_M; no hay safetensors del modelo mergeado, lo que dificulta re-cuantizar a otras precisiones o hacer ajustes posteriores.
- No hay informacion sobre sesgos, evaluaciones de seguridad ni comportamiento fuera de distribucion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/savysavy21/fieldatlas-reader
- Bounty Field Atlas #45 en poidh: https://poidh.xyz/mainnet/bounty/45
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
