# NeuralNotwerk/pplx-decider-flash-v1.3-Glint-d1q

## Resumen

`pplx-decider-flash-v1.3-Glint-d1q` es una reconstruccion cuantizada en enteros de 8 bits del modelo de decision `perplexity-ai/pplx-decider-flash-v1.3`, publicada por NeuralNotwerk el 28 de diciembre de 2026 con licencia Apache 2.0. No es un modelo de generacion de texto: es un modelo de clasificacion y decision disenado para responder preguntas tipadas (`noul`, `choice` y `score`) sobre un estado dado, tanto a partir de texto como de imagenes.

El archivo convierte 200 matrices del modelo base (almacenadas como 208 lineares enteros) a codigos de 8 bits para pesos y 8 bits para activaciones (formato `w8a8.d1q`), pensado para ejecutarse exclusivamente en el Glint Decision Server (`gds`), un servidor ligero en Rust que implementa kernels enteros para CPU, Intel, AMD y NVIDIA. El repositorio ocupa 6,8 GB e incluye ademas una torre de vision sin cuantizar que solo se necesita cuando las peticiones contienen imagenes.

Su relevancia practica radica en el compromiso entre fidelidad y eficiencia: segun la model card, sobre 185 respuestas reales retenidas fuera de calibracion, la diferencia media frente al original en float32 es de aproximadamente 0,0043 a 0,0045, con un 0,0 % de decisiones cambiadas en la mayoria de backends (un unico caso de 0,5 % con Vulkan en RTX 4090). El modelo no incorpora datos publicados sobre arquitectura interna, numero de parametros ni contexto, mas alla de lo que se deduce del material de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base usa proyecciones de atencion, gated delta nets y feed-forward; la cuantizacion afecta a esas capas) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos y activaciones enteros de 8 bits (`w8a8.d1q`); GPTQ para la resolucion de codigos; embeddings, matriz de codigos de respuesta, normas, convolucion/decaimiento/compuertas de las gated delta nets, productos de atencion y toda la parte de vision permanecen en coma flotante |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (formato propietario de Glint Decision Server) + `vision.safetensors` (tensores en float, copia sin cuantizar del original) |

## Arquitectura y entrenamiento

El modelo base, `perplexity-ai/pplx-decider-flash-v1.3` (revision `3df8d577c17facbdc995536bfb65785f1582a1e6`), se ejecutaba originalmente bajo transformers 5.17.0 y torch 2.14.0 (la conversion se hizo con torch 2.11.0). A partir de sus descripciones en la model card, la parte de lenguaje combina proyecciones de atencion, gated delta nets y proyecciones feed-forward, mientras que la parte de vision esta compuesta por una torre de vision y su proyector. No hay datos publicados sobre el numero de capas, dimensiones de modelo, tokens de entrenamiento ni fases de RLHF/DPO.

La innovacion de esta version es el proceso de cuantizacion integer: los 208 lineares enteros se resolvieron con GPTQ usando estadisticas de activacion extraidas de 172 peticiones reales de decision (534 preguntas, 329.414 tokens), sin redondeo directo de pesos. La parte de vision se copio byte a byte del original. Los resultados de los kernels enteros coinciden bit a bit con la simulacion en Python (208 de 208 productos de una peticion golden, en todos los backends y tarjetas). Se aprecia, asi mismo, que dos ejecuciones correctas (CPU y simulacion) difieren entre si en una media de 0,0079 y un maximo de 0,045 sobre 60 respuestas, atribuido a diferencias de ultimo bit en coma flotante que alteran los codigos de activacion.

## Capacidades

