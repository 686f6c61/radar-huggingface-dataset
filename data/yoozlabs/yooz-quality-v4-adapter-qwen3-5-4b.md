# YoozLabs/Yooz-Quality-v4-Adapter-Qwen3.5-4B

## Resumen

Yooz-Quality-v4-Adapter-Qwen3.5-4B, tambien identificado como `nava-touchup`, es un adaptador LoRA en precision BF16 desarrollado por YoozLabs para la funcionalidad "Nava AI Touch-Up", orientada a la limpieza de texto procedente de dictado por voz. El adaptador se monta en tiempo de ejecucion sobre el modelo base cuantizado `YoozLabs/Qwen3.5-4B-qat-lean-4bit-mlx`, un Qwen3.5 de 4B parametros en formato MLX de 4 bits, y se distribuye como un fichero `adapters.safetensors` con 248 tensores BF16 junto a su `adapter_config.json`.

La propuesta tecnica destaca por su eficiencia: un unico modelo base de 4 bits (2,37 GB) se carga una sola vez y se comparte entre los modos `vanilla` (bypass), `nava-touchup` y `nava-structure` mediante intercambio de pesos LoRA en tiempo de ejecucion con un coste de aproximadamente 0,02 ms por cambio. En Apple M4 Pro, la version `-O` alcanza 58,94 tok/s con 2.406 MB residentes, lo que supone unos 968 MB menos que el modelo fusionado de 6 bits anterior (57,89 tok/s, 3.374 MB).

El adaptador es relevante para desarrolladores que despliegan pipelines de dictado por voz en hardware Apple (MLX) y necesitan limpiar, puntuar y estructurar transcripciones sin cargar modelos adicionales ni duplicar memoria. Su licencia Apache 2.0 facilita la integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank=8, scale=20.0) sobre transformer Qwen3.5 de 4B |
| Parametros totales | Modelo base de 4B; adaptador ~15,5 MiB (248 tensores BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Base en 4 bits (QAT lean 4-bit MLX); adaptador en BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador); MLX (modelo base) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 8 con escala 20,0 sobre las 16 capas superiores del modelo base (L16..L31), afectando a 124 modulos lineales. El modelo base es un Qwen3.5 de 4B parametros cuantizado a 4 bits mediante QAT (quantization-aware training) en formato MLX, con un peso de 2,37 GB. La arquitectura subyacente es un transformer decoder-only, aunque la model card no detalla configuracion de atencion, cabezas ni dimensiones internas.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica principal es el intercambio en caliente de adaptadores LoRA sobre un unico base compartido, lo que permite alternar entre modos de limpieza de texto sin recargar pesos y con un sobrecoste de memoria minimo. El adaptador esta especializado en tareas de limpieza de texto para dictado por voz (`voice-dictation`, `text-cleanup`).

## Capacidades

- Limpieza de texto procedente de dictado por voz: correccion de puntuacion, mayusculas y artefactos de transcripcion.
- Modo `nava-touchup`: pulido de texto dictado.
- Modo `nava-structure`: estructuracion del texto dictado.
- Modo `vanilla`: bypass del adaptador sobre el mismo base.
- Intercambio en tiempo de ejecucion de adaptadores LoRA (0,02 ms por cambio).
- Inferencia optimizada en Apple Silicon via MLX.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Limpieza de transcripciones de voz en aplicaciones de notas: el adaptador corrige puntuacion y artefactos de ASR sobre el texto bruto, manteniendo el modelo base cargado una sola vez en memoria.
- Dictado en editores de texto y correo: integracion en pipelines MLX en macOS que alternan entre `nava-touchup` y `vanilla` segun el contexto, con un coste de cambio de 0,02 ms.
- Estructuracion de actas y reuniones: el modo `nava-structure` reorganiza el texto dictado en secciones o listas sin necesitar un segundo modelo.
- Asistentes de voz locales en Apple Silicon: despliegue en M4 Pro con 2.406 MB residentes y 58,94 tok/s, adecuado para portatiles con memoria unificada limitada.
- Procesamiento por lotes de audios transcritos: limpieza masiva de transcripciones en servidores con MLX, compartiendo el base de 2,37 GB entre los tres modos.
- Aplicaciones de accesibilidad: dictado asistido para usuarios con movilidad reducida, donde la limpieza automatica reduce la correccion manual posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son de inferencia en Apple M4 Pro:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion (`-O`) | 58,94 tok/s |
| Tiempo de pared | 371,7 ms |
| Memoria residente | 2.406 MB |
| Comparativa con modelo fusionado 6-bit | 57,89 tok/s y 3.374 MB (~968 MB mas) |
| Coste de cambio de adaptador | ~0,02 ms |

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~2,4 GB residentes para el base 4-bit mas el adaptador (~15,5 MiB).
- Hardware objetivo: Apple Silicon (medido en Apple M4 Pro); no se documenta soporte en GPU NVIDIA.
- Cabe en GPU de consumo con memoria unificada de 8 GB o superior en equipos Apple; no disponible para RTX 4090 u otras GPU NVIDIA con este formato.
- Opciones de despliegue: MLX (libreria `mlx`), con carga del base `Qwen3.5-4B-qat-lean-4bit-mlx` y el adaptador `adapters.safetensors`.
- Latencia y throughput: 58,94 tok/s y 371,7 ms de tiempo de pared en M4 Pro con la version `-O`.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (adaptadores LoRA de limpieza de texto para dictado sobre modelos de 4B en MLX).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado; al ser un adaptador de limpieza de texto, puede introducir correcciones no solicitadas en transcripciones ambiguas.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base debe cumplir su propia licencia (no detallada en la informacion disponible).
- Caveat de produccion: el adaptador depende del base exacto `YoozLabs/Qwen3.5-4B-qat-lean-4bit-mlx`; no se garantiza compatibilidad con otras cuantizaciones o versiones del base.
- El repo aparece con 0 descargas y 0 likes y un tamano de 0,0 GB, lo que sugiere un artefacto recien publicado o no verificado por la comunidad.
- No se documentan pruebas de robustez, evaluaciones cualitativas ni limites de longitud de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/YoozLabs/Yooz-Quality-v4-Adapter-Qwen3.5-4B
- Modelo base: https://huggingface.co/YoozLabs/Qwen3.5-4B-qat-lean-4bit-mlx
