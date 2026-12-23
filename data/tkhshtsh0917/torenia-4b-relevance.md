# tkhshtsh0917/torenia-4B-relevance

## Resumen

torenia-4B-relevance es un modelo derivado de Qwen3.5-4B, ajustado mediante LoRA por el autor tkhshtsh0917 para una tarea muy concreta: puntuar y ordenar pasajes en japones segun su relevancia para una pregunta de busqueda. No es un modelo generativo de proposito general, sino un "decision model" que evalua pares pregunta-pasaje uno a uno y devuelve una puntuacion binaria que permite reordenar candidatos de un sistema de recuperacion (reranking). El modelo esta pensado como apoyo a revision humana, no como sustituto de ella.

La relevancia actual del modelo radica en su enfoque: en lugar de depender de embeddings de similitud, utiliza un LLM de 4,8 mil millones de parametros como juez de relevancia, con una interfaz de decision propia (decision_inference.json) que no es compatible con los pipelines estandar de Transformers. Su ventana de contexto es de 2.048 tokens incluyendo prompt y esquema, lo que limita su uso a pasajes cortos. La version v0.2.0 se centra exclusivamente en ranking de pasajes en japones, y el propio autor advierte de que la generalizacion fuera de los conjuntos evaluados es incierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone Qwen3.5-4B, ajuste LoRA) |
| Parametros totales | 4.841.450.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (incluyendo prompt y esquema) |
| Tipos de cuantizacion | BF16 (este repo); Q8_0 disponible en el repo GGUF |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF en repo separado |

## Arquitectura y entrenamiento

El backbone es Qwen3.5-4B (revision 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a), sobre el que se aplico un ajuste LoRA con rango 16, alpha 32, dropout 0.05 y learning rate 0.00005, con la cabeza de decision congelada. Se entrenaron cuatro ejecuciones LoRA de una epoca (semillas 42, 7, 1 y 2) cuyos pesos finales se promediaron en float32 y se devolvieron a BF16. La funcion de perdida combina entropia cruzada mas 0.5 veces un termino de Brier.

El conjunto de entrenamiento consta de 16.500 decisiones en 1.870 grupos: 1.000 ejemplos de relevancia, 4.001 decisiones de suficiencia, 750 de subpreguntas, 750 de soporte de frases, 4.999 comprobaciones de afirmaciones de tres vias y 5.000 valoraciones de utilidad en cuatro niveles. De ellos, 2.195 usan objetivos solo de profesor con peso reducido a la mitad y 1.158 mezclan etiquetas de construccion y objetivos de profesor. No se anadieron juicios de MIRACL ni etiquetas de evaluacion web al conjunto de entrenamiento. La interfaz de inferencia requiere el archivo decision_inference.json y el tokenizador completos; los pipelines estandar de text-generation y sequence-classification no implementan esta interfaz.

## Capacidades

- Puntuacion de relevancia pregunta-pasaje en japones, devolviendo una puntuacion de decision binaria que permite ordenar pasajes por probabilidad de responder a la pregunta.
- Reranking de resultados de busqueda dentro de un pool fijo de pasajes evaluados.
- Evaluacion de si un pasaje responde explicitamente a cualquier parte de la pregunta (no exige cobertura completa).
- Soporte de tareas auxiliares experimentales: verificacion de frases individuales, valoracion graduada de utilidad, cobertura de subpreguntas y decisiones de suficiencia.
- No es un modelo generativo de texto general ni un asistente conversacional; su uso previsto es exclusively la puntuacion de pares pregunta-pasaje.
- No dispone de tool calling, capacidades de agente, vision ni audio.
- Capacidades multilingues: solo japones.

## Casos de uso

- Reranking en sistemas de recuperacion japoneses: dado un pool de pasajes recuperados por un buscador inicial (BM25 o embeddings), el modelo puntua cada par pregunta-pasaje y reordena los candidatos para presentar primero los mas prometedores a un revisor humano.
- Apoyo a revision humana en busqueda documental: el modelo prioriza pasajes que responden a parte de la pregunta, reduciendo el numero de pasajes que un revisor debe inspeccionar, pero manteniendo la revision humana como paso obligatorio antes de aceptar o rechazar etiquetas.
- Filtrado previo en pipelines de anotacion de datos: para construir conjuntos de datos de relevancia en japones, el modelo puede preordenar candidatos y los anotadores confirman solo los primeros puestos, acelerando el etiquetado.
- Evaluacion de cobertura de subpreguntas: en consultas complejas descompuestas en subpreguntas, el modelo puede puntuar que pasajes cubren cada subpregunta, aunque esta capacidad esta marcada como experimental.
- Verificacion de soporte de frases: dado un pasaje y una afirmacion, el modelo puede evaluar si la frase esta respaldada por el pasaje, como filtro preliminar en tareas de fact-checking en japones.
- Analisis de calidad de corpus de recuperacion: para auditar un indice documental, el modelo puede puntuar pares pregunta-pasaje de referencia y detectar pasajes mal etiquetados o irrelevantes en el corpus.

## Benchmarks y rendimiento

