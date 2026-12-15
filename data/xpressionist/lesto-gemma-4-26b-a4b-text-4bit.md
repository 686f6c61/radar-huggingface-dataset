# xpressionist/lesto-gemma-4-26b-a4b-text-4bit

## Resumen

Lesto 26B-A4B 4-bit es una cuantización de 4 bits publicada por el usuario xpressionist sobre el modelo base `google/gemma-4-26B-A4B-it` de Google, empaquetada en formato MLX para Apple Silicon. El proyecto Lesto es un experimento personal de inferencia rápida de Gemma 4 en Macs con chip de Apple, sin afiliación ni respaldo de Google. El checkpoint ocupa 14,2 GB en el repositorio y está pensado para cargarse en motores MLX compatibles con Gemma 4.

La aportación técnica principal es doble: por un lado, las 115 proyecciones de atención se cuantizan a 4 bits afines con grupo de tamaño 64 aplicando el método oQe de oMLX (recorte ponderado por importancia y reajuste por mínimos cuadrados), lo que reduce la divergencia KL respecto al modelo original frente a la cuantización estándar de 4 bits; por otro, se añade un fichero auxiliar que lista los 162.489 tokens de salida en escritura latina de los 262.144 totales, de modo que el motor Lesto evalúa solo ese subconjunto y acelera la decodificación alrededor de un 5 %.

