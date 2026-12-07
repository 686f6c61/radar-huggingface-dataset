# scasella91/Inkling-2-Mini-GT-MLX-2bit

## Resumen

Inkling-2-Mini-GT-MLX-2bit es una cuantización a 2 bits del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollada por el usuario scasella91 y publicada bajo licencia Apache-2.0. El modelo base, obra de Thinking Machines Lab, es un transformer con arquitectura MoE y pasadas repetidas (looped transformer) de 26.388.641.280 parámetros totales, de los cuales aproximadamente 5.400 millones se activan en cada pasada. Esta versión emplea una técnica propietaria denominada Loop-Torque de asignación mixta de precisión, orientada a conservar la calidad en transformers con bucles donde la cuantización uniforme degrada el rendimiento de forma desproporcionada.

El checkpoint está empaquetado de forma nativa para Apple Silicon mediante la librería mlx y mlx-vlm, con tensores afines de grupo 64 y un único despacho `mx.gather_qmm`, sin necesidad de código de modelo personalizado. El objetivo es permitir la ejecución de un modelo de 26 400 millones de parámetros en equipos Mac con 16 o 18 GB de memoria unificada, algo imposible con cuantizaciones convencionales de mayor precisión. Según el autor, el trunk principal ocupa 9,06 GiB en disco y alcanza un pico de 11,52 GiB de memoria Metal medida en un M4 Pro de 24 GB.

La relevancia actual reside en la combinación de tres factores: la compresión extrema a 2 bits con pérdida de calidad controlada, la inclusión de un motor opcional GT-KV que extiende el contexto hasta 128K, y la publicación de resultados empíricos comparativos frente a cuantizaciones uniformes de 2 y 3 bits del mismo modelo base. El repositorio incluye además una cabeza de decodificación especulativa MTP (Multi-Token Prediction) de 606,35 MiB que se distribuye sin indexar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con pasadas repetidas (looped transformer) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | Aproximadamente 5.400 millones (MoE con bucle) |
| Longitud de contexto | 128K con el motor GT-KV opcional; contexto nativo no disponible |
| Tipos de cuantizacion | 2 bits mixta (Loop-Torque), grupo 64, afín; existe hermana de 3 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos (MoE) combinada con un esquema de transformer con bucles: el mismo bloque se reutiliza en múltiples pasadas (el autor menciona 24 a 48 pasadas), lo que reduce el número de parámetros únicos necesarios para alcanzar una profundidad efectiva elevada. De los 26 400 millones de parámetros totales, aproximadamente 5 400 millones se activan por token en cada pasada, lo que sitúa el coste computacional de inferencia en el rango de un modelo denso de 5 a 6 mil millones de parámetros. Esta combinación de MoE y bucles es poco habitual y explica por qué la cuantización uniforme falla: los expertos activados en distintas pasadas tienen sensibilidades distintas a la reducción de precisión.

El trabajo de cuantización de scasella91 introduce Loop-Torque, una asignación de bits no uniforme entre módulos que reserva mayor precisión a los tensores más sensibles del bucle y comprime con más agresividad los menos críticos. El resultado es un trunk de 9,06 GiB que, según las mediciones del autor, supera a una cuantización uniforme de 3 bits de 11,91 GiB en la métrica agregada Pooled-400 (80,50 % frente a 74,50 %) y en GSM8K (91,67 % frente a 65,83 %). No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, ni sobre si el modelo base recibió RLHF o DPO. La cabeza MTP de decodificación especulativa se incluye como `mtp.safetensors` sin indexar en el manifiesto de pesos.

## Capacidades

