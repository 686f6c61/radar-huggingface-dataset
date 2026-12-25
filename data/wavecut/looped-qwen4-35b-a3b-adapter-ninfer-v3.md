# WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3

## Resumen

Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 es un adaptador para el modelo Qwen4-35B-A3B de Qwen que transforma el transformer en un modelo de profundidad recurrente ("looped transformer"): las capas centrales 12-27 se ejecutan tres veces por token, reentrando en el núcleo desde el estado que deja la pasada anterior. El adaptador lo publica WaveCut como overlay para su runtime NInfer-all, y se basa en el adaptador Looped Qwen4-35B-A3B v2.2 de Jason Titus (entrada y cuatro mixers entre pasadas, 12,8 M de parámetros FP32).

La propuesta no añade parámetros al modelo base ni modifica sus pesos: el adaptador aporta 51.261.440 bytes (0,05 GiB) de tensores FP32 que NInfer-all inyecta al arrancar sobre un artefacto Qwen4-35B-A3B ya cuantizado (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0, GSQ-RCO, QUASAR o NVFP4). El objetivo es reducir la longitud de la cadena de razonamiento en tareas de planificación y depuración de código manteniendo la precisión del modelo base.

Su relevancia actual es doble: por un lado, demuestra una técnica de escalado por cómputo en inferencia (iterar profundidad en lugar de aumentar parámetros) aplicada a un MoE de 35B; por otro, introduce una dependencia fuerte de un runtime concreto (NInfer-all 2026-12-17.1 o posterior), lo que condiciona por completo su despliegue. La licencia es MIT y el modelo base se distribuye en formato GGUF, con soporte de MTP y visión en los artefactos de base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con profundidad recurrente (looped): capas centrales 12-27 reiteradas 3 veces por token mediante adaptador de entrada y mixers entre pasadas, más gate conditioning por pasada y hyper-connections de 4 flujos |
| Parametros totales | 35B en el modelo base (Qwen4-35B-A3B); adaptador con 12,8 M de parámetros FP32 (46 tensores) según la card |
| Parametros activos | A3B en el modelo base (3B activos declarados por el nombre del modelo base); no disponible en detalle para el adaptador |
| Longitud de contexto | No disponible en la información proporcionada (la evaluación del adaptador menciona hasta 28.672 tokens de razonamiento) |
| Tipos de cuantizacion | Adaptador en FP32; artefactos base en UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0 (bloques GGUF de Unsloth), GSQ-RCO, QUASAR y NVFP4 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Fichero propietario `.ninfer` (51.261.440 bytes; SHA-256 `076305023d720a22e188eeab6505ec2ea05e894870afbd2d7303eb363c63841b`) cargado por NInfer-all; no contiene pesos del modelo base ni tokenizer |

## Arquitectura y entrenamiento

El adaptador implementa inferencia con profundidad recurrente sobre Qwen4-35B-A3B. En lugar de ejecutar cada capa una sola vez, las capas 12-27 se ejecutan tres veces por token: cada pasada posterior reentra en el núcleo con el estado que dejó la anterior. La inyección pasa por una entrada (rank 128 sobre el stack de 8.192 valores) y cuatro mixers entre pasadas (rank 128) situados antes de cada una de las cuatro capas de atención dispersa (15, 19, 23 y 27), con sus normalizaciones y gates condicionados por la pasada, sobre un stack de hyper-connections de 4 flujos. Cada delta que añade el adaptador se escala al flujo que actualiza y no modifica los pesos de ninguna capa, por lo que cada pasada usa los kernels nativos del artefacto base, conservando MTP y visión.

