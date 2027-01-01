# Xylolabs/clef-flash-Tensix-BFP4

## Resumen

Clef-Flash-Tensix-BFP4 es una version cuantizada del modelo base Cloudflare/clef-flash, publicada por Xylolabs para su ejecucion sobre aceleradores Tenstorrent Tensix (arquitectura Blackhole). La cuantizacion se realiza mediante formatos de bloque en coma flotante (`bfloat4_b`) almacenados como tiles Tensix en la carpeta `bfp4-packed/`, con las matrices de atencion, DeltaNet y MLP en BFP4 y el resto de tensores en BF16. El repositorio ocupa 9,14 GB y se distribuye con licencia Apache 2.0.

El modelo esta orientado a tareas de clasificacion de texto y toma de decisiones sobre opciones etiquetadas (decision-model), con soporte de ingles y coreano. Su relevancia actual reside en que demuestra una ruta de despliegue de bajo coste energetico y alto rendimiento sobre hardware Tenstorrent: segun las mediciones del autor, con cuatro chips Blackhole alcanza 5.112,71 tok/s en prefill (pp512) y 131,99 tok/s en decodificacion sostenida con un consumo de 236,9 W, y mantiene una divergencia media KL frente a BF16 de 0,00846. La integracion se realiza a traves de `tensix-runner` y kernels de `tensix-kernels`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet (hibrida: atencion, DeltaNet y MLP) |
| Parametros totales | no disponible (el recuento publicado por HF no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en tiles Tensix) para atencion, DeltaNet y MLP; BF16 para el resto de tensores |
| Idiomas soportados | en, ko |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles Tensix empaquetados en `bfp4-packed/`); unico formato publicado |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer hibrido que combina capas de atencion, capas DeltaNet y bloques MLP. La variante publicada por Xylolabs aplica cuantizacion de bloque en coma flotante a 4 bits (`bfloat4_b`) sobre las matrices de atencion, DeltaNet y MLP, manteniendo en BF16 los tensores restantes; los pesos se almacenan en formato de tiles Tensix para ejecucion directa con `tensix-runner` y kernels de `tensix-kernels` version 0.4.0 o posterior. Las capas 0, 16 y 31 alcanzan una correlacion Pearson coseno (PCC) igual o superior a 0,999951 respecto al original, y la decodificacion greedy coincide con Transformers en 32 de 32 token con un chip, y 31 mas 1 de 32 con dos y cuatro chips.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre tecnicas de alineacion (RLHF, DPO) en la informacion proporcionada. La ficha de cuantizacion reporta una divergencia media KL de 0,00846 frente a BF16, medida sobre 44 registros, 55 preguntas y 40 preguntas etiquetadas, con longitudes entre 152 y 16.384 token.

## Capacidades

- Generacion de texto y clasificacion de texto (pipeline declarado: `text-classification`).
- Toma de decisiones sobre opciones etiquetadas, con evaluacion de distribuciones de probabilidad sobre opciones permitidas.
- Razonamiento de un paso orientado a seleccion de respuesta correcta en conjuntos de preguntas etiquetadas.
- Multilingue limitado a ingles y coreano.
- Ejecucion optimizada en aceleradores Tenstorrent mediante `tensix-runner`, con soporte de trazado de ejecucion (`--trace`) y decodificacion especulativa desactivada (MTP off) en las mediciones publicadas.
- Despliegue multi-chip con tensor parallelism de 2 y 4 chips (TP2 y TP4).
- Soporte de codigo y otras capacidades del modelo base: no disponible.

## Casos de uso

- Clasificacion de texto en produccion sobre hardware Tenstorrent: el modelo resuelve tareas de clasificacion con un pipeline declarado `text-classification` y puede desplegarse en TT-QuietBox 2 con throughput sostenido de 64 tok/s por chip.
- Sistemas de decision con opciones etiquetadas: la evaluacion por divergencia KL sobre distribuciones de opciones permitidas indica idoneidad para tareas de seleccion entre alternativas (enrutamiento, moderacion, etiquetado de intenciones).
- Atencion al cliente en ingles y coreano: las dos lenguas soportadas permiten desplegar un clasificador de intenciones o enrutador de tickets sin infraestructura GPU dedicada.
- Despliegue con restricciones energeticas: un solo chip Blackhole a 69,9 W ofrece 60,01 tok/s en decodificacion, adecuado para entornos con presupuesto de potencia ajustado.
- Procesamiento por lotes de media a larga longitud: el prefill pp512 de 3.032,29 tok/s por chip y la estabilidad de tg128 a d=4096 (59,52 tok/s) permiten procesar documentos de hasta 16.384 token con degradacion minima.
- Investigacion en cuantizacion: la disponibilidad de KL frente a BF16 y PCC por capa permite usar el modelo como referencia reproducible para estudiar el efecto de formatos de bloque de 4 bits.
- Evaluacion de portabilidad de modelos a hardware no-GPU: sirve como caso practico de migracion de pesos Cloudflare/clef-flash a tiles Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. ExistEN mediciones de fidelidad y rendimiento sobre Tenstorrent Blackhole `p300c` (180 W TDP, relojes de fabrica, batch 1, decodificacion trazada, MTP desactivado, `ttnn 0.83.0`):

