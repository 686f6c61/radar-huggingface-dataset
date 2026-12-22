# TriPrism/ShortStack-5M-2.0-Ultra

## Resumen

ShortStack 5M 2.0 Ultra es un modelo de lenguaje causal compacto desarrollado por TriPrism, una organizacion que investiga las capacidades y limitaciones de los modelos de lenguaje de parametros reducidos. Con 4.639.104 parametros (aproximadamente 4,64 millones), se trata de un transformer decoder-only de tipo GPT-2 orientado a generacion de texto en ingles y frances, disenado explicitamente para experimentacion, inferencia ligera, uso educativo e investigacion sobre el comportamiento de LLM compactos.

El modelo pertenece a la familia ShortStack, organizada en tres niveles de publicacion (Base, 1 Medium y 2.0 Ultra), donde las etiquetas de version reflejan la estructura de releases y no el numero de parametros. La version Ultra es la de mayor nivel experimental de la familia y se presenta como un fine-tune de ShortStack-5M-1-Medium.

Su relevancia actual reside en que sirve como banco de pruebas para estudiar hasta que punto un presupuesto de parametros de un solo digito de millones puede desarrollar capacidades de modelado linguistico utiles, asi como para validar pipelines de entrenamiento e inferencia con requisitos de hardware minimos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (tipo GPT-2) |
| Parametros totales | 4.639.104 (aproximadamente 4,64 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (principal), frances (documentacion y soporte adicional) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer causal de tipo decoder-only, compatible con la libreria transformers de Hugging Face y con la arquitectura gpt2 segun las etiquetas del repositorio. El objetivo de entrenamiento es el modelado autoregresivo de lenguaje. No se dispone de informacion detallada sobre el numero de capas, dimensiones de atencion, cabezas, funcion de activacion ni longitud de contexto maxima en la informacion proporcionada.

Los datasets listados en la model card incluyen HuggingFaceFW/fineweb, openai/gsm8k, roneneldan/TinyStories, open-web-math/open-web-math y wikimedia/wikipedia, lo que sugiere una mezcla de texto web, cuentos sinteticos, matematicas y enciclopedia. El modelo parte de un fine-tune sobre TriPrism/ShortStack-5M-1-Medium. No se especifica el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ingles y, en menor medida, frances.
- Modelado de lenguaje general con capacidades basicas de razonamiento y sentido comun, limitadas por el tamano del modelo.
- Razonamiento aritmetico elemental, segun los resultados declarados en ArithMark.
- Capacidad de continuacion de texto y generacion de historias cortas, coherente con el uso de TinyStories en el entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (etiquetas think), vision, audio ni capacidades multimodales.
- Capacidad multilingue limitada a ingles y frances.

## Casos de uso

- Investigacion sobre LLM compactos: el modelo sirve como objeto de estudio para analizar como escalan las capacidades de lenguaje con 4,64 M de parametros, permitiendo comparar curvas de aprendizaje frente a modelos mayores.
- Educacion y docencia: util para demostrar en aula el funcionamiento interno de un transformer causal, la tokenizacion y el proceso de generacion autoregresiva con un modelo que se ejecuta en cualquier portatil.
- Pruebas de pipelines de inferencia: permite validar integraciones con transformers, text-generation-inference o endpoints compatibles sin consumir recursos de GPU relevantes.
- Generacion de texto de baja latencia en entornos embebidos: al ocupar apenas unos pocos MB en disco, puede desplegarse en dispositivos con memoria muy limitada para tareas de continuacion de texto o generacion de plantillas.
- Prototipado de fine-tuning: su tamano reducido permite iterar rapidamente en experimentos de ajuste fino y evaluar tecnicas de entrenamiento antes de escalar a modelos mayores.
- Evaluacion de benchmarks y metodologias: la model card incluye resultados en HellaSwag, ARC, PIQA, ArithMark, Tiny Theory of Mind y BananaMind Base Bench, lo que lo convierte en un caso de prueba para comparar metodologias de evaluacion en modelos pequenos.
- Generacion de historias cortas y texto creativo simple, aprovechando el entrenamiento sobre TinyStories.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| HellaSwag | Normalized Accuracy | 29,53 |
| ARC-Easy | Normalized Accuracy | 36,70 |
| ARC-Challenge | Normalized Accuracy | 25,43 |
| PIQA | Accuracy | 55,44 |
| ArithMark-4 | Experimental Mean Scoring | 29,74 |
| ArithMark-3.0 | Experimental Sum Scoring | 31,20 |
| ArithMark-2.0 | Experimental Sum Scoring | 25,84 |
| Tiny Theory of Mind | Custom Evaluation | 31,50 |
| BananaMind Base Bench 1.1 | Accuracy | 32,57 |
| BananaMind Base Bench 1.1 | Weighted Accuracy | 30,84 |
| BananaMind Base Bench 1.1 | Overall Elo | 860 |

No se han publicado en la informacion disponible resultados de benchmarks estandar adicionales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en precision completa (fp32), dado que 4,64 M de parametros ocupan aproximadamente 18,6 MB en fp32 y unos 9,3 MB en fp16.
- GPU recomendadas: no requiere GPU dedicada; cualquier CPU moderna es suficiente. Funciona en GPU consumer de gama baja (GTX 1050, RTX 3050) y en GPUs de datacenter (A100, H100) sin aprovechar su capacidad.
- Cabe en cualquier GPU consumer, integrada o incluso en Raspberry Pi y dispositivos moviles.
- Opciones de despliegue: transformers, text-generation-inference (etiqueta text-generation-inference y endpoints_compatible en el repositorio), y previsiblemente llama.cpp u Ollama si se genera una conversion a GGUF (no confirmado en la informacion disponible).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera latencia de milisegundos en CPU y throughput muy alto en GPU, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ShortStack 5M 2.0 Ultra | 4,64 M | No disponible | Apache 2.0 | Hugging Face (TriPrism) |
| ShortStack 5M 1 Medium | No disponible | No disponible | No disponible | Hugging Face (TriPrism, modelo base) |
| GPT-2 small | 124 M | 1.024 tokens | MIT | Hugging Face (OpenAI) |
| TinyStories-1M | 1 M | No disponible | No disponible | Hugging Face (roneneldan) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada. ShortStack 5M 2.0 Ultra se situa en un rango de parametros intermedio entre TinyStories-1M y GPT-2 small, con una licencia permisiva Apache 2.0.

## Limitaciones y advertencias

- Riesgo elevado de alucinacion y de generacion de texto incoherente debido al presupuesto de parametros de 4,64 M.
- Capacidades de razonamiento, sentido comun y matematicas muy limitadas, reflejadas en los resultados de benchmarks (por debajo del 40 % en la mayoria de tareas).
- Cobertura multilingue restringida a ingles y frances; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no documentada, lo que impide planificar usos que requieran ventanas largas.
- Modelo marcado como experimental y orientado a investigacion y educacion; no se recomienda su uso en produccion para tareas criticas.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en el model-index).
- Licencia Apache 2.0: permite uso comercial con atribucion, pero el modelo no ofrece garantias de calidad para aplicaciones comerciales reales.
- No se documentan sesgos especificos, pero al entrenarse sobre fineweb, wikipedia y otros corpus web es esperable heredar sesgos de dichos datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TriPrism/ShortStack-5M-2.0-Ultra
- Organizacion TriPrism: https://huggingface.co/TriPrism
- Modelo base: https://huggingface.co/TriPrism/ShortStack-5M-1-Medium
- Dataset fineweb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Dataset gsm8k: https://huggingface.co/datasets/openai/gsm8k
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset open-web-math: https://huggingface.co/datasets/open-web-math/open-web-math
- Dataset wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
