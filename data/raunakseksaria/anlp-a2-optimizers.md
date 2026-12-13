# RaunakSeksaria/anlp-a2-optimizers

## Resumen

`RaunakSeksaria/anlp-a2-optimizers` no es un modelo generativo al uso, sino un artefacto de investigacion que empaqueta cinco checkpoints de un mismo decodificador transformer denso de 26,45 millones de parametros, entrenado desde cero con cinco optimizadores distintos: AdamW, MARS, Lion, Muon y Sophia-H. El objetivo es comparar el comportamiento de cada optimizador bajo un presupuesto de datos identico (44,43 millones de tokens, una sola pasada sobre el corpus `browndw/human-ai-parallel-corpus`), lo que lo convierte en un recurso util para estudiar la eficiencia de optimizadores en pretraining de modelos pequenos.

El autor, RaunakSeksaria, lo publica en el contexto de la asignatura ANLP (Assignment 2, Task 2), y los pesos se organizan como `<optimizer>/final.pt`, cada uno con el `state_dict` del modelo y su configuracion. El tokenizador es el de la Task 1 (`tokenizer.json`) y el codigo de entrenamiento vive en un repositorio de entrega separado.

Su relevancia es metodologica mas que de producto: permite reproducir y auditar comparativas entre familias de optimizadores (adaptativos, con momento, con signo, con ortogonalizacion y de segundo orden aproximado) sobre una tarea concreta de generacion texto-a-texto, con metricas de perdida, perplejidad, BLEU y ROUGE-L. No debe confundirse con un modelo listo para produccion: no hay model card de uso, ni pipeline declarado, ni licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (variante v1 de la Task 1) |
| Parametros totales | 26,45 M |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en `final.pt`, sin versiones GGUF/ONNX publicadas) |
| Idiomas soportados | no disponible (corpus de entrenamiento en ingles, segun el nombre del dataset) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`<optimizer>/final.pt` con `{'model': state_dict, 'config': ...}`) |

## Arquitectura y entrenamiento

El modelo base es un decodificador transformer denso de 26,45 M de parametros, definido en la Task 1 del mismo trabajo y reutilizado sin cambios arquitectonicos en la Task 2. Se entrena desde cero (sin inicializacion preentrenada) sobre `browndw/human-ai-parallel-corpus`, consumiendo 44,43 M de tokens, equivalentes a una pasada sobre el conjunto de datos. La tarea es de generacion condicionada texto-a-texto, evaluada con BLEU (estandar y suavizado) y ROUGE-L ademas de la perdida de validacion y la perplejidad.

La innovacion del artefacto esta en el protocolo experimental: cinco optimizadores representativos de distintas familias se aplican al mismo modelo y datos. AdamW cubre la familia adaptativa clasica; Lion la de actualizaciones con signo; Muon la de ortogonalizacion de actualizaciones; MARS una variante con momento de segundo orden; y Sophia-H la de segundo orden aproximado basada en Hessiano. El resultado mas llamativo es que Muon alcanza la perdida final de AdamW con el 68 % de los datos (aceleracion 1,47x) y MARS con el 71 % (1,41x), mientras Lion y Sophia no llegan a igualar a AdamW dentro del presupuesto. El coste de memoria de estado del optimizador varia entre 100,9 MB (Lion) y 302,7 MB (MARS), con picos de memoria de entrenamiento en torno a 5,1-5,3 GB.

## Capacidades

- Generacion de texto condicionada (texto-a-texto) sobre el dominio del corpus de entrenamiento.
- Produccion de resumenes o reescrituras evaluables con BLEU y ROUGE-L, segun la formulacion de la tarea.
- Servir como banco de pruebas reproducible para comparar optimizadores de pretraining.
- Inspeccion del estado del optimizador y de la configuracion de entrenamiento en cada checkpoint.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues: no disponibles; el corpus y las metricas sugieren un alcance limitado al ingles.

## Casos de uso

- Investigacion sobre optimizadores: comparar curvas de perdida y perplejidad de AdamW, MARS, Lion, Muon y Sophia-H bajo un presupuesto de datos fijo, usando los cinco checkpoints como referencia.
- Reproducibilidad de experimentos: validar implementaciones propias de Muon o MARS contra los pesos y resultados publicados en la model card.
- Docencia en cursos de NLP: ilustrar el efecto del optimizador en la calidad final de un modelo pequeno con metricas concretas (perplejidad de 27,45 con Muon frente a 36,34 con AdamW).
- Estudio de eficiencia de datos: analizar cuanto datos necesita cada optimizador para alcanzar una perdida objetivo (0,68x con Muon, 0,71x con MARS, 1,00x con AdamW).
- Analisis de coste de memoria: medir el impacto del estado del optimizador en el pico de memoria (de 100,9 MB a 302,7 MB de estado) para planificar entrenamientos con GPU limitada.
- Generacion de texto a pequena escala en entornos de prueba: usar el checkpoint de Muon como modelo de juguete para prototipos de pipelines de generacion condicionada, siempre que el dominio coincida con el corpus.
- Base para fine-tuning educativo: partir de un checkpoint de 26,45 M de parametros para experimentos de ajuste con recursos minimos.

