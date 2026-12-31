# NeuralNotwerk/kev-0.8b-Glint-d1q

## Resumen

`kev-0.8b-Glint-d1q` es una conversion cuantizada del modelo `jaredpalmer/kev-0.8b` (un adaptador LoRA de rango 16 y una cabeza de puntero montados sobre `Qwen/Qwen3.5-0.8B-Base`, revision `dc7cdfe2ee4154fa7e30f5b51ca41bfa40174e68`) a los formatos `d1q` del Glint Decision Server (`gds`), un servidor de decisiones de codigo abierto que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. Lo publica NeuralNotwerk el 28 de diciembre de 2026 bajo licencia Apache 2.0.

El modelo no es un generador de texto generalista: es un cabeza de clasificacion/decision de 0,8 mil millones de parametros pensado para ejecutarse en matrices enteras de GPU Intel, AMD y NVIDIA, o en CPU, dentro del runner Glint. El repositorio incluye varias codificaciones alternativas (int8 x int8, int4 x int8, int4 x int4 y variantes de punto flotante pequeno) calibradas con GPTQ sobre estadisticas de activaciones de peticiones reales, con el objetivo de reducir el peso entre 0,76 y 1,01 GB por fichero.

Su relevancia practica radica en la transparencia de su calibracion: el autor documenta para cada formato la desviacion frente al modelo en float32 (media, percentil 99, maximo y numero de respuestas cambiadas sobre 261) y las tasas nativas conseguidas por back-end (hasta 23.133 tokens/s en CUDA sobre Ada con int8 x int8). Es, por tanto, un caso de estudio de despliegue de clasificadores cuantizados fuera de los formatos habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (base `Qwen/Qwen3.5-0.8B-Base` con adaptador LoRA de rango 16 fusionado en float32 y cabeza de puntero), lineal con secciones GDN y atencion |
| Parametros totales | ~0,8 mil millones (indicado por el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 x int8, int4 x int8, int4 x int4 (y variantes de float pequeno / NVFP4 mencionadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` con extension `.d1q` (formatos propietarios de Glint Decision Server); tokenizer.json y config.json en `release/` |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-0.8B-Base` y le aplica un adaptador LoRA de rango 16 mas una cabeza de puntero de clasificacion. El adaptador se fusiona en float32 sobre el tronco y, a continuacion, el proceso de cuantizacion reencodea 150 matrices del tronco resultante (almacenadas como 156 lineales enteras) en codigos de 8 y 4 bits, enteros o float. No se menciona entrenamiento adicional del modelo resultante: los pesos provienen del original y del proceso de calibracion.

La innovacion clave es la calibracion: todos los ficheros estan calibrados con GPTQ, que resuelve cada codigo de peso contra estadisticas de activacion de peticiones reales, y las escalas de peso se obtienen mediante una busqueda sobre esas mismas estadisticas (no hay redondeo simple). En los ficheros enteros se calibra un factor de paso por matriz para las entradas; en los ficheros float, el paso por fila se toma de su valor maximo en tiempo de ejecucion y los pesos se resuelven contando con el ruido que eso anade. En la variante `int4` mixta, solo el 7% del trabajo multiplicativo y el 2% del fichero usan int4 x int4 (salidas feed-forward L19-L22 e entradas feed-forward L20-L22), mientras que el 93% del trabajo y el 46% del fichero permanecen en int8 x int8. Existe tambien una variante `w8a8e` generada a partir de un modelo ecualizado.

## Capacidades

- Respuesta a preguntas tipadas de decision (`noul`, `choice`, `score`) sobre un estado, dentro del protocolo de Glint Decision Server.
- Clasificacion de texto (`pipeline_tag: text-classification`).
- Ejecucion nativa en matrices enteras de GPU Intel (SYCL y Vulkan), AMD (HIP y Vulkan), NVIDIA (CUDA hasta Ada y Vulkan) y en CPU; soporte de Metal (Apple) y NPU Rockchip RK3588 anunciado como no probado.
- Cuantizacion dual: los formatos int8 x int8 corren de forma nativa en multiples back-ends, con tasas medidas de 14.155-23.133 tokens/s segun GPU.
- No se documentan capacidades de generacion libre de texto, ni de tool calling, ni de vision o audio en la informacion disponible.

## Casos de uso

- Clasificacion de peticiones en un servidor de decisiones: integrar el modelo en Glint Decision Server para responder preguntas `choice`, `noul` o `score` sobre el estado de un sistema, aprovechando que el formato d1q se ejecuta de forma nativa en matrices enteras.
- Despliegue en CPU para entornos sin GPU: la variante int8 x int8 rinde entre 306 y 358 tokens/s en CPU con 1-6 respuestas cambiadas frente a float32, adecuado para volumen bajo o entornos air-gapped.
- Aceleracion en GPU Intel/AMD/NVIDIA: usar el back-end Vulkan o SYCL/HIP/CUDA para alcanzar entre 6.000 y 23.000 tokens/s con las variantes int8, utiles en pipelines de clasificacion en tiempo real.
- Experimentacion de cuantizacion controlada: el repositorio documenta la desviacion de cada formato frente a float32 (media, p99, maximo y respuestas cambiadas sobre 261), lo que permite evaluar el compromiso entre tamanio (0,76-1,01 GB) y fidelidad en investigacion sobre cuantizacion de clasificadores.
- Prototipado en GPU de consumo: los ficheros de 0,76-1,01 GB caben en GPU de consumo, lo que permite validar el modelo y el runner Glint localmente antes de desplegar en infraestructura.
- Seleccion de formato segun tolerancia a error: dado que el autor marca explicitamente las variantes "fuera de nuestros limites" y desaconseja `int4-all`, se puede escoger el fichero que mejor se ajuste al umbral de fidelidad aceptable en cada aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Si se proporcionan metricas del proceso de calibracion frente a float32 sobre 261 respuestas de prueba:

| Fichero | Tamano | Media | p99 | Maximo | Respuestas cambiadas | Estado |
|---|---|---|---|---|---|---|
| `kev-0.8b-w8a8.d1q` | 1,01 GB | 0,0098 | 0,040 | 0,051 | 7 (2,7%) | fuera de limites |
| `kev-0.8b-w8a8e.d1q` | 1,01 GB | 0,0081 | 0,040 | 0,051 | 4 (1,5%) | fuera de limites |
| `kev-0.8b-w4a8.d1q` | 0,76 GB | 0,0326 | 0,127 | 0,177 | 21 (8,0%) | fuera de limites |
| `kev-0.8b-int4.d1q` | 0,99 GB | 0,0122 | 0,039 | 0,053 | 5 (1,9%) | fuera de limites |
| `kev-0.8b-int4-all.d1q` | 0,76 GB | 0,1133 | 0,336 | 0,376 | 62 (23,8%) | no recomendado |

Rendimiento de tokens/s por back-end (datos del README para w8a8 / w8a8e): CPU 358 / 306; SYCL Intel 14.155 / 14.168; HIP AMD 15.052 / 14.979; CUDA NVIDIA hasta Ada 23.133 / 22.684; Vulkan Intel 7.281 / 7.255; Vulkan AMD 6.245 / 6.237; Vulkan NVIDIA 8.053 / 8.016. Johnson NVFP4 solo es nativo en NVIDIA Blackwell y el autor indica que nunca lo ha ejecutado alli; Metal (Apple) y NPU Rockchip RK3588 figuran como no probados.

## Requisitos de hardware

- Tamanio de fichero: entre 0,76 GB (`w4a8` y `int4-all`) y 1,01 GB (`w8a8`, `w8a8e`), sin contar el overhead del runner Glint Decision Server.
- GPU recomendadas: NVIDIA hasta Ada (CUDA, nativo, hasta 23.133 tokens/s), AMD (HIP, 15.052 tokens/s), Intel (SYCL, 14.155 tokens/s). Tambien funcionan por Vulkan en Intel, AMD y NVIDIA con tasas inferiores (6.237-8.053 tokens/s).
- Cabe en GPU de consumo: el repositorio no ofrece estimaciones especificas de VRAM, pero con ficheros de 0,76-1,01 GB la inferencia es viable en GPU de consumo; no se indica un modelo concreto.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), con back-ends CPU, SYCL (Intel), HIP (AMD), CUDA (NVIDIA), Vulkan, Metal y NPU Rockchip RK3588 segun disponibilidad. No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los valores de tokens/s por back-end figuran en la tabla de benchmarks/calibracion; no se publica latencia por peticion ni consumo energetico.

## Comparativa con modelos similares

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada. El unico punto de referencia es el modelo original `jaredpalmer/kev-0.8b` (adaptador sobre `Qwen/Qwen3.5-0.8B-Base`) y el base `Qwen/Qwen3.5-0.8B-Base`; el README reporta que las respuestas del modelo cuantizado difieren en 1-62 respuestas sobre 261 frente al modelo en float32 (comportamiento equivalente al original no cuantizado en cada formato). No hay datos de benchmarks publicos ni comparativas con clasificadores alternativos.

## Limitaciones y advertencias

- El modelo solo se puede ejecutar dentro de Glint Decision Server (`gds`); los formatos `.d1q` no son cargables por runners estandar como llama.cpp, vLLM, Ollama o TGI.
- El autor clasifica todas las variantes como "fuera de nuestros limites" segun la tolerancia de aceptacion, y marca `int4-all` como no recomendada (62 de 261 respuestas cambiadas, 23,8%).
- La variante NVFP4 es nativa solo en NVIDIA Blackwell y el autor declara que nunca la ha ejecutado alli.
- Metal (Apple), NPU Rockchip RK3588, manos de `int4` y `int4-all` en varios back-ends figuran como no probados.
- No hay informacion sobre sesgos, idiomas soportados, contexto maximo ni comportamiento multilingue; todos estos datos son "no disponibles".
- Riesgo de alucinacion no evaluado: no se publican benchmarks de calidad ni pruebas especificas.
- Licencia Apache 2.0: permite uso comercial sin restricciones documentadas, pero la ausencia de benchmarks de calidad y de datos sobre sesgos obliga a evaluar el modelo contra el original antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/kev-0.8b-Glint-d1q
- Modelo base: https://huggingface.co/jaredpalmer/kev-0.8b
- Modelo tronco: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