- Clasificacion y decision tipada: responde tres clases de pregunta: `noul` (valor continuo/puntuacion), `choice` (hasta 255 opciones) y `score`.
- Entrada multimodal: soporta peticiones con texto e imagenes si se carga `--vision`; sin esa bandera, las peticiones con imagenes se rechazan.
- Procesamiento de contexto largo en magnitudes de cientos de miles de tokens agregados en sus pruebas (534 preguntas y 329.414 tokens en la calibracion), aunque la ventana maxima oficial no se explicita.
- Ejecucion determinista en hardware entero: sumas enteras identicas a la simulacion en Python tanto en CPU como en tarjetas.
- Despliegue multiplataforma mediante Glint: backends SYCL, HIP, CUDA, Vulkan y CPU.
- API HTTP `POST /v1/systemone` para integrar las decisiones en servicios externos.
- Limitacion funcional destacada: el modo `locate` (extraccion de fragmentos literales) y el modo aislado del modelo original no estan soportados en esta version.

## Casos de uso

- Enrutamiento de peticiones en un servidor de decision: integrando `gds` con la API `/v1/systemone`, se pueden formular preguntas `choice` con hasta 255 opciones y obtener seleccion de categoria o ruta de forma reproducible en hardware entero.
- Puntuacion de guardarrailes y politicas: preguntas `noul` o `score` permiten evaluar si un texto pasa un umbral de peligro, calidad o adecuacion; la calibracion preserva los cruces del 0,5 con 0 decisiones cambiadas en las peticiones reales retenidas.
- Clasificacion de imagenes combinada con texto: con el archivo `vision.safetensors`, el servidor responde preguntas sobre capturas o fotografias (23 peticiones con imagenes en las pruebas de precision, con 0 a 2 decisiones cambiadas de 117).
- Despliegue en entornos sin aceleracion propietaria: el backend CPU rinde 74 tokens/s con 12 hilos en un EPYC 7532, suficiente para servicios de clasificacion con trafico moderado.
- Evaluacion de modelos y control de calidad offline: el servidor permite repetir las mismas peticiones frente al modelo base en float32 y cuantificar la deriva con diferencias medias y percentiles P99 documentados.
- Servidores de bajo consumo o equipos de escritorio con GPU de consumo: el formato soporta RTX 4090 con CUDA (9.006 tokens/s) o Vulkan (3.185 tokens/s), y tarjetas Intel Arc Pro B70 y Radeon R9700 en sus backends nativos.
- Sistemas con requisitos de determinismo bit a bit: al coincidir las sumas enteras con la simulacion en Python, el modelo es util para auditoria y reproduccion exacta de decisiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, etc.). La model card si reporta metricas de fidelidad frente al original en float32 y de velocidad:

| Ejecucion | Respuestas | Diferencia media | Percentil 99 | Maxima | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, muestra de peticiones retenidas | 60 | 0,0073 | 0,049 | 0,049 | 0 (0,0 %) |
| Arc Pro B70, SYCL, todas las retenidas | 185 | 0,0045 | 0,039 | 0,046 | 0 (0,0 %) |
| Arc Pro B70, Vulkan, todas las retenidas | 185 | 0,0043 | 0,032 | 0,040 | 0 (0,0 %) |
| Radeon R9700, HIP, todas las retenidas | 185 | 0,0044 | 0,032 | 0,040 | 0 (0,0 %) |
| Radeon R9700, Vulkan, todas las retenidas | 185 | 0,0041 | 0,041 | 0,054 | 0 (0,0 %) |
| RTX 4090, CUDA, todas las retenidas | 185 | 0,0043 | 0,030 | 0,042 | 0 (0,0 %) |
| RTX 4090, Vulkan, todas las retenidas | 185 | 0,0044 | 0,039 | 0,052 | 1 (0,5 %) |
| Simulacion entera exacta, muestra CPU | 60 | 0,0064 | 0,036 | 0,036 | 0 (0,0 %) |
| Tarjetas (6 ejecuciones), `score`, 40 peticiones inventadas | 120 | 0,0090–0,0105 | 0,029–0,044 | 0,040–0,047 | 2–4 |
| Tarjetas (6 ejecuciones), `choice` de 11 a 23 opciones, 30 inventadas | 60 | 0,0082–0,0101 | 0,045–0,080 | 0,045–0,080 | 0–1 |
| Tarjetas (6 ejecuciones), 23 peticiones con imagenes | 117 | 0,0040–0,0048 | 0,019–0,033 | 0,024–0,048 | 0–2 |