Evaluacion en Japanese MIRACL dev (7.663 pasajes juzgados, 1.594 positivos, 738 preguntas), con el modelo Q8_0:

| Modelo | Mean AP | Recall de positivos en la mitad superior |
|---|---:|---:|
| torenia 4B relevance Q8_0 | 0,8324 | 89,02% |
| Qwen3.5-4B antes del entrenamiento torenia, misma interfaz | 0,7674 | 84,76% |
| Ruri v3 310M por similitud de embeddings | 0,7819 | 83,06% |

La comparacion predeclarada con el modelo base dio +0,0650 MAP (intervalo de confianza del 95% emparejado: +0,0476 a +0,0823, 4.000 remuestreos de 647 grupos de preguntas conectadas). Ruri fue una comparacion exploratoria. Estas mediciones cubren reranking dentro de un pool fijo de pasajes juzgados y no miden recuperacion sobre indice completo, latencia ni ahorro de tiempo humano. En un estudio web separado con 101 preguntas mixtas juzgadas por IA, la diferencia de MAP sobre el mismo base fue de +0,0116 (intervalo del 95%: -0,0149 a +0,0404). El benchmark de ranking reportado usa la conversion GGUF Q8_0; no se ha medido MAP por separado con el runtime de Transformers.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 9 GiB para los pesos mas memoria de inferencia, segun la model card.
- GPU recomendadas: GPU con soporte CUDA y al menos 10-12 GiB de VRAM para BF16; el ejemplo oficial tambien funciona en CPU con --bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GiB o mas (por ejemplo RTX 3060 12GB, RTX 4070, RTX 4090). La version GGUF Q8_0 reduce el requisito de memoria.
- Opciones de despliegue: el repositorio incluye un ejemplo con uv y el script examples/rank_passages.py del proyecto torenia; para llama.cpp existe un repositorio GGUF separado (torenia-4B-relevance-GGUF). Los pipelines estandar de Transformers no implementan la interfaz de decision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mean AP (MIRACL ja) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| torenia-4B-relevance | 4,84B | 2.048 tokens | 0,8324 | Apache 2.0 | Hugging Face (BF16 y GGUF) |
| Qwen3.5-4B (base, misma interfaz) | 4,84B | no disponible | 0,7674 | Apache 2.0 | Hugging Face |
| Ruri v3 310M (embeddings) | 310M | no disponible | 0,7819 | no disponible | Hugging Face |

Ruri v3 es un modelo de embeddings de 310M parametros usado como comparacion exploratoria por similitud de embeddings; no es un modelo de decision con la misma interfaz. La comparacion con el base Qwen3.5-4B es la unica predeclarada y con intervalo de confianza.

## Limitaciones y advertencias

- El modelo esta disenado como apoyo a revision humana: no debe usarse para asignar etiquetas de correccion automaticas ni como regla de parada de busqueda.
- Los scores son senales de ordenacion, no probabilidades calibradas: de los scores >= 0,9, 878 de 2.134 fueron juzgados negativos; de los scores <= 0,1, 201 de 4.950 fueron positivos.
- La generalizacion fuera de los pools de pasajes evaluados es incierta; el estudio web con 101 preguntas mixtas no mostro una mejora estadisticamente significativa sobre el base.
- El criterio de publicacion conjunto de tres tareas sigue sin cumplirse; la verificacion de frases, la utilidad graduada, la cobertura de subpreguntas y la suficiencia son experimentales.
- Los resultados de suficiencia variaron segun el juez; los experimentos de busqueda en vivo no establecieron una mejora en respuestas totalmente respaldadas.
- Ventana de contexto limitada a 2.048 tokens incluyendo prompt y esquema; los inputs que superen el limite deben rechazarse, no recortarse silenciosamente.
- Solo soporta japones; no hay capacidades multilingues.
- Posible exposicion previa durante el preentrenamiento del base a los datos de evaluacion.
- No usar la relevancia de pasajes como regla de parada, umbral universal ni garantia de veracidad de las afirmaciones.
- La version v0.2.0 no es compatible con servicios existentes basados en v0.1.0: hay que elegir el archivo explicitamente y mantener los servicios separados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tkhshtsh0917/torenia-4B-relevance
- Repositorio GGUF: https://huggingface.co/tkhshtsh0917/torenia-4B-relevance-GGUF
- Version v0.1.0 (GGUF): https://huggingface.co/tkhshtsh0917/torenia-4B-GGUF/tree/d4cd8e66e0bec4270e2517388f24dc14d1a7a435
- Proyecto torenia (GitHub): https://github.com/tkhshtsh0917/torenia
- Guia de relevancia: https://github.com/tkhshtsh0917/torenia/blob/main/docs/guides/relevance.md
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- Dataset Japanese MIRACL dev: https://huggingface.co/datasets/miracl/miracl/tree/5be20db9509754dadad47689368639fcec739c00/miracl-v1.0-ja
- Corpus MIRACL (revision usada): https://huggingface.co/datasets/miracl/miracl-corpus/tree/d921ec7e349ce0d28daf30b2da9da5ee698bef0d
