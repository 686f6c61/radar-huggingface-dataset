# NeuralNotwerk/d3-mini-Glint-d1q

## Resumen

d3-mini-Glint-d1q es una conversion cuantizada del modelo base vllm-sr/d3-mini realizada por NeuralNotwerk para el Glint Decision Server (gds), un servidor ligero de proposito especifico que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo no es un generador de texto generalista: se distribuye con `pipeline_tag` de clasificacion de texto y su funcion es producir decisiones estructuradas, no continuaciones libres.

La relevancia tecnica del repositorio esta en el formato propietario `d1q`, que re-codifica 200 matrices del modelo de lenguaje (almacenadas como 208 linears enteras) en codigos de 8 y 4 bits, enteros o de coma flotante pequena, con calibracion GPTQ contra estadisticas de activacion de peticiones reales. El repositorio ofrece seis variantes de precision con compromisos distintos entre tamano (4,35-6,24 GB), exactitud frente al modelo float32 y soporte nativo por hardware (CPU, SYCL en Intel, HIP en AMD, CUDA en NVIDIA hasta Ada, Vulkan y NPU Rockchip RK3588).

El proyecto es muy reciente (creado el 28 de diciembre de 2026, sin descargas ni likes) y su ecosistema de ejecucion esta restringido al propio Glint Decision Server: los archivos solo se cargan en `gds`. La torre de vision se incluye aparte, 667 MB en bfloat16 sin cuantizar, y solo es necesaria para imagen y video.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atencion y modulos `gdn_in` / `gdn_out` (arquitectura exacta del base no detallada en la informacion disponible) |
| Parametros totales | no disponible (208 matrices lineales en el language model; recuento de parametros no publicado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (W8A8), int4 x int8 (W4A8), int4 x int4 mixto con secciones criticas en int8, int4 x int4 completo, FP8 E4M3 con escala por fila, MXFP8 (E4M3 con escala potencia de dos cada 32); vision tower en bfloat16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con extension `.d1q.safetensors` (formato propietario del Glint Decision Server) |

Tamano del repositorio completo: 55,4 GB. Tamano por variante: W8A8 6,13 GB; W4A8 4,35 GB; int4 mixto 5,80 GB; int4 completo 4,35 GB; FP8 6,13 GB; MXFP8 6,24 GB; vision tower 667 MB.

## Arquitectura y entrenamiento

El modelo es una conversion, no un entrenamiento desde cero: parte de vllm-sr/d3-mini, del que no se detalla en la informacion disponible ni el numero de tokens de entrenamiento ni la composicion del dataset ni si hubo RLHF o DPO. La unica innovacion tecnica documentada es el proceso de cuantizacion: GPTQ resuelve cada codigo de peso contra estadisticas de activacion extraidas de peticiones reales y las escalas de peso se obtienen mediante una busqueda sobre esas mismas estadisticas, de modo que ningun peso se redondea de forma directa. En los ficheros enteros se aplica un factor de paso calibrado por matriz para las entradas; en los ficheros de coma flotante, cada fila toma su paso de su valor maximo en tiempo de ejecucion y los pesos se resuelven contando con el ruido que esto introduce.

La cuantizacion selectiva de la variante `int4` mixta es el detalle de ingenieria mas relevante: solo el 19% del trabajo de multiplicacion usa int4 x int4 (salidas feed-forward de L21-L30 y entradas feed-forward de L22-L30), mientras que el 81% restante y el 50% del fichero permanecen en int8 x int8 (gdn_out y gdn_in en las capas pares, atencion en las capas impares 3, 7, 11, 15, 19, 23, 27 y 31, y las capas 0-21 y 31 de feed-forward). Esta distribucion explica que ocupe 5,80 GB con solo 0,6% de respuestas alteradas, frente a las 15 alteraciones (8,3%) del int4 x int4 completo de 4,35 GB.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: `noul`, `choice` y `score`, segun la documentacion del Glint Decision Server.
- Clasificacion de texto, que es el `pipeline_tag` declarado.
- Procesamiento de imagen y video mediante la torre de vision y su proyector, siempre que se cargue `d3-mini.vision.safetensors` (667 MB, bfloat16 sin cuantizar).
- Ejecucion en hardware de matrices enteras de Intel (SYCL), AMD (HIP), NVIDIA (CUDA hasta Ada, y NVFP4 nativo solo en Blackwell), Vulkan (Intel, AMD, NVIDIA), Metal en Apple y NPU Rockchip RK3588.
- No hay soporte declarado de tool calling, function calling, razonamiento multi-paso, modo thinking, audio ni generacion de texto libre: el modelo "solo funciona en Glint".

## Casos de uso

- Clasificacion de tickets en produccion: sobre la variante W8A8, que en NVIDIA Ada (CUDA) alcanza 8.751 tokens/s con solo 3 de 180 respuestas alteradas frente al float32, se puede clasificar cada entrada en categorias cerradas con latencia baja y sin salida libre que sanear.
- Enrutado de decisiones con puntuaciones: la salida `score` permite ordenar o priorizar elementos (por ejemplo, candidatos de un ranking interno) dentro de un servidor `gds`, evitando construir un pipeline de generacion completo.
- Tareas de decision sobre imagen: cargando la torre de vision sin cuantizar se pueden emitir decisiones sobre fotogramas o imagenes fijas en entornos donde no interesa un modelo multimodal generativo.
- Despliegue en CPU sin GPU dedicada: la variante W8A8 se ejecuta de forma nativa en CPU a 60 tokens/s con 2 respuestas alteradas de 180, suficiente para clasificacion por lotes en servidores commodity.
- Inferencia en placa embebida: la NPU del Rockchip RK3588 soporta el formato int4 de forma nativa (opcion mas lenta que ensanchar a int8), lo que permite clasificacion local en dispositivos edge con la variante de 4,35 GB.
- Servicio en hardware AMD o Intel: en Intel con SYCL la W8A8 da 5.397 tokens/s y 0 respuestas alteradas; en AMD con HIP, 7.178 tokens/s y 2 alteradas, lo que permite servir decisiones tipadas en flotas x86 o EPYC sin depender de CUDA.
- Control de calidad de modelos: la tabla de desviacion frente al float32 (media, percentil 99 y maximo de distancia, y numero de respuestas cambiadas de 180) sirve para elegir la variante segun la tolerancia del caso de uso, y la variante FP8 o la int4 mixta son candidatas razonables cuando se acepta una desviacion moderada a cambio de ahorrar memoria.

## Benchmarks y rendimiento

La model card no publica benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Publica, en cambio, medidas de fidelidad frente al modelo float32 (180 respuestas evaluadas, distancia media / percentil 99 / maximo y numero de respuestas cambiadas) y de rendimiento en tokens por segundo por backend:

| Variante | Tamano | Distancia media / p99 / max | Respuestas cambiadas de 180 | Rendimiento declarado |
|---|---|---|---|---|
| W8A8 (int8 x int8) | 6,13 GB | 0,0060 / 0,037 / 0,077 | 3 (1,7%) | CPU 60 tok/s; SYCL 5.397 tok/s; HIP 7.178 tok/s; CUDA Ada 8.751 tok/s; Vulkan Intel 2.856 tok/s; Vulkan AMD 2.805 tok/s; Vulkan NVIDIA 3.170 tok/s |
| W4A8 (int4 x int8) | 4,35 GB | 0,0161 / 0,136 / 0,168 | 3 (1,7%), fuera de los limites del autor | SYCL nativo (3 cambiadas); resto sin probar o ensanchado a int8 |
| int4 mixto (secciones criticas en int8) | 5,80 GB | 0,0096 / 0,054 / 0,107 | 1 (0,6%) | SYCL nativo (1 cambiada); resto sin probar |
| int4 completo | 4,35 GB | 0,0957 / 0,456 / 0,484 | 15 (8,3%), fuera de los limites del autor | SYCL nativo (15 cambiadas); resto sin probar |
| FP8 E4M3 | 6,13 GB | 0,0089 / 0,071 / 0,073 | 2 (1,1%), fuera de los limites del autor | SYCL (2 cambiadas); resto sin probar |
| MXFP8 | 6,24 GB | 0,0085 / 0,048 / 0,056 | 3 (1,7%) | SYCL (3 cambiadas); resto sin probar |

No hay datos de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- Memoria: las variantes int4 e int4-all ocupan 4,35 GB en disco, la int4 mixta 5,80 GB y las de 8 bits (W8A8, FP8, MXFP8) entre 6,13 y 6,24 GB. Hay que anadir 667 MB si se necesita la torre de vision y la memoria del runtime de `gds`.
- GPU NVIDIA: CUDA hasta Ada con soporte nativo de int8 x int8 (8.751 tok/s en W8A8); NVFP4 solo es nativo en Blackwell y el autor declara explicitamente que nunca lo ha ejecutado alli. En Blackwell, las variantes int4 se anuncian como nativas; la int4 x int4 mixta no dispone de instruccion y se resuelve con dos productos int8.
- GPU AMD: HIP con soporte nativo en W8A8 (7.178 tok/s); las variantes int4, FP8 y MXFP8 no estan probadas en HIP salvo que se ensanchen a int8.
- GPU Intel: SYCL nativo en W8A8 (5.397 tok/s, 0 respuestas cambiadas); el resto de formatos solo se ejecuta con conversion.
- GPU Apple: Metal no esta probado; se ejecuta con aritmetica de shader o ensanchando a int8. En macOS 27 se indican tipos FP8 y MX disponibles.
- Placa embebida: la NPU del Rockchip RK3588 soporta int4 nativo como opcion (mas lenta que int8) y tambien int8 ensanchado.
- CPU: la W8A8 funciona de forma nativa a 60 tokens/s con 2 respuestas cambiadas de 180, descrita como lenta pero funcional; el resto de variantes se ejecuta sin evaluar o ensanchada a int8/float32.
- Opciones de despliegue: unicamente Glint Decision Server (`gds`). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.d1q.safetensors` es propietario.
- Latencia y throughput: los valores de tokens/s anteriores son las unicas cifras publicadas; no se detallan latencias absolutas ni tamano de lote.

## Comparativa con modelos similares

No se han identificado en la informacion disponible modelos comparables de la misma categoria (servidor de decision con formato de pesos propietario y calibracion GPTQ por estadisticas de peticiones reales). A modo de referencia del propio repositorio, la comparativa interna entre variantes es:

| Variante | Tamano | Fidelidad frente a float32 | Soporte nativo mas extendido | Licencia |
|---|---|---|---|---|
| W8A8 | 6,13 GB | Mejor del conjunto en relacion exactitud/rendimiento medido (3 de 180 cambiadas) | CPU, SYCL, HIP, CUDA Ada, Vulkan | Apache 2.0 |
| int4 mixto | 5,80 GB | 1 de 180 cambiadas | SYCL; resto sin probar | Apache 2.0 |
| int4 completo | 4,35 GB | 15 de 180 cambiadas (fuera de limites) | SYCL; ensanchado a int8 en el resto | Apache 2.0 |
| FP8 E4M3 | 6,13 GB | 2 de 180 cambiadas (fuera de limites) | SYCL; resto sin probar | Apache 2.0 |
| MXFP8 | 6,24 GB | 3 de 180 cambiadas | SYCL; resto sin probar | Apache 2.0 |

El modelo base vllm-sr/d3-mini aparece referenciado en los metadatos, pero en la informacion disponible no se detallan sus especificaciones para compararlos.

## Limitaciones y advertencias

- El modelo solo funciona dentro de Glint Decision Server: no es cargable en vLLM, llama.cpp, Ollama, TGI ni transformadores estandar, lo que limita su portabilidad y crea dependencia de un servidor concreto.
- No es un modelo generativo general: no se documenta generacion de texto libre, tool calling, agentes ni razonamiento multi-paso. Usarlo fuera del esquema `noul` / `choice` / `score` no esta soportado.
- Cuatro de las seis variantes (W4A8, int4 completo, FP8 y MXFP8) estan declaradas explicitamente por el autor como "fuera de nuestros limites" de fidelidad frente al float32; el int4 completo altera 15 de 180 respuestas (8,3%).
- La cobertura de pruebas es muy desigual: buena parte de las combinaciones formato x backend figuran como "untested". NVFP4 en Blackwell no se ha ejecutado nunca segun el autor, y varias rutas dependen de drivers que aun no implementan las instrucciones int4.
- No hay informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base; al no haber datos de composicion del entrenamiento, el control de sesgos queda fuera del alcance del repositorio.
- Longitud de contexto no disponible: no se puede asumir ninguna ventana concreta para peticiones largas.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 28 de diciembre de 2026: es un artefacto sin validacion externa, por lo que cualquier uso en produccion exigiria evaluacion propia frente al modelo float32.
- Licencia Apache 2.0, permisiva para uso comercial, aunque la licencia del modelo base y las condiciones de uso del Glint Decision Server deben verificarse por separado.
- La cuantizacion de la torre de vision no existe: el fichero de vision conserva los bytes bfloat16 originales, por lo que las tareas de imagen y video mantienen el coste de memoria del modelo base en esa parte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/d3-mini-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversion: fichero `RECIPE.md` incluido en el propio repositorio de Hugging Face (sin URL publica independiente en la informacion disponible)
