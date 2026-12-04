# sahilchachra/Inkling-2-Mini-Uncensored-MXFP4-Mixed

## Resumen

Inkling-2-Mini-Uncensored-MXFP4-Mixed es una conversión a formato MLX del modelo OpenUncensored/Inkling-2-Mini-Uncensored, que a su vez deriva de thinkingmachines/Inkling-2-Mini. Se trata de un modelo de lenguaje y visión con arquitectura MoE (mezcla de expertos) de 26.388.641.280 parámetros totales y aproximadamente 3.400 millones de parámetros activos, con un decodificador con bucles (looped decoder) y entrada de imagen. La variante Uncensored elimina los mecanismos de rechazo del modelo original mediante la edición de las proyecciones de salida de atención en las capas 4 a 23.

La contribución específica de esta ficha es la cuantización mixta para Apple Silicon: los expertos de las capas 0 a 19 se convierten a MXFP4, mientras que los de las capas 20 a 23 conservan su formato nativo MXFP8, y las matrices densas elegibles pasan a MXFP8. El resultado son 17,50 GB de pesos principales en 16 shards, más 0,64 GB del borrador especulativo DSpark. Está pensado para ejecutarse en Macs con 32 GB o más de memoria unificada, aunque también funciona en equipos de 24 GB mediante offload de expertos a SSD.

La relevancia actual radica en que permite ejecutar un modelo multimodal MoE de 26B en hardware de consumo Apple con una degradación medida y documentada frente al checkpoint nativo, algo poco habitual en el ecosistema MLX. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con decodificador con bucles (looped decoder) y torre de visión; transformer con mezcla de expertos |
| Parametros totales | 26.388.641.280 |
| Parametros activos | Aproximadamente 3.400 millones (3.4B) |
| Longitud de contexto | No disponible (la validación solo cubre hasta 2k tokens; no se especifica el máximo) |
| Tipos de cuantizacion | MXFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23, matrices densas elegibles), BF16 (proyecciones o_proj/wo_ud capas 4-23, torre de visión), FP32 (routers, controladores de bucle, queries de atención residual y cross-pass, normas) |
| Idiomas soportados | No disponible (la model card no los enumera) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (16 shards), más mtp.safetensors para el borrador DSpark |
| Tamano del repo | 18,2 GB |
| Modulos cuantizados | 198 (12 passthrough mxfp8, 126 quant mxfp8, 60 requant mxfp4) |
| Error relativo medio introducido | Denso MXFP8: 0,027 (n=126); expertos NVFP4→MXFP4: 0,118 (n=60) |
| Libreria | MLX 0.32.4, mlx-vlm 0.8.1 (commit 91b37cd), transformers 5.16.1 |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un MoE con decodificador con bucles: el bloque decodificador se reutiliza varias pasadas, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Dispone de 26,4B parámetros totales con unos 3,4B activos por token, lo que reduce el coste computacional de inferencia. Incorpora una torre de visión para entrada de imagen, routers con pesos en FP32, controladores de bucle y queries de atención residual y cross-pass también en FP32, además de proyecciones de attention sink y tensores de convolución corta. El checkpoint nativo almacena los expertos de las capas 0 a 19 en NVFP4 (entrenados así) y los de las capas 20 a 23 en MXFP8.

