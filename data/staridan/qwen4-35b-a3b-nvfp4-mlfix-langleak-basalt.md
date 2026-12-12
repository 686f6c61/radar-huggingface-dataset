# staridan/Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt

## Resumen

Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt es un paquete de pesos cuantizados en NVFP4 para el runtime Basalt, derivado del modelo Qwen4-35B-A3B de Alibaba. No se trata de un modelo entrenado desde cero, sino de una compilación comunitaria publicada por el usuario staridan que integra en los pesos dos correcciones LoRA de terceros para mitigar la fuga de idioma (language leak) que afecta al modelo base en respuestas no inglesas. El paquete está pensado para descargarse como un único fichero `.basalt` y ejecutarse directamente, sin necesidad de soporte de LoRA en tiempo de ejecución ni de un proceso de fusión manual.

El modelo subyacente, Qwen4-35B-A3B, es una arquitectura Mixture-of-Experts con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, según se deduce de su nomenclatura. La compilación incorpora dos adaptadores: el Multilingual-Fix de LPFchan (LoRA de rango 37 sobre la cabeza de salida `lm_head`, orientado a eliminar caracteres CJK, kana y hangul espurios) y el langleak-fix de Baguvics (LoRA de rango 16 sobre proyecciones de atención y GDN, orientado a evitar la mezcla de palabras latinas entre idiomas).

