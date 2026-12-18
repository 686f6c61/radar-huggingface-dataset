# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer.all

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer.all es un adaptador de bucle recurrente (looped transformer) para Qwen4-35B-A3B, empaquetado como overlay para el motor de inferencia NInfer-all. Lo publica el usuario WaveCut y contiene el checkpoint `ckpt_best` de Jason Titus (Looped Qwen4-35B-A3B) convertido al formato `.ninfer` propietario. El adaptador añade 12,8 millones de parámetros FP32 en 46 tensores (una entrada de rango 128 sobre un stack de 8.192 valores y cuatro mezcladores cross-pass de rango 128 antes de las capas 15, 19, 23 y 27), sin modificar los pesos base.

El mecanismo hace que las capas 12-27 del modelo base se ejecuten tres veces por token: cada pasada posterior reentra en el núcleo desde el estado que dejó la anterior, a través de la entrada y un mezclador antes de cada una de las cuatro capas de atención dispersa, sobre el stack de hyper-connection de cuatro flujos. Esto aumenta la profundidad efectiva de razonamiento sin multiplicar el número de parámetros ni el coste de memoria de pesos, ya que cada pasada reutiliza los kernels del artefacto base.

Es relevante porque demuestra una vía de aumento de capacidad de razonamiento en modelos MoE mediante adaptadores de bajo rango sobre modelos ya cuantizados (GGUF Unsloth Dynamic), aunque con dependencias fuertes: solo funciona sobre NInfer-all, un fork del motor, y requiere una tabla n-gram de 38,15 GiB para decodificación especulativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped transformer recurrente sobre MoE base (Qwen4-35B-A3B) con hyper-connection de 4 flujos |
| Parámetros totales | 12,8 M en el adaptador (46 tensores FP32); el modelo base tiene 35B totales |
| Parámetros activos | 3B en el modelo base (MoE); no aplica al adaptador |
| Longitud de contexto | No disponible |
| Tipos de cuantización | El adaptador se distribuye en FP32; los artefactos base soportan UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M y Q8_0 (GGUF Unsloth Dynamic) |
| Idiomas soportados | No disponible (heredados del modelo base) |
| Licencia | MIT |
| Formato de pesos | `.ninfer` (51.261.440 bytes, 0,05 GiB; SHA-256 `74b678ac7b68370579e732f41f7239de60ed56d6ec780ad671b10ef4198e3807`) |

## Arquitectura y entrenamiento

El adaptador implementa un esquema de profundidad recurrente (recurrent-depth / looped transformer) sobre el modelo base Qwen4-35B-A3B. Concretamente, las capas 12-27 del modelo base se ejecutan tres veces por token: la primera pasada es la normal, y las dos siguientes reentran en el núcleo partiendo del estado residual que dejó la pasada anterior. Antes de cada una de las cuatro capas de atención dispersa (15, 19, 23 y 27) se inserta un mezclador cross-pass de rango 128 que combina el estado actual con la información de la pasada previa. La entrada del bucle es una proyección de rango 128 sobre el stack de hyper-connection de 8.192 valores (4 × 2.048), con normas y puertas condicionadas por la pasada.

Cada delta que añade el adaptador se escala al flujo que actualiza, de modo que ningún peso de capa base cambia y todas las pasadas usan los kernels nativos del artefacto base. Los 684 tensores de actualización de bajo rango del checkpoint original (13,3 M de parámetros) se descartaron porque su matriz `B` es cero en `ckpt_best` y añaden ceros exactos. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF/DPO. El checkpoint se distribuye sin tokenizer y sin pesos base; requiere un artefacto Qwen4-35B-A3B compatible en NInfer-all.

## Capacidades

