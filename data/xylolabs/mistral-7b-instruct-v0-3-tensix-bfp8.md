# Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8

## Resumen

Mistral-7B-Instruct-v0.3-Tensix-BFP8 es una version cuantizada y empaquetada del modelo Mistral-7B-Instruct-v0.3 de Mistral AI, publicada por Xylolabs y optimizada para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El modelo conserva la arquitectura y los pesos base de Mistral 7B Instruct v0.3, pero las capas de atencion y MLP se almacenan en formato block-floating-point `bfloat8_b` (BFP8), mientras que el resto de tensores permanecen en `bf16`.

El objetivo del empaquetado es habilitar inferencia de texto de un modelo de 7.000 millones de parametros sobre hardware Tensix con un consumo energetico y una huella de memoria reducidos: el directorio `bfp8-packed/` ocupa 7,956 GB frente a los aproximadamente 14 GB del modelo en BF16. La cuantizacion BFP8 mantiene una divergencia muy baja respecto al modelo original (KL media de 0,00070 sobre 16.288 posiciones en ingles y coreano), lo que lo hace adecuado para despliegues en produccion donde la fidelidad de generacion es critica.

El modelo esta orientado a desarrolladores que despliegan LLMs sobre NPUs de Tenstorrent (por ejemplo, TT-QuietBox 2 con chips Blackhole p300c) y necesitan un checkpoint listo para el runtime `tensix-runner`. Su relevancia actual radica en que ofrece una alternativa de inferencia de bajo consumo (entre 86,3 W y 245,5 W segun configuracion, con 1,605-2,165 J/token en BFP8) frente a GPUs convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Mistral-7B-Instruct-v0.3) con pesos empaquetados en block-floating-point para Tensix |
| Parametros totales | 7B (heredados del modelo base Mistral-7B-Instruct-v0.3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base soporta 32.768 tokens) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y MLP, resto en `bf16`); tambien se distribuye una variante BFP4 (`bfloat4_b`) en `bfp4-packed/` |
| Idiomas soportados | No disponibles de forma explicita; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 (coincide con el modelo base) |
| Formato de pesos | Safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; convertibles a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base Mistral-7B-Instruct-v0.3, un transformer decoder-only denso de 7.000 millones de parametros con atencion de ventana deslizante y RoPE. Xylolabs no ha reentrenado el modelo: aplica una tecnica de cuantizacion GPTQ con representacion block-floating-point (`bfloat8_b`) sobre las matrices de atencion y MLP, manteniendo el resto de tensores en `bf16`. El empaquetado esta disenado especificamente para el formato nativo de los cores Tensix de Tenstorrent, de modo que el runtime `tensix-runner` pueda cargar los pesos sin reordenaciones costosas en tiempo de ejecucion.