Es relevante ahora porque demuestra que una cuantización de 4 bits bien calibrada puede acercarse más al modelo fuente que la cuantización estándar (KL de 0,171 frente a 0,308) manteniendo el peso en la mitad del tamaño de un checkpoint de 8 bits, y porque introduce una optimización de cabeza de salida específica para idiomas de escritura latina que puede interesar a quien despliegue modelos grandes en equipos de consumo con memoria unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Gemma 4 (MoE, según la nomenclatura A4B del modelo base); detalles internos no disponibles en la información proporcionada |
| Parametros totales | 26B nominales según el nombre del modelo base; no disponible el desglose verificado |
| Parametros activos | 4B nominales según la nomenclatura A4B del modelo base; no disponible el desglose verificado |
| Longitud de contexto | no disponible (los benchmarks del autor usan prompts de 1k, 8k y 16k tokens) |
| Tipos de cuantizacion | 4 bits afines (grupo 64) en la mayoría de tensores, incluidas las 115 proyecciones de atención; routers y tensores indicados en la configuración a 8 bits permanecen en 8 bits |
| Idiomas soportados | no disponibles en la model card; la cabeza latina cubre escritura latina y se midió con 28 idiomas, con daños en vietnamita y comportamiento incorrecto en ruso, chino, árabe y griego si la cabeza está activa |
| Licencia | apache-2.0 |
| Formato de pesos | MLX safetensors (repo de 14,2 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización del modelo base `google/gemma-4-26B-A4B-it`, no un modelo entrenado desde cero. La arquitectura subyacente es la de Gemma 4 en configuración MoE con 26B parámetros nominales y 4B activos por token, según la nomenclatura del nombre. El autor no documenta la arquitectura interna ni los datos de entrenamiento del modelo base, y esta ficha no dispone de esa información.

La innovación técnica del checkpoint está en el proceso de cuantización. Las 115 proyecciones de atención se redondean a 4 bits afines con grupo de tamaño 64 mediante el método oQe de oMLX, que combina recorte ponderado por importancia y un reajuste por mínimos cuadrados, calibrado sobre un conjunto de texto multilingüe público de oMLX. El resultado es un formato MLX afín estándar, cargable por cualquier motor MLX que soporte Gemma 4. Además, se incluye un fichero con los 162.489 tokens de salida en escritura latina más los tokens especiales y de reserva de bytes; el motor Lesto puntúa solo ese subconjunto, lo que reduce la memoria leída por token y aportó alrededor de un 5 % de velocidad de decodificación en las mediciones del autor. La tabla completa de tokens no se elimina y se sigue usando para leer la entrada.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, heredada del modelo base instruct.
- Razonamiento y matemáticas: capacidades del modelo base Gemma 4 26B-A4B-it, no verificadas de forma independiente en esta ficha.
- Generación de código y soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Multilingüismo: la model card documenta pruebas con 28 idiomas de escritura latina; la cabeza latina es opcional y se desactiva con `MLX_SERVE_LATIN_HEAD_OFF=1`.
- Cabeza de salida restringida a escritura latina: opcional, activada por defecto en Lesto con este checkpoint; no la usan otros motores.
- Modo de razonamiento con etiquetas think: no disponible en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada (el checkpoint se etiqueta como `text-4bit`).

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el checkpoint está empaquetado en MLX y pensado para motores MLX compatibles con Gemma 4, de modo que se puede cargar directamente en un Mac con memoria unificada suficiente sin necesidad de GPU dedicada.
- Asistente personal conversacional en escritorio: con prompts de hasta 8k tokens el autor mide 93,6 tok/s de decodificación en un M4 Pro de 20 núcleos GPU y 64 GB, suficiente para interacción fluida de un solo usuario.
- Evaluación comparativa de cuantizaciones: la model card publica divergencia KL frente al modelo fuente (0,171 frente a 0,308 de la cuantización estándar de 4 bits), lo que permite usar este checkpoint como referencia en estudios de compresión de modelos.
- Despliegue de bajo consumo de memoria en equipos de consumo: un repositorio de 14,2 GB frente a los aproximadamente 28 GB de un checkpoint de 8 bits del mismo modelo base permite ejecutar el modelo en máquinas con menos memoria unificada.
- Procesamiento de documentos largos en inglés e italiano: los benchmarks del autor cubren prompts de 1k, 8k y 16k tokens con calidad comparable a la cuantización de 8 bits en lecturas ciegas (34 empates de 40 pares en inglés con prompts de 1k y 16k).
- Generación de texto en idiomas de escritura latina con la cabeza activa: la model card documenta respuestas idénticas a la cabeza desactivada en italiano, francés, español, portugués, catalán, rumano, alemán, neerlandés, sueco, danés, noruego, finés, polaco, checo, eslovaco, esloveno, croata, estonio, letón, lituano, irlandés, galés, islandés, albanés y turco.
- Integración en pipelines de servidor MLX: el formato afín estándar permite cargar los pesos en motores como mlx-serve, oMLX, vllm-mlx, mlx-vlm o mlx-lm, aunque la cabeza latina solo la aprovecha Lesto.

## Benchmarks y rendimiento

Calidad frente al modelo fuente, medida como divergencia KL de la distribución del siguiente token (top 10 tokens) en 200 prompts con un mismo motor (menor es más cercano):

| Checkpoint | KL al modelo fuente |
|---|---:|
| `mlx-community` 4-bit | 0,308 |
| Este checkpoint | 0,171 |
| `mlx-community` 8-bit | 0,023 |

El checkpoint obtiene una KL menor que la cuantización estándar de 4 bits en 160 de los 200 prompts. El autor advierte de que la KL no indica cómo se leen las respuestas y que no comparó este checkpoint con el 4 bits estándar mediante lectura ciega.

Lectura ciega de pares de respuestas frente al checkpoint de 8 bits de `mlx-community`:

| Lectura | Pares | Preferido este | Preferido 8-bit | Empate | Conflictos factuales | Defectos este / 8-bit |
|---|---:|---:|---:|---:|---:|---:|
| Italiano, prompts de 8k | 20 | 2 | 1 | 17 | 0 | 1 / 4 |
| Inglés, prompts de 8k | 20 | 2 | 1 | 17 | 0 | 3 / 3 |
| Inglés, prompts de 1k y 16k | 40 | 4 | 2 | 34 | 0 | 3 / 4 |

Un hablante nativo de italiano, también a ciegas y sin el texto fuente, marcó los 20 pares italianos como empates. Las respuestas de este checkpoint fueron algo más cortas: mediana de 117 tokens frente a 131,5.

Velocidad en un M4 Pro de 20 núcleos GPU y 64 GB con macOS 26.7.2, un usuario a la vez, 15 peticiones en frío por tamaño de prompt y respuesta de 200 tokens, sobre el capítulo I de *On the Origin of Species* de Darwin:

| Motor y checkpoint | Decodificación tok/s, 1k / 8k | Primer texto s, 1k / 8k | Respuesta de 200 tokens s, 1k / 8k |
|---|---:|---:|---:|
| Lesto, este checkpoint + drafter estándar | 109,3 / 97,3 | 1,22 / 7,89 | 3,04 / 9,92 |
| Lesto, este checkpoint | 93,6 / 86,6 | 1,22 / 7,88 | 3,35 / 10,17 |
| Lesto, `mlx-community` 4-bit | 88,5 / 81,8 | 1,22 / 7,95 | 3,47 / 10,39 |
| mlx-serve 26.12.3, `mlx-community` 4-bit | 78,5 / 68,4 | 1,30 / 8,48 | 3,84 / 11,34 |
| oMLX 0.8.5, `mlx-community` 4-bit | 70,0 / 51,6 | 1,51 / 9,51 | 4,36 / 13,37 |
| vllm-mlx 0.6.0, `mlx-community` 4-bit | 68,4 / 51,3 | 1,35 / 9,36 | 4,26 / 13,25 |
| mlx-vlm 0.8.4, `mlx-community` 4-bit | 68,2 / 51,0 | 1,35 / 9,36 | 4,27 / 13,26 |
| mlx-lm 0.32.2, `mlx-community` 4-bit | 65,8 / 58,0 | 1,38 / 9,70 | 4,40 / 13,15 |

La ganancia de velocidad de este checkpoint en Lesto procede de la cabeza latina: en un benchmark anterior sin la cabeza, el autor indica que rindió a la misma velocidad que el 4 bits estándar en los seis motores medidos.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 14,2 GB, por lo que se necesita al menos esa cantidad de memoria más el margen del motor y de la caché KV; el autor no publica una cifra oficial de memoria en ejecución.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente; las mediciones del autor se hicieron en un M4 Pro de 20 núcleos GPU y 64 GB.
- Compatibilidad con GPU de consumo: el formato MLX está orientado a Apple Silicon; no se documenta soporte para GPU NVIDIA o AMD en la información proporcionada.
- Opciones de despliegue: Lesto 0.30.1 (con o sin drafter estándar), mlx-serve, oMLX, vllm-mlx, mlx-vlm y mlx-lm; la cabeza latina solo la usa Lesto.
- Latencia y throughput estimados: en el M4 Pro citado, 93,6 tok/s de decodificación con prompts de 1k y 86,6 tok/s con prompts de 8k sin drafter; 109,3 y 97,3 tok/s con el drafter estándar; primer texto en 1,22 s con 1k y 7,88 s con 8k.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad frente al fuente (KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Lesto 26B-A4B 4-bit) | 26B nominales, 4B activos | no disponible | 0,171 | apache-2.0 | MLX safetensors, Hugging Face |
| `mlx-community` 4-bit de Gemma 4 26B-A4B | 26B nominales, 4B activos | no disponible | 0,308 | no disponible en esta ficha | MLX safetensors, Hugging Face |
| `mlx-community` 8-bit de Gemma 4 26B-A4B | 26B nominales, 4B activos | no disponible | 0,023 | no disponible en esta ficha | MLX safetensors, Hugging Face |
| `google/gemma-4-26B-A4B-it` (modelo base) | 26B nominales, 4B activos | no disponible | 0 (referencia) | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Es una cuantización con pérdida: las respuestas no son idénticas palabra por palabra a las del modelo fuente, aunque el autor la sitúa más cerca del fuente que la cuantización estándar de 4 bits según la divergencia KL.
- La cabeza latina daña el vietnamita y produce transliteraciones incorrectas en ruso, chino, árabe y griego, además de alterar emojis; debe desactivarse con `MLX_SERVE_LATIN_HEAD_OFF=1` para cualquier script no latino.
- La cabeza latina solo la aprovecha el motor Lesto; otros motores MLX ignoran el fichero de tokens.
- La evaluación de calidad se hizo con lectores que eran modelos de IA sin el texto fuente, por lo que un error compartido por ambas respuestas puede pasar inadvertido; los prompts en italiano solo existen a 8k.
- El autor no comparó este checkpoint con el 4 bits estándar mediante lectura ciega.
- Riesgo de alucinación: no se documenta una evaluación específica; aplican los riesgos heredados del modelo base.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: el checkpoint declara apache-2.0, pero el modelo base es de Google y el autor indica que Gemma es una marca de Google LLC; conviene revisar los términos del modelo base antes de un uso comercial.
- El proyecto Lesto es un experimento personal sin afiliación ni respaldo de Google.
- El recuento de parámetros está sin verificar y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- En el 4 bits estándar la velocidad de decodificación a 8k varía alrededor de un 5 % entre lanzamientos del mismo binario; según el autor, las cifras de este checkpoint son estables.

## Enlaces

- Hugging Face: https://huggingface.co/xpressionist/lesto-gemma-4-26b-a4b-text-4bit
- Repositorio de Lesto: https://github.com/fedeandri/lesto
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