El adaptador deriva de Looped Qwen4-35B-A3B v2.2 (`ckpt_best`) de Jason Titus y se reparte como overlay NInfer-all: el fichero no incluye pesos base ni tokenizer y se adjunta con la opción `--loop-adapter` al arrancar sobre un artefacto Qwen4-35B-A3B. La configuración por defecto es tres pasadas y sin LoopCD; `--loop-passes 1` desactiva el efecto y equivale al modelo base. No se especifica en la información disponible el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO para el adaptador; el autor indica que las cifras de referencia son las del release v2.2, no de este repackaging NInfer-all.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" sobre Qwen4-35B-A3B, con cadenas de razonamiento de hasta 28.672 tokens evaluadas en la comparativa del release base.
- Razonamiento de planificación y depuración de código con cadenas más cortas: según la card, 49% menos en una prueba de planificación y 46% menos en corrección de bugs con tres pasadas.
- Programación competitiva y matemáticas abiertas: disponibles en el modelo base, aunque la card advierte que en estas tareas tres pasadas no ahorran tokens y ralentizan unas 1,8 veces, por lo que recomienda `--loop-passes 1`.
- Capacidades del modelo base conservadas (MTP y visión) al no modificar pesos: la tabla de bases indica que mantiene MTP y Vision con el loop.
- Inferencia con cuantizaciones agresivas (UD-IQ1_S) hasta 8 bits (Q8_0), además de GSQ-RCO, QUASAR y NVFP4 con drafter DFlash2 en los artefactos compatibles.
- Soporte de tool calling / function calling y de agentes: no disponible de forma específica en la información proporcionada; heredado del modelo base si este lo soporta.
- Capacidades multilingües: no disponibles (el campo de idiomas del repo está vacío).

## Casos de uso

- Depuración de código en producción: el adaptador reduce un 46% la longitud del razonamiento en corrección de bugs con tres pasadas, lo que abarata el coste por consulta en pipelines de revisión de PR siempre que el artefacto base esté servido por NInfer-all.
- Planificación de agentes multi-paso: con un 49% menos de tokens de razonamiento en la prueba de planificación, encaja en bucles de planificación de agentes donde cada paso reinyecta el historial y el coste de decodificación se acumula.
- Despliegue de razonamiento en hardware con VRAM limitada: al admitir UD-IQ1_S y UD-IQ4_XS como base, permite servir un MoE de 35B (3B activos) en GPUs de gama alta de consumo, añadiendo solo 0,05 GiB de adaptador.
- Evaluación de técnicas de profundidad recurrente en investigación: el adaptador permite comparar empíricamente tres pasadas frente a una sobre el mismo artefacto base con una única bandera (`--loop-passes`), sin reentrenar nada.
- Rutas de visión con razonamiento: los artefactos base conservan el proyector de visión al aplicar el overlay, de modo que se puede usar en tareas de comprensión de imagen que requieran cadena de razonamiento.
- Servicio híbrido por tarea: la card recomienda usar tres pasadas para planificación y depuración, y una pasada para matemáticas abiertas y programación competitiva, lo que se traduce en configurar dos endpoints NInfer-all con el mismo artefacto base y distintos valores de `--loop-passes`.
- Evaluación comparativa con decodificación especulativa: los artefactos NVFP4 con drafter DFlash2 también aceptan el overlay, permitiendo combinar especulación y profundidad recurrente en una misma instancia.

## Benchmarks y rendimiento

Los datos publicados en la información disponible provienen del release Looped Qwen4-35B-A3B v2.2 comparado con el modelo base sobre ocho conjuntos de prueba, con hasta 28.672 tokens de razonamiento:

| Metrica | Base | Tres pasadas | Diferencia |
|---|---|---|---|
| Precision media (8 conjuntos) | 81,98% | 82,57% | +0,59 pp; p = 0,795 (no significativa) |
| Longitud de razonamiento, planificacion | Referencia | -49% | Reduccion |
| Longitud de razonamiento, correccion de bugs | Referencia | -46% | Reduccion |
| Matematicas abiertas y programacion competitiva | Referencia | Ahorro medio nulo; ~1,8x mas tiempo | Empeora |

