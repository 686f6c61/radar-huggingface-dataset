# Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4

## Resumen

Tileward-Qwen4-35B-A3B-TWFP4 es una compresión del modelo Qwen4-35B-A3B desarrollada por Tileward-Inc. Se trata de una variante cuantizada a 4 bits en formato FP4 (TWFP4, formato propietario de Tileward) con activaciones también a 4 bits, que reduce el peso en disco de los 113,65 GB del original a 45,60 GB, un 60% menos (factor 2,5x). El modelo base es un MoE (mezcla de expertos) de Qwen con 35B parámetros totales y 3B activos, publicado bajo licencia Apache-2.0.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión agresiva que mantiene la calidad del original dentro de un margen de 0,42 puntos en MMLU (82,0 frente a 82,4); por otro, advierte de que los pesos no están publicados en Hugging Face y solo se distribuyen bajo petición mediante una reunión con un ingeniero de Tileward. Es, por tanto, un modelo de interés para evaluación técnica pero no directamente descargable.

El modelo está pensado para servir con text-generation-inference y se ha validado en una GPU RTX PRO 6000 Blackwell, donde ocupa 22,0 GiB de VRAM cargado (frente a 66,3 GiB del original), lo que permite cachés de contexto mucho mayores (6.003.611 tokens frente a 1.624.264 al 90% de la tarjeta).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, basada en Qwen4-35B-A3B |
| Parametros totales | 35B (heredados del modelo base) |
| Parametros activos | 3B (heredados del modelo base) |
| Longitud de contexto | Hasta 1.040.384 tokens verificados en la prueba de hechos ocultos (contexto nativo del base no disponible) |
| Tipos de cuantizacion | TWFP4 (4 bits en pesos y 4 bits en activaciones, formato propietario Tileward) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (pesos no publicados en el repositorio; servicio bajo peticion) |

## Arquitectura y entrenamiento

El modelo es una compresión del Qwen4-35B-A3B, un transformer con arquitectura de mezcla de expertos (MoE) de 35B parámetros totales y 3B activos por token. Tileward no describe en la model card el proceso de compresión más allá de indicar que aplica su formato TWFP4, que cuantiza tanto pesos como activaciones a 4 bits. No se detalla el dataset de calibración, el número de tokens usado para la compresión ni si hubo destilación o ajuste fino posterior.

La innovación técnica principal es el formato TWFP4 con activaciones a 4 bits, que según el autor mantiene el rendimiento en MMLU dentro de un punto porcentual del original (82,0 frente a 82,4) y no degrada tareas de tool calling ni de recuperación de hechos ocultos en contexto largo. El autor declara que el modelo es "level with the original" en hechos inventados, tool calls y hechos ocultos. No se especifica si se aplicó RLHF o DPO en la compresión; se asume que el modelo base ya los incorpora.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Tool calling / function calling: el autor reporta 600 de 600 tool calls correctas con thinking activado (frente a 590 de 600 del original).
- Razonamiento multi-paso con modo thinking (etiquetas think mencionadas en la model card del base, no reproducidas aquí).
- Recuperación de hechos en contexto largo: 80 de 80 hechos ocultos encontrados hasta 1.040.384 tokens.
- Capacidades multilingües: no disponible (los idiomas no están declarados en el repositorio).
- Visión, audio u otras modalidades: no disponible en la información proporcionada.

## Casos de uso

- Servicio de generación de texto en producción con memoria limitada: al ocupar 22,0 GiB de VRAM cargado frente a 66,3 GiB del original, permite desplegar el modelo en una sola GPU de 24-48 GB y liberar memoria para caché KV, lo que se traduce en contextos efectivos de hasta 6 millones de tokens al 90% de una RTX PRO 6000 Blackwell.
- Procesamiento de documentos largos y recuperación de hechos: la prueba de 80 de 80 hechos ocultos hasta 1.040.384 tokens lo hace adecuado para análisis de contratos, expedientes o corpus extensos donde se necesita localizar información concreta sin truncar el contexto.
- Automatización de agentes con tool calling: las 600 de 600 llamadas correctas con thinking activado lo sitúan como candidato para pipelines de agentes que encadenan funciones externas (APIs, bases de datos, calculadoras) en entornos de producción.
- Atención al cliente multi-turno: el contexto largo y la paridad con el original en hechos inventados (4,9% frente a 5,0%) reducen el riesgo de respuestas fabricadas en conversaciones extensas.
- Generación de documentación técnica y resúmenes: la tasa de "next-word agreement" del 88,1% con el original indica que el texto generado es estilísticamente próximo al modelo sin comprimir, útil para tareas de redacción asistida donde se busca consistencia.
- Evaluación comparativa de técnicas de cuantización: al publicarse junto a las variantes TWX4 (36,40 GB, MMLU 82,3) y TWHX4 (45,36 GB, MMLU 82,2), sirve como referencia para estudiar el compromiso entre tamaño, precisión y latencia en formatos de 4 bits.
- Despliegue con text-generation-inference: el tag del repositorio y el formato indican compatibilidad con TGI, lo que facilita integrarlo en infraestructuras de serving existentes.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Modelo | Tamaño en disco | MMLU (5-shot) |
|---|---|---|
| Qwen4-35B-A3B (original de Qwen) | 113,65 GB | 82,4 |
| Qwen FP8 release | 60,17 GB | 82,6 |
| Tileward Qwen4-35B-A3B TWX4 | 36,40 GB | 82,3 |
| Tileward Qwen4-35B-A3B TWHX4 | 45,36 GB | 82,2 |
| **Tileward Qwen4-35B-A3B TWFP4** | **45,60 GB** | **82,0** |

