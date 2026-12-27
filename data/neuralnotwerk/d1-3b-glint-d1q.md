# NeuralNotwerk/d1-3B-Glint-d1q

## Resumen

d1-3B-Glint-d1q es una conversion del modelo LiquidAI/d1-3B al formato entero `d1q` propietario del servidor de decisiones Glint Decision Server (`gds`), desarrollado por NeuralNotwerk. El modelo original, de tipo decision-model y con pipeline de clasificacion de texto, responde a preguntas tipadas sobre un estado: `noul` (umbral booleano), `choice` (seleccion entre opciones) y `score` (puntuacion). La conversion re-codifica 166 matrices del modelo de lenguaje como codigos enteros de 8 bits para pesos y activaciones (w8a8), manteniendo en coma flotante las capas de embedding, normalizacion, los taps de convolucion y los productos de atencion.

El objetivo de la build es doble: reducir el espacio de pesos del transformer de 30 capas a 3,0 GB y hacerlo ejecutable sobre el hardware de matrices enteras de tarjetas Intel, AMD y NVIDIA, ademas de en CPU. Tiene relevancia practica para despliegues de decision de baja latencia, donde el modelo evalúa peticiones en lugar de generar texto libre y donde la deriva numerica frente al original en float32 debe quedar acotada.

La licencia LFM Open License v1.0 restringe el uso comercial a entidades con menos de 10 millones de dolares de ingresos anuales. El repositorio tiene 3,8 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 30 capas con modulo de vision y proyector (modelo base LiquidAI/d1-3B); convolucion, atencion y feed-forward en proyecciones cuantizadas |
| Parametros totales | 3B (segun nomenclatura del modelo base; no se detalla el desglose) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8: pesos enteros de 8 bits y activaciones de 8 bits, codificados mediante GPTQ; embedding, normas, taps de convolucion y productos de atencion en coma flotante |
| Idiomas soportados | no disponible |
| Licencia | lfm1.0 (LFM Open License v1.0); uso comercial limitado a entidades con ingresos anuales inferiores a 10 millones de dolares |
| Formato de pesos | `d1q.safetensors` (solo ejecutable en Glint Decision Server); fichero de vision separado en safetensors sin cuantizar |

## Arquitectura y entrenamiento

El modelo deriva de LiquidAI/d1-3B, revisión `05b80faf55536582ad5ffb2da7456f6a653acf71`, ejecutado en transformers 5.7.0 y torch 2.11.0. La build cuantizada conserva en enteros de 8 bits las proyecciones de convolucion, atencion y feed-forward de las 30 capas; el embedding (que tambien actua como tabla de salida), las normas, los taps de convolucion y los productos de atencion permanecen en coma flotante. El modulo de vision y el proyector se distribuyen aparte, sin cuantizar, en `d1-3b.vision.safetensors` (853 MB), y solo son necesarios cuando la peticion incluye imagenes.

La cuantizacion no usa redondeo directo: cada codigo se resolvio mediante GPTQ (pesos por GPTQ) contra estadisticas de activacion recogidas de 249 peticiones reales de decision (720 preguntas y 320.597 tokens). La validacion se hizo frente al original en float32 con 85 peticiones retenidas (259 respuestas: 202 `noul` y 57 `choice`, 219.772 tokens) y con peticiones sinteticas. En CPU, la diferencia media de las respuestas fue 0,0062 y la maxima 0,073, con 2 decisiones cambiadas de 259 (0,8%); en RTX 4090 con CUDA, diferencia media 0,0064, maxima 0,063 y 2 cambios (0,8%). Las sumas enteras coinciden bit a bit con la simulacion en Python (166 de 166 productos de una peticion dorada en todos los backends y niveles). Con imagenes, la peor error relativo de las caracteristicas de vision fue 4,4e-6 en CPU y 1,2e-5 en las tarjetas, sin diferencias en tokens ni valores de pixel procesados por el procesador original.

## Capacidades

