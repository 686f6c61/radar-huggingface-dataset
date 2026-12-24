# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

Gemma-4-26B-A4B Tenstorrent Tensix es una distribucion cuantizada y empaquetada del modelo multimodal google/gemma-4-26B-A4B, preparada por Xylolabs para ejecutarse sobre aceleradores NPU Tenstorrent de las generaciones Wormhole y Blackhole mediante la pila Tensix (tt-metal, TT-NN, tt-forge). El paquete no es un modelo nuevo: mantiene la arquitectura y los pesos del modelo base, pero los transforma a formatos de bloque de coma flotante (block floating point, BFP) optimizados para el hardware de Tenstorrent.

El problema que resuelve es la falta de soporte nativo eficiente para modelos de gran tamano en NPUs Tensix: en lugar de ejecutar el modelo en BF16 completo, Xylolabs aplica cuantizacion GPTQ a los bloques de atencion, MLP y expertos enrutados, obteniendo representaciones `bfloat4_b` y `bfloat8_b` con empaquetado especifico para los nucleos Tensix. El repositorio ocupa 44,0 GB e incluye dos variantes empaquetadas (17,926 GB en BFP4 y 30,168 GB en BFP8), con metricas de divergencia KL frente al modelo original sobre WikiText-2 y Wikipedia en coreano.

