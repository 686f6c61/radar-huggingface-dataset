# Vivek-Reddy18/xlm-roberta-large-tweets-ood-qwen

## Resumen

xlm-roberta-large-tweets-ood-qwen es un clasificador de texto afinado a partir de FacebookAI/xlm-roberta-large (560M parametros) por Vivekananda Reddy Tippireddy (Vivek-Reddy18). Su tarea es la deteccion binaria de texto generado por IA frente a texto humano en publicaciones cortas de redes sociales (tuits de aproximadamente 23 palabras), con un enfasis explicito en la generalizacion a generadores no vistos durante el entrenamiento.

El modelo forma parte de un estudio empirico mas amplio sobre atribucion de autoria de LLM y deteccion de texto generado por maquina, que compara arquitecturas transformer afinadas con detectores estadisticos zero-shot sobre los benchmarks Tweets, Ghostbuster, MGTBench y Oliveira (portugues). Este checkpoint concreto se entreno con datos humanos mas generaciones de Llama3 (1B/3B/8B) y Mistral-7B (v1/v2/v3), y se evalua estrictamente zero-shot sobre la familia Qwen3 (4B/8B/14B), que queda completamente fuera de entrenamiento y validacion.

La relevancia del modelo reside en su protocolo leave-one-family-out: en lugar de medir la deteccion sobre generadores ya vistos, mide la transferencia a una familia de modelos desconocida, un escenario mas realista para moderacion y analisis forense. Con 0,6323 de Macro F1 binario y 67,60 % de exactitud sobre Qwen3 no visto, supera al BERT multilingue (0,594) segun el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa-large) con cabeza de clasificacion |
| Parametros totales | 559.897.607 (aproximadamente 560M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion habilitada en entrenamiento e inferencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | en (ingles; el modelo base XLM-R es multilingue, pero el afinamiento es solo en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa-large, un encoder transformer de 24 capas y 560M parametros preentrenado de forma multilingue. Sobre esa base se anade una cabeza de clasificacion y se afina de forma supervisada para etiquetas de autoria fina: humano, Llama3 (1B/3B/8B) y Mistral-7B (v1/v2/v3). En evaluacion, cualquier etiqueta de LLM se mapea a la clase binaria "ai", de modo que el modelo aprende a discriminar estilo humano frente a estilo de modelo, no solo un generador concreto.

El conjunto de entrenamiento contiene 23.199 ejemplos y el de validacion 2.585, todos con texto humano mas generaciones de Llama3 y Mistral. La familia Qwen3 se excluye por completo para construir el test out-of-domain de 2.562 ejemplos (650 humanos y 1.912 Qwen3). La configuracion de entrenamiento usa Adafactor con scale_parameter, relative_step y warmup_init, tamano de lote efectivo 64 (16 x 4 de acumulacion), longitud maxima de 512 tokens, hasta 10 epocas con early stopping de paciencia 5 seleccionando el mejor checkpoint por Macro F1 de validacion, weight decay 0,01, precision FP16 con gradient checkpointing y semilla 42. No se documenta RLHF ni DPO, al tratarse de un clasificador supervisado y no de un modelo generativo.

## Capacidades

- Clasificacion binaria de texto: distingue texto humano de texto generado por IA en publicaciones cortas de redes sociales.
- Deteccion cross-family: generaliza a generadores no vistos (Qwen3) sin reentrenamiento, gracias al protocolo leave-one-family-out.
- Atribucion de autoria aproximada: devuelve la etiqueta fina mas cercana (human, Llama3 o Mistral) ademas de la prediccion binaria.
- Salida de confianza por prediccion (score) apta para umbrales ajustables en produccion.
- Procesamiento de textos de hasta 512 tokens con truncacion.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un encoder de clasificacion, no un modelo generativo.
- Sin capacidades de vision, audio ni modo thinking.
- Capacidad multilingue limitada: el afinamiento es exclusivamente en ingles, aunque la base XLM-R tenga preentrenamiento multilingue.

## Casos de uso

- Moderacion de contenido en plataformas sociales: clasificar publicaciones cortas como humanas o generadas por IA para priorizar revision manual, usando el score de confianza como umbral y aceptando que en textos de 20-30 palabras la senal estilistica es limitada.
- Investigacion sobre deteccion de texto generado: servir como baseline afinado frente a detectores estadisticos zero-shot en estudios de atribucion de autoria, replicando el protocolo leave-one-family-out del autor.
- Analisis forense de campanas de desinformacion: detectar lotes de tuits sospechosos de generacion automatica y marcar los de mayor confianza para analisis humano posterior.
- Evaluacion de robustez de detectores: usar el checkpoint como referencia para medir cuanto cae el rendimiento al cambiar de generador (Llama3/Mistral en entrenamiento frente a Qwen3 en test).
- Filtrado de datasets: descartar o etiquetar muestras generadas por IA al construir corpus de texto humano para entrenamiento, con revision humana de los casos dudosos.
- Docencia y experimentacion: ilustrar en cursos de NLP el flujo completo de afinamiento de un encoder para clasificacion y la diferencia entre evaluacion in-domain y out-of-domain.
- Clasificacion por lotes en pipelines de datos: al ser un encoder de 560M, permite throughput alto en CPU o GPU modestas para etiquetar grandes volumenes de tuits.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el benchmark Tweets Cross-Family OOD con Qwen3 no visto, n = 2.562 (650 humanos + 1.912 Qwen3):

| Metrica | Valor |
|---|---:|
| Macro F1 binario | 0,6323 |
| Exactitud | 0,6760 |
| F1 ponderado | 0,6948 |
| Precision ponderada | 0,7410 |
| Recall ponderado | 0,6760 |
| F1 clase IA / F1 clase humano | 0,76 / 0,51 |

Comparacion mencionada por el autor: BERT multilingue obtiene 0,594 de Macro F1 binario en el mismo escenario, frente a 0,6323 de este modelo. No se han publicado en la informacion disponible resultados en MMLU, HumanEval, GSM8K ni otros benchmarks estandar, ya que el modelo es un clasificador y no un LLM generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1-1,3 GB para los pesos (560M parametros) mas overhead de activaciones; en la practica, menos de 2 GB con lotes pequenos.
- En cuantizacion INT8 el peso baja a unos 560 MB; en INT4, a unos 280 MB (cuantizacion no documentada por el autor, pero viable con herramientas estandar de transformers).
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. Tambien funciona en CPU para volumenes moderados.
- Cabe holgadamente en GPU consumer, incluida una GTX 1650 de 4 GB o incluso en CPU con llama.cpp u ONNX Runtime.
- Opciones de despliegue: pipeline de transformers, Text Embeddings Inference (el modelo declara compatibilidad con endpoints), ONNX Runtime, o exportacion a otros runtimes de clasificacion. vLLM y llama.cpp estan orientados a modelos generativos y no son la via natural para este encoder.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, con throughput alto en batching.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Macro F1 (Qwen3 OOD) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| xlm-roberta-large-tweets-ood-qwen | 560M | 512 | 0,6323 | MIT | Hugging Face |
| BERT multilingue (referencia del autor) | aproximadamente 178M | 512 | 0,594 | Apache 2.0 (base) | Hugging Face |
| XLM-RoBERTa-large base (sin afinar) | 560M | 512 | no disponible | MIT | Hugging Face |
| Detectores estadisticos zero-shot (estudio del autor) | no aplica | no aplica | no disponible en esta ficha | variable | variable |

La comparacion se limita a lo declarado por el autor; no se dispone de datos publicos de otros detectores afinados sobre el mismo benchmark en la informacion proporcionada.

## Limitaciones y advertencias

- Textos cortos: con 20-30 palabras la senal estilistica es escasa; el propio autor advierte que la exactitud mejora de forma significativa en pasajes mas largos.
- Desequilibrio de clases en la evaluacion: el test contiene 650 humanos frente a 1.912 textos Qwen3, lo que explica el F1 de 0,51 en la clase humana frente al 0,76 en la clase IA; el modelo tiende a predecir "ai".
- Solo ingles: aunque la base sea multilingue, el afinamiento es exclusivamente en ingles y no hay garantia de rendimiento en castellano u otros idiomas.
- Sesgo de generadores vistos: entrenado solo con Llama3 y Mistral; la transferencia a otras familias (Qwen3, GPT, Claude, Gemini) no esta garantizada y puede degradarse.
- Riesgo de falsos positivos: nunca debe usarse como evidencia unica en decisiones de integridad academica, moderacion o disciplinarias, tal como advierte el autor.
- Licencia MIT: permite uso comercial, pero el modelo base XLM-RoBERTa-large conserva su propia licencia (MIT) y conviene revisar los terminos de los datos de entrenamiento, no documentados en detalle.
- Sin verificacion independiente: los resultados de benchmarks son declarados por el autor y no han sido verificados por terceros.
- Modelo con 0 descargas y 0 likes en el momento de la ficha: ecosistema de validacion practicamente nulo.

## Enlaces

- Hugging Face: https://huggingface.co/Vivek-Reddy18/xlm-roberta-large-tweets-ood-qwen
- Perfil del autor con el resto de checkpoints del estudio: https://huggingface.co/Vivek-Reddy18
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-large