La relevancia de esta ficha es doble: por un lado, documenta una solución práctica a un problema reportado en el repositorio oficial de Qwen (fuga de idioma en aproximadamente 25 de cada 60 respuestas en ruso a temperatura 0,7 según mediciones de la comunidad); por otro, ilustra un flujo de cuantización y fusión de LoRA sobre pesos NVFP4 sin GPU, empleando numpy en CPU. La licencia es Apache 2.0 y el paquete declara soporte para 18 idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con proyecciones GDN (atención lineal) |
| Parámetros totales | 35B (según nomenclatura del modelo base) |
| Parámetros activos | ~3B (según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (pesos), int8 por filas en secciones `dense_i8`, BF16 en tensores de pool |
| Idiomas soportados | ru, en, uk, de, fr, es, it, pl, hu, el, ar, he, ja, ko, zh, th, hi, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (paquete binario propio del runtime Basalt); origen BF16 en safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 35B parámetros totales y unos 3B activos por token. La model card del paquete menciona explícitamente proyecciones GDN (atención lineal) junto a proyecciones de atención convencionales, lo que sugiere una arquitectura híbrida que combina capas de atención estándar con capas de atención lineal. El paquete Basalt almacena estas proyecciones en un orden de cabecera distinto al del checkpoint original (orden «GGUF value-head»), y la conversión requiere una transformación específica de filas (`vrows`, `zrows`) documentada en el conversor oficial del runtime.

Esta compilación no entrena el modelo: parte del paquete NVFP4 `jesdga/Qwen4-35B-A3B-Basalt` (34 384 266 513 bytes) y del paquete intermedio `pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt` v3.2 (34 396 851 560 bytes), que ya incluía el adaptador Multilingual-Fix. Sobre esa base se fusiona el adaptador langleak de Baguvics mediante una técnica de «inserción puntual»: se descargan cinco shards BF16 del checkpoint original (15,16 GiB), se fusiona cada uno de los 190 módulos objetivo con la fórmula `W' = W + (α/r)·B·A` en float32 (α = 16, r = 16, escala 1,0), se redondea a BF16 con round-to-nearest-even, se aplica la transformación de orden GDN y se cuantiza a int8 por filas (`scale = f32(amax/127)`, códigos con redondeo nearest-ties-to-even y recorte a ±127). Los tensores de pool `ssm_alpha` y `ssm_beta` se conservan en BF16 sin cuantizar. Todo el proceso se ejecuta en CPU con numpy, sin GPU ni calibración con vLLM.

El paquete final tiene 34 410 449 077 bytes y SHA256 `2f0068ecfb187269a642e1823e136628736b322d6766c0f5e3590cb156922495`. El autor verifica que el SHA256 del paquete base coincide con el publicado por pierpaolo v3.2, garantizando que la compilación parte de un origen auténtico.

## Capacidades

- Generación de texto multilingüe en 18 idiomas declarados, con mitigación específica de la fuga de idioma en respuestas no inglesas.
- Razonamiento y generación de código, heredados del modelo base Qwen4-35B-A3B (no se detallan capacidades específicas en la información disponible).
- Corrección de dos modos de fuga: inserción de caracteres CJK, kana y hangul (corregida por el adaptador de LPFchan sobre `lm_head`) y mezcla de palabras latinas entre idiomas (corregida por el adaptador de Baguvics sobre atención y GDN).
- Ejecución mediante el runtime Basalt con un único fichero `.basalt`, sin soporte de LoRA en tiempo de ejecución.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de pensamiento: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de asistentes multilingües en producción: el paquete integra ambas correcciones de fuga de idioma, por lo que un servicio que atienda a usuarios en ruso, alemán, japonés o español reduce la aparición de caracteres chinos o palabras inglesas espurias sin necesidad de post-procesado adicional.
- Sustitución directa de LoRA en tiempo de ejecución: al estar los adaptadores fusionados en los pesos, entornos con el runtime Basalt que no soportan carga dinámica de LoRA pueden beneficiarse de las correcciones descargando un solo fichero.
- Evaluación comparativa de correcciones comunitarias: investigadores que estudien la fuga de idioma pueden usar este paquete como referencia frente al modelo base sin corregir y frente a las variantes con una sola corrección.
- Servicios de traducción y localización: el soporte declarado de 18 idiomas y la reducción de mezcla léxica lo hacen adecuado para pipelines de traducción automática que requieran coherencia monolingüe por segmento.
- Atención al cliente en mercados de Europa del Este y Asia: la cobertura de ruso, ucraniano, polaco, húngaro, griego, árabe, hebreo, japonés, coreano, chino, tailandés, hindi y vietnamita permite atender múltiples mercados con un único modelo.
- Generación de contenido editorial multilingüe: la corrección de mezcla de palabras latinas entre lenguas afines (por ejemplo, español, italiano y francés) reduce el riesgo de contaminación cruzada en textos generados.
- Inferencia en infraestructura con memoria limitada: la cuantización NVFP4 reduce el tamaño del paquete a unos 34,4 GB, lo que facilita su despliegue en GPUs con 48 GB o más sin recurrir a BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card únicamente aporta una medición cualitativa de la comunidad sobre el problema de fuga: aproximadamente 25 de cada 60 respuestas en ruso presentaban contaminación lingüística con el modelo original a temperatura 0,7. No se proporcionan métricas de precisión, MMLU, HumanEval ni comparaciones cuantitativas tras aplicar las correcciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el paquete pesa 34 410 449 077 bytes (aproximadamente 32 GB), por lo que se requiere una GPU con al menos 40 GB de memoria para cargar los pesos NVFP4 completos, más margen para el contexto y los estados de activación.
- GPU recomendadas: A100 (40 GB o 80 GB), H100 (80 GB), L40S (48 GB) o GPUs con 48 GB o más. En GPUs de 24 GB (RTX 4090, RTX 3090) no cabe el paquete completo en NVFP4.
- Cabe en consumer GPU: no en configuraciones de una sola GPU de 24 GB; sí en GPUs profesionales de 48 GB o en configuraciones multi-GPU.
- Opciones de despliegue: el paquete está diseñado exclusivamente para el runtime Basalt, que consume ficheros `.basalt`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible en la información proporcionada.
- Requisitos para la construcción del paquete (no para inferencia): CPU con numpy, 15,16 GiB de descarga de shards BF16 y espacio en disco para el paquete resultante de 34,4 GB. No requiere GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt (este paquete) | 35B totales / ~3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, runtime Basalt |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 | Apache 2.0 (según modelo base) | Hugging Face |
| jesdga/Qwen4-35B-A3B-Basalt | 35B totales / ~3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, runtime Basalt |
| pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt v3.2 | 35B totales / ~3B activos | no disponible | NVFP4 | Apache 2.0 | Hugging Face, runtime Basalt |

La diferencia principal frente a las alternativas es la integración simultánea de ambos adaptadores de corrección de fuga de idioma, ausente en el paquete de pierpaolo (solo mlfix) y en el de jesdga (sin correcciones). El modelo base en BF16 ofrece mayor fidelidad numérica pero requiere más memoria y no incorpora las correcciones.

## Limitaciones y advertencias

- Es una compilación comunitaria no afiliada a Qwen ni a Alibaba; la calidad de las correcciones depende de los adaptadores de terceros y no de un proceso de validación oficial.
- Los benchmarks de rendimiento tras aplicar las correcciones no están publicados, por lo que no puede confirmarse cuantitativamente la mejora ni posibles regresiones en otras tareas.
- La corrección de fuga de idioma se ha medido de forma cualitativa (25 de 60 respuestas en ruso); no se documentan tasas de error en el resto de los 18 idiomas declarados.
- Riesgo de alucinación: inherente al modelo base Qwen4-35B-A3B; la información disponible no cuantifica este riesgo ni el efecto de las correcciones sobre él.
- Limitaciones de contexto: la longitud de contexto del modelo base no se especifica en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el paquete depende del runtime Basalt; conviene verificar la licencia de dicho runtime antes de un despliegue en producción.
- El paquete solo es compatible con el runtime Basalt; no se garantiza su uso con vLLM, llama.cpp, Ollama u otros motores de inferencia.
- La fusión de LoRA se realizó en CPU con numpy y redondeo a BF16 antes de la cuantización a int8 por filas; este proceso introduce una pérdida de precisión adicional respecto a una fusión en BF16 nativo.
- El paquete no incluye soporte de LoRA en tiempo de ejecución, por lo que no es posible aplicar adaptadores adicionales sin reconstruir el fichero.

## Enlaces

- Página del modelo en Hugging Face: https://huggingface.co/staridan/Qwen4-35B-A3B-NVFP4-mlfix-langleak-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete NVFP4 de origen (jesdga): https://huggingface.co/jesdga/Qwen4-35B-A3B-Basalt
- Paquete intermedio con mlfix (pierpaolo): https://huggingface.co/pierpaolo/Qwen4-35B-A3B-NVFP4-mlfix-Basalt
- Adaptador Multilingual-Fix (LPFchan): https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Adaptador langleak-fix (Baguvics): https://huggingface.co/Baguvics/Qwen4-35B-A3B-langleak-fix-LoRA
- Issue sobre fuga de idioma en Qwen4: https://github.com/QwenLM/Qwen4/issues/15
- Conversor oficial del runtime Basalt: https://github.com/jesdga95/basalt