- Generación de texto y razonamiento multi-paso, con especial rendimiento medido en tareas de matemáticas (GSM8K) y razonamiento STEM (ARC+STEM).
- Generación de código y resolución de problemas de programación (evaluado en MBPP-versión con pass@1).
- Capacidad multimodal de entrada imagen-texto, según el pipeline declarado image-text-to-text.
- Soporte de tool calling y salida estructurada en JSON, evaluado en el conjunto Tool-JSON.
- Motor GT-KV opcional para extender el contexto hasta 128K tokens con pasadas globales SO(4) a 4 bits.
- Cabeza de decodificación especulativa MTP incluida en el repositorio, aunque su ejecución en runtimes externos no fue verificada por el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia matemática y resolución de problemas cuantitativos en local: el modelo alcanza un 91,67 % en GSM8K con solo 9,06 GiB de pesos, lo que permite desplegar un tutor o verificador de cálculos en un Mac de 16 GB sin conexión a la nube.
- Generación de código en entornos de desarrollo sobre Apple Silicon: con un 62,50 % de pass@1 en MBPP-versión y soporte de tool calling, puede integrarse en asistentes de IDE o scripts de automatización que requieran ejecución local por privacidad.
- Automatización de flujos con salida JSON estructurada: el 90 % de acierto en Tool-JSON lo hace adecuado para pipelines que necesiten extraer datos de formularios, clasificar tickets o rellenar plantillas con formato estricto.
- Análisis de documentos e imágenes en local: la capacidad image-text-to-text permite procesar capturas, diagramas o documentos escaneados sin enviar datos a servicios externos, útil en entornos sanitarios o jurídicos con requisitos de confidencialidad.
- Prototipado de agentes multi-paso en estaciones de trabajo Mac: la ventana de 128K con GT-KV permite mantener historiales largos de conversación y resultados intermedios de herramientas dentro de un mismo contexto.
- Investigación y docencia sobre cuantización extrema: el repositorio y el motor GT-KV publicados en GitHub permiten reproducir los experimentos de asignación de bits y estudiar el comportamiento de transformers con bucles bajo compresión agresiva.
- Despliegue en equipos con memoria unificada limitada: con 11,52 GiB de pico medido en un M4 Pro de 24 GB, el modelo cabe en Mac de 16 o 18 GB, lo que habilita inferencia de un modelo de 26 400 millones de parámetros en hardware de consumo.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en Apple M4 Pro de 24 GB con subprocesos aislados. La comparación es frente a cuantizaciones uniformes del mismo modelo base.

| Modelo | Bytes trunk (GiB) | Teacher KL (nats) | Top-1 agree | GSM8K (N=120) | MBPP pass@1 (N=80) | ARC+STEM (N=160) | Tool-JSON (N=40) | Pooled-400 | Prefill 2K / decode 256 (tok/s) | Pico Metal |
|---|---|---|---|---|---|---|---|---|---|---|
| VI Uniform 2bit | 9,0633 | 0,10930 | 86,58 % | 39,17 % (47/120) | 63,75 % (51/80) | 73,75 % (118/160) | 100,00 % (40/40) | 64,00 % (256/400) | 373,1 / 28,5 | 11,53 GiB |
| GT-MLX 2bit (este) | 9,0613 | 0,07506 | 89,32 % | 91,67 % (110/120) | 62,50 % (50/80) | 78,75 % (126/160) | 90,00 % (36/40) | 80,50 % (322/400) | 367,1 / 29,6 | 11,52 GiB |
| VI Uniform 3bit | 11,9109 | 0,02296 | 93,84 % | 65,83 % (79/120) | 66,25 % (53/80) | 78,75 % (126/160) | 100,00 % (40/40) | 74,50 % (298/400) | 369,5 / 28,8 | 14,37 GiB |
| GT-MLX 3bit | 11,9091 | 0,02133 | 93,98 % | 86,67 % (104/120) | 68,75 % (55/80) | 78,12 % (125/160) | 92,50 % (37/40) | 80,25 % (321/400) | 370,3 / 29,9 | 14,36 GiB |

El autor reporta una mejora de +16,50 puntos porcentuales en Pooled-400 frente a la cuantización uniforme de 2 bits, con p = 2,17e-19 en GSM8K, y de +6,00 puntos frente a la uniforme de 3 bits. No se han publicado resultados de benchmarks del modelo base sin cuantizar en la información disponible.

## Requisitos de hardware