- Respuesta a preguntas tipadas de decision: `noul` (decision booleana con umbral 0,5), `choice` (seleccion entre opciones, validada con listas de 11 a 23 opciones) y `score` (puntuacion por nivel).
- Modelo de lenguaje subyacente de 3B parametros, con capacidad de procesar estado textual.
- Soporte multimodal para peticiones con imagenes mediante el modulo de vision y proyector separados (`--vision`).
- Inferencia entera regulada por backend: SYCL y Vulkan en Intel Arc Pro B70, HIP y Vulkan en AMD Radeon AI PRO R9700, CUDA y Vulkan en NVIDIA RTX 4090, y backend de CPU.
- Ejecucion determinista en cuanto a sumas enteras: resultado bit a bit identico a la simulacion Python.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni decodificacion especulativa.
- Idiomas soportados: no disponibles.

## Casos de uso

- Enrutamiento de peticiones en una pasarela de servicio: el modelo responde a preguntas `choice` sobre el estado para decidir la ruta o el nivel de servicio; con 20.163 tokens/s en Radeon R9700 con HIP o 16.776 tokens/s en RTX 4090 con CUDA, el coste por peticion es bajo.
- Filtrado previo (gating) de contenido: las preguntas `noul` permiten clasificar un estado por encima o por debajo de 0,5 para descartar o admitir entradas antes de un modelo mayor.
- Puntuacion de riesgo o prioridad: las preguntas `score` asignan un nivel a una entrada; en la validacion con 30 peticiones sinteticas (60 respuestas) la diferencia media fue 0,0061, con 2 decisiones cambiadas (3,3%).
- Toma de decisiones sobre imagenes: con el modulo de vision activado mediante `--vision`, el modelo evalua peticiones que incluyen fotografias o imagenes sinteticas; en la validacion con 23 peticiones (117 respuestas), la diferencia media en CPU fue 0,0042 sin cambios de decision.
- Despliegue en CPU para entornos sin GPU: en 16 hilos de un EPYC 7532 se midieron 126 tokens/s, suficiente para volumenes moderados con requisitos de cumplimiento estrictos, sin enviar datos a hardware dedicado.
- Ejecucion sobre hardware Intel o AMD: los backends SYCL y HIP permiten aprovechar tarjetas Arc Pro B70 y Radeon AI PRO R9700, lo que facilita auditar el comportamiento numerico en distintas arquitecturas antes de elegir una.
- Validacion de deriva de cuantizacion: la receta documentada (GPTQ con estadisticas reales y limites de error por backend) permite usar el modelo como referencia en pruebas de regresion de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de fidelidad frente al modelo original en float32 y de velocidad, que se recogen a continuacion.

| Metrica de fidelidad (85 peticiones retenidas, 259 respuestas) | Diferencia media | Percentil 99 | Maxima | Decisiones cambiadas |
|---|---|---|---|---|
| Glint, CPU | 0,0062 | 0,040 | 0,073 | 2 (0,8%) |
| Arc Pro B70, SYCL | 0,0068 | 0,059 | 0,068 | 5 (1,9%) |
| Arc Pro B70, Vulkan | 0,0059 | 0,037 | 0,057 | 3 (1,2%) |
| Radeon R9700, HIP | 0,0068 | 0,032 | 0,067 | 3 (1,2%) |
| Radeon R9700, Vulkan | 0,0066 | 0,044 | 0,060 | 2 (0,8%) |
| RTX 4090, CUDA | 0,0064 | 0,044 | 0,063 | 2 (0,8%) |
| RTX 4090, Vulkan | 0,0059 | 0,033 | 0,036 | 5 (1,9%) |
| Simulacion entera exacta (muestra, 131 respuestas) | 0,0063 | 0,034 | 0,050 | 2 (1,5%) |
| CPU, `score` (40 peticiones, 120 respuestas) | 0,0069 | 0,042 | 0,048 | 1 (0,8%) |
| CPU, `choice` de 11 a 23 opciones (30 peticiones, 60 respuestas) | 0,0061 | 0,029 | 0,029 | 2 (3,3%) |

