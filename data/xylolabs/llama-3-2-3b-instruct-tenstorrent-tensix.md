# Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-3B-Instruct-Tenstorrent-Tensix es una cuantizacion empaquetada del modelo instructivo Llama 3.2 3B de Meta, publicada por Xylolabs y optimizada para ejecutarse sobre aceleradores Tenstorrent Tensix (Blackhole y Wormhole) mediante el stack `tt-metal`/`ttnn`. El modelo aplica block floating point (BFP) en formatos `bfloat4_b` y `bfloat8_b` a las capas de atencion y MLP, manteniendo el resto de tensores en BF16, con el objetivo de reducir la huella de memoria y aumentar el rendimiento en hardware Tenstorrent sin degradar la calidad de la salida.

El repositorio ofrece dos variantes empaquetadas: `bfp4-packed/` (2,383 GB, KL media de 0,0442) y `bfp8-packed/` (3,792 GB, KL media de 0,0008), que se ejecutan con `tensix-runner` v0.4.0 o superior y los kernels `tensix-kernels`. Es relevante para desarrolladores que quieran desplegar un LLM de 3B en silicio Tenstorrent con cuantizacion especifica de la arquitectura, en lugar de los formatos GGUF o AWQ habituales para GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2 3B Instruct, decoder-only) |
| Parametros totales | 3,2 mil millones (modelo base Llama-3.2-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | `bfloat4_b` y `bfloat8_b` (block floating point) en capas de atencion y MLP; resto en BF16 |
| Idiomas soportados | en, ko (segun etiquetas del repo) |
| Licencia | Llama 3.2 Community License + Acceptable Use Policy |
| Formato de pesos | safetensors empaquetados en carpetas `bfp4-packed/` y `bfp8-packed/`; unpack a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (GPTQ, segun el repositorio `tensix-bfp-gptq`) del checkpoint oficial `meta-llama/Llama-3.2-3B-Instruct`. La innovacion principal es el uso de block floating point con formatos `bfloat4_b` y `bfloat8_b` especificos de Tenstorrent Tensix, aplicados a las capas de atencion y MLP, mientras que el resto de parametros permanecen en BF16. Los pesos se empaquetan en carpetas separadas para cada precision, con tamanos de 2,383 GB (BFP4) y 3,792 GB (BFP8).

La cuantizacion se valida con metricas de divergencia KL frente al modelo original: 0,0442 para BFP4 y 0,0008 para BFP8. Ademas, se reporta que las capas 0, 14 y 27 alcanzan un PCC >= 0,999962, y que la decodificacion greedy coincide con Transformers en 31/32 casos mas un empate para `bfp4-packed` (1 y 2 chips) y en 32/32 para `bfp4-packed` con 4 chips y `bfp8-packed` en 1, 2 y 4 chips. No se proporcionan datos sobre el entrenamiento original de Llama 3.2 3B (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto en ingles y coreano, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento y comprension de instrucciones en modo chat (modelo instruct).
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte de tool calling y function calling, heredado del modelo base (no se detalla en la model card).
- Capacidades multilingues limitadas a en y ko segun las etiquetas del repositorio.
- Ejecucion optimizada en hardware Tenstorrent Tensix (Blackhole y Wormhole) mediante `tensix-runner` y `ttnn`.
- No se mencionan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole (TT-QuietBox 2): el modelo esta empaquetado para ejecutarse en 1, 2 o 4 chips con `tensix-runner`, alcanzando 155-221 tokens/s en decode segun configuracion, lo que lo hace adecuado para entornos con aceleradores Tenstorrent en lugar de GPU.
- Inferencia de bajo consumo energetico: con 77,5 W en 1 chip BFP4 y 0,493 J/token, es adecuado para despliegues con restricciones termicas o de consumo en edge o servidores compactos.
- Asistentes conversacionales en ingles y coreano: el modelo base Instruct permite gestionar dialogos multi-turno con instrucciones, y la cuantizacion BFP8 (KL 0,0008) preserva casi por completo la calidad del original.
- Generacion de codigo en pipelines locales: al ser un modelo de 3B, cabe en un solo chip Tenstorrent y puede integrarse en flujos de autocompletado o generacion de scripts con latencia de 103-155 tokens/s en decode.
- Prototipado de agentes con tool calling: el formato instruct de Llama 3.2 soporta function calling, y el modelo puede usarse como componente de agentes en entornos con hardware Tenstorrent.
- Evaluacion de cuantizacion BFP: el repositorio sirve como referencia para investigar el impacto de `bfloat4_b` y `bfloat8_b` en calidad (KL, PCC) y rendimiento (pp512, tg128) sobre silicio Tensix.
- Educacion e investigacion en arquitecturas de aceleradores: permite estudiar el mapeo de un transformer de 3B sobre Tensix con kernels `tt-metal`/`ttnn` y comparar configuraciones de 1, 2 y 4 chips.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole `p300c` (180 W TDP, clocks de stock, batch 1, decode trazado, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 | tg128 d0 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 6.999,07 | 155,03 | 122,79 | 157,14 | 77,5 | 0,493 |
| `bfp4-packed/` | 2 | 11.122,42 | 201,32 | 166,23 | 221,31 | 128,6 | 0,581 |
| `bfp4-packed/` | 4 | 11.668,09 | 185,38 | 157,89 | 202,56 | 197,6 | 0,976 |
| `bfp8-packed/` | 1 | 5.845,94 | 103,03 | 91,61 | 114,56 | 76,2 | 0,665 |
| `bfp8-packed/` | 2 | 8.398,73 | 159,79 | 136,20 | 169,50 | 135,0 | 0,797 |
| `bfp8-packed/` | 4 | 10.168,01 | 165,14 | 142,95 | 179,82 | 221,5 | 1,232 |

Metricas de calidad de cuantizacion:

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media |
|---|---|---:|---:|
| `bfp4-packed/` | Attn y MLP `bfloat4_b`; resto BF16 | 2,383 | 0,0442 |
| `bfp8-packed/` | Attn y MLP `bfloat8_b`; resto BF16 | 3,792 | 0,0008 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: no aplica directamente; el modelo se ejecuta en memoria de chips Tenstorrent Tensix (Blackhole `p300c` o Wormhole), no en GPU.
- Tamanos empaquetados: 2,383 GB (BFP4) y 3,792 GB (BFP8); el repositorio completo ocupa 5,4 GB.
- Hardware recomendado: Tenstorrent Blackhole `p300c` (TT-QuietBox 2) con 1, 2 o 4 chips; se mencionan tambien Wormhole en las etiquetas.
- Consumo medido: 76,2-77,5 W con 1 chip, 128,6-135,0 W con 2 chips y 197,6-221,5 W con 4 chips.
- No cabe en GPU consumer: el formato de pesos es especifico de Tenstorrent Tensix (`bfloat4_b`/`bfloat8_b` empaquetado), no GGUF ni safetensors estandar para CUDA.
- Opciones de despliegue: `tensix-runner` v0.4.0 o superior, con `tensix-kernels` (rama v0.4.0); unpack a BF16 con `tensix_bfp.packed unpack` del repo `tensix-bfp-gptq`.
- Latencia y throughput: ver tabla de benchmarks; el primer arranque compila los kernels y tarda mas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Tenstorrent-Tensix (este) | 3,2B | no disponible | BFP4/BFP8 Tensix | Tenstorrent Blackhole/Wormhole | Llama 3.2 Community |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | no disponible | BF16 original | GPU/CPU | Llama 3.2 Community |
| Llama-3.2-3B-Instruct en GGUF (comunidad) | 3,2B | no disponible | Q4/Q5/Q8 | CPU/GPU consumer | Llama 3.2 Community |
| Llama-3.2-3B-Instruct en AWQ/GPTQ (comunidad) | 3,2B | no disponible | INT4/INT8 | GPU NVIDIA | Llama 3.2 Community |

La diferencia clave frente a las alternativas es el formato de cuantizacion y el hardware: este modelo solo es utilizable en silicio Tenstorrent, mientras que las variantes GGUF/AWQ se ejecutan en CPU y GPU convencionales. No se dispone de comparativas de rendimiento con esas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se ejecuta en hardware Tenstorrent Tensix con `tensix-runner`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni GPU NVIDIA/AMD en su formato empaquetado.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,0442 frente al original, con 1 caso de discrepancia en decodificacion greedy (31/32 mas empate); BFP8 reduce la divergencia a 0,0008 y coincide en 32/32.
- El primer arranque compila kernels y presenta mayor latencia; requiere `tensix-runner` v0.4.0 o superior y `tensix-kernels` rama v0.4.0.
- Idiomas limitados a en y ko segun las etiquetas; no se garantiza soporte de otros idiomas.
- Licencia Llama 3.2 Community License con Acceptable Use Policy: hay restricciones de uso comercial y de redistribucion que deben revisarse antes de produccion.
- Riesgo de alucinacion inherente al modelo base de 3B; no se han publicado evaluaciones de seguridad o sesgo en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- El modelo tiene 18 descargas y 0 likes en Hugging Face, lo que indica un nivel de validacion comunitario muy bajo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
