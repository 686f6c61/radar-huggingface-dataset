# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 es un adaptador de bucle (loop adapter) para el modelo Qwen4-35B-A3B, empaquetado como overlay para el motor de inferencia NInfer-all. Lo publica el usuario WaveCut y deriva del adaptador Looped Qwen4-35B-A3B de Jason Titus (sliderforthewin). No es un modelo completo: es un fichero `.ninfer` de 51,26 MB que se acopla en tiempo de arranque a un artefacto base Qwen4-35B-A3B cuantizado en formato GGUF, sin modificar los pesos del modelo base.

El adaptador implementa un transformer recurrente en profundidad: hace que las capas centrales del modelo base (15 a 27) se ejecuten tres veces por token, de forma que cada pasada posterior reentra en el núcleo desde el estado que dejó la anterior, a través de una entrada y un mezclador entre pasadas antes de cada una de las cuatro capas de atención dispersa. El resultado es un aumento de la profundidad efectiva de cómputo sin cambiar los pesos ni los kernels del artefacto base.

Es relevante porque demuestra una vía de bajo coste (12,8M de parámetros FP32 en el adaptador) para mejorar ligeramente la perplejidad de un MoE grande mediante recurrencia en profundidad, manteniendo intactas las capacidades multimodales (MTP, visión) del modelo base y reutilizando su infraestructura de inferencia. Requiere una compilación específica de NInfer-all con el pull request #634.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle sobre transformer MoE (Qwen4-35B-A3B) con recurrencia en profundidad sobre las capas 15-27 |
| Parametros totales | 12,8M en el adaptador (46 tensores FP32); el modelo base Qwen4-35B-A3B no se incluye |
| Parametros activos | No aplica al adaptador; el base es MoE (parámetros activos no disponibles) |
| Longitud de contexto | No disponible (la del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | El adaptador es FP32; los artefactos base compatibles son UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M y Q8_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (51.261.440 bytes; SHA-256 `74b678ac7b68370579e732f41f7239de60ed56d6ec780ad671b10ef4198e3807`) |

## Arquitectura y entrenamiento

El adaptador añade una entrada (rango 128 sobre el stack de 8.192 valores) y un mezclador entre pasadas (rango 128) antes de cada una de las capas 15, 19, 23 y 27 del modelo base, con sus normas y puertas condicionadas por pasada. Se compone de 46 tensores FP32. El checkpoint original incluía 684 tensores de actualización de bajo rango (13,3M de parámetros), pero se omiten en la conversión porque la matriz `B` de cada actualización es cero en `ckpt_best` y aporta ceros exactos.

Cada delta que añade el adaptador se escala al stream que actualiza, y ningún peso de capa se modifica, por lo que cada pasada ejecuta los kernels propios del artefacto base. El número de pasadas es fijo en el arranque (por defecto 3, rango de 1 a 8); cada pasada mantiene sus propias claves, valores y estados de Gated DeltaNet, de modo que con T=3 un token realiza 72 visitas de capa en lugar de 40. La conversión solo requiere leer el `config.json` del checkpoint base y se realiza con `python3 -m tools.convert --recipe loop_adapter --components loop`. No se dispone de información sobre el dataset de entrenamiento ni sobre el proceso de RLHF/DPO del adaptador.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen4-35B-A3B, con profundidad de cómputo efectiva aumentada mediante tres pasadas sobre el núcleo.
- Conserva las capacidades multimodales del base: MTP (multi-token prediction) y visión se mantienen con el bucle activado.
- Soporte de tool calling y function calling a través del servidor NInfer, que responde peticiones con formato OpenAI y Anthropic en el puerto 8080.
- Modo de bucle configurable: `--loop-passes` de 1 a 8, y LoopCD-Hidden con `--loop-cd-omega` (0 lo desactiva, `auto` usa el valor del adaptador, 0) y `--loop-cd-ref prev|first`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de audio ni de agente multi-paso específicas del adaptador.

## Casos de uso

- Investigación en recurrencia en profundidad: el adaptador permite experimentar con transformers recurrentes sobre un MoE grande sin reentrenar el modelo base, variando el número de pasadas y la configuración de LoopCD para medir el efecto en perplejidad y calidad.
- Evaluación comparativa de profundidad efectiva: sirve para estudiar si aumentar las visitas de capa (de 40 a 72 con T=3) mejora tareas de razonamiento frente al modelo base, manteniendo los mismos pesos y kernels.
- Inferencia de bajo coste en hardware de consumo: al combinarse con artefactos UD-IQ1_S o UD-IQ4_XS y `--expert-residency host`, permite ejecutar un MoE de 35B con expertos en memoria de host y caché en GPU en dos RTX 3090.
- Despliegue como servicio compatible con OpenAI y Anthropic: el servidor `ninfer-serve` expone la API en el puerto 8080, lo que facilita integrar el modelo bucleado en aplicaciones existentes sin cambiar el cliente.
- Análisis de estabilidad numérica: el adaptador se ha validado contra una referencia FP64 independiente, lo que lo hace útil para estudiar la fidelidad de la implementación bucleada en distintos regímenes de cuantización.
- Prototipado de mejoras de perplejidad a bajo coste: con solo 12,8M de parámetros en el adaptador, equipos con recursos limitados pueden probar variantes de bucle sobre un base ya disponible.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre WikiText (primeros 40 KB de `00.txt`, 9.450 tokens, KV en INT8), con UD-IQ4_XS y tabla n-gram IQ4_NL, en dos RTX 3090:

| Ejecucion | Mean NLL |
|---|---:|
| Modelo base | 1,882633 |
| Overlay, T=1 | 1,882633 (identico) |
| Overlay, T=2 | 1,882326 |
| Overlay, T=3 (expertos en host, en disco o dos etapas de pipeline) | 1,880099 (identico) |
| Overlay, T=3, `--loop-cd-omega 0,15` | 1,880973 |

Validación contra referencia FP64 sobre 501 tokens de WikiText (slice de capas 2-5 del checkpoint BF16 más capas 15, 16 y 28 del adaptador y dos mezcladores): la NLL media de NInfer queda dentro del 0,07% de una transcripción FP64 independiente a una pasada (12,115247 frente a 12,124053) y dentro del 0,04% a dos y tres pasadas, con y sin LoopCD (12,102362 frente a 12,106533 con T=3). Tres pasadas reducen la NLL de WikiText un 0,13%. Los resultados de benchmark propios del release están en la model card del adaptador original.

## Requisitos de hardware

- El adaptador en sí ocupa 0,05 GiB; el requisito real lo marca el artefacto base Qwen4-35B-A3B, de 35B parámetros en formato MoE.
- Configuración de referencia del autor: dos NVIDIA GeForce RTX 3090 (24 GB, 390 W, límite por defecto), driver 580.178.04, Ryzen 9 9900X y compilación CUDA 13.4.3.
- Con `--expert-residency host` los expertos enrutados residen en memoria de host con caché en GPU; sin esa opción permanecen en la GPU donde caben.
- Opciones de despliegue: `ninfer-serve` (API OpenAI y Anthropic en el puerto 8080), `ninfer` y `ninfer-perplexity`, desde una release build o la imagen Docker que incluya el pull request #634.
- Se requiere una tabla n-gram (IQ4_NL o Q8_0) junto al artefacto base.
- Latencia y throughput: no disponibles en la información proporcionada (solo se indica que a T=3 un token realiza 72 visitas de capa frente a 40).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 | 12,8M (adaptador) sobre base 35B MoE | No disponible | NLL WikiText 1,880099 a T=3 | MIT | Hugging Face, requiere NInfer-all con PR #634 |
| Qwen4-35B-A3B (base) | 35B MoE | No disponible | NLL WikiText 1,882633 | No disponible | Hugging Face |
| Looped-Qwen4-35B-A3B (sliderforthewin) | Adaptador original | No disponible | Resultados en su model card | No disponible | Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | No disponible | No disponible | Rechaza este overlay (stack de 4 × 2560 frente a 4 × 2048) |

## Limitaciones y advertencias

- No es un modelo autónomo: necesita un artefacto base Qwen4-35B-A3B cuantizado (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M o Q8_0) y su tabla n-gram correspondiente.
- Requiere una compilación de NInfer-all con el pull request #634; las versiones estándar y releases antiguas no leen el overlay.
- El número de pasadas es fijo en el arranque y no puede cambiarse en caliente; cada pasada adicional multiplica las visitas de capa (72 frente a 40 con T=3).
- La mejora de perplejidad es modesta (0,13% de reducción de NLL en WikiText con tres pasadas), por lo que el coste computacional adicional debe valorarse frente al beneficio.
- No compatible con artefactos de geometría distinta, como Qwen3.8-Flash-Next, cuyo stack de valores no coincide.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; heredados del modelo base.
- Idiomas soportados: no disponibles.
- La licencia MIT cubre el adaptador, pero el uso comercial del modelo base Qwen4-35B-A3B depende de su propia licencia, no especificada aquí.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3
- Adaptador original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Pull request #634: https://github.com/iamwavecut/ninfer-all/pull/634
- Documentación del bucle: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen4-35b-a3b
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Artefacto UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Artefacto UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Artefacto UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Artefacto Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-v3