| Rendimiento (una peticion a la vez) | Tokens por segundo |
|---|---|
| Radeon R9700, HIP | 20.163 |
| RTX 4090, CUDA | 16.776 |
| Arc Pro B70, SYCL | 13.320 |
| Radeon R9700, Vulkan | 8.687 |
| RTX 4090, Vulkan | 6.071 |
| Arc Pro B70, Vulkan | 5.738 |
| CPU, 16 hilos en EPYC 7532 | 126 |

## Requisitos de hardware

- Pesos del modelo de lenguaje: 3,0 GB (`d1-3b-w8a8.d1q.safetensors`), mas los ficheros de `release/` necesarios para `gds`.
- Modulo de vision adicional: 853 MB (`d1-3b.vision.safetensors`), solo si se procesan imagenes. Repositorio completo: 3,8 GB.
- VRAM estimada: no se publica una cifra explicita; el tamano de los pesos enteros w8a8 (3,0 GB) es el componente dominante y deja holgura en tarjetas de 12 GB o superiores.
- GPU probadas por el autor: Intel Arc Pro B70 (SYCL y Vulkan), AMD Radeon AI PRO R9700 (HIP y Vulkan) y NVIDIA RTX 4090 (CUDA y Vulkan).
- Cabe en GPU de consumo: el rendimiento se demuestra en RTX 4090; no se detallan otras tarjetas de consumo.
- Opciones de despliegue: unicamente Glint Decision Server (`gds`), compilado con Cargo y con kernels de CPU via `make -C kernels/cpu`. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 126 tokens/s en CPU (16 hilos de EPYC 7532) frente a 5.738-20.163 tokens/s en las tarjetas probadas, con una peticion a la vez.

## Comparativa con modelos similares

No se dispone de datos de otros modelos de decision en formato cuantizado comparables directamente. Como referencia, se compara con el modelo original del que deriva:

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| d1-3B-Glint-d1q (esta build) | 3B | no disponible | d1q.safetensors w8a8, solo en Glint | LFM Open License v1.0 (limite 10 M USD de ingresos) | Hugging Face, 0 descargas |
| LiquidAI/d1-3B (original) | 3B | no disponible | Pesos del original (safetensors, segun referencia) | LFM Open License v1.0 | Hugging Face, modelo base oficial |

## Limitaciones y advertencias

- Restriccion de licencia: el uso comercial solo se concede a entidades con ingresos anuales inferiores a 10 millones de dolares segun LFM Open License v1.0; para uso comercial en organizaciones mayores es necesario consultar los terminos completos del fichero LICENSE.
- Ejecucion exclusiva en Glint Decision Server: el fichero `d1q` no se puede cargar con transformers, vLLM, llama.cpp ni otras herramientas convencionales.
- Ambito de uso acotado: el modelo esta pensado para responder preguntas tipadas sobre un estado, no para generacion de texto libre ni para tareas abiertas.
- Riesgo de alucinacion no evaluado en la model card: las metricas publicadas miden solo la fidelidad frente al original, no la calidad absoluta de las decisiones.
- Deriva numerica: dos ejecuciones correctas (CPU y simulacion) difieren con media 0,0072 y maximo 0,061 (131 respuestas), por diferencias de ultimo bit en coma flotante que alteran los codigos de activacion; las decisiones pueden cambiar en empates con margen inferior a 0,1.
- Calibracion solo con texto: las estadisticas de GPTQ proceden de 249 peticiones textuales, de modo que el comportamiento con imagenes se verifico solo como control de fidelidad, no de calidad perceptual.
- Datos de validacion limitados: 85 peticiones retenidas y 30 sinteticas; la tasa de cambios en `choice` de 11 a 23 opciones llego al 3,3%.
- Idiomas y contexto: no disponibles, por lo que no se puede garantizar cobertura multilingue ni ventanas largas.
- Proyecto con muy poca adopcion (0 descargas y 0 likes en el momento de la consulta) y autor poco contrastado; conviene evaluar con datos propios antes de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/d1-3B-Glint-d1q
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Repositorio de Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Licence (LFM Open License v1.0): fichero LICENSE del repositorio Hugging Face
- Receta de conversion: RECIPE.md del repositorio Hugging Face
