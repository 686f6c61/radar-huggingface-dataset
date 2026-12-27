# Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4

## Resumen

InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4 es una version cuantizada del backbone de texto del modelo multimodal OpenGVLab/InternVL3_5-8B, adaptada especificamente para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). La publica Xylolabs como un proyecto comunitario independiente, no afiliado a Tenstorrent Inc., y se distribuye como tiles Tensix empaquetados en el directorio `text-bfp4-packed/` con un tamano de 6,409 GB.

El modelo conserva el pipeline de generacion de texto del InternVL3.5-8B original (derivado a su vez de Qwen3, ambos bajo licencia Apache 2.0) pero sustituye las matrices de atencion y MLP por el formato `bfloat4_b` de punto flotante en bloque, manteniendo el resto en BF16. Proporciona una via para desplegar un modelo de 8B en hardware Tenstorrent, que hasta ahora tenia un ecosistema de software mucho mas limitado que el de NVIDIA o AMD. Su relevancia actual radica en que permite inferencia local de un modelo de texto de 8B en NPUs Tensix con menos de 1 julio por token en configuracion de un solo chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de InternVL3.5, derivado de Qwen3) |
| Parametros totales | no disponible (el modelo base es de 8B; el recuento exacto del checkpoint cuantizado no aparece en la informacion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 en bloque (`bfloat4_b`) para atencion y MLP; resto en BF16 |
| Idiomas soportados | Multilingue (sin lista exhaustiva en la informacion disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors evp empaquetado (`text-bfp4-packed/`), con opcion de desdesempaquetado a BF16 |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) del backbone de texto de InternVL3.5-8B, realizado con el flujo `tensix-bfp-gptq`. Concretamente, las capas de atencion y MLP se almacenan en `bfloat4_b` (punto flotante en bloque de 4 bits), mientras que las capas de normalizacion, embeddings y otras operaciones permanecen en BF16. El formato de pesos se empaqueta en tiles Tensix nativos del flujo de herramientas `tt-metal`/`ttnn` para su despliegue en Wormhole y Blackhole.

No se han publicado datos de entrenamiento en la model card; el modelo base InternVL3_5-8B se construye sobre Qwen3, una familia de transformers con entrenamiento estandar de preentrenamiento y post-entrenamiento, aunque los detalles concretos (tokens, composicion del dataset, RLHF/DPO) no aparecen en la informacion proporcionada. La metrica de calidad reportada por el autor es una divergencia KL media de 0,04864 frente a BF16 sobre 15.976 posiciones de texto en ingles y coreano (plano y con plantilla de chat). Se reporta tambien coincidencia greedy de 32/32 tokens frente a transformers en configuraciones de 1, 2 y 4 chips.

## Capacidades

- Generacion de texto autoregresiva sobre el backbone de texto de InternVL3.5-8B.
- Razonamiento y conocimiento general en lengua multilingue (se verifica en ingles y coreano).
- Soporte de chat con plantilla de modelo (se menciona inferencia chat-templada).
- Integracion con `tensix-runner` para ejecucion en NPUs Tenstorrent Wormhole y Blackhole.
- Ejecucion paralela en 1, 2 o 4 chips con `FABRIC_1D_RING` para inferencia tensor-parallel.
- No incluye capacidades de vision, a pesar de ser derivado de InternVL3.5: el checkpoint es unicamente de texto (el autor lo indica explicitamente como "text backbone").
- No se documenta soporte de tool calling ni modos de razonamiento especiales en la informacion disponible.

## Casos de uso

- Inferencia local en hardware Tenstorrent: desplegar un modelo de 8B en un TT-QuietBox 2 (Blackhole p300c) sin depender de GPUs NVIDIA, aprovechando la via de ejecucion unica de `tensix-runner`.
- Servicio de chat de baja latencia: con 118 tok/s de decode en 2 chips y 77 tok/s en 1 chip, el modelo es adecuado para asistencia conversacional en un entorno con recursos limitados de energia (83 W por chip).
- Edge/NPU en planta o laboratorio: ejecutar un modelo de 8B en un acelerador dedicado de bajo consumo para tareas de procesado de texto donde no interesa una GPU dedicada.
- Evaluacion experimental de cuantizacion BFP4: servir como base para comparar perdida de calidad (KL de 0,0486) frente a BF16 en tareas de generacion de texto.
- Prototipado en investigacion con Tenstorrent: validar pipelines de inferencia tensor-parallel (TP2 y TP4) sobre Wormhole y Blackhole.
- Alternative text generation backend: integrarse como backend de texto detras de un orquestador junto a otros modelos, aprovechando la licencia Apache 2.0 y el formato multilingue.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (p300c, limite de 180 W, batch 1, decode trazado sin MTP, TT-NN 0.83.0):

| Configuracion | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Consumo (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.176,82 | 77,74 | 67,74 | 83,25 | 83,0 | 0,997 |
| text-bfp4-packed | 2 | 5.881,91 | 118,38 | 101,30 | 127,12 | 141,8 | 1,115 |
| text-bfp4-packed | 4 | 7.892,06 | 114,95 | 101,45 | 123,49 | 228,6 | 1,852 |

Metrica de calidad:

| Metrica | Valor | Ambito |
|---|---|---|---|
| Divergencia KL media vs BF16 | 0,04864 | 15.976 posiciones (ingles, coreano, plano y chat) |
| Coincidencia greedy | 32/32 | 1, 2 y 4 chips |
| Min layer PCC | >= 0,999993 | 1, 2 y 4 chips |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Plataforma de destino: NPUs Tenstorrent Tensix, concretamente Wormhole y Blackhole (se han medido resultados en Blackhole p300c con limite de 180 W y en configuracion TT-QuietBox 2).
- Tamano del repositorio: 6,4 GB; los tiles empaquetados ocupan 6.409 GB.
- No se ha medido despliegue en GPU NVIDIA/AMD: el formato de pesos empaquetado esta pensado para Tensix, aunque es posible desempaquetar a BF16 con `tensix-bfp-gptq` si la arquitectura del modelo lo permite en otro backend.
- Opciones de despliegue: `tensix-runner` (para Tenstorrent), y la ruta de desempaquetado `tensix-bfp-gptq` para llevar a BF16 y usar en transformers si se dispone de GPU adecuada.
- Latencia y throughput: segun la tabla anterior (decode de 77,74 tok/s en 1 chip y 118,38 tok/s en 2 chips; prefill pp512 de hasta 7.892 tok/s en 4 chips).
- Consumo y energia: 83 W por chip en configuracion de 1 chip (0,997 J/tok) y 141,8 W en 2 chips (1,115 J/tok).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs InternVL3.5-8B-Text (este) | backbone 8B, cuantizado BFP4 | no disponible | Tenstorrent Tensix | Apache 2.0 | Hugging Face (repo 6,4 GB) |
| OpenGVLab/InternVL3_5-8B | 8B (multimodal) | no disponible | GPU generica | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8B | no disponible en la info | GPU generica | Apache 2.0 | Hugging Face |
| Otros modelos de 8B en TensorCore de NVIDIA con GPTQ/AWQ | 8B | no disponible | NVIDIA | Apache 2.0 (segun modelo) | Hugging Face |

La diferencia clave respecto a los originales es el formato y el backend: este checkpoint solo funciona de forma nativa en Tenstorrent, no con CUDA. El detalle comparativo de benchmarks academicos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No incluye capacidades de vision: aunque deriva de un InternVL (modelo multimodal), este checkpoint es unicamente el backbone de texto.
- Es una cuantizacion post-entrenamiento a 4 bits en bloque, por lo que hay perdida de calidad mensurable (KL media de 0,04864 frente a BF16); no esta cuantificado el impacto en tareas concretas.
- Compatibilidad de software restringida: los tiles empaquetados estan pensados para `tensix-runner` y `ttnn` sobre Tenstorrent Wormhole/Blackhole, con requisitos de version concretos (TT-NN 0.83.0 y kernels compatibles). No es un checkpoint de transformers portable directo.
- Proyecto comunitario no oficial: Xylolabs indica explicitamente que no esta afiliado a Tenstorrent Inc.; la continuidad y el soporte no estan garantizados por el fabricante del hardware.
- El modelo base Qwen3 puede presentar sesgos y alucinaciones propios de los modelos de lenguaje de su tamano; no se ha documentado una evaluacion de seguridad especifica.
- No se documentan limitaciones de longitud de contexto en la informacion proporcionada; al no indicarse, no se puede asumir la ventana del modelo base.
- El uso comercial esta permitido por la licencia Apache 2.0, pero las modificaciones deben respetar el NOTICE del repositorio.
- No se han publicado evaluaciones en benchmarks academicos del checkpoint cuantizado; los datos disponibles se limitan a la KL frente a BF16 y a las metricas de rendimiento en Blackhole.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/internvl3.5-8b-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/InternVL3.5-8B-Text-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
