# yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Answer

## Resumen

CRISP-Qwen3-4B-Self-Contrast-Answer es un ajuste fino (finetune) del modelo Qwen3-4B de Alibaba Qwen, publicado por el usuario yunjae-won como parte de la coleccion CRISP (Contrastive Rewards from Instruction-Steered Policies). El modelo se entrena con una tecnica de destilacion contrastiva denominada Self-Contrast (answer), descrita en el articulo "Let's Fail Step by Step: Better Contrastive Distillation with Reliable Worse Teachers" (arXiv 2612.15491, ICLR 2027).

La innovacion principal es que el propio Qwen3-4B actua como profesor y como alumno: se puntua cada finalizacion del estudiante con y sin la respuesta de referencia, y la recompensa mide el incremento en log-probabilidad de los tokens cuando la pista esta disponible. El entrenamiento se realiza sobre un split matematico de OpenThoughts (30.000 ejemplos) durante 100 pasos con un coeficiente KL de 5.

El checkpoint publicado corresponde al paso 90 y reporta una Accuracy@12 media del 25,90% en un conjunto de evaluacion que agrupa AMC23, AIME24, AIME25 y dos ediciones de HMMT25. Su relevancia radica en que demuestra que un modelo de 4.000 millones de parametros puede mejorar en razonamiento matematico mediante auto-destilacion contrastiva sin necesidad de un profesor externo de mayor tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 (aproximadamente 4,02 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; heredada de Qwen3-4B |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de transformers |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 40,2 GB |
| Modelo base | Qwen/Qwen3-4B |
| Dataset de entrenamiento | yunjae-won/openthoughts_math_30k_opsd_split |
| Metodo | Self-Contrast (answer), destilacion contrastiva |
| Coeficiente KL (beta) | 5 |
| Pasos de entrenamiento | 100 (checkpoint publicado: step-90) |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3-4B, que emplea atencion con mecanismos propios de la familia Qwen3 (incluyendo atencion con query-key normalization y soporte de modo pensamiento en el modelo base). El ajuste fino no modifica la arquitectura: se parte de los pesos de Qwen3-4B y se aplica un entrenamiento de destilacion contrastiva durante 100 pasos.

El metodo Self-Contrast (answer) utiliza el mismo Qwen3-4B como profesor y como estudiante. Para cada finalizacion generada por el estudiante, el profesor puntua la secuencia en dos condiciones: con la respuesta de referencia disponible como pista y sin ella. La recompensa es la diferencia de log-probabilidad por token entre ambas condiciones, de modo que el modelo aprende a producir razonamientos que se benefician de la respuesta correcta. El entrenamiento se realiza sobre 30.000 ejemplos matematicos de OpenThoughts con un coeficiente KL de 5 que regula la divergencia respecto a la politica base.

El checkpoint principal (`main`) apunta a `step-90`, y el repositorio incluye etiquetas intermedias cada 10 pasos desde `step-10` hasta `step-100`. La evaluacion se realizo desactivando el modo pensamiento y muestreando 12 finalizaciones por problema con temperatura 1,0, top-p 1,0, sin corte top-k y con un limite de 16.384 tokens nuevos.

## Capacidades

- Generacion de texto en formato conversacional (pipeline text-generation con soporte de chat).
- Razonamiento matematico: entrenado especificamente sobre problemas de competicion (AMC, AIME, HMMT).
- Destilacion de conocimiento: el modelo incorpora senales de un profesor self-contrastivo para mejorar la calidad del razonamiento.
- Compatibilidad con text-generation-inference y endpoints compatibles (segun los tags del Hub).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo pensamiento: la evaluacion se realizo con el modo pensamiento desactivado; no se detalla si el modelo conserva la capacidad de activarlo.

## Casos de uso

- Resolucion de problemas matematicos de competicion: el modelo esta entrenado sobre un split de OpenThoughts math y evaluado en AMC23, AIME24, AIME25 y HMMT25, por lo que es adecuado para generar soluciones paso a paso en problemas de olimpiada.
- Generacion de soluciones con muestreo multiple (best-of-N): la evaluacion emplea Accuracy@12, de modo que el modelo esta pensado para escenarios donde se generan varias finalizaciones y se selecciona la mejor, como en pipelines de verificacion o reranking.
- Investigacion en destilacion contrastiva: el modelo sirve como referencia reproducible para estudiar el metodo Self-Contrast (answer) y comparar checkpoints intermedios (step-10 a step-100) en experimentos academicos.
- Prototipado de tutoria matematica: dado su tamano de 4B parametros, puede desplegarse en entornos con recursos limitados para asistir en la resolucion de ejercicios con explicaciones paso a paso.
- Fine-tuning posterior: al estar basado en Qwen3-4B y publicado en safetensors, puede usarse como punto de partida para ajustes adicionales en dominios matematicos o cientificos.
- Evaluacion de tecnicas de auto-destilacion: permite reproducir el protocolo de evaluacion (temperatura 1,0, top-p 1,0, 16.384 tokens nuevos, modo pensamiento desactivado) para comparar con otros metodos de destilacion.
- Despliegue en entornos con GPU de gama media: su tamano de 4B parametros facilita la inferencia en GPUs consumer de 24 GB con cuantizacion, aunque no se han publicado requisitos especificos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy@12 media (AMC23, AIME24, AIME25, HMMT25 feb, HMMT25 nov) | 25,90% (step-90) |
| Configuracion de evaluacion | Modo pensamiento desactivado, 12 finalizaciones por problema, temperatura 1,0, top-p 1,0, sin top-k, limite de 16.384 tokens nuevos |

No se han publicado resultados desglosados por benchmark ni comparaciones con modelos similares en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa para un modelo de 4B parametros en safetensors, la inferencia en bf16 requiere aproximadamente 8-10 GB de VRAM, aunque este dato no aparece en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado en la informacion; por tamano (4B parametros) es plausible en GPUs de 24 GB con cuantizacion, pero no se ha documentado.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag), endpoints compatibles (tag). No se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CRISP-Qwen3-4B-Self-Contrast-Answer | 4,02B | no disponible | no disponible | Hugging Face (yunjae-won) |
| Qwen/Qwen3-4B (modelo base) | 4,02B | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) |
| Alternativas de 4B para matematicas | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial esta permitido. Es imprescindible consultar la licencia del modelo base Qwen3-4B antes de cualquier despliegue en produccion.
- Idiomas no disponibles: no se documenta el soporte multilingue; el entrenamiento se limita a un dataset matematico en ingles presumiblemente, aunque esto no se confirma.
- Riesgo de alucinacion: como todo modelo de generacion de texto, puede producir razonamientos plausibles pero incorrectos; la evaluacion con Accuracy@12 sugiere que una unica muestra puede fallar con frecuencia.
- Rendimiento modesto en matematicas: la Accuracy@12 media del 25,90% indica que el modelo no resuelve la mayoria de los problemas de competicion incluso con 12 intentos.
- Contexto no documentado: no se especifica la longitud de contexto efectiva del checkpoint, aunque se hereda de Qwen3-4B.
- Modo pensamiento: la evaluacion se realizo con el modo pensamiento desactivado; no se documenta el comportamiento con el modo activado.
- Checkpoint concreto: el modelo principal corresponde a step-90 de un entrenamiento de 100 pasos; los checkpoints intermedios pueden tener comportamiento distinto.
- Repositorio de 40,2 GB: el tamano del repo incluye multiples checkpoints, lo que puede complicar la descarga y el almacenamiento.
- Sin datos de benchmarks desglosados ni comparativas publicadas: no es posible verificar el rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Answer
- Checkpoint step-90: https://huggingface.co/yunjae-won/CRISP-Qwen3-4B-Self-Contrast-Answer/tree/step-90
- Coleccion CRISP: https://huggingface.co/collections/yunjae-won/crisp-contrastive-rewards-from-instruction-steered-policies
- Articulo: https://arxiv.org/abs/2612.15491
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/yunjae-won/openthoughts_math_30k_opsd_split
