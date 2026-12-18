# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 es un adaptador de bajo rango (46 tensores FP32, 12,8 millones de parametros) que convierte el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros totales, en un transformer recurrente en profundidad. El adaptador, publicado por WaveCut, procede del trabajo Looped Qwen4-35B-A3B de Jason Titus y se distribuye como overlay para NInfer-all, el fork de NInfer mantenido por el propio autor.

Su mecanismo es inusual: no modifica ningun peso del modelo base, sino que hace que las capas 12-27 se ejecuten tres veces por token. Cada pasada posterior reentra en el nucleo desde el estado que dejo la anterior, mediante una entrada y un mezclador entre pasadas situados antes de cada una de las cuatro capas de atencion dispersa, operando sobre una pila de hiperconexion de cuatro flujos. Todos los deltas que anade el adaptador se escalan al flujo que actualizan, de modo que cada pasada usa los kernels originales del artefacto base.

Es relevante porque demuestra una via de incrementar la profundidad efectiva de un MoE grande sin reentrenar pesos ni duplicar memoria, con un coste de almacenamiento de 0,05 GiB. La contrapartida es una dependencia fuerte del runtime: solo funciona con NInfer-all (rama master, build 2026-12-17.4 o posterior, con el PR #634) y requiere una tabla n-gram de 38,15 GiB en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped transformer) mediante adaptador de bajo rango; nucleo de capas 12-27 ejecutado 3 veces por token |
| Parametros totales | 35.000 millones en el modelo base (Qwen4-35B-A3B); el adaptador suma 12,8 millones en FP32 (46 tensores) |
| Parametros activos | No disponible (el modelo base es MoE, pero la model card no detalla el numero de parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | El adaptador se distribuye en FP32 sin cuantizar; los artefactos base compatibles son Unsloth Dynamic GGUF en UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Un archivo `.ninfer` de 51.261.440 bytes (0,05 GiB); el checkpoint original es safetensors (`ckpt_best.safetensors`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con atencion dispersa y una pila de hiperconexion de cuatro flujos (4 x 2048 valores en el adaptador, frente a los 4 x 2560 de Qwen3.8-Flash-Next, que por eso rechaza el overlay). El adaptador introduce una entrada de rango 128 sobre la pila de 8.192 valores y un mezclador entre pasadas de rango 128 antes de cada una de las capas 15, 19, 23 y 27, con sus normas y compuertas condicionadas por pasada. Por defecto se ejecutan tres pasadas y no se aplica LoopCD.

En cuanto al entrenamiento, la model card no documenta el dataset, el numero de tokens, la composicion ni si hubo RLHF o DPO; solo indica que el adaptador proviene de `ckpt_best` del proyecto Looped Qwen4-35B-A3B de Jason Titus. Un detalle tecnico relevante: los 684 tensores de actualizacion de bajo rango del checkpoint (13,3 millones de parametros) se descartan en la conversion porque la matriz `B` de cada actualizacion es cero en `ckpt_best` y solo anadiria ceros exactos. La conversion se realiza con `python3 -m tools.convert --model Qwen4-35B-A3B --recipe loop_adapter`, leyendo unicamente el `config.json` del checkpoint base.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen4-35B-A3B; el adaptador esta etiquetado con el tag `reasoning`.
- Razonamiento multi-paso mediante profundidad recurrente: las capas 12-27 se reevaluan tres veces por token, lo que incrementa el computo por token sin cambiar los pesos.
- Capacidades multimodales (vision) y prediccion multi-token (MTP) conservadas en los artefactos base compatibles, segun la tabla de bases de la model card.
- Compatibilidad con cuantizacion GGUF dinamica de Unsloth (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M) y Q8_0.
- Soporte de tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de pensamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento con presupuesto de computo ajustable: el adaptador permite pasar de una a tres pasadas por token sobre el mismo artefacto base, de modo que un pipeline puede aumentar la profundidad efectiva en tareas dificiles sin descargar otro modelo.
- Despliegue con huella de disco minima: al ocupar 0,05 GiB y no contener pesos base ni tokenizador, el adaptador se puede versionar y distribuir junto a un unico artefacto Qwen4-35B-A3B cuantizado en lugar de mantener variantes duplicadas.
- Evaluacion de investigacion sobre transformers recurrentes: sirve para reproducir el experimento de profundidad recurrente sobre un MoE de 35.000 millones con kernels sin modificar, comparando una pasada frente a tres.
- Inferencia en entornos con VRAM limitada: combinado con UD-IQ1_S o UD-IQ4_XS, permite ejecutar el modelo base cuantizado manteniendo MTP y vision, aunque requiere la tabla n-gram de 38,15 GiB en BF16.
- Servicio de generacion de codigo y matematicas: el modelo base y el tag `reasoning` apuntan a tareas de razonamiento; la profundidad recurrente es adecuada para problemas que se benefician de mas pasos de computo por token.
- Experimentacion con atencion dispersa e hiperconexiones: el adaptador expone puntos de inyeccion concretos (capas 15, 19, 23 y 27) utiles para estudiar el efecto de mezcladores entre pasadas sobre una pila de cuatro flujos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la documentacion del repositorio (`docs/looped-qwen.md`) para las mediciones, pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del artefacto base elegido (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M o Q8_0) y de la tabla n-gram, que en BF16 ocupa 38,15 GiB.
- GPU recomendadas: no disponible. El autor menciona que paga alquileres de GPU de varios cientos de dolares al mes para NInfer-all, lo que sugiere hardware de datacenter, pero no se especifican modelos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente NInfer-all (rama master, build 2026-12-17.4 o posterior con el PR #634), desde sus releases de GitHub o la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream y las releases antiguas no leen el overlay. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. Cualitativamente, el coste por token aumenta al ejecutar tres veces las capas 12-27.
- Almacenamiento: 0,05 GiB para el adaptador, mas el artefacto base y la tabla n-gram (38,15 GiB en BF16; existen tablas Q8_0 e IQ4_NL mas pequenas, desaconsejadas salvo falta de disco).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 | 12,8 M (adaptador) sobre base de 35.000 M | No disponible | Adaptador de profundidad recurrente para MoE | MIT | Hugging Face, requiere NInfer-all |
| Qwen/Qwen4-35B-A3B (base) | 35.000 M | No disponible | MoE estandar, una pasada por capa | No disponible | Hugging Face |
| Looped-Qwen4-35B-A3B (sliderforthewin) | Checkpoint completo con 684 tensores de bajo rango (13,3 M) | No disponible | Version original del adaptador looped | No disponible | Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | MoE con pila de 4 x 2560 | No disponible | Rechaza este overlay por incompatibilidad de geometria |

## Limitaciones y advertencias

- Dependencia critica del runtime: solo funciona con NInfer-all (rama master, build 2026-12-17.4 o posterior, PR #634). El NInfer upstream y las releases antiguas no leen el archivo.
- Requiere una tabla n-gram de 38,15 GiB en BF16; las tablas Q8_0 e IQ4_NL del mismo repositorio no se recomiendan salvo falta de espacio en disco.
- Incompatible con artefactos Qwen3.8-Flash-Next: su pila de 4 x 2560 valores no encaja con los 4 x 2048 del adaptador.
- El adaptador no incluye pesos base ni tokenizador; sin `--loop-adapter` el modelo base se ejecuta como modelo base, sin efecto del loop.
- Sin datos publicados de benchmarks, contexto, idiomas ni parametros activos: no es posible estimar su rendimiento frente al modelo base sin medirlo.
- El proyecto depende de financiacion del autor para el alquiler de GPU; la continuidad del mantenimiento de NInfer-all no esta garantizada.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero aplican los del modelo base, que tampoco se detallan.
- Licencia MIT para el adaptador; las condiciones del modelo base Qwen4-35B-A3B no se detallan en la informacion proporcionada y deben verificarse antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador original de Jason Titus: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Pull request #634: https://github.com/iamwavecut/ninfer-all/pull/634
- Documentacion tecnica del looped Qwen: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen4-35b-a3b
- Artefacto base UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
- Artefacto base UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Artefacto base UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Artefacto base Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Tabla n-gram BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Contacto para patrocinio: https://selit.ski/#contact