## Benchmarks y rendimiento

Resultados publicados en la model card (mismo modelo, mismos datos, un optimizador por ejecucion):

| Optimizador | Val loss | Val ppl | Human | LLM | BLEU | BLEU (sm.) | ROUGE-L | Estado (MB) | Pico (MB) | tok/s | Min | Alcanza AdamW final con | Aceleracion |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AdamW | 3,5931 | 36,34 | 4,290 | 3,371 | 0,59 | 0,62 | 13,36 | 201,8 | 5.187 | 98.515 | 10,0 | 1,00x datos | 1,00x |
| MARS | 3,4868 | 32,68 | 4,206 | 3,258 | 0,79 | 0,82 | 13,71 | 302,7 | 5.287 | 96.010 | 10,3 | 0,71x datos | 1,41x |
| Lion | 3,6045 | 36,76 | 4,294 | 3,385 | 0,78 | 0,80 | 13,08 | 100,9 | 5.086 | 99.751 | 9,6 | nunca | 0,89x |
| Muon | 3,3125 | 27,45 | 4,051 | 3,077 | 0,77 | 0,80 | 13,16 | 147,8 | 5.133 | 89.851 | 10,5 | 0,68x datos | 1,47x |
| Sophia | 3,6592 | 38,83 | 4,341 | 3,442 | 0,70 | 0,73 | 13,78 | 201,8 | 5.187 | 92.881 | 10,5 | nunca | 0,75x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: muy baja; con 26,45 M de parametros en fp32 el modelo ocupa aproximadamente 106 MB, y en fp16 alrededor de 53 MB, sin contar activaciones ni overhead del runtime.
- VRAM para entrenamiento: el pico reportado durante el pretraining esta entre 5.086 MB (Lion) y 5.287 MB (MARS), incluyendo estado del optimizador y activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060 de 12 GB o superior cubre el entrenamiento con margen. Para inferencia basta una GPU integrada o incluso CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 6 GB para replicar el entrenamiento y con menos de 1 GB para inferencia.
- Opciones de despliegue: al ser un `state_dict` de PyTorch sin arquitectura publicada en el repo, requiere cargar la definicion del modelo desde el repositorio de codigo de la entrega; no hay conversion a GGUF, ONNX ni integracion con vLLM, llama.cpp, Ollama o TGI documentada.
- Latencia y throughput: durante el entrenamiento se registran entre 89.851 y 99.751 tokens por segundo segun el optimizador; no hay datos de latencia de inferencia publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RaunakSeksaria/anlp-a2-optimizers | 26,45 M | no disponible | Comparativa de 5 optimizadores en pretraining | no disponible | Pesos en PyTorch, codigo en repo externo |
| Modelos tipo GPT-2 small | 124 M | 1.024 tokens | Transformer decoder generativo | MIT (referencia) | Ampliamente disponible |
| Modelos tipo TinyLlama / Qwen2.5-0.5B | 0,5-1,1 B | 2.048-32.768 tokens | Transformer decoder con instrucciones | Apache 2.0 | Hugging Face, GGUF, vLLM |

La comparacion directa con modelos de produccion no es significativa: este artefacto no compite en calidad generativa, sino en valor experimental sobre optimizadores. No se dispone de otros repositorios equivalentes de comparativa de optimizadores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: su calidad generativa esta limitada por 26,45 M de parametros y una sola pasada sobre 44,43 M de tokens.
- No hay licencia declarada, lo que impide asumir permisos de uso comercial o redistribucion.
- No se especifica la longitud de contexto, la composicion exacta del corpus ni el idioma de forma explicita.
- La arquitectura no esta incluida en el repositorio de pesos; sin el codigo de la entrega no se puede cargar el modelo.
- Riesgo alto de alucinacion y de degradacion fuera del dominio del corpus de entrenamiento.
- Los resultados de benchmarks son de una unica ejecucion por optimizador; no se reportan intervalos de confianza ni semillas multiples.
- Las metricas BLEU y ROUGE-L son bajas en terminos absolutos (BLEU entre 0,59 y 0,79), lo que refleja un modelo de juguete, no un sistema desplegable.
- El nombre del repositorio y la model card lo identifican como trabajo academico; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/RaunakSeksaria/anlp-a2-optimizers
- Dataset de entrenamiento: https://huggingface.co/datasets/browndw/human-ai-parallel-corpus
- Repositorio de codigo de la entrega: no disponible en la informacion proporcionada
- Paper o blog asociado: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
