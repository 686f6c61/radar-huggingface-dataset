# patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-Thor

## Resumen

DeepSeek-V4.1-Flash-1214-U312-Thor es una version cuantizada y podada del modelo MoE DeepSeek-V4.1-Flash-1214 (unos 763.000 millones de parametros), publicada por el usuario patrickbdevaney con el objetivo de hacerlo caber en los 128 GB de memoria unificada de una unica placa NVIDIA Jetson AGX Thor. La variante aplica poda de expertos (se conservan 312 de los 384 expertos enrutados por capa), un pool de expertos en precision mixta de aproximadamente 1,77 bits por peso (mayoritariamente IQ1_M) y un overlay NVFP4 para el camino denso (atencion, indexador disperso y experto compartido).

El modelo mantiene las capacidades del modelo base: generacion de texto, conversacion, tool calling con llamadas en paralelo, vision (pipeline `image-text-to-text`) y capas especulativas DSpark/MTP del propio modelo base. Se sirve mediante un motor CUDA propio con API compatible con OpenAI, y tambien existe una version GGUF para llama.cpp. Su relevancia radica en que demuestra inferencia de un MoE de gran escala en hardware de borde con memoria unificada, con 24,1 tok/s en decodificacion simple y 32,1 tok/s con decodificacion especulativa a 8K de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer con 40 capas, 384 expertos enrutados por capa en el modelo base, mas dos tablas de lookup Engram n-gram |
| Parametros totales | ~763.000 millones (modelo base); build podado U312g con 312 de 384 expertos por capa (12.480 slots de experto conservados) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 200K medido en el motor CUDA; configuracion de arranque por defecto 32K |
| Tipos de cuantizacion | IQ1_M (12.368 de 12.480 slots de experto), IQ2_XXS, IQ2_XS, Q3_K para expertos sensibles, MXFP4 para 77 super-expertos, NVFP4 con redondeo GPTQ para el camino denso; ~1,77 bits/peso en el pool de expertos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos propietarios del motor CUDA (108,3 GiB build + 3,42 GiB overlay NVFP4); version alternativa en GGUF (104,8 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 384 expertos enrutados por capa, donde reside la practica totalidad de los ~763.000 millones de parametros, complementado con dos tablas de lookup Engram n-gram de unos 203 GB. La variante U312g reduce el modelo a 128 GB mediante cuatro tecnicas: poda de expertos por saliencia (masa de enrutamiento y norma de salida medidas por dominio sobre un corpus de calibracion, con un solver que elige conjuntamente el conjunto de expertos a conservar y la precision de cada uno bajo un presupuesto fijo de bytes); pool de expertos en precision mixta a ~1,77 bits por peso; overlay NVFP4 con redondeo GPTQ para atencion, indexador disperso y experto compartido; y mantencion de Engram en NVMe mediante lecturas `O_DIRECT` de unos pocos KB por token, de modo que sus ~203 GB nunca entran en RAM.

No se dispone de informacion sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). La innovacion destacable de esta variante es la combinacion de poda selectiva de expertos con cuantizacion extrema y decodificacion especulativa mediante las capas DSpark/MTP del propio modelo base, que elevan el rendimiento de 24,1 a 32,1 tok/s (2,71 tokens por paso de verificacion).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto de hasta 200K tokens.
- Tool calling y function calling, incluido soporte de llamadas en paralelo, con el parser del modelo base 1214.
- Capacidades de vision mediante torre visual heredada del modelo base (pipeline `image-text-to-text`).
- Decodificacion especulativa nativa con capas DSpark/MTP del modelo base.
- Razonamiento y generacion de codigo (capacidades heredadas del modelo base; sin benchmarks de tarea publicados todavia).
- Servidor con API compatible con OpenAI (streaming, tool calls e imagenes).
- Capacidades multilingues: no disponible.

## Casos de uso

- Inferencia en el borde con Jetson AGX Thor: despliegue de un MoE de 763.000 millones de parametros en una unica placa de 128 GB con memoria unificada, util para robots, vehiculos o instalaciones sin centro de datos.
- Asistente conversacional local con contexto largo: el motor mantiene 22,4 tok/s incluso a 200K de contexto, lo que permite resumir documentos extensos o mantener sesiones largas sin salir del dispositivo.
- Automatizacion con tool calling: la fidelidad del 0,979 en top-1 sobre nombres y parametros de llamadas frente al modelo sin podar lo hace adecuado para agentes que invocan APIs en produccion.
- Analisis de imagenes y documentos: la torre visual permite procesar capturas, diagramas o documentos escaneados junto con texto en el mismo flujo.
- Prototipado de agentes multi-paso: el soporte de llamadas en paralelo y la API compatible con OpenAI facilitan integrarlo en frameworks de agentes existentes.
- Investigacion sobre cuantizacion extrema: el repositorio documenta gates de calidad registrados antes de los datos y metricas de fidelidad (KL top-32 de 0,7511 y acuerdo top-1 de 0,7278), lo que lo convierte en una referencia reproducible para estudiar poda y cuantizacion de MoE.
- Servicio local con llama.cpp: la version GGUF permite desplegar el modelo en DGX Spark, AMD Strix Halo o Apple Silicon de 128 GB (recetas no probadas), a costa de unas 3 veces menos velocidad (~8,1 tok/s).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tarea en la informacion disponible. El autor indica explicitamente que todavia no hay puntuaciones de tareas (codigo, matematicas, conocimiento, uso de herramientas) frente al modelo base y que se publicaran en la model card.

