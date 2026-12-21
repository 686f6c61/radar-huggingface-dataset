# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix es una distribucion cuantizada del modelo Qwen/Qwen3.5-4B preparada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). El paquete incluye pesos empaquetados en formato block-floating-point propietario de Tensix (`bfloat4_b` y `bfloat8_b`), almacenados como tiles de Tensix, junto con el resto de capas en BF16/FP32. Se trata de un proyecto comunitario independiente, no afiliado a Tenstorrent Inc.

El modelo base Qwen3.5-4B es un transformer multimodal de 4.000 millones de parametros con soporte de entrada de imagen y texto (`image-text-to-text`). Esta distribucion no cambia la arquitectura, sino que aplica cuantizacion post-entrenamiento con GPTQ sobre las capas de atencion, DeltaNet y MLP, manteniendo el resto en precision completa. Dos variantes estan disponibles: `bfp4-packed` (5,474 GB empaquetados, KL media de 0,04447 sobre 16.312 posiciones en ingles y coreano) y `bfp8-packed` (7,258 GB, KL media de 0,00084).

Su relevancia radica en que permite desplegar un modelo multimodal de 4B en hardware Tenstorrent con consumo y latencia medidos (por ejemplo, 92,52 tokens/s en estado estacionario con un solo chip Blackhole p300c para `bfp4-packed`, con 69,6 W y 0,752 J/token).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion, DeltaNet y MLP (arquitectura del modelo base Qwen3.5-4B) |
| Parametros totales | 4B (segun modelo base Qwen/Qwen3.5-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block-floating-point de Tensix) en atencion, DeltaNet y MLP; resto en BF16/FP32 |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Tensix tiles empaquetados (carpetas `bfp4-packed/` y `bfp8-packed/`); unpack a BF16 mediante `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B base, que combina capas de atencion con DeltaNet (un mecanismo de atencion lineal recurrente) y bloques MLP, en un modelo multimodal de 4B de parametros. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion tecnica de esta distribucion es el esquema de cuantizacion block-floating-point de Tensix: los pesos de atencion, DeltaNet y MLP se convierten a `bfloat4_b` o `bfloat8_b` mediante GPTQ y se almacenan como tiles nativos del acelerador, mientras que las capas restantes permanecen en BF16/FP32. El proceso se documenta en el repositorio `tensix-bfp-gptq`. La evaluacion de calidad se mide como divergencia KL media frente al modelo original sobre 16.312 posiciones de texto en ingles y coreano, tanto con plantilla plana como de chat.

## Capacidades

- Generacion de texto y razonamiento conversacional, heredadas del modelo base Qwen3.5-4B.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), lo que permite tareas de vision-lenguaje.
- Soporte de plantilla de chat (la evaluacion KL incluye posiciones con plantilla de chat).
- Capacidades multilingues: la evaluacion cubre ingles y coreano; el conjunto completo de idiomas del modelo base no esta disponible en la informacion proporcionada.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo thinking ni agentes multi-paso.
- Ejecucion especifica sobre hardware Tenstorrent Tensix (Blackhole) mediante `tensix-runner`, con decodificacion trazada (`traced decode`) y MTP desactivado en las mediciones publicadas.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: despliegue de un modelo de 4B con entrada de imagen y texto sobre un chip Blackhole p300c, aprovechando el formato `bfloat4_b` para reducir el espacio de pesos a 5,474 GB y operar con 69,6 W de consumo.
- Servicio de chat de baja latencia en edge: con `bfp4-packed` en un solo chip se alcanzan 92,52 tokens/s en estado estacionario y 87,10 tokens/s en `tg128 d0`, adecuado para asistentes conversacionales con requisitos de eficiencia energetica (0,752 J/token).
- Escalado horizontal en TT-QuietBox 2: con 4 chips Blackhole se obtienen 178,04 tokens/s en estado estacionario para `bfp4-packed`, util para servir varios usuarios concurrentes en un nodo.
- Evaluacion de cuantizacion de bajo bit en produccion: la variante `bfp8-packed` ofrece KL media de 0,00084 con 73,94 tokens/s en un chip, indicada cuando la fidelidad al modelo original es prioritaria frente al ahorro de memoria.
- Investigacion en atencion lineal y modelos hibridos: el modelo base combina atencion con DeltaNet, por lo que esta distribucion sirve para estudiar el comportamiento de mecanismos de atencion lineal cuantizados en silicio Tensix.
- Prototipado de pipelines de vision-lenguaje en entornos sin GPU: al ejecutarse sobre `tensix-runner` y `tt-metal`/`ttnn`, permite validar aplicaciones image-text-to-text en infraestructura Tenstorrent sin depender de CUDA.
- Benchmarking de kernels y compiladores: el paquete incluye metricas reproducibles (pp512, tg128, d4096, vatios, J/token) que permiten comparar versiones de `ttnn` y de los kernels (`--kernels`).

## Benchmarks y rendimiento

Resultados publicados en la model card para Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 3.759,64 | 87,10 | 83,13 | 92,52 | 69,6 | 0,752 |
| `bfp4-packed/` | 2 | 5.591,09 | 118,94 | 116,12 | 131,61 | 119,4 | 0,907 |
| `bfp4-packed/` | 4 | 5.188,80 | 160,00 | 156,02 | 178,04 | 207,0 | 1,163 |
| `bfp8-packed/` | 1 | 2.408,79 | 62,07 | 62,98 | 73,94 | 68,9 | 0,933 |
| `bfp8-packed/` | 2 | 4.652,04 | 97,05 | 96,27 | 109,86 | 124,3 | 1,131 |
| `bfp8-packed/` | 4 | 3.520,26 | 132,74 | 134,11 | 152,71 | 227,6 | 1,490 |

Calidad de cuantizacion (KL media frente al modelo base sobre 16.312 posiciones en ingles y coreano):

| Carpeta | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| `bfp4-packed/` | 5,474 | 0,04447 |
| `bfp8-packed/` | 7,258 | 0,00084 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole, en concreto TT-QuietBox 2 con chip `p300c` (180 W TDP). No se documenta soporte para Wormhole ni para GPU NVIDIA/AMD en esta distribucion.
- Memoria: los pesos empaquetados ocupan 5,474 GB (`bfp4-packed`) o 7,258 GB (`bfp8-packed`); el repositorio completo ocupa 9,3 GB.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole. Con 1 chip se obtienen 92,52 tokens/s en estado estacionario (`bfp4-packed`); con 4 chips, 178,04 tokens/s.
- No cabe en GPU de consumo: los pesos estan en formato de tiles de Tensix y requieren `tensix-runner` para su ejecucion; el unpack a BF16 con `tensix_bfp.packed unpack` permite recuperar pesos en BF16, pero no se documenta un camino de despliegue en GPU.
- Opciones de despliegue: `tensix-runner` (>= ce67aea) sobre `tt-metal`/`ttnn` 0.83.0; descarga con `hf download Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix --include "bfp4-packed/*"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Eficiencia: 0,752 J/token con `bfp4-packed` en 1 chip; 0,933 J/token con `bfp8-packed` en 1 chip. El consumo crece con el numero de chips (hasta 227,6 W con 4 chips en `bfp8-packed`).
- Latencia y throughput: prefilling de 3.759,64 tokens/s (pp512) con `bfp4-packed` en 1 chip; 5.591,09 tokens/s con 2 chips. La decodificacion a contexto 4096 se mantiene en 83,13 tokens/s (1 chip) y 156,02 tokens/s (4 chips) para `bfp4-packed`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (`bfp4-packed`) | 4B | no disponible | Tensix tiles `bfloat4_b`, Blackhole | Apache 2.0 | Hugging Face, 49 descargas |
| Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix (`bfp8-packed`) | 4B | no disponible | Tensix tiles `bfloat8_b`, Blackhole | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (modelo base) | 4B | no disponible | BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Otros modelos de 4B multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de otros fabricantes de aceleradores (por ejemplo, distribuciones para GPU o NPU) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de hardware: el modelo solo se ejecuta sobre Tenstorrent Blackhole con `tensix-runner` y `ttnn` 0.83.0; no es portable a GPU sin un proceso de unpack y conversion no documentado en la informacion disponible.
- Perdida de calidad por cuantizacion: `bfp4-packed` presenta una KL media de 0,04447, cincuenta veces superior a la de `bfp8-packed` (0,00084); en tareas sensibles a la fidelidad conviene usar `bfp8-packed`.
- Evaluacion de calidad limitada a 16.312 posiciones en ingles y coreano; no hay datos de otros idiomas ni de tareas de vision.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que el rendimiento en tareas concretas no esta verificado.
- Las mediciones se realizaron con MTP desactivado y decodificacion trazada; el rendimiento en otras configuraciones puede diferir.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben asumirse los del modelo base Qwen3.5-4B.
- Licencia Apache 2.0 heredada del modelo base; los cambios se detallan en el fichero `NOTICE` del repositorio.
- El repositorio tiene solo 49 descargas y 0 likes, lo que indica un nivel de validacion comunitario muy bajo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3.5-4b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