La evaluacion de fidelidad reportada por el autor mide la divergencia KL entre la salida del modelo cuantizado y el modelo original en 16.288 posiciones, combinando WikiText-2 (ingles) y Wikipedia en coreano, con y sin plantilla de chat. Para BFP8 la KL media es 0,00070, un valor muy bajo que indica una degradacion practicamente despreciable; para BFP4 sube a 0,03221. No se dispone de informacion sobre el proceso de entrenamiento original del modelo base (composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto en ingles y otros idiomas, con soporte de plantilla de chat Instruct.
- Razonamiento y respuesta a instrucciones, heredados de Mistral-7B-Instruct-v0.3.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` y kernels `tensix-kernels`.
- Decodificacion trazada (traced decode) con batch 1 en el runtime de referencia; MTP desactivado en las mediciones publicadas.
- Soporte de despliegue multi-chip con paralelismo de tensor (TP2 y TP4) en Blackhole.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling ni modo de razonamiento explicito (etiquetas think), aunque el modelo base podria heredar algunas de ellas.

## Casos de uso

- Inferencia de bajo consumo en edge y equipos de sobremesa con NPU Tenstorrent: el checkpoint BFP8 permite ejecutar Mistral 7B en un TT-QuietBox 2 con un consumo de 86,3 W (1 chip) a 245,5 W (4 chips), adecuado para entornos donde la eficiencia energetica es prioritaria.
- Servicio de generacion de texto en produccion sobre Blackhole: con 2 chips en BFP8 se alcanzan 90,87 tokens/s en tg128 y 94,42 tokens/s en regimen estable, suficiente para asistentes conversacionales de baja concurrencia con batch 1.
- Evaluacion comparativa de hardware NPU frente a GPU: las metricas publicadas (pp512, tg128, d4096, J/tok) permiten comparar directamente el rendimiento de Tensix con alternativas CUDA en tareas de generacion de texto.
- Prototipado de pipelines de cuantizacion block-floating-point: el repositorio `tensix-bfp-gptq` permite desempaquetar a BF16 y estudiar el efecto de BFP8/BFP4 sobre la calidad de generacion en un modelo de referencia conocido.
- Despliegue multilingue en ingles y coreano: la evaluacion KL cubre ambos idiomas, por lo que el modelo es razonablemente fiable para aplicaciones en esos idiomas, aunque no se documenta un soporte multilingue exhaustivo.
- Integracion en flujos de investigacion sobre aceleradores abiertos: al estar bajo Apache 2.0 y ser un proyecto comunitario independiente, puede usarse como base para experimentos con kernels Tensix personalizados o para validar nuevas tecnicas de cuantizacion.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de 180 W por placa, batch 1, decodificacion trazada sin MTP):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.276,13 | 72,07 | 69,33 | 82,47 | 82,0 | 0,995 |
| `bfp4-packed/` | 2 | 5.706,69 | 125,54 | 108,36 | 133,62 | 149,3 | 1,118 |
| `bfp4-packed/` | 4 | 8.029,99 | 124,11 | 119,51 | 126,84 | 208,0 | 1,640 |
| `bfp8-packed/` | 1 | 2.160,43 | 43,47 | 38,73 | 53,81 | 86,3 | 1,605 |
| `bfp8-packed/` | 2 | 5.006,02 | 90,87 | 81,31 | 94,42 | 149,6 | 1,584 |
| `bfp8-packed/` | 4 | 7.260,29 | 107,32 | 96,91 | 113,42 | 245,5 | 2,165 |

Fidelidad respecto al modelo base (KL media sobre 16.288 posiciones en ingles y coreano):

| Formato | Tamano empaquetado (GB) | KL media |
|---|---:|---:|
| BFP4 (`bfp4-packed/`) | 4,466 | 0,03221 |
| BFP8 (`bfp8-packed/`) | 7,956 | 0,00070 |

La coincidencia greedy-32 con `transformers` es de 31/32 en 1 chip BFP4 y de 32/32 en 2 chips BFP4 y en 1, 2 y 4 chips BFP8.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole (la tabla de rendimiento usa Blackhole p300c en TT-QuietBox 2).
- VRAM estimada: no aplica en el sentido tradicional de GPU; el checkpoint BFP8 empaquetado ocupa 7,956 GB en disco y el BFP4 4,466 GB, que deben caber en la memoria del sistema/NPU.
- GPU recomendadas: no disponible; el modelo esta orientado exclusivamente a NPUs Tensix.
- Compatibilidad con GPU de consumo: no disponible; no se documenta ejecucion en RTX 4090 u otras GPUs convencionales.
- Opciones de despliegue: `tensix-runner` (runtime de Xylolabs) con `tensix-kernels` sobre TT-NN 0.83.0; conversion a BF16 con `tensix-bfp-gptq` para su uso con `transformers`.
- Latencia y throughput: en Blackhole p300c con 1 chip, 43,47 tokens/s en tg128 para BFP8 y 72,07 tokens/s para BFP4; con 2 chips, 90,87 y 125,54 tokens/s respectivamente. Consumo entre 82,0 W y 245,5 W segun configuracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Mistral-7B-Instruct-v0.3-Tensix-BFP8 (este) | 7B | No disponible | Safetensors BFP8/BFP4 para Tensix | Apache 2.0 | Hugging Face, 49 descargas |
| Mistral-7B-Instruct-v0.3 (base) | 7B | 32.768 | Safetensors BF16 | Apache 2.0 | Hugging Face |
| Mistral-7B-Instruct-v0.3-Tensix-BFP4 | 7B | No disponible | Safetensors BFP4 para Tensix | Apache 2.0 | Mismo repositorio (`bfp4-packed/`) |
| Mistral-7B-Instruct-v0.3 cuantizado en GGUF (comunidad) | 7B | 32.768 | GGUF Q4/Q5/Q8 | Apache 2.0 | Hugging Face |

La comparativa con modelos de otros ecosistemas cuantizados (por ejemplo, versiones GGUF para llama.cpp o AWQ/GPTQ para GPU) no esta documentada en la informacion proporcionada; el punto diferencial de este checkpoint es su empaquetado nativo para Tensix, no una mejora de calidad frente al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al derivar del modelo base, hereda los sesgos de Mistral-7B-Instruct-v0.3.
- Riesgo de alucinacion: no evaluado en la informacion disponible; la cuantizacion BFP8 introduce una divergencia minima (KL 0,00070), pero el comportamiento en tareas abiertas no se ha medido.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en el repositorio; la evaluacion de fidelidad solo cubre ingles y coreano.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, siempre que se respeten las obligaciones de atribucion y el archivo `NOTICE` con las modificaciones.
- Caveat de produccion: el proyecto es comunitario e independiente, no esta afiliado ni respaldado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Dependencia de hardware especifico: el checkpoint esta empaquetado para NPUs Tensix y requiere `tensix-runner` y `tensix-kernels`; no es directamente ejecutable en GPUs sin desempaquetar a BF16.
- La variante BFP4 reduce el tamano a 4,466 GB pero eleva la KL a 0,03221, lo que puede degradar la calidad en tareas sensibles.
- El numero de descargas (49) y likes (0) indica un modelo poco adoptado, con soporte comunitario limitado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-Instruct-v0.3-Tensix-BFP8
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.3
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-7b-instruct-v0.3-tenstorrent-tensix/
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
