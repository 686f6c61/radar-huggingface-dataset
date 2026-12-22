# noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF es una familia de cuantizaciones GGUF del modelo multimodal Muse-Glimmer-1.5-30B (meta-models), publicada por el usuario noMasGPUs bajo el nombre CoffeyRoast v2. El objetivo declarado es ejecutar el modelo base en una unica GPU de 16 GB de VRAM (RTX 5080, arquitectura Blackwell) manteniendo decodificacion especulativa DFlash-2, contexto de 256K y hasta 1M de tokens en vivo, algo que segun la model card no cabe con cuantizaciones 4-bit estandar.

El modelo base tiene 27.854.794.531 parametros segun los metadatos del Hub y un pipeline image-text-to-text, por lo que es un modelo multimodal de texto e imagen. La receta destaca por el uso combinado de NVFP4 (formato de 4 bits nativo de Blackwell), matrices de importancia Q8_0 calibradas con la plantilla de chat del modelo, reparacion de normas a bf16(w+1) y un parche en C++ para llama.cpp que implementa el motor DFlash-2.

La relevancia actual radica en la optimizacion agresiva de memoria: pesos en GPU de entre 11,08 GiB y 11,88 GiB frente a los 13,90 GiB de las cuantizaciones Q4_K convencionales, con velocidades declaradas de hasta 259,7 tok/s en tareas de codigo. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); el modelo base no detalla arquitectura interna en la informacion disponible |
| Parametros totales | 27.854.794.531 (27,85 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (1M) en la edicion ColdBrew-1M; 256K+DFlash en las ediciones Blackwell |
| Tipos de cuantizacion | NVFP4 (Blackwell), Q8_0, Q5_K, Q4_K, Q3_K; imatrix Q8_0 de 52 capas |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Lo que si se documenta es que el modelo cuenta con 52 capas de atencion, de las cuales 13 son de atencion global (capas 3, 7 a 51), y que dispone de un drafter especulativo DFlash-2 con tensores propios (selector y conv_proj).

La innovacion tecnica principal de esta publicacion es la receta de cuantizacion hibrida: mezcla NVFP4 en las 52 capas de atencion y en el tensor output.weight con Q3_K en las capas FFN menos sensibles, seleccionadas mediante un algoritmo de mochila (knapsack) guiado por una matriz de importancia Q8_0 de 416 tensores calibrada con la plantilla Jinja del modelo. Todas las 313 normas se reparan a bf16(w+1) para evitar deriva numerica. Ademas, se incluye un parche en C++ (patches/coffeyroast_v2_llama_cpp.patch) que implementa el motor DFlash-2 de decodificacion especulativa, con tasas declaradas de 4,87x en tareas de codigo frente a la linea base sin DFlash.

## Capacidades

- Generacion de texto conversacional multimodal (entrada de imagen y texto, salida de texto).
- Razonamiento y resolucion de tareas de codigo: la model card reporta 12/12 en una bateria de 12 tareas de codigo con pruebas unitarias reales en todas las ediciones CoffeyRoast.
- Decodificacion especulativa DFlash-2 con ventanas de contexto extendidas (256K+DFlash y 1M en vivo).
- Recuperacion de informacion en contexto largo: verificacion NIAH (needle-in-a-haystack) a 129K tokens en la edicion Espresso y a 1M tokens en ColdBrew-1M.
- Soporte de plantilla de chat Jinja con etiquetas especiales (se mencionan `<|start|>`, `to=self` y etiquetas de llamada a funcion, sin detalle completo en la informacion disponible).
- Capacidades de vision integradas en las ediciones de 16 GB (la model card indica "64K + Vision" en el consumo de VRAM).
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo en estacion de trabajo con GPU de 16 GB: la edicion Espresso permite ejecutar el modelo con decodificacion especulativa a 259,5 tok/s en tareas de codigo, lo que hace viable un asistente interactivo con 12/12 de tasa de acierto en pruebas unitarias reales sobre una RTX 5080.
- Analisis de documentos largos con imagenes: la edicion ColdBrew-1M soporta 1M de tokens de contexto en 15.749 MiB de VRAM, adecuada para procesar manuales tecnicos o informes extensos con figuras en una sola pasada.
- Revision de codigo y generacion de pruebas en CI/CD: el parche llama.cpp y el drafter DFlash-2 permiten integrar el modelo en pipelines con throughput superior a 200 tok/s, reduciendo el tiempo de generacion de parches y tests.
- Atencion al cliente multimodal: el pipeline image-text-to-text permite recibir capturas de pantalla o fotos de productos junto con texto, con contexto de 256K para historiales largos de conversacion.
- Extraccion de informacion estructurada con JSON: la model card reporta picos de 178,5 tok/s en generacion JSON en la edicion Lungo, util para pipelines de extraccion de datos.
- Prototipado de agentes con llamadas a funciones: la plantilla de chat incluye etiquetas de function calling, lo que permite construir agentes multi-paso en entornos con VRAM limitada.
- Despliegue en hardware no Blackwell: la edicion Universal-Espresso usa cuantizaciones Q5_K/Q4_K/Q3_K y es compatible con RTX 30/40, AMD ROCm y Apple Silicon, con 259,7 tok/s declarados en codigo.

## Benchmarks y rendimiento

Resultados declarados por el autor en una unica RTX 5080 de 16 GB (Windows WDDM):

| Edicion | Pesos en GPU (+embd host) | Codigo 12 tareas | Vel. codigo | Media 5 tareas (t=0.2) | Media 5 tareas (t=1.0) | KLD medio vs Q8_0 | VRAM en vivo |
|---|---|---|---|---|---|---|---|
| Meta INT4-Q4_K (sin DFlash) | 13,90 GiB (+0,70G) | No disponible | ~51,7 t/s | 47,9 t/s | 47,9 t/s | 0,131 | 15.490 MiB |
| Unsloth UD-Q4_K_XL (sin DFlash) | 13,90 GiB (+0,70G) | 12/12 (100%) | 53,3 t/s | 53,0 t/s | 53,0 t/s | 0,131 | 15.432 MiB |
| Unsloth NVFP4 (sin DFlash) | 13,89 GiB (+1,33G) | No disponible | ~48,7 t/s | 48,7 t/s | 48,7 t/s | 0,127 | 15.433 MiB |
| CoffeyRoast Blackwell-NVFP4-Espresso | 11,58 GiB (+1,33G) | 12/12 (100%) | 259,5 t/s (4,87x) | 184,1 t/s | 125,5 t/s | 0,183 | 15.378 MiB |
| CoffeyRoast Blackwell-NVFP4-Lungo | 11,88 GiB (+1,33G) | 12/12 (100%) | 219,2 t/s (4,11x) | 145,5 t/s | 118,5 t/s | 0,175 (PPL 3,185) | 15.525 MiB |
| CoffeyRoast Universal-Espresso | 11,66 GiB (+1,33G) | 12/12 (100%) | 259,7 t/s (4,87x) | 130,2 t/s | 120,8 t/s | 0,193 | 15.342 MiB |
| CoffeyRoast ColdBrew-1M | 11,08 GiB (+1,33G) | 12/12 (100%) | 62,9 t/s (1,18x) | No disponible | No disponible | 0,246 | 15.749 MiB @ 1M ctx |

Pico de decodificacion declarado: 266,84 tok/s (7,02 tok/step, 5,16x sobre la linea base) en tareas TS/React, y 259,54 tok/s en razonamiento tipo Raft.

## Requisitos de hardware

- VRAM estimada: entre 11,08 GiB y 11,88 GiB de pesos en GPU segun edicion, mas 1,33 GiB de embeddings en host (Q8_0). Consumo total en vivo de 15.342 a 15.749 MiB incluyendo KV cache y vision.
- GPU objetivo: RTX 5080 de 16 GB (Blackwell) para las ediciones NVFP4; RTX 30/40, AMD ROCm y Apple Silicon para Universal-Espresso.
- GPUs de 24-32 GB (RTX 3090, 4090, 5090): el autor recomienda usar UD-Q4_K_XL o NVFP4 de Meta/Unsloth con el parche C++ de llama.cpp, ya que no necesitan comprimir capas FFN.
- Cabe en GPU de consumo: si, en tarjetas de 16 GB como la RTX 5080 con las ediciones CoffeyRoast.
- Opciones de despliegue: llama.cpp con el parche incluido (patches/coffeyroast_v2_llama_cpp.patch); el repositorio esta etiquetado como endpoints_compatible.
- Latencia y throughput: 259,5 tok/s en codigo (Espresso), 219,2 tok/s (Lungo), 62,9 tok/s con 1M de contexto (ColdBrew-1M); prefill de 2.069 t/s declarado en NIAH de 36K en la edicion Lungo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (codigo, 16 GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-CoffeyRoast (Espresso) | 27,85B | 256K+DFlash / 1M (ColdBrew) | 259,5 t/s, 12/12 | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B Meta INT4-Q4_K | 27,85B | No disponible | ~51,7 t/s | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B Unsloth UD-Q4_K_XL | 27,85B | No disponible | 53,3 t/s, 12/12 | Apache 2.0 | GGUF en Hugging Face |
| Muse-Glimmer-1.5-30B Unsloth NVFP4 | 27,85B | No disponible | ~48,7 t/s | Apache 2.0 | GGUF en Hugging Face |

## Limitaciones y advertencias

- Las ediciones NVFP4 requieren hardware Blackwell (RTX 50) para aprovechar el formato; en otras GPUs hay que usar Universal-Espresso.
- La cuantizacion hibrida NVFP4/Q3_K incrementa la divergencia respecto al Q8_0 de referencia: KLD de 0,175 a 0,193 en las ediciones NVFP4 y Universal frente a 0,127-0,131 de las cuantizaciones Q4_K estandar.
- El rendimiento con contexto muy largo cae de forma notable: ColdBrew-1M baja a 62,9 t/s frente a 259,7 t/s en codigo con contexto corto.
- Los benchmarks son mediciones del autor en una unica configuracion (RTX 5080, Windows WDDM) y no han sido verificados de forma independiente.
- La decodificacion especulativa DFlash-2 requiere aplicar el parche C++ a llama.cpp; sin el parche no se obtienen las velocidades declaradas.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de alucinacion del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B.
- El repositorio ocupa 58,8 GB en total por incluir multiples ediciones; hay que descargar solo el archivo GGUF necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/noMasGPUs/Muse-Glimmer-1.5-30B-CoffeyRoast-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Parche llama.cpp mencionado en la model card: patches/coffeyroast_v2_llama_cpp.patch (incluido en el repositorio)
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion disponible.