Es relevante porque habilita inferencia de un modelo MoE multimodal de 26B parametros en hardware alternativo a NVIDIA, con datos publicados de rendimiento (89,28 tokens/s de generacion en una sola placa Blackhole p300c) y sin necesidad de reimplementar el modelo desde cero gracias a `tensix-runner`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de google/gemma-4-26B-A4B (transformer con expertos enrutados); detalles de capas y atencion no disponibles |
| Parametros totales | 26B (segun nombre del modelo base) |
| Parametros activos | 4B (segun sufijo A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `bfloat4_b` (bloques de atencion, MLP y expertos enrutados; resto BF16) y `bfloat8_b` (mismos bloques; resto BF16), ambos empaquetados con GPTQ |
| Idiomas soportados | no disponible (la evaluacion KL usa WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetado en carpetas `bfp4-packed/` y `bfp8-packed/`; desempaquetable a BF16 |

## Arquitectura y entrenamiento

La ficha corresponde a un artefacto de cuantizacion, no a un entrenamiento nuevo. El modelo subyacente es google/gemma-4-26B-A4B, una mezcla de expertos (MoE) multimodal de 26B parametros totales con 4B activos por token; los detalles exactos de capas, funcion de activacion, mecanismo de atencion y composicion del dataset de preentrenamiento no estan disponibles en la informacion proporcionada. Tampoco se documenta si el modelo base empleo RLHF, DPO u otra etapa de alineamiento.

La innovacion tecnica del paquete es el algoritmo de cuantizacion BFP con GPTQ de Xylolabs (`tensix-bfp-gptq`): se representan los pesos en bloques de 4 u 8 bits con exponente compartido (`bfloat4_b` y `bfloat8_b`), formato nativo de los nucleos Tensix. Los pesos se almacenan empaquetados y se desempaquetan en tiempo de ejecucion con los kernels de `tensix-kernels`; el repositorio referencia TT-NN 0.83.0 y una coincidencia de decodificacion voraz de 32/32 tokens frente a transformers en todas las filas evaluadas, con PCC por capa >= 0,999977. La divergencia KL media frente al modelo original es de 0,04541 para BFP4 y 0,00268 para BFP8, calculada sobre 8.184 posiciones.

## Capacidades

- Generacion de texto multimodal anotada como pipeline `image-text-to-text`: `tensix-runner` v0.2.0 o posterior soporta ejecucion con entrada de imagen y texto (`--image`) en Blackhole.
- Razonamiento y generacion de lenguaje heredados del modelo base google/gemma-4-26B-A4B; no hay descripcion detallada de capacidades concretas en la ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no documentadas como lista cerrada; la evaluacion de calidad incluye texto en ingles y coreano.
- Decodificacion de tokens en modo voraz con salida equivalente al modelo en transformers (32/32 coincidencias).
- Compatibilidad con paralelismo tensorial (TP2, TP4) en Blackhole.

## Casos de uso

- Inferencia en servidores con NPU Tenstorrent: desplegar un MoE multimodal de 26B en TT-QuietBox 2 (Blackhole) sin GPU NVIDIA, usando `bfp4-packed` para un consumo de 62,4 W en una placa y 112,5 W en dos placas.
- Servicios de baja potencia: con 0,612 J/token en configuracion de una placa y 101,85 tokens/s en regimen estable, el paquete encaja en despliegues con restricciones energeticas donde el coste por token es el criterio principal.
- Escalado de throughput por paralelismo tensorial: activando TP2 o TP4 en Blackhole se alcanzan 122,14 y 123,21 tokens/s en regimen estable, util en entornos de alto volumen con presupuesto de varios chips.
- Tareas de comprension imagen-texto: el soporte `--image` en `tensix-runner` permite analisis de imagenes acompanadas de instrucciones textuales en el mismo hardware.
- Investigacion sobre cuantizacion en formatos alternativos: comparar BFP4 (17,926 GB empaquetados, KL 0,04541) frente a BFP8 (30,168 GB, KL 0,00268) para caracterizar el compromiso entre huella de memoria y fidelidad.
- Desempaquetado a BF16 como puente: el repositorio se puede convertir a BF16 y utilizarse como checkpoint de referencia para validar percepcion por capa (PCC >= 0,999977) frente a los kernels Tensix.
- Evaluacion comparativa de precision numerica: los datos de KL sobre WikiText-2 y Wikipedia en coreano sirven como base reproducible para medir el impacto de la cuantizacion antes de migrar aplicaciones a NPU.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, lote 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Estable (tokens/s) | W | J/token |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.519,67 | 89,28 | 80,54 | 101,85 | 62,4 | 0,612 |
| `bfp4-packed/` | 2 (TP2) | 3.098,96 | 103,71 | 98,58 | 122,14 | 112,5 | 0,921 |
| `bfp4-packed/` | 4 (TP4) | 3.338,33 | 105,24 | 99,80 | 123,21 | 199,6 | 1,620 |
| `bfp8-packed/` | 2 (TP2) | 2.639,21 | 87,51 | 83,47 | 101,87 | 120,4 | 1,181 |

Calidad de la cuantizacion (media KL frente al modelo base, 8.184 posiciones sobre WikiText-2 test y Wikipedia en coreano, texto plano):

| Carpeta | Fortmato | Tamano empaquetado (GB) | Media KL |
|---|---|---:|---:|
| `bfp4-packed/` | `bfloat4_b` en atencion, MLP y expertos enrutados; resto `bf16` | 17,926 | 0,04541 |
| `bfp8-packed/` | `bfloat8_b` en atencion, MLP y expertos enrutados; resto `bf16` | 30,168 | 0,00268 |

Comparativa frente a transformers: coincidencia de 32/32 tokens en decodificacion voraz en todas las filas, con PCC por capa >= 0,999977. Medidas tomadas con `tensix-runner` (codigo fuente de 2026-12-15 a 2026-12-18), `tensix-kernels` (2026-12-14 a 2026-12-17) y TT-NN 0.83.0. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K o equivalentes) en la informacion disponible.

## Requisitos de hardware

- Memoria de los pesos empaquetados: 17,926 GB en `bfp4-packed/` y 30,168 GB en `bfp8-packed/`; el repositorio completo ocupa 44,0 GB.
- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole; las mediciones publicadas corresponden a Blackhole en TT-QuietBox 2 con placa p300c de 180 W.
- No hay compatibilidad documentada con GPU NVIDIA o AMD ni con GPU de consumo: el formato `bfloat4_b`/`bfloat8_b` es especifico de Tensix y los kernels son de tt-metal/TT-NN.
- Escalado: 1, 2 (TP2) y 4 (TP4) chips; el BFP4 escala de 89,28 a 103,71 y 105,24 tokens/s en tg128, mientras BFP8 solo se reporta en TP2.
- Consumo: 62,4 W (1 chip BFP4), 112,5 W (2 chips BFP4), 199,6 W (4 chips BFP4) y 120,4 W (2 chips BFP8).
- Software de despliegue: `tensix-runner` (v0.2.0 o superior para entradas de imagen) y `tensix-kernels` como kernels de ejecucion; TT-NN 0.83.0. No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Desempaquetado alternativo: `tensix-bfp-gptq` permite convertir a BF16 para inspeccion o uso con otras pilas, sin cifras de rendimiento publicadas para ese formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (BFP4) | 26B totales, 4B activos | no disponible | Apache 2.0 | NPU Tenstorrent Wormhole/Blackhole | 89,28 tokens/s tg128 en 1 placa Blackhole; KL 0,04541 |
| Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix (BFP8) | 26B totales, 4B activos | no disponible | Apache 2.0 | NPU Tenstorrent Wormhole/Blackhole | 87,51 tokens/s tg128 en 2 placas Blackhole; KL 0,00268 |
| google/gemma-4-26B-A4B (modelo base) | 26B totales, 4B activos | no disponible | Apache 2.0 | GPU/CPU generica | no disponible |
| Alternativas de cuantizacion GGUF/int8 para el mismo modelo base | 26B totales, 4B activos | no disponible | Apache 2.0 | GPU/CPU | no disponible |

La comparativa se limita al modelo base y a las dos variantes empaquetadas; no se dispone de datos de otros modelos del mismo tamano o de cuantizaciones alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estrecha de hardware: los pesos estan empaquetados en `bfloat4_b`/`bfloat8_b` para nucleos Tensix y requieren `tensix-runner` y `tensix-kernels`; no se pueden cargar directamente en vLLM, llama.cpp u Ollama sin desempaquetar previamente a BF16.
- Perdida de calidad en BFP4: la media KL de 0,04541 es unas 17 veces mayor que la de BFP8 (0,00268); para aplicaciones sensibles a fidelidad conviene BFP8 a costa de 30,168 GB y mayor consumo (120,4 W frente a 112,5 W en TP2).
- Las metricas de calidad se calcularon solo sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano en texto plano; no cubren codigo, matematicas, vision ni otros idiomas.
- El rendimiento publicado se midio en lote 1 y decodificacion trazada sin MTP; no hay datos de latencia con batching ni de contexto largo.
- El modelo base es multimodal pero las cifras de rendimiento son de tarea texto; el soporte de imagen depende de `tensix-runner` v0.2.0 o superior y no tiene rendimiento medido.
- Licencia Apache 2.0 heredada del modelo base, con modificaciones documentadas en el fichero `NOTICE`; antes de uso comercial conviene revisar tambien la licencia del checkpoint google/gemma-4-26B-A4B original.
- Riesgo de alucinacion del modelo base: no se documentan evaluaciones de factualidad ni de seguridad en la ficha.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Repositorio con 48 descargas y 1 like en el momento de la consulta; el soporte y la cadena de mantenimiento son limitados.
- La documentacion no especifica la longitud de contexto ni la lista de idiomas soportados del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-tenstorrent-tensix/
- Runner de ejecucion: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Herramienta de cuantizacion y desempaquetado BFP: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks (BENCHMARKS.md dentro del repositorio): https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
