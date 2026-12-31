# spacetime9/QUARTZ-OMEGA-0.8B

## Resumen

QUARTZ-OMEGA-0.8B v3 es un modelo de lenguaje de menos de 1.000 millones de parametros desarrollado por Shubham Barmase (usuario spacetime9 en Hugging Face) que propone una arquitectura post-transformer en la que todas las capas de atencion global cuadratica han sido eliminadas (0/24). El objetivo declarado es obtener coste lineal O(T) en tiempo y memoria constante O(1) respecto a la longitud de contexto, manteniendo una ventana de 100.000 tokens con un consumo de VRAM plano de aproximadamente 3,00 GB en una NVIDIA Tesla T4.

El modelo se distribuye como checkpoint autonomo en FP16 (~1,49 GB), INT8 (~770 MB) e INT4 (~440 MB), sin dependencia de pesos base externos, bajo licencia Apache 2.0 y con soporte exclusivo de ingles. Su relevancia radica en que combina una huella de memoria muy reducida con resultados de evaluacion que, segun el autor, igualan o superan a referencias de 2.000 millones de parametros en algunas tareas de EleutherAI lm-eval, ademas de incorporar mecanismos de razonamiento latente y aprendizaje continuo sin olvido catastrofico declarado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Post-transformer con 0/24 capas de atencion global cuadratica; atencion de coste lineal O(T) y memoria constante O(1) |
| Parametros totales | 0,8B (aproximadamente 800 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 100.000 tokens |
| Tipos de cuantizacion | FP16 (~1,49 GB), INT8 (~770 MB), INT4 (~440 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints PyTorch; el tamano del repositorio es de 3,2 GB |

## Arquitectura y entrenamiento

La arquitectura se presenta como post-transformer con 24 capas y cero capas de atencion global cuadratica, frente a las 6/24 de la referencia Qwen3.5-0.8B que el autor usa como linea base. El mecanismo de atencion resultante escala de forma lineal con la longitud de secuencia y mantiene memoria constante, lo que se traduce en un crecimiento de VRAM de solo 0,03 GB al pasar de 2K a 100K tokens en la medicion sobre Tesla T4 en FP16. El modelo incorpora ademas componentes de razonamiento latente, que permiten responder sin generar tokens intermedios de cadena de pensamiento, y de aprendizaje continuo, orientados a adquirir nuevos formatos de tarea de forma secuencial sin degradar el conocimiento previo.

La model card no detalla el numero total de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los unicos datos de entrenamiento y evaluacion disponibles son los resultados de aprendizaje continuo declarados: olvido secuencial del 0,00% en cuatro formatos de tarea distintos, deriva de fluidez de 0,00 con perplejidad WikiText-2 estable en 25,88 y una pureza de despacho de habilidades del 100,0% con un 99,8% de preservacion de prosa general. Tampoco se especifica el planificador de atencion concreto ni los detalles del mecanismo de memoria constante.

## Capacidades

- Generacion de texto en ingles con perplejidad WikiText-2 de 25,88 en el checkpoint base.
- Razonamiento directo sin tokens verbales de cadena de pensamiento (etiquetas think solo mencionadas de forma generica en los tags de razonamiento latente).
- Evaluacion zero-shot en tareas de sentido comun, comprension lectora y razonamiento cientifico (ARC-Challenge, ARC-Easy, OpenBookQA, BoolQ, CommonsenseQA, PIQA, WinoGrande, HellaSwag, TruthfulQA).
- Aprendizaje continuo secuencial con olvido catastrofico declarado del 0,00% en cuatro formatos de tarea.
- Contexto largo de hasta 100.000 tokens con memoria constante.
- Soporte de tool calling, function calling, agentes o capacidades multimodales: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.

## Casos de uso

- Procesamiento de documentos largos: el modelo mantiene 100.000 tokens de contexto con 3,00 GB de VRAM, por lo que puede resumir o extraer informacion de contratos, articulos o informes extensos en una sola pasada sobre GPUs de gama media.
- Despliegue en hardware economico: con checkpoints INT4 de ~440 MB e INT8 de ~770 MB, es viable ejecutar inferencia en GPUs consumer de 8 GB o en entornos con VRAM limitada como Tesla T4, donde la linea base Qwen3.5-0.8B sufre OOM a 100.000 tokens.
- Clasificacion y respuesta zero-shot: los resultados en ARC-Challenge (66,80%), BoolQ (60,80%) y CommonsenseQA (57,60%) permiten usarlo como clasificador o respondedor sin fine-tuning en tareas de opcion multiple y si/no.
- Razonamiento de baja latencia: al responder de forma directa sin generar miles de tokens de cadena de pensamiento, es adecuado para pipelines interactivos donde la latencia de salida es critica.
- Aprendizaje continuo en produccion: la propiedad declarada de 0,00% de olvido secuencial permite adaptar el modelo a nuevos formatos de tarea sin reentrenar desde cero ni degradar la fluidez del lenguaje.
- Evaluacion comparativa de arquitecturas: como referencia abierta de atencion lineal con 24 capas, sirve para estudios academicos sobre escalado de contexto y consumo de memoria frente a transformers clasicos.
- Generacion de texto en aplicaciones de bajo presupuesto: el checkpoint FP16 de ~1,49 GB cabe en GPUs consumer de 4 GB o superiores, lo que facilita pruebas locales con llama.cpp o PyTorch.

## Benchmarks y rendimiento

Escalado de velocidad y VRAM en NVIDIA Tesla T4 (15 GB, FP16), segun datos de la model card:

| Contexto | Qwen3.5-0.8B (6/24 quad) | QUARTZ-OMEGA-0.8B v3 (0/24 quad) | Ventaja |
|---:|---:|---:|---:|
| 512 | 1.608 tok/s · 2,49 GB | 2.293 tok/s · 2,61 GB | 1,43x mas rapido |
| 2.048 | 1.874 tok/s · 2,66 GB | 3.363 tok/s · 2,97 GB | 1,79x mas rapido |
| 8.192 | 2.880 tok/s · 3,34 GB | 3.760 tok/s · 2,98 GB | 1,31x mas rapido; -0,36 GB |
| 16.384 | 2.808 tok/s · 4,25 GB | 3.602 tok/s · 2,98 GB | 1,28x mas rapido; -1,27 GB |
| 32.768 | 2.342 tok/s · 6,07 GB | 3.740 tok/s · 2,98 GB | 1,60x mas rapido; 2,04x menos VRAM |
| 65.536 | 1.740 tok/s · 9,72 GB | 3.769 tok/s · 2,98 GB | 2,17x mas rapido; 3,26x menos VRAM |
| 100.000 | OOM (>15 GB) | 3.787 tok/s · 3,00 GB | Sin OOM; +0,03 GB en 50x contexto |

Evaluacion de razonamiento directo y aprendizaje continuo (250 preguntas por tarea, 1.000 en total, sin tokens extra de pensamiento):

| Modelo | ARC-Challenge | OpenBookQA | BoolQ | CommonsenseQA | Media 4 tareas | WikiText-2 PPL |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-0.8B (6/24 quad) | 57,20% | 59,60% | 52,80% | 56,40% | 56,50% | 26,33 |
| QUARTZ-OMEGA-0.8B base (R=0) | 61,20% | 57,60% | 55,20% | 56,40% | 57,60% | 25,88 |
| QUARTZ-OMEGA-0.8B v3 | 66,80% | 58,00% | 60,80% | 57,60% | 60,80% | 25,88 |

Evaluacion zero-shot con EleutherAI lm-eval-harness (limit=200 por tarea, varianza de muestreo estimada de ±3%):

| Benchmark | Metrica | QUARTZ-OMEGA-0.8B v3 | Qwen3.5-2B (referencia) |
|---|---|---:|---:|
| PIQA | acc_norm | 69,00% | ~73,0% |
| ARC-Easy | acc_norm | 66,00% | ~66,4% |
| WinoGrande | acc | 64,00% | ~63,2% |
| BoolQ | acc | 63,50% | no disponible |
| HellaSwag | acc_norm | 55,50% | no disponible |
| TruthfulQA | mc2 | 46,80% | no disponible |
| ARC-Challenge | acc_norm | 38,50% | ~41,5% |
| OpenBookQA | acc_norm | 37,50% | no disponible |

La media declarada de 8 benchmarks es del 55,10%. Los datos de TruthfulQA (46,80% en mc2) indican margen de mejora en veracidad, y en ARC-Challenge el modelo queda por debajo de Qwen3.5-2B (~38,5% frente a ~41,5%).

## Requisitos de hardware

- VRAM para inferencia: ~1,49 GB en FP16, ~770 MB en INT8 y ~440 MB en INT4; en ejecucion real con contexto de 100.000 tokens, 3,00 GB pico en FP16 sobre Tesla T4 (pesos residentes de 2,53 GB).
- GPUs recomendadas: NVIDIA Tesla T4 (15 GB) validada en las mediciones del autor; cualquier GPU con al menos 4 GB de VRAM para FP16 y 2 GB para INT4.
- Cabe en GPU consumer: si, en tarjetas de 4 GB o superiores (RTX 3050, RTX 4060, RTX 4090, entre otras) con las cuantizaciones indicadas.
- Opciones de despliegue: el modelo se publica como PyTorch, por lo que puede ejecutarse con scripts propios; vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible (los formatos GGUF no se mencionan).
- Latencia y throughput: pico de 3.787 tok/s de prefill a 100.000 tokens en Tesla T4 FP16; el autor describe el razonamiento directo como de latencia en milisegundos frente a miles de milisegundos con cadena de pensamiento verbal.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| QUARTZ-OMEGA-0.8B v3 | 0,8B | 100.000 | Media lm-eval 55,10%; 3,00 GB VRAM a 100K | Apache 2.0 | Hugging Face (pytorch) |
| Qwen3.5-0.8B (linea base del autor) | 0,8B | no disponible | Media 4 tareas 56,50%; OOM a 100K en T4 | no disponible | no disponible |
| Qwen3.5-2B (referencia del autor) | 2B | no disponible | ARC-Easy ~66,4%; WinoGrande ~63,2%; ARC-Challenge ~41,5% | no disponible | no disponible |

## Limitaciones y advertencias

- Solo admite ingles; no hay evidencia de capacidades multilingues.
- Los benchmarks lm-eval se calcularon con limit=200 por tarea y varianza de muestreo estimada de ±3%, por lo que los resultados no equivalen a los splits completos.
- El modelo tiene 0 descargas y 0 likes en Hugging Face y fue publicado el 31 de diciembre de 2026; no existe validacion independiente de los resultados declarados por el autor.
- No se documenta el dataset de entrenamiento ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos, toxicidad o riesgo de alucinacion; el resultado de TruthfulQA (46,80% en mc2) sugiere margen de mejora en veracidad.
- No se dispone de informacion sobre soporte de tool calling, agentes o vision; en aplicaciones que requieran estas capacidades debe verificarse antes de integrarlo.
- La licencia Apache 2.0 permite uso comercial, pero no cubre responsabilidades derivadas de datos de entrenamiento no documentados.
- El rendimiento real puede variar respecto a las mediciones en Tesla T4 segun la implementacion de atencion lineal y la cuantizacion elegida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spacetime9/QUARTZ-OMEGA-0.8B
- Perfil del autor en Hugging Face: https://huggingface.co/spacetime9
- Perfil del autor en GitHub: https://github.com/shu195
- ORCID del autor: https://orcid.org/0009-0006-3806-0932
- Perfil del autor en X: https://x.com/ShubhamBarmase2