Rendimiento en tokens por segundo (una peticion a la vez):

| Plataforma | Backend | Tokens/s |
|---|---|---|
| RTX 4090 | CUDA | 9.006 |
| Radeon R9700 | HIP | 7.158 |
| Arc Pro B70 | SYCL | 5.347 |
| RTX 4090 | Vulkan | 3.185 |
| Arc Pro B70 | Vulkan | 2.843 |
| Radeon R9700 | Vulkan | 2.799 |
| CPU (12 hilos, EPYC 7532) | CPU | 74 |

## Requisitos de hardware

- Memoria: el archivo de pesos `w8a8.d1q.safetensors` ocupa 6,1 GB; el repo completo alcanza 6,8 GB. No se desglosa la memoria necesaria para activaciones ni para el archivo de vision.
- GPU compatibles segun la model card: RTX 4090 (CUDA y Vulkan), Radeon R9700 (HIP y Vulkan), Intel Arc Pro B70 (SYCL y Vulkan), con backends construidos desde `kernels/<nombre>/`.
- CPU: funciona con backend CPU; se reportan 74 tokens/s en 12 hilos de un EPYC 7532 en carga compartida. No se indica la memoria minima.
- Cabe en: RTX 4090 (24 GB) segun resultados propios; no se documentan pruebas en tarjetas de consumo inferiores.
- Despliegue: unicamente el Glint Decision Server (`gds`), servidor en Rust con kernels propio; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores arriba son tokens por segundo en modo de una peticion simultanea; latencia no publicada. El CPU y la simulacion pueden diferir en la ultima bit, lo que afecta a los codigos de activacion y, por tanto, al determinismo entre backends.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| pplx-decider-flash-v1.3-Glint-d1q | Decision, 8 bits enteros | No disponible | No disponible | Apache 2.0 | HF + Glint (solo `gds`) | Diferencia media 0,0043–0,0045 frente al original en tarjetas; hasta 9.006 tokens/s en RTX 4090 |
| perplexity-ai/pplx-decider-flash-v1.3 | Decision, float32 | No disponible | No disponible | No disponible | HF | Referencia de fidelidad |
| Otros clasificadores de texto | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han documentado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Requisito de ejecucion: solo corre en Glint Decision Server; las herramientas estandar de inferencia (transformers, vLLM, llama.cpp) no son compatibles con el formato `d1q`.
- Alcance funcional reducido: no genera texto libre y no soporta `locate` (fragmentos literales) ni el modo aislado del modelo original.
- Deriva frente al original: aunque las peticiones reales retenidas no cambian decisiones, las peticiones `score` inventadas superaron el limite del 2 % de decisiones cambiadas en 4 de 6 ejecuciones (hasta 3,3 %), y las `choice` de 11 a 23 opciones lo superaron en 2 de 6 (P99 de 0,071–0,080 frente a 0,07).
- La calibracion solo uso peticiones de texto; la evaluacion con imagenes se hizo con imagenes sinteticas y una fotografia, no con trafico real.
- La model card subraya que no se ha medido la calidad de las respuestas del modelo original, solo la cercania del archivo cuantizado a este.
- Comportamiento no determinista entre backends: dos ejecuciones correctas (CPU y simulacion) pueden diferir una media de 0,0079 y hasta 0,045 en 60 respuestas, por diferencias de ultimo bit en coma flotante.
- Sin datos publicados sobre sesgos, idiomas soportados, ventana de contexto maxima ni riesgo de alucinacion.
- Sin `--vision` el servidor rechaza las peticiones con imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/pplx-decider-flash-v1.3-Glint-d1q
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
