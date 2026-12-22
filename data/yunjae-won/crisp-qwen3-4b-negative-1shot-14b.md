# yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-14B

## Resumen

CRISP-Qwen3-4B-Negative-1Shot-14B es un ajuste fino (fine-tuning) del modelo Qwen3-4B de Alibaba, publicado por el usuario yunjae-won. Se trata de un modelo de generacion de texto orientado a razonamiento matematico, obtenido mediante destilacion de conocimiento contrastiva (contrastive distillation) a partir de un profesor de 14B (Qwen3-14B). El metodo, denominado Negative-1Shot, compara las respuestas del profesor bajo un prompt estandar de matematicas frente a una politica de referencia del mismo profesor guiada negativamente con un ejemplo resuelto que comienza con un enfoque invalido.

El modelo forma parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies) y acompana al articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv:2612.15491, ICLR 2027). La relevancia radica en que propone una senal de recompensa que aprovecha un profesor deliberadamente peor para mejorar la destilacion hacia un estudiante pequeno de 4B parametros, con un coste computacional reducido (50 pasos de entrenamiento y coeficiente KL de 0,05).

El checkpoint publicado (`main`, que apunta a `step-50`) reporta una precision media Accuracy@12 del 42,58% promediando AMC23, AIME24, AIME25, HMMT25 February y HMMT25 November, con el modo de pensamiento desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B; detalles internos no disponibles) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Profesor | Qwen3-14B |
| Metodo | Negative-1Shot (14B) |
| Coeficiente KL (beta) | 0,05 |
| Pasos de entrenamiento | 50 |
| Checkpoint reportado | step-50 |
| Tamano del repositorio | 40,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.022 millones de parametros. No se dispone de informacion detallada sobre la arquitectura interna (numero de capas, dimensiones, atencion, etc.) en los metadatos proporcionados; se hereda directamente del modelo base de Qwen.

El entrenamiento se realizo por destilacion de conocimiento contrastiva. La recompensa compara las respuestas de Qwen3-14B bajo el prompt estandar de matematicas frente a una politica de referencia del mismo Qwen3-14B guiada negativamente con un ejemplo resuelto que empieza con un enfoque invalido. El estudiante (Qwen3-4B) se entrena con un coeficiente KL de 0,05 durante 50 pasos sobre el split de matematicas de OpenThoughts (`openthoughts_math_30k_opsd_split`). Se publican checkpoints cada 10 pasos (`step-10` a `step-50`), siendo `step-50` el reportado en la Figura 7 del articulo y usado en las Tablas 5, 6, 8, 9 y 10. La innovacion tecnica principal es el uso de un "profesor peor pero fiable" (negative one-shot) como senal contrastiva para mejorar la destilacion.

## Capacidades

- Generacion de texto y razonamiento matematico (foco principal del ajuste).
- Resolucion de problemas de competicion (AMC23, AIME24, AIME25, HMMT25) con muestreo multiple (Accuracy@12).
- Modo de pensamiento (thinking) disponible en el modelo base, aunque en la evaluacion reportada se desactivo.
- Generacion conversacional (tag `conversational`).
- Compatibilidad con text-generation-inference y endpoints compatibles (segun tags del Hub).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible explicitamente; el razonamiento matematico por pasos esta implicito en el dominio.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta ajustado especificamente sobre datos de matematicas de OpenThoughts y evaluado en AMC/AIME/HMMT, por lo que es adecuado para generar soluciones paso a paso en problemas de nivel olimpiada con muestreo multiple.
- Generacion de soluciones con verificacion por muestreo (best-of-N): la metrica reportada Accuracy@12 sugiere que el modelo se beneficia de generar varias completions y seleccionar la correcta, util en pipelines de evaluacion automatica.
- Destilacion y experimentacion academica: sirve como referencia reproducible para estudiar destilacion contrastiva con profesores negativos, dado que se publican checkpoints intermedios cada 10 pasos.
- Tutoria matematica automatizada: puede integrarse en asistentes que expliquen resoluciones paso a paso, aprovechando el formato conversacional y el modo de pensamiento del modelo base.
- Investigacion en recompensas contrastivas: util como estudiante de 4B en experimentos que comparen metodos de destilacion (Negative-1Shot frente a otras variantes de la coleccion CRISP).
- Prototipado de pipelines de razonamiento en entornos con recursos limitados: al ser un modelo de 4B, permite iterar rapidamente en GPUs de gama media antes de escalar a modelos mayores.
- Generacion de datos sinteticos de matematicas: puede emplearse para producir trazas de razonamiento que alimenten otros entrenamientos, siempre que se valide la correccion de las salidas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean Accuracy@12 (step-50) | 42,58% |
| Conjuntos evaluados | AMC23, AIME24, AIME25, HMMT25 February, HMMT25 November |
| Configuracion de evaluacion | Thinking desactivado, 12 completions por problema, temperature 1.0, top-p 1.0, sin top-k, limite de 16.384 tokens nuevos |

No se han publicado en la informacion disponible resultados desglosados por benchmark ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo denso de 4B en safetensors, la inferencia en fp16 requiere del orden de 8-9 GB de VRAM (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en GPUs de 12-16 GB o superiores en fp16, y en GPUs de 8 GB con cuantizacion (no confirmado en la ficha del autor).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (segun tags). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CRISP-Qwen3-4B-Negative-1Shot-14B | ~4B | No disponible | Mean Accuracy@12 42,58% (step-50) | No disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (base) | ~4B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Qwen) |
| Qwen3-14B (profesor) | ~14B | No disponible | No disponible en esta ficha | No disponible | Hugging Face (Qwen) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; conviene verificar antes de desplegar en produccion.
- Idiomas soportados no disponibles: el ajuste se centra en matematicas en ingles (dataset OpenThoughts), por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: como modelo de generacion de texto, puede producir pasos de razonamiento plausibles pero incorrectos; la evaluacion con Accuracy@12 indica que una unica completion puede fallar con frecuencia.
- El modo de pensamiento se desactivo en la evaluacion reportada; el rendimiento con thinking activado no esta documentado en la informacion disponible.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion comunitaria.
- Tamano del repositorio de 40,2 GB, inusualmente grande para un modelo de 4B, lo que sugiere la presencia de multiples checkpoints; conviene revisar el contenido antes de descargar.
- Entrenamiento muy corto (50 pasos) y coeficiente KL bajo (0,05): puede estar infraajustado o sobrerregularizado segun el caso.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-14B
- Checkpoint step-50: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Negative-1Shot-14B/tree/step-50
- Articulo: https://arxiv.org/abs/2612.15491
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Dataset: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