- Generación de texto y razonamiento con profundidad efectiva ampliada por las tres pasadas del núcleo (capas 12-27).
- Razonamiento multi-paso: el bucle recurrente permite reutilizar el estado intermedio entre pasadas, lo que favorece tareas de razonamiento iterativo.
- Soporte de visión y MTP (multi-token prediction) heredados del modelo base, según la tabla de artefactos compatibles.
- Capacidades multilingües: no disponible (heredadas del modelo base).
- Tool calling y function calling: no disponible explícitamente; dependen del modelo base.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático complejo: el bucle de tres pasadas sobre las capas 12-27 permite refinar el estado intermedio antes de emitir la respuesta, útil en problemas de varios pasos donde una sola pasada no converge.
- Investigación en arquitecturas recurrentes: el adaptador sirve como banco de pruebas para estudiar el efecto de la profundidad recurrente en modelos MoE ya cuantizados sin reentrenar el modelo base.
- Evaluación de motores de inferencia: permite comparar el rendimiento de NInfer-all con y sin `--loop-adapter` sobre el mismo artefacto base, midiendo el coste de las dos pasadas adicionales.
- Despliegue con cuantización agresiva: al no modificar los pesos base, puede combinarse con UD-IQ1_S o UD-IQ4_XS para ejecutar razonamiento recurrente en hardware con VRAM limitada.
- Generación de código con verificación iterativa: el estado recurrente entre pasadas puede aprovecharse en pipelines donde el modelo revisa su propia salida antes de finalizar.
- Prototipado de decodificación especulativa: la tabla n-gram de 38,15 GiB y el soporte MTP del modelo base permiten experimentar con decodificación especulativa sobre el adaptador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 0,05 GiB en disco; la VRAM total depende del artefacto base elegido (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M o Q8_0) y de la tabla n-gram de 38,15 GiB en BF16.
- GPU recomendadas: no disponible. El autor menciona alquiler de GPU para NInfer-all, sin especificar modelos.
- Cabe en GPU de consumo: no disponible; depende de la cuantización del base y de la tabla n-gram.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer-all), build compatible 2026-12-17.4 o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. Requiere el PR #634. El NInfer upstream y las versiones antiguas no leen el overlay. Se activa con `--loop-adapter` al arrancar sobre un artefacto Qwen4-35B-A3B.
- Latencia y throughput: no disponible. Las mediciones del autor se ejecutaron con UD-IQ4_XS, pero no se reportan cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Adapter-NInfer.all | 12,8 M adaptador sobre 35B base (3B activos) | No disponible | Looped transformer recurrente (3 pasadas) | MIT | Solo NInfer-all |
| Looped-Qwen4-35B-A3B (sliderforthewin) | Checkpoint original con 13,3 M en updates de bajo rango | No disponible | Looped transformer recurrente | No disponible | Hugging Face (checkpoint safetensors) |
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | No disponible | MoE estándar | No disponible | Hugging Face |
| Qwen3.8-Flash-Next | No disponible | No disponible | MoE (stack 4 × 2560) | No disponible | No disponible; el adaptador lo rechaza por incompatibilidad de stack |

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: el NInfer upstream y las versiones anteriores no leen el overlay; requiere el PR #634 y un build concreto (2026-12-17.4).
- Requiere una tabla n-gram de 38,15 GiB en BF16; las tablas Q8_0 e IQ4_NL del mismo repositorio no se recomiendan salvo falta de disco.
- Incompatible con artefactos Qwen3.8-Flash-Next: el stack de 4 × 2560 valores no coincide con los 4 × 2048 del adaptador.
- No incluye pesos base ni tokenizer; debe combinarse con un artefacto Qwen4-35B-A3B compatible.
- El adaptador añade dos pasadas adicionales sobre las capas 12-27, lo que incrementa el coste de cómputo por token; no se reportan cifras de latencia.
- Riesgo de alucinación y sesgos: no disponible (heredados del modelo base, no documentados en la información proporcionada).
- Licencia MIT del adaptador; las condiciones del modelo base y del checkpoint original de Jason Titus no se detallan en la información disponible.
- El proyecto depende de financiación externa para el alquiler de GPU de NInfer-all, según declara el autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer.all
- Checkpoint original: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible 2026-12-17.4: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Pull request #634: https://github.com/iamwavecut/ninfer-all/pull/634
- Documentación de Looped Qwen: https://github.com/iamwavecut/ninfer-all/blob/master/docs/looped-qwen.md#looped-qwen4-35b-a3b
- Artefacto base UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
- Artefacto base UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Artefacto base UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Artefacto base Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Tabla n-gram BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Contacto del autor: https://selit.ski/#contact