Las metricas disponibles son de fidelidad frente al modelo base sin podar y de velocidad:

| Metrica | Motor CUDA (este repo) | llama.cpp (GGUF) |
|---|---|---|
| Decodificacion simple | 24,1 tok/s @ 8K; 22,4 tok/s @ 200K | ~8,1 tok/s (16K contexto) |
| Decodificacion especulativa | 32,1 tok/s @ 8K (2,71 tokens por paso) | ~9,1 tok/s (DSpark drafter) |
| Prefill | 311 tok/s @ 8K | lento en prompts largos |
| KL top-32 al modelo base | 0,7511 | 0,7406 |
| Acuerdo top-1 | 0,7278 | 0,7295 |
| Memoria libre minima | 10,1 GiB simple; 4,6 GiB especulativa | 11,6 GiB simple; 3,8 GiB con drafter |
| Pesos | 108,3 GiB build + 3,42 GiB overlay NVFP4 | 104,8 GB GGUF |

Ademas, en los tokens de nombre y parametros de tool calls sobre filas reservadas, el acuerdo top-1 con el modelo 1214 sin podar es de 0,979 (KL 0,034).

## Requisitos de hardware

- VRAM/memoria: 128 GB de memoria unificada en NVIDIA Jetson AGX Thor; el motor CUDA solo soporta `sm_110a` y requiere CUDA 13 y liburing.
- GPU recomendadas: NVIDIA Jetson AGX Thor (128 GB) es el unico dispositivo probado. Otras maquinas de 128 GB (DGX Spark, AMD Strix Halo 128 GB, Apple Silicon 128 GB) requieren la version GGUF y el fork de llama.cpp; son plausibles pero no estan probadas.
- Disco: unos 124 GB para el repositorio (incluye ambos overlays) mas unos 203 GB en NVMe local para los dos ficheros de filas Engram.
- Consumer GPU: no cabe en GPUs de consumo convencionales; el requisito minimo es un dispositivo de 128 GB de memoria unificada.
- Opciones de despliegue: motor CUDA propio con API compatible con OpenAI (servidor y script de arranque en `cuda/` del repositorio de pipeline); llama.cpp mediante el fork del autor y la version GGUF.
- Latencia y throughput: 24,1 tok/s en decodificacion simple a 8K, 22,4 tok/s a 200K, 32,1 tok/s con decodificacion especulativa a 8K y 311 tok/s de prefill a 8K.
- Advertencia operativa: no arrancar el motor junto a otro proceso que cargue modelos, ya que en la memoria unificada de Thor puede provocar un reinicio forzado de la placa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-U312-Thor (este) | ~763.000 M (base), 312/384 expertos por capa | hasta 200K | 24,1 tok/s simple, 32,1 tok/s especulativa en Jetson Thor; sin benchmarks de tarea | MIT | Hugging Face, motor CUDA propio y GGUF |
| DeepSeek-V4.1-Flash-1214 (base) | ~763.000 M | no disponible | referencia de fidelidad; no cabe en 128 GB sin cuantizar/podar | no disponible | Hugging Face (`deepseek-ai/DeepSeek-V4.1-Flash-1214`) |
| DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF | mismos pesos en GGUF (104,8 GB) | 16K medido | ~8,1 tok/s simple, ~9,1 tok/s con drafter | MIT | Hugging Face, llama.cpp fork |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No hay benchmarks de tarea publicados frente al modelo base; el autor advierte de que los publicara, incluidos los que resulten desfavorables.
- La poda de expertos y la cuantizacion IQ1_M introducen divergencia respecto al modelo base: KL top-32 de 0,7511 y acuerdo top-1 de 0,7278, lo que puede degradar tareas sensibles a precision.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el modelo hereda el comportamiento del base sin evaluacion especifica.
- El motor CUDA solo se ha probado en Jetson AGX Thor (`sm_110a`, CUDA 13, liburing); el despliegue en DGX Spark, Strix Halo o Apple Silicon es plausible pero no esta verificado.
- La version GGUF es aproximadamente 3 veces mas lenta y muestra prefill lento en prompts largos.
- Requiere unos 203 GB adicionales en NVMe local para los ficheros Engram; sin ellos el modelo no funciona.
- No arrancar el servidor junto a otro proceso de carga de modelos en Thor: riesgo de reinicio forzado.
- Idiomas soportados no disponibles en la informacion.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, cuyo licenciamiento no se detalla en la informacion disponible.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-U312-Thor
- Hugging Face (version GGUF): https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Repositorio del motor CUDA y recetas de portado: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor
- Recetas de portado (PORTING): https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/PORTING
- Servidor CUDA y script de arranque: https://github.com/patrickbdevaney/deepseek-v4.1-flash-reap-thor/tree/main/cuda
