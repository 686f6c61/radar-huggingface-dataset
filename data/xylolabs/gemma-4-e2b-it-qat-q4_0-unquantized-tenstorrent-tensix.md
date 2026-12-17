# Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix

## Resumen

Repositorio de pesos cuantizados de `google/gemma-4-E2B-it-qat-q4_0-unquantized` empaquetados específicamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y su valor es que permite ejecutar la familia Gemma 4 E2B en NPUs Tensix sin pasar por el stack de PyTorch en tiempo de inferencia: los pesos se almacenan como *tiles* Tensix empaquetados con una precisión por carpeta.

El modelo base es la variante instruct de Gemma 4 E2B con cuantización QAT (quantization-aware training) en formato q4_0, de ahí el sufijo `unquantized` del nombre original. La conversión aplica block floating point (`bfloat4_b` y `bfloat8_b`) sobre atención y MLP, mientras que cabeza, embeddings y torres de audio y visión permanecen en `bf16`. El pipeline declarado es `any-to-any`, lo que refleja que el modelo base maneja texto, imagen y audio.

Es relevante porque ofrece una ruta de despliegue real sobre hardware no-GPU con métricas de rendimiento y consumo publicadas (prefill pp512, decode tg128/d4096, vatios y julios por token), además de dos niveles de precisión con compromiso explícito entre tamaño y fidelidad (KL media y top-1 frente a Transformers).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura exacta del base no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (MLP) y `bfloat8_b` (atencion y MLP); `bf16` para cabeza, embeddings, audio y vision; base QAT q4_0 |
| Idiomas soportados | Ingles y coreano verificados en la evaluacion; resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Tiles Tensix empaquetados (`bfp4-mlp-packed/`, `bfp8-packed/`), unpack a `bf16` para Transformers via `tensix_bfp.packed unpack`; repo con libreria `transformers` y `safetensors` |

## Arquitectura y entrenamiento

No se documenta en la informacion disponible la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion ni si emplea alguna variante híbrida). Lo que sí se detalla es el esquema de cuantizacion aplicado en esta conversión: cuantizacion en bloques con formato block floating point propio de Tensix, con dos configuraciones. En `bfp4-mlp-packed` el MLP usa `bfloat4_b` y la atencion `bfloat8_b`; en `bfp8-packed` ambas usan `bfloat8_b`. En los dos casos la cabeza de salida, los embeddings y las torres de audio y vision se mantienen en `bf16`, lo que explica que el tamaño empaquetado (8.547 GB y 9.326 GB) sea muy superior al de una cuantizacion 4 bits pura.

El modelo base procede de un entrenamiento con QAT en q4_0, de modo que los pesos ya están adaptados a la cuantizacion antes de la conversión a block floating point. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. La validacion de fidelidad se hace por comparacion numérica contra Transformers: coincidencia greedy de 32/32 tokens y PCC por capa >= 0.999969 en Blackhole.

## Capacidades

- Generacion de texto multimodal: el pipeline es `any-to-any` y el modelo base integra torres de imagen y audio junto al decodificador de texto.
- Entrada de imagen y audio: el README indica que `--image` y `--audio` funcionan en Blackhole con `tensix-runner` a partir del commit `75a66da`.
- Razonamiento y conversacion multiturno: es una variante instruct (`-it`), orientada a chat.
- Multilingue: evaluado en ingles y coreano; no hay lista oficial de idiomas en esta ficha.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (thinking): no disponible en la informacion proporcionada.
- Ejecucion en NPU Tensix: capacidades de despliegue propias de la conversion, con prefill y decode trazados en `tensix-runner`.

## Casos de uso

- Inferencia de bajo consumo en borde: el paquete `bfp4-mlp-packed` consume 53.0 W y 0.502 J/token en Blackhole p300c con un solo chip, lo que permite desplegar un modelo multimodal en un dispositivo con limite de placa de 180 W y presupuesto térmico reducido.
- Servicio de chat con SLA de latencia en NPU: con 90.61 tok/s en decode tg128 y 3,984.31 tok/s en prefill pp512 sobre un chip, es adecuado para asistentes conversacionales de un solo usuario o baja concurrencia donde el coste energético importa.
- Procesamiento de documentos con imagen: al mantener las torres de visión en `bf16` y soportar `--image`, se puede usar para extraccion de informacion de capturas, formularios o graficos en entornos sin GPU.
- Transcripcion y comprension de audio en local: la ruta `--audio` permite construir asistentes de voz o pipelines de resumen de reuniones ejecutados íntegramente en el dispositivo.
- Evaluacion de hardware y benchmarking de compiladores: el par de carpetas con KL media y top-1 medidos (0.06007/88.34 % frente a 0.00154/98.23 %) sirve para comparar el impacto de precisión de kernels Tensix en un modelo de referencia conocido.
- Prototipado de modelos multimodal en investigación: el unpack a `bf16` con `tensix_bfp.packed unpack` permite volver a Transformers para depurar o comparar salidas sin reentrenar.
- Despliegue en racks Wormhole/Blackhole: el empaquetado en tiles Tensix evita conversiones en tiempo de carga y simplifica la distribucion de artefactos en flotas con NPUs Tenstorrent.