- Memoria: el trunk principal ocupa 9,06 GiB en disco; el pico de memoria Metal medido es de 11,52 GiB en un M4 Pro de 24 GB. El autor estima que cabe en equipos Mac de 16 o 18 GB de memoria unificada.
- GPU recomendadas: Apple Silicon exclusivamente, dado que el formato es MLX. El autor midió en un M4 Pro de 24 GB; no se proporcionan datos para M1, M2, M3 ni M4 Max.
- Cabe en GPU de consumo: no aplica a GPUs NVIDIA o AMD en su formato actual; requiere Apple Silicon con memoria unificada.
- Opciones de despliegue: mlx-vlm (carga estándar `mlx_vlm.load`), CLI GT-KV incluido en el repositorio complementario, y potencialmente runtimes MLX externos como oMLX o mlx-lm, aunque la ejecución especulativa MTP en estos no fue verificada por el autor.
- Latencia y throughput: 367,1 tok/s de prefill a 2K y 29,6 tok/s de decodificación a 256 tokens en M4 Pro; con GT-KV a 128K, 29,4 tok/s de decodificación y 11,38 GiB de pico.
- Almacenamiento: 9,65 GiB en total con la cabeza MTP incluida, o 9,06 GiB si solo se carga el trunk indexado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pooled-400 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini GT-MLX 2bit (este) | 26,4B totales / ~5,4B activos | 128K con GT-KV | 80,50 % | Apache-2.0 | Hugging Face, MLX |
| Inkling-2-Mini GT-MLX 3bit | 26,4B totales / ~5,4B activos | 128K con GT-KV | 80,25 % | Apache-2.0 | Hugging Face, MLX |
| Inkling-2-Mini MLX 2bit uniforme (VisualInference) | 26,4B totales / ~5,4B activos | No disponible | 64,00 % | Apache-2.0 | Hugging Face, MLX |
| Inkling-2-Mini MLX 3bit uniforme (VisualInference) | 26,4B totales / ~5,4B activos | No disponible | 74,50 % | Apache-2.0 | Hugging Face, MLX |

La comparación se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de modelos alternativos de tamaño o categoría similar en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2 bits implica una pérdida de calidad respecto al modelo base sin cuantizar; el propio autor reporta un Teacher KL de 0,07506 nats, superior al 0,02133 de la variante de 3 bits.
- El modelo está empaquetado exclusivamente para MLX y Apple Silicon; no es ejecutable en GPUs NVIDIA, AMD ni en CPU convencional sin conversión adicional no documentada.
- El rendimiento en Tool-JSON cae al 90,00 % frente al 100,00 % de las cuantizaciones uniformes, lo que puede afectar a pipelines que dependan de salida estructurada estricta.
- El autor advierte que la ejecución especulativa de la cabeza MTP en runtimes externos (oMLX, mlx-lm) no fue verificada de forma separada; solo se validó la carga y generación nativa con mlx-vlm.
- La información sobre idiomas soportados no está disponible, por lo que no se puede garantizar un rendimiento multilingüe equilibrado.
- Los benchmarks proceden de un único equipo (M4 Pro de 24 GB) y de conjuntos de evaluación con tamaños muestrales moderados (N=400 en total, N=120 en GSM8K); la extrapolación a otros hardware o dominios debe hacerse con cautela.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos del modelo base: no documentados en la información proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y las técnicas de cuantización deben verificarse contra la licencia original de thinkingmachines/Inkling-2-Mini, que el autor declara también Apache-2.0 en el commit fcd43a4241eb71e9f56f5f4d4bb125438cc613d9.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scasella91/Inkling-2-Mini-GT-MLX-2bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante hermana de 3 bits: https://huggingface.co/scasella91/Inkling-2-Mini-GT-MLX-3bit
- Repositorio de código y motor GT-KV: https://github.com/scasella/gt-mlx-inkling2
- Observatorio interactivo (GitHub Pages): https://scasella.github.io/gt-mlx-inkling2/
- Space estático en Hugging Face: https://huggingface.co/spaces/scasella91/Inkling-2-Mini-GT-MLX-Observatory