El proceso de conversión de esta variante decodifica cada módulo cuantizado una sola vez a FP32 (códigos FP4 × escalas de bloque E4M3 × escala externa FP32 por experto) y redondea directamente al formato destino, sin paso intermedio de reconstrucción a BF16. La conversión se hace por streaming módulo a módulo con un pico de aproximadamente 9 GB mediante el script `convert.py` incluido en el repo. Los expertos que ya estaban en el formato destino se copian bit a bit. La variante Uncensored del modelo base se obtuvo editando las 20 proyecciones de salida de atención (`o_proj`/`wo_ud`, capas 4-23), que en esta conversión se mantienen en BF16 para no añadir redondeo adicional sobre el cambio que define la variante. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think): la validación muestra que el modelo razona antes de responder en tareas de aritmética, lógica y código.
- Matemáticas: resuelve problemas aritméticos y de palabras (por ejemplo, 17×19 = 323; problema de tipos de interés con resultado 72).
- Generación de código: produce funciones como `is_prime`; en la validación alcanzó el límite de tokens dentro del bloque de razonamiento.
- Comprensión de imágenes: entrada image-text-to-text con torre de visión; identifica formas y colores (círculo rojo, cuadrado azul).
- Recuperación de información en contexto: localiza un código dentro de un prompt de 1645 tokens.
- Traducción: inglés→francés verificado en la validación.
- Capacidad de seguir instrucciones con formato restringido (por ejemplo, listar colores primarios).
- Variante sin rechazos (uncensored): no aplica mecanismos de negativa del modelo original.
- Soporte de decodificación especulativa mediante el borrador DSpark incluido (`mtp.safetensors`).
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Soporte multilingüe: no disponible (solo se verificó inglés→francés).

## Casos de uso

- Asistente conversacional local en Mac: el modelo cabe en 32 GB de memoria unificada y permite conversaciones multi-turno con contexto de hasta varios miles de tokens en hardware de consumo, sin depender de la nube.
- Análisis de imágenes en local: la torre de visión permite clasificar o describir imágenes (formas, colores, contenido) en flujos de trabajo de escritorio, adecuado para prototipos de accesibilidad o catalogación.
- Razonamiento matemático asistido: resuelve problemas aritméticos y de palabras con modo de pensamiento, útil para herramientas educativas o de verificación de cálculos en local.
- Generación de código en entornos de desarrollo Apple: produce funciones y fragmentos de código; puede integrarse en editores o scripts de macOS mediante MLX, aunque conviene limitar la longitud de generación por el coste del modo de pensamiento.
- Procesamiento de documentos con recuperación en contexto: la capacidad de localizar información en prompts de más de 1600 tokens permite extraer datos concretos de contratos, informes o registros.
- Traducción y reescritura de textos: traduce entre idiomas (verificado inglés→francés) y puede usarse para tareas de transformación de texto en pipelines locales.
- Investigación sobre modelos sin censura: la variante uncensored sirve para estudiar comportamientos del modelo sin capas de rechazo, en entornos controlados y con las advertencias de seguridad correspondientes.
- Despliegue con offload en equipos de 24 GB: mediante el offload de expertos a SSD de mlx-vlm (caché de 2,5 GB), el modelo puede ejecutarse en Macs de 24 GB a costa de velocidad (4,4 tok/s en decodificación en un M5 Pro).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una validación de regresión con prompts fijos, decodificación greedy y comparación con el checkpoint nativo, ejecutada en un M5 Pro de 24 GB con offload de expertos a SSD:

| Modelo | Pesos (GB) | Tareas texto | Visión | Acuerdo top-1 vs nativo | KL vs nativo (top-20) | NLL de la continuación nativa | Salidas greedy idénticas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nativo NVFP4/MXFP8 (fuente) | 19,53 | 9/9 | 2/2 | 0,988 | 0 | 0,229 | – |
| MXFP4 | 14,75 | 9/9 | 2/2 | 0,962 | 0,0288 | 0,252 | 1/9 |
| MXFP4-Mixed (este) | 17,50 | 9/9 | 2/2 | 0,972 | 0,0186 | 0,247 | 1/9 |
| MXFP8 | 27,70 | 9/9 | 2/2 | 0,983 | 0,0046 | 0,230 | 1/9 |

Las tareas de texto incluyen aritmética (17×19), un problema de palabras con tipos de interés, capital de Australia, colores primarios con formato restringido, un silogismo, una función `is_prime`, traducción inglés→francés, una explicación benigna de ganzuado y la recuperación de un código en un prompt de 1645 tokens. Las tareas de visión son un círculo rojo y un cuadrado azules sintéticos. El acuerdo top-1 del modelo nativo consigo mismo (0,988) marca el ruido de fondo de la métrica. La velocidad medida con offload en 24 GB fue de 4,4 tok/s en decodificación (el nativo, 3,5 tok/s), limitada por la paginación de expertos desde SSD y no representativa de la velocidad con pesos completamente residentes.