## Benchmarks y rendimiento

Fidelidad frente a Transformers (7,968 posiciones de chat en ingles y coreano; WikiText-2 y Wikipedia en coreano):

| Carpeta | Precision | Tamano empaquetado (GB) | KL media | Top-1 (%) |
|---|---|---:|---:|---:|
| `bfp4-mlp-packed/` | MLP `bfloat4_b`; atencion `bfloat8_b`; cabeza, embeddings, audio y vision `bf16` | 8.547 | 0.06007 | 88.34 |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; cabeza, embeddings, audio y vision `bf16` | 9.326 | 0.00154 | 98.23 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-mlp-packed/` | 1 | 3,984.31 | 90.61 | 89.79 | 105.68 | 53.0 | 0.502 |
| `bfp8-packed/` | 1 | 4,522.98 | 79.37 | 83.24 | 98.59 | 63.8 | 0.647 |

Condiciones declaradas: `tensix-runner` `ce67aea`, `tensix-kernels` `02d7470`, TT-NN 0.83.0; la coincidencia greedy-32 con Transformers es 32/32 y el PCC por capa >= 0.999969. No hay resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. No es un paquete para GPU convencional.
- Memoria: 8.547 GB (`bfp4-mlp-packed`) o 9.326 GB (`bfp8-packed`) de pesos empaquetados; el repo completo ocupa 10.6 GB. La memoria de dispositivo necesaria no se detalla, pero debe cubrir al menos el tamano empaquetado mas las activaciones y el KV cache.
- GPU recomendadas: no aplica; para GPU habria que usar el modelo base `google/gemma-4-E2B-it-qat-q4_0-unquantized` o desempaquetar a `bf16` y ejecutar en Transformers.
- Consumo medido: 53.0 W (`bfp4-mlp-packed`) y 63.8 W (`bfp8-packed`) en Blackhole p300c con limite de placa de 180 W.
- Opciones de despliegue: `tensix-runner` con `tensix-kernels` (ruta principal, con soporte de `--image` y `--audio` en Blackhole desde `75a66da`), y `tensix_bfp.packed unpack` para volver a `bf16` y ejecutar con Transformers. vLLM, llama.cpp, Ollama y TGI no estan soportados por este formato.
- Throughput y latencia: ver tabla de benchmarks; prefill 3,984-4,523 tok/s y decode 79-91 tok/s en un chip, con tg sostenido de 98.59-105.68 tok/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision | Licencia | Plataforma |
|---|---|---|---|---|---|
| Este paquete (`bfp4-mlp-packed`) | no disponible | no disponible | BFP4/BFP8/BF16, 8.547 GB | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| Este paquete (`bfp8-packed`) | no disponible | no disponible | BFP8/BF16, 9.326 GB | Apache 2.0 | Tensix (Wormhole, Blackhole) |
| `google/gemma-4-E2B-it-qat-q4_0-unquantized` | no disponible | no disponible | QAT q4_0 | no disponible en esta ficha | GPU/CPU via Transformers |
| Otras conversiones GGUF/AWQ de Gemma 4 E2B | no disponible | no disponible | 4-8 bits | depende del repo | GPU/CPU |

La comparativa cuantitativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada; la unica comparacion medida es la de las dos carpetas entre si y frente al modelo base en Transformers (KL media y top-1).

## Limitaciones y advertencias

- Dependencia fuerte de hardware: los pesos solo son directamente ejecutables en Tensix; fuera de esa plataforma hay que desempaquetar a `bf16`, con el coste de memoria correspondiente.
- La variante `bfp4-mlp-packed` pierde fidelidad de forma apreciable: top-1 del 88.34 % y KL media 0.06007 frente a 98.23 % y 0.00154 en `bfp8-packed`. Para tareas sensibles a exactitud conviene la version bfp8.
- Evaluacion de fidelidad limitada a 7,968 posiciones de chat en ingles y coreano; no cubre otros idiomas, codigo ni matematicas.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- El soporte de imagen y audio en Blackhole requiere versiones concretas de `tensix-runner` (`75a66da` o posterior); con versiones anteriores solo hay texto.
- El rendimiento publicado es con batch 1 y decode trazado sin MTP; el throughput con concurrencia alta no esta caracterizado.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Aunque la licencia del repo es Apache 2.0, el uso comercial debe verificar tambien los terminos del modelo base de Google, que no se detallan aqui.
- Repositorio sin descargas ni likes en el momento de la consulta y con fecha de creacion posterior a la mayoria de stacks estables: conviene fijar versiones de commits de las herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it-qat-q4_0-unquantized
- Repositorio de conversion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Tablas completas de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E2B-it-qat-q4_0-unquantized-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
