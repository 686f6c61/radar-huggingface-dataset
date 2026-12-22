# yunjae-won/CRISP-Qwen3-4B-Teacher-Contrast-Answer

## Resumen

CRISP-Qwen3-4B-Teacher-Contrast-Answer es un ajuste fino (finetune) del modelo base Qwen/Qwen3-4B, publicado por el usuario yunjae-won en Hugging Face. Se trata de un modelo de generacion de texto especializado en matematicas y entrenado mediante destilacion contrastiva de conocimiento (knowledge distillation) a partir de un profesor de mayor tamano, Qwen3-14B. El metodo, denominado Teacher-Contrast (answer), se describe en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027).

La innovacion principal del enfoque es que el profesor puntua cada respuesta del estudiante con y sin la respuesta de referencia disponible, calculando la ganancia en log-probabilidad de los tokens cuando la pista esta presente. Este reward contrastivo guia el ajuste del estudiante durante 100 pasos de entrenamiento con un coeficiente KL de 1, sobre un subconjunto de datos matematicos de OpenThoughts. El checkpoint principal corresponde al paso 20, con una precision media Accuracy@12 del 25,62 % en un conjunto de benchmarks de competicion.

El modelo cuenta con 4.022.468.096 parametros (aproximadamente 4B), se distribuye en formato safetensors y es compatible con transformers y text-generation-inference. Su relevancia actual radica en que demuestra una tecnica de destilacion que aprovecha profesores de mayor tamano sin necesidad de que el profesor sea perfecto, aplicada a un modelo pequeno de 4B orientado a razonamiento matematico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B); detalles internos no disponibles |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-4B no se detalla aqui) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Metodo de entrenamiento | Teacher-Contrast (answer), destilacion contrastiva |
| Profesor | Qwen3-14B |
| Coeficiente KL (beta) | 1 |
| Pasos de entrenamiento | 100 |
| Checkpoint reportado | step-20 (main) |
| Tamano del repo | 80,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3-4B, un transformer de aproximadamente 4.000 millones de parametros. Sobre esta base se aplica un proceso de destilacion contrastiva supervisada por un profesor Qwen3-14B. El profesor puntua cada finalizacion del estudiante en dos condiciones: con la respuesta de referencia disponible y sin ella. El reward resultante mide el incremento en la log-probabilidad de los tokens cuando la pista esta presente, de modo que el estudiante aprende a acercarse al comportamiento del profesor en las regiones donde la respuesta correcta aporta informacion util.