| Metrica | 1 chip | 2 chips (TP2) | 4 chips (TP4) |
|---|---:|---:|---:|
| pp512 (tok/s) | 3.032,29 | 4.326,19 | 5.112,71 |
| tg128 d=0 (tok/s) | 60,01 | 88,19 | 118,95 |
| tg128 d=4096 (tok/s) | 59,52 | 86,32 | 109,09 |
| Decodificacion sostenida (tok/s) | 64,13 | 94,83 | 131,99 |
| Potencia (W) | 69,9 | 134,1 | 236,9 |
| Energia (J/tok) | 1,090 | 1,414 | 1,794 |

| Metrica de fidelidad | Valor |
|---|---|
| KL medio frente a BF16 | 0,00846 |
| PCC en capas 0, 16 y 31 | >= 0,999951 |
| Coincidencia greedy con Transformers | 32/32 (1 chip); 31+1/32 (2 y 4 chips) |

## Requisitos de hardware

- Hardware objetivo: Tenstorrent Blackhole (`p300c`), con configuraciones de 1, 2 y 4 chips (TT-QuietBox 2).
- VRAM estimada para GPU convencional: no disponible; el modelo se publica exclusivamente en formato de tiles Tensix y no como checkpoint BF16 desplegable directamente.
- Tamano empaquetado del repositorio: 9,14 GB (`bfp4-packed/`).
- GPU recomendadas: no aplica; para ejecucion en GPU seria necesario desempaquetar los tiles a BF16 con `python -m tensix_bfp.packed unpack` y reconstruir el checkpoint.
- Opciones de despliegue: `tensix-runner` (v0.4.0 o posterior) con `tensix-kernels` (rama v0.4.0); tambien via `oTensix` con nombre corto `clef-flash:9b`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- NOTA: la primera ejecucion compila los kernels, por lo que la latencia inicial es mayor.
- Latencia y throughput: 3.032,29 tok/s en pp512 con 1 chip; 60,01 tok/s en tg128 con 1 chip; 131,99 tok/s en decodificacion sostenida con 4 chips y 236,9 W.

## Comparativa con modelos similares

| Modelo | Formato/hardware | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/clef-flash-Tensix-BFP4 | BFP4 en tiles Tensix (Blackhole) | no disponible | Apache 2.0 | 9,14 GB, 18 descargas |
| Cloudflare/clef-flash (base) | BF16 (original) | no disponible | Apache 2.0 | Upstream del modelo |
| Xylolabs/clef-flash-Tenstorrent-Tensix | Tiles Tensix (variante original citada en la card) | no disponible | Apache 2.0 | Referenciada en la model card |
| Otros modelos comparables de clasificacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo soporta ingles y coreano; no se garantiza calidad en castellano ni en otras lenguas.
- La ficha declara el pipeline `text-classification`, pero los ejemplos de arranque usan generacion libre ("What is the capital of France?"); conviene verificar el comportamiento real en tareas abiertas frente a la evaluacion de opciones.
- Al estar cuantizado a 4 bits, existe degradacion probabilistica frente al modelo BF16 (KL medio 0,00846); en tareas sensibles a la calibracion de probabilidades conviene medir con datos propios.
- La ejecucion requiere hardware Tenstorrent Blackhole y la cadena `tensix-runner` + `tensix-kernels`; no hay vias de despliegue documentadas sobre GPU, vLLM, llama.cpp u Ollama.
- La coincidencia greedy con Transformers no es total en configuraciones multi-chip (31+1/32 en 2 y 4 chips), lo que puede producir divergencias de salida entre topologias.
- Riesgo de alucinacion en generacion abierta: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial; se requiere citar Cloudflare/clef-flash y respetar `LICENSE`, `NOTICE` y `CODE_LICENSE`.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tensix-BFP4
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/clef-flash-tenstorrent-tensix/
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- oTensix: https://github.com/XylolabsInc/oTensix
