# NeuralNotwerk/h2o-lightning-4b-Glint-d1q

## Resumen

`NeuralNotwerk/h2o-lightning-4b-Glint-d1q` es una conversion cuantizada del modelo `h2oai/h2o-lightning-4b` al formato propietario `d1q` del Glint Decision Server (`gds`), un servidor de inferencia especializado en responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo resultante es un clasificador de texto puro: se ha eliminado la torre de vision del modelo original y no soporta respuestas de tipo caja (bounding boxes).

La relevancia de este repositorio es operativa mas que arquitectonica: distribuye hasta ocho variantes de cuantizacion (int8, int4 mixto, int4 completo y formatos de coma flotante pequena, presumiblemente FP8/NVFP4/MXFP4 entre los "other number formats") con calibracion GPTQ sobre estadisticas reales, y publica mediciones detalladas de velocidad y fidelidad por backend de hardware (CPU, SYCL, HIP, CUDA, Vulkan, Metal y NPU RK3588). El modelo solo funciona dentro de Glint; no es un checkpoint utilizable con transformers, vLLM o llama.cpp.

No se dispone de datos en la informacion proporcionada sobre numero de parametros, longitud de contexto, idiomas o licencia especifica de los pesos convertidos, mas alla de la licencia Apache 2.0 declarada en metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de `h2oai/h2o-lightning-4b`; trunk con matrices lineales y cabecera de calibracion) |
| Parametros totales | no disponible (el nombre sugiere ~4B, no confirmado en la informacion) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 x int8 (w8a8), int8 x int8 equalizado (w8a8e), int4 x int8 (w4a8), int4 x int4 mixto con secciones criticas en int8 (int4), int4 x int4 completo (int4-all); formatos de coma flotante pequena (fp8 y otros, detalle no disponible) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.d1q.safetensors` (requiere Glint Decision Server) |

Tamanos de los ficheros principales:

| Fichero | Formato | Tamano |
|---|---|---|
| `h2o-lightning-4b-w8a8.d1q.safetensors` | int8 x int8 | 4.85 GB |
| `h2o-lightning-4b-w8a8e.d1q.safetensors` | int8 x int8 equalizado | 4.86 GB |
| `h2o-lightning-4b-w4a8.d1q.safetensors` | int4 x int8 | 3.07 GB |
| `h2o-lightning-4b-int4.d1q.safetensors` | int4/int8 mixto | 4.52 GB |
| `h2o-lightning-4b-int4-all.d1q.safetensors` | int4 x int4 | 3.07 GB |

El repositorio completo ocupa 46.6 GB.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `h2oai/h2o-lightning-4b`, pero la informacion disponible no detalla la arquitectura del trunk ni los datos de entrenamiento del modelo original. Lo que si documenta el autor es el proceso de cuantizacion: las 200 matrices del trunk (almacenadas como 208 lineales enteras) se han recodificado a codigos de 8 y 4 bits, enteros o flotantes, mediante GPTQ. Todas las escalas de peso se obtuvieron por busqueda sobre estadisticas de activacion de peticiones reales, y las escalas de entrada para los ficheros enteros usan un factor de paso calibrado por matriz. En los ficheros de coma flotante, el paso por fila se deriva en tiempo de ejecucion del valor maximo de la fila, y los pesos se resolvieron contando el ruido que introduce ese calculo.

La variante `w8a8e` parte de un modelo equalizado. La variante `int4` aplica 4 bits solo al 19 % del trabajo de multiplicacion (salidas de feed-forward de L21-L30 y entradas de feed-forward de L22-L30), manteniendo en int8 el 81 % restante (matrices `gdn_out`, `gdn_in`, entradas de atencion y de feed-forward, y salidas de atencion en las capas 3, 7, 11, 15, 19, 23, 27 y 31), lo que preserva la fidelidad con un ahorro moderado de tamano. La cabecera de calibracion no se modifica y viaja dentro del propio fichero. El repositorio incluye `RECIPE.md` con los comandos exactos de conversion.

## Capacidades

- Clasificacion de texto y respuesta a preguntas tipadas del servidor Glint: `noul`, `choice` y `score` sobre un estado.
- Fidelidad medida sobre una bateria de 292 peticiones frente al modelo float32 original, con metricas de cambio de respuesta (media, percentil 99 y maximo).
- Ejecucion nativa en hardware de matriz entera de Intel, AMD y NVIDIA, ademas de CPU, Vulkan y Metal.
- Sin capacidades multimodales: la torre de vision fue eliminada en la conversion y no se emiten respuestas de tipo caja.
- Sin generacion de texto libre, tool calling, agentes ni razonamiento multi-paso: no es un modelo generativo, y solo funciona dentro de Glint.
- Soporte multilingue: no disponible.

## Casos de uso

- Enrutado y clasificacion de decisiones dentro del Glint Decision Server: el modelo responde preguntas `choice` y `score` sobre un estado, integrable como paso de decision en pipelines internos.
- Clasificacion de texto de baja latencia en CPU: con `w8a8` se miden 24 tokens/s en CPU con 1 respuesta cambiada de 292, util para servicios sin GPU.
- Despliegue en GPU de consumo con Vulkan: en Vulkan NVIDIA se alcanzan 753 tokens/s con `w8a8` (2 respuestas cambiadas), apto para estaciones de trabajo con drivers genericos.
- Aceleracion en GPU AMD con ROCm/HIP: 1.772 tokens/s con `w8a8` y 1 respuesta cambiada, adecuado para servidores de clasificacion de alto volumen.
- Aceleracion en GPU Intel con SYCL: 1.454 tokens/s con `w8a8` y 2 respuestas cambiadas, opcion para flotas con aceleradores Intel.
- Despliegue en placa embebida Rockchip RK3588: el formato entero esta pensado para ejecutarse en la NPU, aunque las pruebas en esta plataforma figuran como no realizadas.
- Ahorro de memoria en produccion con `int4` mixto: 4.52 GB frente a 4.85 GB de `w8a8`, con 1 respuesta cambiada de 292, para entornos con VRAM limitada.
- Reduccion de error de cuantizacion frente a modelos base cuantizados convencionales: la variante `w8a8e` usa un modelo equalizado y reporta 2 respuestas cambiadas en HIT y CUDA frente a 4 en `w8a8`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor publica, en cambio, metricas propias de fidelidad y rendimiento por backend sobre 292 peticiones:

| Variante | Peor ejecucion (media / p99 / max; respuestas cambiadas) | CPU | SYCL Intel | HIP AMD | CUDA NVIDIA (hasta Ada) | Vulkan NVIDIA |
|---|---|---|---|---|---|---|
| `w8a8` | 0.0105 / 0.602 / 0.602; 4 de 292 (1.4 %), fuera de limites | 24 tok/s, 1 cambio | 1.454 tok/s, 2 cambios | 1.772 tok/s, 1 cambio | 1.987 tok/s, 4 cambios | 753 tok/s, 2 cambios |
| `w8a8e` | 0.0090 / 0.602 / 0.602; 4 de 292 (1.4 %), fuera de limites | 22 tok/s, 3 cambios | 1.469 tok/s, 2 cambios | 1.805 tok/s, 2 cambios | 2.044 tok/s, 2 cambios | 778 tok/s, 4 cambios |
| `w4a8` | 0.0197 / 0.602 / 0.602; 8 de 292 (2.7 %), fuera de limites | corre, no evaluado | 8 cambios | no probado | no probado | no probado |
| `int4` | 0.0142 / 0.046 / 0.054; 1 de 292 (0.3 %), fuera de limites | corre, no evaluado | 1 cambio | no probado | no probado | no probado |
| `int4-all` | 0.1058 / 0.636 / 0.656; 34 de 292 (11.6 %), fuera de limites, no recomendado | corre, no evaluado | 34 cambios | no probado | no probado | no probado |

Otras medidas reportadas: Vulkan Intel 736 tok/s (`w8a8`) y 758 (`w8a8e`); Vulkan AMD 707 y 723 tok/s; Metal y NPU RK3588 sin probar; NVFP4 nativo solo en Blackwell y nunca ejecutado por el autor.

## Requisitos de hardware

- VRAM estimada: aproximadamente 4.85 GB para `w8a8`/`w8a8e`, 4.52 GB para `int4` y 3.07 GB para `w4a8` e `int4-all`, mas el margen de activaciones y del servidor Glint.
- Cabe en GPU de consumo: si, en cualquier tarjeta con al menos ~6 GB de VRAM mediante CUDA o Vulkan; la NPU RK3588 esta prevista pero no probada.
- GPU recomendadas por backend: NVIDIA hasta Ada para CUDA nativo; AMD para HIP nativo; Intel para SYCL nativo; NVIDIA Blackwell solo con NVFP4 y sin validar.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`). No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI, porque los pesos en formato `.d1q` no son compatibles con esos motores.
- Latencia y throughput: 22-24 tok/s en CPU, 707-778 tok/s en Vulkan (NVIDIA, AMD, Intel) y 1.454-2.044 tok/s en SYCL, HIP y CUDA con los formatos int8; en `w4a8` y `int4` la mayoria de backends figuran sin probar o con ensanchado a int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y motor | Licencia |
|---|---|---|---|---|
| `NeuralNotwerk/h2o-lightning-4b-Glint-d1q` | no disponible (~4B segun nombre) | no disponible | `.d1q`, solo Glint | Apache 2.0 |
| `h2oai/h2o-lightning-4b` (base) | no disponible (~4B) | no disponible | safetensors del autor | no disponible en la informacion |
| Otros modelos de clasificacion cuantizados int8 | no disponible | no disponible | GGUF / safetensors segun autor | variable |

