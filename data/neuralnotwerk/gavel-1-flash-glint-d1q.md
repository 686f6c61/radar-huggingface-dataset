# NeuralNotwerk/gavel-1-flash-Glint-d1q

## Resumen

`gavel-1-flash-Glint-d1q` es una version cuantizada a enteros de 8 bits del modelo de decision `grafanalabs/gavel-1-flash`, publicada por NeuralNotwerk. No es un modelo de lenguaje generativo al uso: es un modelo de clasificacion y decision que responde preguntas tipadas (`noul`, `choice` y `score`) sobre un estado, y solo funciona dentro del Glint Decision Server (`gds`), un servidor escrito en Rust que ejecuta las operaciones en hardware de matrices enteras de Intel, AMD y NVIDIA o en CPU.

La relevancia de esta ficha esta en que documenta un caso poco comun de cuantizacion post-entrenamiento con GPTQ sobre un modelo de decision multimodal (texto e imagen), con metricas de fidelidad frente al modelo original en float32 en lugar de benchmarks clasicos de LLM. El repo ocupa 6,8 GB y el fichero de pesos cuantizado `gavel-1-flash-w8a8.d1q.safetensors` pesa 6,1 GB; la torre de vision se distribuye sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y gated delta net (segun la model card: proyecciones de atencion, gated-delta-net y feed-forward) mas torre de vision con proyector |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, formato propietario `d1q` (8-bit weights x 8-bit activations) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`gavel-1-flash-w8a8.d1q.safetensors`, `gavel-1-flash.vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base `grafanalabs/gavel-1-flash` combina atencion clasica con gated delta nets, una familia de capas recurrentes con estado. En la version cuantizada, 200 matrices del modelo de lenguaje (almacenadas como 208 lineales enteras) se re-codifican como codigos enteros de 8 bits, mientras que se mantienen en coma flotante el embedding, la matriz de codigos de respuesta, las normas, la convolucion, la decaimiento y las puertas de escritura de las gated delta nets, los productos de atencion y toda la parte de vision. La torre de vision y su proyector se copian byte a byte del original sin cuantizar.

La cuantizacion se hizo con GPTQ contra estadisticas de activacion extraidas de 172 peticiones reales de decision (534 preguntas, 329.414 tokens), sin redondeo directo de pesos. La revision de origen es `grafanalabs/gavel-1-flash@7efaaf8a1971b05f84f2bce9ecc227eba735bfb6`, ejecutada bajo transformers 5.17.0 y torch 2.11.0 (el modelo original fija torch 2.14.0). No se documenta el numero de tokens de preentrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion y decision tipada: responde preguntas de tipo `noul` (si/no con probabilidad), `choice` (hasta 255 opciones) y `score` (puntuacion).
- Entrada multimodal: acepta texto e imagenes; la torre de vision es opcional y, si no se carga `--vision`, las peticiones con imagenes se rechazan.
- Decisiones calibradas: la model card reporta diferencias medias frente al original en float32 de 0,0042 a 0,0104 segun backend y tipo de pregunta.
- Ejecucion en hardware heterogeneo: backends SYCL, HIP, CUDA, Vulkan y CPU.
- API HTTP: `POST /v1/systemone` en el Glint Decision Server.
- No soporta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso; la model card no menciona ninguna de estas capacidades.
- La funcion `locate` (spans verbatim) y el modo aislado del modelo original no estan servidos por `gds`.

## Casos de uso

- Enrutado de peticiones en produccion: el modelo responde `choice` sobre un conjunto cerrado de hasta 255 opciones, adecuado para decidir a que cola, modelo o servicio enviar una peticion entrante.
- Filtrado binario con umbral: las preguntas `noul` devuelven una probabilidad que se compara con 0,5; util para moderacion, aceptacion de solicitudes o disparo de alertas.
- Puntuacion de calidad o riesgo: las preguntas `score` permiten asignar un nivel a un texto o imagen, por ejemplo para priorizar tickets de soporte.
- Clasificacion de imagenes en flujos documentales: con la torre de vision cargada, el modelo puede responder preguntas tipadas sobre capturas, formularios o fotografias.
- Despliegue en hardware modesto: el backend CPU rinde 81 tokens/s con 12 hilos de un EPYC 7532, lo que permite ejecutar el modelo en servidores sin GPU.
- Inferencia de baja latencia en GPU de consumo: en una RTX 4090 con CUDA alcanza 8.861 tokens/s, adecuado para servicios con muchos QPS y respuestas cortas.
- Evaluacion offline de politicas: el modelo puede aplicarse sobre lotes de estados historicos para medir como cambiaria una decision con distintos umbrales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card publica metricas de fidelidad frente al modelo original en float32 sobre peticiones retenidas:

| Run | Respuestas | Diferencia media | Percentil 99 | Mayor | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, muestra de peticiones retenidas | 60 | 0,0062 | 0,039 | 0,039 | 1 (1,7 %) |
| Arc Pro B70, SYCL, todas las retenidas | 185 | 0,0045 | 0,039 | 0,041 | 0 (0,0 %) |
| Arc Pro B70, Vulkan, todas las retenidas | 185 | 0,0048 | 0,036 | 0,110 | 0 (0,0 %) |
| Radeon R9700, HIP, todas las retenidas | 185 | 0,0042 | 0,031 | 0,031 | 0 (0,0 %) |
| Radeon R9700, Vulkan, todas las retenidas | 185 | 0,0045 | 0,034 | 0,066 | 0 (0,0 %) |
| RTX 4090, CUDA, todas las retenidas | 185 | 0,0049 | 0,044 | 0,045 | 1 (0,5 %) |
| RTX 4090, Vulkan, todas las retenidas | 185 | 0,0045 | 0,029 | 0,037 | 0 (0,0 %) |
| Simulacion entera exacta, misma muestra que CPU | 60 | 0,0050 | 0,040 | 0,040 | 1 (1,7 %) |
| Glint, tarjetas (6 runs), `score`, 40 peticiones inventadas | 120 | 0,0087 a 0,0104 | 0,033 a 0,039 | 0,040 a 0,059 | 0 a 1 |
| Glint, tarjetas (6 runs), `choice` de 11 a 23 opciones, 30 inventadas | 60 | 0,0067 a 0,0096 | 0,037 a 0,069 | 0,037 a 0,069 | 0 a 0 |
| Glint, tarjetas (6 runs), 23 peticiones con imagenes | 117 | 0,0037 a 0,0042 | 0,024 a 0,040 | 0,028 a 0,053 | 0 a 1 |

Los limites declarados por el autor son: media 0,012, percentil 99 de 0,07, maximo 0,20 y 2 % de decisiones cambiadas en tarjetas; media 0,01, percentil 99 de 0,06, maximo 0,15 y 1,5 % en CPU. La calibracion se hizo solo con texto; las filas con imagenes son una comprobacion sobre imagenes sinteticas y una fotografia.

Rendimiento en tokens por segundo, una peticion a la vez:

| Backend | Tokens/s |
|---|---|
| Arc Pro B70, SYCL | 5.295 |
| Arc Pro B70, Vulkan | 2.854 |
| Radeon R9700, HIP | 7.205 |
| Radeon R9700, Vulkan | 2.799 |
| RTX 4090, CUDA | 8.861 |
| RTX 4090, Vulkan | 3.162 |
| CPU, 12 hilos de EPYC 7532 | 81 |

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 6,1 GB; hay que sumar la torre de vision sin cuantizar (tamano no disponible) y las activaciones.
- GPU recomendadas: RTX 4090 (CUDA o Vulkan), Radeon R9700 (HIP o Vulkan), Arc Pro B70 (SYCL o Vulkan). No se documenta soporte para A100 ni H100.
- GPU de consumo: el fichero de 6,1 GB entra en tarjetas con 8 GB o mas de VRAM, aunque la model card no publica requisitos minimos verificados.
- CPU: funciona sin GPU; el ejemplo de la model card usa 12 hilos de un EPYC 7532.
- Despliegue: exclusivamente mediante el Glint Decision Server (`gds`), compilado con `cargo build --release` y `make -C kernels/cpu`; los backends de dispositivo se construyen desde `kernels/<nombre>/`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 8.861 tokens/s en RTX 4090 con CUDA y 81 tokens/s en CPU con 12 hilos; no se publica latencia por peticion.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `grafanalabs/gavel-1-flash` es la referencia natural, pero la model card no publica su tamano en parametros ni sus resultados absolutos, solo la distancia entre ambos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gavel-1-flash-Glint-d1q | no disponible | no disponible | apache-2.0 | Hugging Face, solo via gds |
| grafanalabs/gavel-1-flash | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Solo se ejecuta en el Glint Decision Server; no es compatible con transformers, vLLM ni llama.cpp.
- La evaluacion mide fidelidad frente al original, no calidad absoluta: el autor declara que no ha medido si las respuestas del modelo original son buenas.
- La calibracion GPTQ se hizo solo con peticiones de texto; el comportamiento con imagenes se comprobo sobre datos sinteticos y una fotografia.
- La muestra de CPU (60 respuestas) y la de `choice` con 11 a 23 opciones (60 respuestas) son demasiado pequenas para juzgar contra los limites declarados, que exigen 100 respuestas.
- El peor caso observado cambia 1 de 60 respuestas (1,7 %) en el backend CPU.
- No se sirven la funcion `locate` ni el modo aislado del modelo original; las diferencias estan en `docs/pplx.md`.
- Sin `--vision`, las peticiones con imagenes se rechazan.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion, dado que el modelo no genera texto libre.
- La licencia apache-2.0 permite uso comercial, pero la dependencia del servidor `gds` condiciona el despliegue.
- El modelo se creo en diciembre de 2026 y no tiene descargas ni likes registrados; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/gavel-1-flash-Glint-d1q
- Modelo base: https://huggingface.co/grafanalabs/gavel-1-flash
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
