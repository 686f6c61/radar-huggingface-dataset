# SceneWorks/qwen4-35b-a3b-heretic-mlx

## Resumen

Qwen4-35B-A3B-heretic-mlx es una redistribución cuantizada del modelo aimeri/Qwen4-35B-A3B-heretic, publicada por SceneWorks para su uso con la librería mlx-llm dentro de su stack de inferencia. Se trata de un modelo multimodal de tipo image-text-to-text, con arquitectura Mixture of Experts (MoE) de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, según indica el propio identificador del modelo. La variante "heretic" del nombre hace referencia al modelo base del que deriva, un ajuste sobre el Qwen4-35B-A3B oficial de Qwen.

El repositorio distribuye tres niveles de pesos completos: una versión q4 (proyecciones, expertos, cabeza MTP y tabla de búsqueda en 4 bits; embedding de tokens y cabeza de salida en 8 bits; el resto en bf16, incluido el codificador de visión), una versión q8 (los mismos componentes en 8 bits) y una versión bf16 con los archivos del modelo fuente sin modificar. Las cuantizaciones q4 y q8 son grupos afines MLX de tamaño 64, legibles por mlx-llm; otros motores de inferencia pueden no cargarlas correctamente.

El modelo es relevante para desarrolladores que trabajan en el ecosistema Apple Silicon y necesitan desplegar un modelo multimodal MoE grande con pesos ya preparados para MLX. Su licencia Apache-2.0 facilita el uso comercial, aunque la naturaleza "heretic" del ajuste y la falta de documentación sobre idiomas o benchmarks obligan a evaluarlo con cautela antes de llevarlo a producción. El tamaño del repositorio (208,6 GB) refleja que incluye los tres niveles de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal (image-text-to-text) |
| Parametros totales | 35.000 millones (según denominación del modelo) |
| Parametros activos | 3.000 millones por token (según denominación del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (grupos afines MLX de 64), q8 (grupos afines MLX de 64), bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo es un MoE multimodal con 35.000 millones de parámetros totales y 3.000 millones activos, derivado de aimeri/Qwen4-35B-A3B-heretic, que a su vez parte de Qwen/Qwen4-35B-A3B. La model card menciona componentes específicos: un codificador de visión, una cabeza MTP (multi-token prediction), una tabla de búsqueda (lookup table) y proyecciones y expertos propios de la arquitectura MoE. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica documentada en esta redistribución es la receta de cuantización: en q4 se mantienen en 4 bits las proyecciones, los expertos, la cabeza MTP y la tabla de búsqueda, mientras que el embedding de tokens y la cabeza de salida se elevan a 8 bits y el codificador de visión se conserva en bf16. En q8 todos los componentes citados pasan a 8 bits salvo el codificador de visión, que sigue en bf16. El repositorio incluye un archivo DIFFERENCES_FROM_OFFICIAL.json que enumera cada tensor en el que el modelo fuente difiere del release oficial de Qwen, y señala que ninguna de esas diferencias afecta al codificador de visión, la tabla de búsqueda ni la cabeza MTP. No se dispone de información sobre el proceso de ajuste que da lugar a la variante "heretic".

## Capacidades

- Generación de texto y razonamiento general, heredadas de la familia Qwen4.
- Procesamiento de imágenes y texto combinados (pipeline image-text-to-text), con codificador de visión incluido en los tres niveles de pesos.
- Capacidad de predicción multi-token mediante la cabeza MTP incluida en el modelo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (thinking mode): no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: los pesos q4 y q8 están preparados para mlx-llm, lo que permite ejecutar un MoE de 35.000 millones de parámetros en equipos con memoria unificada de Apple, aprovechando que solo se activan 3.000 millones de parámetros por token.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o páginas escaneadas junto a instrucciones textuales para extraer información estructurada.
- Prototipado de asistentes multimodales: el nivel q4 reduce el espacio en disco y memoria frente a bf16, lo que facilita iterar sobre prompts y flujos de conversación en estaciones de trabajo locales antes de escalar.
- Evaluación de modelos ajustados: la inclusión del nivel bf16 sin modificar permite comparar el comportamiento del modelo fuente con las versiones cuantizadas y medir la degradación introducida por la cuantización.
- Investigación sobre cuantización MLX: los archivos SOURCE_REVISION.json y DIFFERENCES_FROM_OFFICIAL.json documentan la receta y las diferencias tensor a tensor, lo que sirve para estudiar el impacto de grupos afines de 64 en modelos MoE multimodales.
- Despliegue en pipelines de SceneWorks: el modelo está empaquetado específicamente para el stack SceneWorks/inference con mlx-llm, por lo que encaja en flujos internos que ya usen esa infraestructura.
- Experimentación con modelos de licencia permisiva: la licencia Apache-2.0 permite integrar el modelo en productos comerciales, siempre que se validen previamente sus sesgos y su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio completo ocupa 208,6 GB e incluye los tres niveles; el nivel q4 es el más ligero y el bf16 el más pesado, pero no se proporcionan cifras exactas por nivel.
- Al ser pesos MLX, el destino natural es hardware Apple Silicon con memoria unificada; no se documenta compatibilidad con GPUs NVIDIA.
- GPU recomendadas: no disponible; para MLX se presupone Apple Silicon (familias M-series), sin modelos concretos especificados.
- ¿Cabe en GPU de consumo? No disponible; dependerá del nivel de cuantización y de la memoria unificada del equipo.
- Opciones de despliegue: mlx-llm (soporte explícito); otros motores pueden no cargar las cuantizaciones q4 y q8 por usar grupos afines MLX de 64.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SceneWorks/qwen4-35b-a3b-heretic-mlx | 35B totales / 3B activos (MoE) | no disponible | Apache-2.0 | Pesos MLX (q4, q8, bf16) en Hugging Face |
| aimeri/Qwen4-35B-A3B-heretic | 35B totales / 3B activos (MoE) | no disponible | no disponible | Modelo fuente del que deriva esta redistribución |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | no disponible | Release oficial de Qwen |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La variante "heretic" implica un ajuste sobre el modelo oficial cuyas características y motivación no se documentan; conviene auditar su comportamiento antes de usarla en producción.
- El archivo DIFFERENCES_FROM_OFFICIAL.json confirma que el modelo fuente difiere del release oficial de Qwen en varios tensores (fuera del codificador de visión, la tabla de búsqueda y la cabeza MTP), por lo que los resultados pueden no coincidir con los del modelo oficial.
- Las cuantizaciones q4 y q8 usan grupos afines MLX de 64 y están pensadas para mlx-llm; otros motores pueden no cargarlas o producir salidas incorrectas.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación.
- No se documentan la longitud de contexto ni los requisitos exactos de memoria por nivel de cuantización, lo que dificulta planificar el despliegue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.
- La licencia Apache-2.0 permite uso comercial, pero debe verificarse que el modelo fuente y el release oficial de Qwen mantengan condiciones compatibles para el uso previsto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SceneWorks/qwen4-35b-a3b-heretic-mlx
- Modelo base: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic
- Revisión del modelo base citada: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic/tree/589cbbc5b9ca330aaed92a76742048c4614c4059
- Release oficial de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