Comparativa de comportamiento frente al original (misma sesión, una RTX PRO 6000 Blackwell):

| Métrica | Qwen4-35B-A3B | TWFP4 |
|---|---|---|
| Hechos inventados al redactar (menor es mejor) | 5,0% | 4,9% |
| Tool calls correctas de 600, con thinking | 590 | 600 |
| Acuerdo de siguiente palabra con el original | – | 88,1% |
| Hechos ocultos encontrados hasta 1.040.384 tokens | 80 de 80 | 80 de 80 |
| VRAM cargado en la tarjeta | 66,3 GiB | 22,0 GiB |
| Tokens de caché al 90% de la tarjeta | 1.624.264 | 6.003.611 |
| Memoria del servidor | 70,2 GiB | 37,8 GiB |

## Requisitos de hardware

- VRAM estimada para inferencia: 22,0 GiB cargado en GPU según la medición del autor en una RTX PRO 6000 Blackwell.
- GPU recomendadas: RTX PRO 6000 Blackwell (validada por el autor); por tamaño, cabría en GPUs de 24 GB o más (RTX 4090, L4, A10G) siempre que el backend soporte el formato TWFP4.
- ¿Cabe en consumer GPU? Sí, en tarjetas de 24 GB como la RTX 4090, aunque no hay confirmación explícita del autor para ese hardware.
- Opciones de despliegue: text-generation-inference (tag del repositorio); otros backends no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tileward-Qwen4-35B-A3B-TWFP4 | 35B totales / 3B activos (MoE) | hasta 1.040.384 tokens verificados | 82,0 | Apache-2.0 | Bajo petición (pesos no publicados) |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos (MoE) | no disponible | 82,4 | Apache-2.0 | Público en Hugging Face |
| Qwen FP8 release | 35B totales / 3B activos (MoE) | no disponible | 82,6 | Apache-2.0 | Público en Hugging Face |
| Tileward Qwen4-35B-A3B TWX4 | 35B totales / 3B activos (MoE) | no disponible | 82,3 | Apache-2.0 | Bajo petición |
| Tileward Qwen4-35B-A3B TWHX4 | 35B totales / 3B activos (MoE) | no disponible | 82,2 | Apache-2.0 | Bajo petición |

## Limitaciones y advertencias

- Los pesos no están publicados en Hugging Face: el acceso es bajo petición mediante reunión con un ingeniero de Tileward, lo que impide su descarga directa y su uso autónomo.
- El resultado de MMLU (82,0) está declarado por el autor y marcado como no verificado (`verified: false`); no hay validación independiente.
- El formato TWFP4 es propietario de Tileward; no se detalla compatibilidad con backends distintos de text-generation-inference ni con herramientas estándar de cuantización.
- No se declaran los idiomas soportados, por lo que el rendimiento multilingüe no puede evaluarse a partir de la información disponible.
- El autor reporta paridad con el original en hechos inventados, pero la tasa del 4,9% sigue implicando riesgo de alucinación en tareas factuales.
- La licencia Apache-2.0 del modelo base permite uso comercial, pero las condiciones de distribución del binario comprimido por Tileward no se detallan más allá del acceso bajo petición.
- No hay información sobre sesgos conocidos, datos de entrenamiento ni proceso de alineación específico de la compresión.
- El contexto máximo verificado (1.040.384 tokens) corresponde a una prueba de recuperación de hechos, no a una garantía de calidad en toda la ventana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Variante TWX4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWX4
- Variante TWHX4: https://huggingface.co/Tileward-Inc/Tileward-Qwen4-35B-A3B-TWHX4
- Research de Tileward: https://tileward.com/research/a-smaller-qwen4-35b-a3b/
- Metodología de evaluación: https://tileward.com/evals/#compressed-model-qwen4-35b-a3b
- Todas las investigaciones de Tileward: https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
- Reserva de reunión con ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19