La comparativa se limita al modelo base y a la categoria generica, ya que la informacion proporcionada no incluye otros modelos concretos con los que contrastar cifras.

## Limitaciones y advertencias

- El formato `.d1q` es propietario y no es portable: fuera de Glint Decision Server los ficheros no se pueden cargar con las herramientas habituales.
- Todas las variantes estan marcadas por el autor como "fuera de nuestros limites" de fidelidad respecto al float32; la peor ejecucion de `w8a8` cambia 4 de 292 respuestas (1.4 %) y `int4-all` cambia 34 (11.6 %), por lo que este ultimo no se recomienda.
- La variante `w8a8` en CPU cambia solo 1 respuesta, pero la metrica de peor ejecucion (p99 y max de 0.602) indica casos con desviacion alta.
- NVFP4 solo es nativo en NVIDIA Blackwell y nunca fue ejecutado por el autor; las cifras de Blackwell, Metal y NPU RK3588 no estan validadas.
- Modelo de clasificacion, no de generacion: no debe usarse para chat, codigo, matematicas ni tareas generativas.
- Sin torre de vision ni respuestas de bounding box: cualquier caso de uso multimodal queda fuera de alcance.
- Riesgo de alucinacion en sentido generativo no aplica, pero si el de clasificacion erronea derivada de la cuantizacion.
- Idiomas, sesgos y composicion de datos de entrenamiento: no disponibles en la informacion proporcionada.
- Restricciones de licencia comercial: la licencia declarada es Apache 2.0, pero se recomienda verificar la licencia del modelo base para usos comerciales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta: no hay validacion externa de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NeuralNotwerk/h2o-lightning-4b-Glint-d1q
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Receta de conversion: `RECIPE.md` dentro del repositorio
- Papers, blogs y demos: no disponibles en la informacion proporcionada.