## Requisitos de hardware

- VRAM/memoria unificada: 17,50 GB de pesos principales más 0,64 GB del borrador DSpark; se recomiendan Macs con 32 GB o más para tener el modelo completamente residente.
- En Macs de 24 GB, los 17,5 GB de pesos quedan al límite del conjunto de trabajo GPU por defecto (~18 GB), por lo que debe usarse offload de expertos a SSD (caché de 2,5 GB en la validación).
- GPU recomendadas: Apple Silicon (M-series) con 32 GB o más de memoria unificada; la validación se ejecutó en un M5 Pro de 24 GB con offload.
- GPU de consumo: sí, en Macs Apple Silicon; no está pensado para GPUs NVIDIA (formato MLX, no GGUF ni CUDA).
- Opciones de despliegue: mlx-vlm (versión 0.8.1, commit 91b37cd) con MLX 0.32.4 y transformers 5.16.1; el repo incluye `convert.py` para reproducir la conversión.
- Latencia y throughput: 4,4 tok/s en decodificación con offload de expertos en un M5 Pro de 24 GB; no se dispone de datos de velocidad con pesos residentes.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pesos (GB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MXFP4-Mixed (este) | 26,4B totales / ~3,4B activos | No disponible | 17,50 | Apache 2.0 | Hugging Face (MLX) |
| Inkling-2-Mini-Uncensored (fuente) | 26,4B totales / ~3,4B activos | No disponible | 19,53 (nativo NVFP4/MXFP8) | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (original) | 26,4B totales / ~3,4B activos | No disponible | No disponible | No disponible | Hugging Face (thinkingmachines) |
| Variante MXFP8 de esta conversión | 26,4B totales / ~3,4B activos | No disponible | 27,70 | Apache 2.0 | Incluida en la validación del repo |

La comparación con modelos de otras familias (por ejemplo, MoE multimodales de tamaño similar) no está disponible en la información proporcionada. Dentro de la misma familia, la variante MXFP4-Mixed ofrece un compromiso entre tamaño (17,50 GB) y fidelidad al nativo (acuerdo top-1 de 0,972, KL de 0,0186), mejor que MXFP4 puro y más compacta que MXFP8.

## Limitaciones y advertencias

- La validación es una comprobación de regresión pequeña (9 prompts de texto y 2 de visión), no un benchmark; no cubre MMLU, contexto largo (>2k tokens), múltiples imágenes ni el borrador especulativo.
- El modo de pensamiento puede consumir el presupuesto de generación antes de emitir una respuesta final: en las tareas de silogismo y código, con un límite de 160 tokens nuevos, el modelo seguía dentro del bloque de razonamiento.
- La variante es uncensored: se han eliminado los rechazos del modelo original, lo que implica riesgo de generar contenido inapropiado o dañino; requiere salvaguardas externas en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad factual.
- Idiomas soportados no documentados; solo se verificó inglés→francés, por lo que el rendimiento en castellano u otros idiomas es desconocido.
- Longitud máxima de contexto no especificada; la recuperación en contexto solo se probó con 1645 tokens.
- El formato es exclusivamente MLX: no es ejecutable en GPUs NVIDIA ni en llama.cpp/Ollama sin conversión adicional.
- En equipos de 24 GB la velocidad está limitada por el offload a SSD (4,4 tok/s) y no representa el rendimiento con pesos residentes.
- La licencia Apache 2.0 permite uso comercial, pero la condición uncensored traslada al desplegador la responsabilidad sobre el contenido generado.
- El error relativo medio de cuantización en los expertos requantizados a MXFP4 es de 0,118, superior al de las matrices densas (0,027), lo que puede afectar sutilmente a la calidad en tareas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahilchachra/Inkling-2-Mini-Uncensored-MXFP4-Mixed
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Anuncio del modelo original: https://thinkingmachines.ai/news/inkling-2-mini/
- Repositorio mlx-vlm (commit usado): https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
