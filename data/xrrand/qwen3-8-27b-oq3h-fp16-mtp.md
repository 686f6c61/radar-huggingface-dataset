# xrrand/Qwen3.8-27B-oQ3h-fp16-mtp

## Resumen

Qwen3.8-27B-oQ3h-fp16-mtp es una cuantizacion mixta del modelo base Qwen/Qwen3.8-27B, publicada por el usuario xrrand mediante la herramienta oQ (oMLX v0.8.2). El checkpoint esta empaquetado en formato MLX, lo que lo orienta especificamente a la inferencia en hardware Apple Silicon (familias M1 a M5), y combina capas en 4 bits, 6 bits, FP16 y FP32 para alcanzar un promedio efectivo de 19,475 bits por peso.

Aunque la nomenclatura del repositorio sugiere 27B, el recuento real de parametros del checkpoint es de 6.276.813.040 pesos logicos distribuidos en tres componentes: el modelo de lenguaje (5.391B), la torre de vision (0.461B) y una cabeza MTP (Multi-Token Prediction) de 0.425B. Esta cabeza MTP habilita decodificacion especulativa, una tecnica que acelera la generacion al proponer varios tokens por paso y verificarlos en paralelo.

El modelo resulta relevante para desarrolladores que trabajan en Mac y necesitan ejecutar localmente un modelo multimodal con capacidad de razonamiento y tool calling, con un consumo de memoria que en las pruebas del autor se mantiene por debajo de los 27 GB incluso con contextos de 131.072 tokens. La licencia no aparece declarada en la informacion disponible, lo que constituye un punto de atencion antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabeza MTP (Multi-Token Prediction); familia qwen3_5 segun tags |
| Parametros totales | 6.276.813.040 (5.391B lenguaje, 0.461B vision, 0.425B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | 256.000 tokens (segun la prueba de tool-eval-bench); el benchmark de rendimiento llega a 131.072 tokens de prefill |
| Tipos de cuantizacion | Mixta oQ: affine 4-bit grupo 64, affine 6-bit grupo 64, FP16, FP32 y U32; promedio efectivo 19,475 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors con libreria mlx (formato MLX) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen/Qwen3.8-27B y conserva su arquitectura transformer con componente de vision, al que se anade una cabeza MTP de 0,425B parametros logicos almacenada en tan solo 0,314 GB. La cuantizacion se realizo con oQ (oMLX v0.8.2) en modo de precision mixta: un 26,186% de los pesos logicos quedan en affine 4-bit (grupo 64), un 20,255% en affine 6-bit (grupo 64), un 0,994% en FP16 y un 7,340% en FP32, mientras que el 45,224% restante se almacena como U32 (2,839B pesos logicos en 10,575 GiB), presumiblemente correspondiente a escalas y metadatos de la cuantizacion. El total ocupa 14,230 GiB en disco y el repositorio pesa 15,3 GB.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens utilizados, ni sobre si hubo fases de RLHF o DPO. La innovacion tecnica destacable del checkpoint es la integracion de la cabeza MTP para decodificacion especulativa, que el autor evalua en su model card con resultados de hasta 46,9 tokens por segundo efectivos en contexto de 4.096 tokens sobre un M5 Max de 128 GB. El benchmark de calidad se ejecuto con esfuerzo de razonamiento medio, temperatura 0,8 y modo hard de tool-eval-bench, lo que indica que el modelo soporta un modo de pensamiento configurable mediante parametros de plantilla de chat.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activable (enable_thinking) y niveles de esfuerzo de razonamiento configurables (en las pruebas se uso reasoning_effort medium).
- Procesamiento de vision: la torre de vision de 0,461B parametros logicos permite entrada de imagenes junto con texto.
- Tool calling y function calling: la prueba tool-eval-bench v3.0.1 con 32 turnos maximos y modo hard obtuvo 92/100, con 92 pruebas superadas, 4 parciales y 8 fallidas.
- Razonamiento multi-paso y uso de agentes: el benchmark se ejecuto con hasta 32 turnos por conversacion, lo que valida cadenas de llamadas a herramientas.
- Decodificacion especulativa mediante cabeza MTP, con ganancias de velocidad medibles en generacion larga.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Contexto largo de hasta 256.000 tokens declarado en la prueba de calidad, con rendimiento medido hasta 131.072 tokens de prefill.

## Casos de uso

- Asistentes de codigo en local para desarrolladores con Mac: el checkpoint ofrece entre 37 y 44 tokens por segundo en generacion segun el benchmark del autor, suficiente para autocompletado interactivo y explicacion de fragmentos sin enviar codigo a la nube.
- Agentes de automatizacion con tool calling: la puntuacion de 92/100 en tool-eval-bench con cadenas de hasta 32 turnos lo hace apto para orquestar APIs, consultas a bases de datos y tareas de varios pasos en un portatil o estacion Apple Silicon.
- Analisis de documentos largos con imagenes: la combinacion de vision y contexto de 256.000 tokens permite procesar informes extensos con graficos, tablas escaneadas y texto en una sola pasada.
- Prototipado de pipelines RAG en local: el prefill de 522 a 940 tokens por segundo medido hasta 131.072 tokens permite indexar y consultar corpus grandes sin infraestructura GPU dedicada.
- Evaluacion y ajuste de prompts con modo de razonamiento: los parametros enable_thinking y reasoning_effort permiten alternar entre respuestas rapidas y cadenas de razonamiento largas segun la tarea.
- Investigacion sobre cuantizacion mixta: el checkpoint sirve como referencia practica para estudiar el impacto de mezclas 4-bit/6-bit/FP16/FP32 en calidad y velocidad sobre hardware Apple.
- Despliegue de asistentes internos con privacidad de datos: al ejecutarse integramente en el dispositivo, evita la exposicion de informacion sensible a servicios externos, aunque debe revisarse la licencia antes de uso corporativo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (M5 Max 128 GB, motor Auto):

| Prueba | Resultado |
|---|---|
| tool-eval-bench v3.0.1 (hardmode, 32 turnos, thinking medium, temp 0,8) | 92/100, 92 superadas, 4 parciales, 8 fallidas, 188/204 puntos |
| Decodificacion especulativa, contexto 0, prompt filler | 41,0 t/s efectivos |
| Decodificacion especulativa, contexto 0, prompt codigo | 42,9 t/s efectivos |
| Decodificacion especulativa, contexto 4.096, prompt filler | 46,9 t/s efectivos |
| Decodificacion especulativa, contexto 8.192, prompt filler | 35,6 t/s efectivos |
| Prefill 1.024 tokens / generacion 128 | TTFT 1.158,6 ms, 883,8 t/s prefill, 47,8 t/s generacion, 16,4 GB pico |
| Prefill 8.192 tokens / generacion 128 | TTFT 9.427,3 ms, 869,0 t/s prefill, 34,1 t/s generacion, 17,6 GB pico |
| Prefill 32.768 tokens / generacion 128 | TTFT 45.530 ms, 719,7 t/s prefill, 38,5 t/s generacion, 19,3 GB pico |
| Prefill 131.072 tokens / generacion 128 | TTFT 250.975 ms, 522,3 t/s prefill, 34,6 t/s generacion, 26,3 GB pico |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria: el benchmark del autor muestra un pico de 16,4 GB con prefill de 1.024 tokens y de 26,3 GB con prefill de 131.072 tokens; el checkpoint ocupa 14,230 GiB en disco.
- Hardware objetivo: Apple Silicon con soporte MLX; las pruebas se realizaron en un M5 Max de 128 GB. Por consumo de memoria, un equipo con 32 GB unificados deberia manejar contextos moderados, y 64 GB o mas dan margen para contextos largos y vision.
- GPU NVIDIA: no hay soporte nativo MLX; seria necesario convertir el checkpoint a otro formato, algo no documentado en la informacion disponible.
- Despliegue: libreria MLX (mlx / mlx-lm); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Throughput medido: 41-47 t/s en generacion corta y 34-40 t/s en contextos largos; prefill de 522 a 940 t/s segun longitud.
- Latencia: TTFT de 1,16 s con 1.024 tokens de prefill y de 251 s con 131.072 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-oQ3h-fp16-mtp (este) | 6,277B logicos | 256.000 tokens | MLX safetensors, cuantizacion mixta | no disponible | Vision y cabeza MTP; 92/100 en tool-eval-bench |
| Qwen/Qwen3.8-27B (base) | no disponible en la informacion | no disponible | safetensors | no disponible | Modelo original sin cuantizar del que deriva este checkpoint |
| Otras cuantizaciones oQ del mismo base | no disponible | no disponible | MLX | no disponible | El autor referencia oMLX v0.8.2 como herramienta; no se detallan variantes |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; es imprescindible verificar la licencia del modelo base Qwen/Qwen3.8-27B antes de cualquier uso comercial.
- El checkpoint esta en formato MLX y depende de la libreria mlx; no es portable directamente a ecosistemas CUDA sin conversion.
- La cuantizacion mixta puede degradar la calidad respecto al modelo base en tareas sensibles; el autor no publica comparativas de calidad frente al original.
- El benchmark de tool calling registra 8 fallos y 4 resultados parciales sobre 104 pruebas, lo que indica margen de error en cadenas de herramientas complejas.
- El TTFT crece de forma marcada con el contexto: 251 s para 131.072 tokens de prefill, lo que limita la interactividad en conversaciones con documentos muy largos.
- No hay informacion sobre sesgos, idiomas soportados ni tasas de alucinacion; deben evaluarse empiricamente antes de produccion.
- El modelo tiene solo 93 descargas y 0 likes, sin validacion independiente de la comunidad; conviene tratar los resultados del autor como preliminares.
- El recuento real de parametros (6,277B) difiere de la denominacion "27B" del nombre, probablemente heredada del modelo base; planificar el hardware segun el recuento real y el tamano del repositorio (15,3 GB).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xrrand/Qwen3.8-27B-oQ3h-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
