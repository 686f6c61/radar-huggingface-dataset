# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs como proyecto comunitario independiente. Su proposito no es ofrecer un modelo nuevo, sino adaptar los pesos del Nemotron 3.5 Lightning a las NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante bloques de coma flotante empaquetados en el formato `bfp4-packed/`, con expertos enrutados en `bfloat4_b` y atencion, Mamba-2 y experto compartido en `bfloat8_b`.

El modelo conserva la arquitectura hibrida del original (atencion y capas Mamba-2, con mezcla de expertos de 30.000 millones de parametros totales y 3.000 millones activos segun el identificador), y se distribuye en 19,554 GB empaquetados, con una divergencia media de KL de 0,0377 frente a la referencia BF16 medida sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano. Es relevante para quienes despliegan inferencia en hardware de Tenstorrent: el repositorio incluye metricas de rendimiento en Blackhole (TT-QuietBox 2) con 1, 2 y 4 chips.

La licencia OpenMDW-1.1 coincide con la del modelo base, y los scripts auxiliares se publican bajo Apache 2.0. Se trata de una cuantizacion especializada, no de un checkpoint generico para GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas Mamba-2 y mezcla de expertos (MoE) |
| Parametros totales | 30B (segun identificador del modelo; recuento no verificado) |
| Parametros activos | 3B (segun identificador del modelo; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 empaquetado: expertos enrutados en `bfloat4_b`, atencion, Mamba-2 y experto compartido en `bfloat8_b`, resto en `bf16`/`fp32` |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 (scripts auxiliares Apache 2.0) |
| Formato de pesos | safetensors empaquetados como tiles Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint BF16 de NVIDIA, no un entrenamiento nuevo. La arquitectura subyacente combina atencion con capas Mamba-2 y una mezcla de expertos con 30B parametros totales y 3B activos, lo que reduce el coste computacional por token frente a un denso equivalente. La cuantizacion aplica bloques de coma flotante (`bfloat4_b` y `bfloat8_b`) selectivamente: los expertos enrutados, que dominan el peso del modelo, se comprimen a 4 bits, mientras que las componentes mas sensibles (atencion, Mamba-2 y experto compartido) se mantienen en 8 bits y el resto en BF16/FP32.

Los pesos se empaquetan como tiles Tensix para ejecutarse en `tt-metal`/`ttnn`/`tt-forge` sobre Wormhole y Blackhole. La calibracion se evaluo con una divergencia media de KL de 0,0377 sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano; la model card advierte de que el valor 0,0328 publicado antes del 22 de diciembre de 2026 se midio contra una referencia BF16 con un paso temporal minimo de Mamba de 0,001 que el modelo oficial no utiliza. La correspondencia greedy-32 con transformers alcanza 31+1/32 en 1 chip y 30+2/32 en TP2 y TP4, con un PCC minimo por capa de 0,999979.

## Capacidades

- Generacion de texto en seis idiomas: ingles, espanol, frances, aleman, italiano y japones.
- Arquitectura MoE con 3B parametros activos, orientada a inferencia de bajo coste por token.
- Capas Mamba-2 para modelado de secuencias largas junto a atencion clasica.
- Capacidad de razonamiento y generacion de codigo heredada del modelo base (sin evaluacion especifica en esta cuantizacion).
- No se documentan soporte de tool calling, function calling, agentes ni modo de pensamiento en la informacion disponible.
- No se documentan capacidades de vision ni audio.
- Ejecucion especifica en NPU Tensix (Wormhole, Blackhole) mediante `tensix-runner` y `tensix-kernels`.

## Casos de uso

- Inferencia en NPU Tenstorrent: despliegue del modelo en Wormhole o Blackhole usando `tensix-runner` con los tiles empaquetados, evitando GPU convencionales.
- Servicio de generacion de texto multilingue en produccion: el soporte de seis idiomas permite atender consultas en ingles, espanol, frances, aleman, italiano y japones con un unico checkpoint.
- Despliegue en equipos TT-QuietBox 2: la model card reporta 91,09 tok/s en 1 chip y 130,11 tok/s en 4 chips para `tg128`, lo que permite dimensionar capacidad de atencion al cliente o generacion de contenido segun el numero de chips.
- Evaluacion de cuantizacion BFP4: util como referencia para medir el impacto de bloques de coma flotante de 4 y 8 bits frente a BF16 en modelos MoE hibridos.
- Prototipado en entornos de bajo consumo: 67,4 W y 0,690 J/tok en un chip Blackhole p300c lo hacen adecuado para pruebas de eficiencia energetica.
- Generacion de codigo y asistencia tecnica: hereda las capacidades del Nemotron 3.5 Lightning base, aunque sin benchmarks propios publicados en esta ficha.
- Investigacion en formatos de pesos para aceleradores: el repositorio sirve como ejemplo reproducible de empaquetado de tiles Tensix y desempaquetado a BF16 con `tensix-bfp-gptq`.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c a 180 W TDP, batch 1, decodificacion trazada sin MTP):

| Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Potencia (W) | J/tok |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 854,89 | 91,09 | 89,80 | 97,74 | 67,4 | 0,690 |
| 2 | 1.022,35 | 110,59 | 110,94 | 116,21 | 113,5 | 0,977 |
| 4 | 1.071,31 | 130,11 | 128,05 | 144,01 | 199,9 | 1,388 |

Fidelidad de la cuantizacion: KL media de 0,0377 sobre 8.188 posiciones (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, familias Wormhole y Blackhole (probado en Blackhole p300c y TT-QuietBox 2).
- Tamano del repositorio: 19,6 GB; carpeta `bfp4-packed/` de 19,554 GB empaquetados.
- No se documenta ejecucion en GPU NVIDIA/AMD ni en CPU; el formato de tiles Tensix no es un GGUF ni un safetensors estandar de transformers.
- Despliegue: `tensix-runner` con `tensix-kernels` sobre TT-NN 0.83.0. Desempaquetado a BF16 con `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`).
- Throughput reportado: hasta 144,01 tok/s en modo Steady con 4 chips y 130,11 tok/s en `tg128`; 91,09 tok/s en un solo chip.
- Eficiencia: 0,690 J/tok con 1 chip, 0,977 J/tok con 2 y 1,388 J/tok con 4.
- No se dispone de estimaciones de VRAM para GPU porque el artefacto esta orientado exclusivamente a Tensix.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 Tensix) | 30B totales / 3B activos | no disponible | Tiles Tensix empaquetados | openmdw-1.1 | Hugging Face, 36 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B / 3B | no disponible | BF16 | openmdw-1.1 | Hugging Face (modelo base) |
| Cuantizaciones GGUF de Nemotron 3.5 Lightning | 30B / 3B | no disponible | GGUF | openmdw-1.1 | no disponible en la informacion proporcionada |

La comparativa se limita al modelo base y a formatos derivados; no se dispone de datos de rendimiento de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad: KL media de 0,0377 frente a BF16, con posibles degradaciones en tareas sensibles no evaluadas.
- El artefacto solo es ejecutable en NPU Tensix; no es portable a GPU, CPU ni a `llama.cpp`/`vLLM` sin desempaquetar a BF16.
- El recuento de parametros del identificador no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan sesgos, riesgos de alucinacion ni evaluaciones de seguridad especificas de esta cuantizacion.
- La longitud de contexto no esta indicada; no debe asumirse un valor concreto para produccion.
- Licencia OpenMDW-1.1: deben revisarse sus terminos antes de uso comercial; los scripts auxiliares van bajo Apache 2.0.
- Proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- La model card corrige un valor de KL publicado anteriormente (0,0328 frente a 0,0377); conviene usar la cifra actualizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/nvidia-nemotron-3.5-lightning-30b-a3b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE y CODE_LICENSE en el repositorio de Hugging Face