No se han publicado resultados de benchmarks en la información disponible para este repackaging NInfer-all v3 concreto más allá de las cifras citadas del release v2.2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El adaptador ocupa 0,05 GiB; el modelo base en Q8_0 requiere del orden de 37-40 GiB considerando pesos y overhead, en UD-Q4_K_M del orden de 19-21 GiB, en UD-IQ4_XS del orden de 18-20 GiB y en UD-IQ1_S del orden de 11-13 GiB (estimaciones según el tamaño del MoE, no publicadas en la card).
- Requisito adicional de almacenamiento: cada artefacto base necesita una tabla de n-gram (BF16, 38,15 GiB recomendada; las tablas Q8_0 e IQ4_NL del mismo repositorio están desaconsejadas salvo falta de disco).
- GPU recomendadas: no disponibles en la card; por tamaño del base, el Q8_0 exige A100 80 GB, H100 80 GB o dos RTX 4090; UD-Q4_K_M y UD-IQ4_XS caben en RTX 4090 24 GB; UD-IQ1_S puede entrar en GPUs de 16 GB (por ejemplo RTX 4080 o 4090 con folio) y probablemente en 12-16 GB dependiendo de la longitud de contexto.
- Cabe en consumer GPU: sí, con las cuantizaciones UD-IQ1_S, UD-IQ4_XS y UD-Q4_K_M; el Q8_0 no en una única GPU de consumo de 24 GB.
- Opciones de despliegue: exclusivamente NInfer-all 2026-12-17.1 o posterior (binarios para Linux y Windows, o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`, con `cuda12.9` para Pascal y Volta). No compatible con vLLM, llama.cpp, Ollama o TGI porque el formato `.ninfer` y el mecanismo `--loop-adapter` son propios del runtime.
- Latencia y throughput estimados: no disponible; la card indica que en matemáticas abiertas y código competitivo tres pasadas tardan aproximadamente 1,8 veces más que una pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-Qwen4-35B-A3B-Adapter-NInfer-v3 (este) | 35B totales / 3B activos + adaptador 12,8 M FP32 | No disponible (evaluado hasta 28.672 tokens) | -49% en planificacion, -46% en bug fixing | MIT | Solo NInfer-all |
| Looped-Qwen4-35B-A3B (v2.2, sliderforthewin) | 35B / 3B activos + adaptador 12,8 M FP32 | No disponible (28.672 tokens de razonamiento) | Igualdad de precision en 8 conjuntos; mismo ahorro de tokens | No disponible en la informacion proporcionada | Repositorio HF separado |
| Qwen4-35B-A3B base | 35B / 3B activos | No disponible | Referencia (81,98% en 8 conjuntos) | No disponible en la informacion proporcionada | Multiples artefactos GGUF en WaveCut y Hugging Face de Qwen |
| Qwen3.8-Flash-Next con stack 4x2560 | No disponible | No disponible | Rechaza el overlay (geometria incompatible) | No disponible | Repositorios propios |

La comparativa se limita a los artefactos y variantes citados en la card; no se han facilitado datos de modelos externos de la misma categoría (MoE de tamaño similar con profundidad recurrente), por lo que no disponible esa ruta de comparación.

## Limitaciones y advertencias

- Dependencia total de NInfer-all: el fichero `.ninfer` no es cargable por vLLM, llama.cpp, Ollama u otros runtimes; requiere NInfer-all 2026-12-17.1 o posterior.
- Geometria fija: el adaptador espera un stack de hyper-connections de 4x2048 valores; artefactos con 4x2560 (Qwen3.8-Flash-Next) lo rechazan.
- En matemáticas abiertas y programación competitiva tres pasadas son más lentas (~1,8x) sin ahorro de tokens; la configuración por defecto no es óptima para todas las cargas.
- La ganancia de precisión (82,57% frente a 81,98%, p = 0,795) no es estadísticamente significativa: el beneficio principal es la reducción de longitud de razonamiento, no la calidad.
- La tabla de n-gram BF16 recomendada suma 38,15 GiB adicionales de disco; las tablas Q8_0 e IQ4_NL están desaconsejadas por el autor salvo falta de espacio.
- El adaptador no incluye tokenizer ni pesos base; hay que gestionar por separado el artefacto Qwen4-35B-A3B y el adaptador.
- La model card está en inglés y el repositorio no declara idiomas soportados: el comportamiento multilingüe efectivo depende del modelo base.
- Riesgo de alucinación, sesgos y limitaciones de contexto del modelo base no están documentados en la información disponible.
- Licencia MIT para el adaptador, pero la licencia del modelo base Qwen4-35B-A3B no consta en la información proporcionada y debe verificarse antes de uso comercial.
- El autor solicita patrocinadores para cubrir los costes de GPU del proyecto; el soporte y la continuidad del proyecto no están garantizados contractualmente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/WaveCut/Looped-Qwen4-35B-A3B-Adapter-NInfer-v3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del adaptador v2.2 (sliderforthewin): https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
- Documentacion de Looped Qwen4-35B-A3B en NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/looped-qwen4.html#looped-qwen4-35b-a3b
- Lista de artefactos Qwen4-35B-A3B para NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/models.html#qwen4-35b-a3b
- Repositorio de NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Artefacto base UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all
- Artefacto base UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all
- Artefacto base UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all
- Artefacto base Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all
- Tabla de n-gram BF16: https://huggingface.co/WaveCut/Qwen4-35B-A3B-ngram-table-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