El entrenamiento se realizo sobre el split matematico de OpenThoughts (dataset yunjae-won/openthoughts_math_30k_opsd_split), durante 100 pasos con un coeficiente KL de 1. Se publican checkpoints cada 10 pasos (de step-10 a step-100), y la rama main apunta a step-20, que es el checkpoint reportado en la Tabla 3 del articulo con una precision media Accuracy@12 del 25,62 %. La evaluacion se realizo desactivando el modo de razonamiento (thinking) y muestreando 12 finalizaciones por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con un limite de 16.384 tokens nuevos. La metrica Accuracy@12 se promedia sobre AMC23, AIME24, AIME25, HMMT25 febrero y HMMT25 noviembre. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato instructivo, heredada del modelo base Qwen3-4B.
- Razonamiento matematico orientado a problemas de competicion (AMC, AIME, HMMT), que es el dominio de entrenamiento.
- Resolucion de problemas paso a paso, aunque la evaluacion reportada se realizo con el modo de razonamiento (thinking) desactivado.
- Generacion de codigo y capacidades generales de Qwen3-4B: no verificadas especificamente en esta ficha, pero presentes por herencia del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el autor no declara idiomas soportados.
- Capacidades especiales (vision, audio, thinking mode): el modelo base Qwen3 dispone de modo de razonamiento con etiquetas think, pero en la evaluacion de este finetune se desactivo.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado especificamente sobre datos matematicos y evaluado en AMC23, AIME24/25 y HMMT25, por lo que es adecuado para generar soluciones a problemas de nivel olimpiada con muestreo multiple (Accuracy@12) y seleccion por mayoria o verificacion.
- Generacion de datos sinteticos matematicos: al ser un modelo pequeno de 4B con foco matematico, puede emplearse para producir conjuntos de problemas resueltos paso a paso que alimenten pipelines de entrenamiento de modelos mayores o de verificadores.
- Asistente de estudio y tutoria matematica: integrado en una aplicacion conversacional, puede explicar soluciones y generar variantes de problemas, aprovechando su formato conversacional.
- Componente de un sistema de verificacion o recompensa: su entrenamiento contrastivo con pistas de respuesta lo hace util como generador de candidatos que luego se filtran con un verificador o con un modelo profesor.
- Experimentacion en destilacion de conocimiento: el checkpoint y el metodo asociado (Teacher-Contrast) sirven como referencia reproducible para investigar tecnicas de destilacion contrastiva con profesores de mayor tamano.
- Despliegue en entornos con recursos limitados: con 4B de parametros y formato safetensors, puede servirse con transformers o text-generation-inference en una unica GPU consumer de gama alta, lo que facilita prototipos y pruebas de concepto.
- Evaluacion comparativa de checkpoints: al publicarse checkpoints cada 10 pasos, el modelo permite estudiar la evolucion del rendimiento matematico durante el entrenamiento y seleccionar el checkpoint mas adecuado para cada tarea.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (step-20) | 25,62 % |
| Benchmarks incluidos en la media | AMC23, AIME24, AIME25, HMMT25 febrero, HMMT25 noviembre |
| Configuracion de evaluacion | Thinking desactivado, 12 muestras por problema, temperatura 1,0, top-p 1,0, sin top-k, maximo 16.384 tokens nuevos |

No se han publicado en la informacion disponible resultados desglosados por benchmark ni comparaciones numericas con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa para un modelo de ~4B en safetensors, la inferencia en precision completa (bf16/fp16) requiere del orden de 8-10 GB de VRAM, y en cuantizacion de 4 bits del orden de 3-4 GB; estos valores son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, el modelo es desplegable en GPUs consumer de gama alta (por ejemplo, RTX 4090) y en GPUs de centro de datos (A100, H100) sin problema de capacidad.
- Cabe en GPU consumer: si, previsiblemente en GPUs con 8 GB o mas de VRAM en cuantizacion, aunque el autor no lo confirma.
- Opciones de despliegue: transformers y text-generation-inference (segun los tags del repositorio). Otras opciones como llama.cpp, Ollama o vLLM no estan confirmadas en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Teacher-Contrast-Answer | ~4B | no disponible | Accuracy@12 media 25,62 % (step-20) | no disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | ~4B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-14B (profesor del metodo) | ~14B | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face (Qwen) |

No se dispone de datos suficientes en la informacion proporcionada para comparar el rendimiento de este finetune con alternativas de la misma categoria (por ejemplo, otros modelos matematicos de ~4B). La unica comparacion disponible es con el propio modelo base y con el profesor, sin cifras publicadas para ellos en este contexto.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta sesgos especificos.
- Riesgo de alucinacion: presente como en cualquier modelo generativo de ~4B; en tareas matematicas puede producir pasos incorrectos, especialmente con razonamiento desactivado.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.
- Restricciones de licencia: la licencia no esta indicada en la informacion proporcionada, por lo que no se puede confirmar el uso comercial sin consultar el repositorio y la licencia del modelo base Qwen3-4B.
- Caveats para produccion: el checkpoint recomendado (step-20) se selecciono con Accuracy@12 sobre benchmarks de competicion y con thinking desactivado; el rendimiento en otros dominios o con razonamiento activado no esta verificado. El repositorio tiene 80,5 GB por incluir multiples checkpoints, lo que puede complicar su descarga y almacenamiento. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion de la comunidad.
- El articulo asociado (arXiv:2612.15491) y la fecha de creacion (diciembre de 2026) corresponden a informacion del propio repositorio; conviene verificar su disponibilidad y vigencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Teacher-Contrast-Answer
- Checkpoint step-20: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Teacher-Contrast-Answer/tree/step-20
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
