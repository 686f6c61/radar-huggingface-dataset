# Osam-2025/quantosimo-maths-marking-v1.1

## Resumen

QuantOsimo Maths Marking Model v1.1 es un adaptador LoRA de tipo prototipo de investigación, desarrollado por el usuario Osam-2025, que se monta sobre la copia de Unsloth de Phi-3.5-mini-instruct (`unsloth/Phi-3.5-mini-instruct`). El adaptador se ha entrenado con preguntas de Matemáticas de los exámenes británicos GCSE, AS-Level y A-Level, junto con sus esquemas de calificación oficiales (mark schemes) de las juntas AQA, Pearson Edexcel y OCR. Su objetivo declarado es la investigación en evaluación automatizada y modelado de esquemas de corrección.

El modelo es relevante como caso de estudio metodológico: el propio autor documenta de forma explícita que el adaptador no ha sido entrenado para comparar respuestas de estudiantes con un esquema, ya que los datos de entrenamiento no contienen respuestas de alumnos ni puntuaciones otorgadas. La model card advierte que QuantOsimo no utiliza este modelo en producción y que el adaptador no ha demostrado capacidad de corregir trabajo estudiantil. Se trata, por tanto, de un artefacto de investigación con limitaciones declaradas y sin evaluación formal.

Técnicamente, el adaptador LoRA (r=16, alpha=16, 3 épocas, longitud máxima de 512 tokens) se entrenó sobre una base cuantizada a 4 bits usando Unsloth y el `SFTTrainer` de TRL en una única GPU Tesla T4 de Kaggle durante 116 minutos. El modelo base Phi-3.5-mini-instruct aporta la arquitectura transformer subyacente, mientras que el adaptador añade el ajuste específico al dominio de esquemas de calificación de matemáticas del currículo del Reino Unido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre transformer decoder-only Phi-3.5-mini-instruct |
| Parametros totales | no disponible (adaptador LoRA; el modelo base Phi-3.5-mini-instruct tiene 3.800 millones) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en entrenamiento (la del modelo base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | Base entrenada en 4-bit (bnb-4bit); adaptador cargado en fp16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `unsloth/Phi-3.5-mini-instruct-bnb-4bit`, una copia de Phi-3.5-mini-instruct con proyecciones q/k/v/o y gate/up/down separadas, cuantizada a 4 bits. El ajuste se realizó mediante LoRA con rango 16 y alpha 16, usando Unsloth y el `SFTTrainer` de TRL, durante 3 épocas con una longitud máxima de secuencia de 512 tokens. El entrenamiento se ejecutó en una única GPU Tesla T4 (había dos disponibles) de Kaggle y duró 116 minutos. El adaptador contiene 224 módulos LoRA.

Los datos de entrenamiento provienen de exámenes de años 2018-2022 y 2025 (excluyendo 2023 y 2024 para poder hacer una comprobación fuera de distribución), con 4.066 ejemplos en el fichero, de los cuales 3.659 se usaron para entrenamiento y 407 para validación. Los 407 ejemplos de validación proceden de los mismos años que los de entrenamiento, por lo que no constituyen un conjunto de test independiente. Cada ejemplo contiene una instrucción de examinador, la pregunta con su puntuación total y el texto del esquema de calificación oficial, pero ningún ejemplo incluye respuestas de estudiantes ni puntuaciones otorgadas. Los datos completos no se publican por derechos de autor de las juntas examinadoras; hay una muestra de 98 ejemplos en el dataset `Osam-2025/uk-gcse-alevel-maths-markschemes-2018-2025`.

## Capacidades

- Generación de texto con formato de esquema de calificación de matemáticas del currículo británico (GCSE Foundation y Higher, AS-Level y A-Level).
- Reproducción de la estructura y el vocabulario de preguntas y mark schemes de AQA, Edexcel y OCR.
- Generación de líneas de esquema con tipos de marca (M1, A1, B1, etc.) y descripciones, aunque con frecuencia vacías o alteradas.
- No se ha demostrado capacidad de comparar respuestas de estudiantes con esquemas ni de otorgar puntuaciones.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés.
- No se documentan modos especiales (thinking, visión, audio).
- El adaptador no ha sido evaluado con respuestas reales o sintéticas de estudiantes.

## Casos de uso

- Investigación en evaluación automatizada: el adaptador sirve como artefacto para estudiar cómo un modelo pequeño ajustado con LoRA reproduce el formato de esquemas de calificación, sin pretender sustituir a un examinador humano.
- Estudio de modelado de mark schemes: permite analizar la estructura y el vocabulario de los esquemas oficiales de AQA, Edexcel y OCR en el dominio de matemáticas, útil para construir taxonomías de tipos de marca.
- Generación de datos sintéticos de formato: puede emplearse para producir ejemplos con la estructura de un esquema de calificación, siempre que se validen manualmente y no se usen como corrección real.
- Reproducción de experimentos de ajuste fino: sirve como referencia metodológica para entrenar adaptadores LoRA sobre bases cuantizadas a 4 bits en hardware de consumo (una T4) con Unsloth y TRL.
- Análisis de fallos en modelos pequeños: los bucles y las repeticiones documentadas en la comprobación de cordura lo convierten en un caso útil para estudiar degeneración en generación con modelos pequeños y ajuste fino.
- Docencia e investigación sobre el currículo británico de matemáticas: permite explorar cómo se formulan las preguntas y los criterios de puntuación en GCSE, AS y A-Level, con fines educativos y de análisis curricular.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una comprobación de cordura (sanity check) sobre 50 preguntas de 2023 y 2024, pero el autor indica explícitamente que no es un benchmark y que las salidas no se puntuaron. Los resultados cualitativos de esa comprobación fueron: 42 de 50 salidas iniciaron un nuevo bloque "### Response:", 31 repitieron el bloque "Examiner Notes" al menos dos veces hasta el límite de tokens, muchas líneas tenían descripciones vacías o tipos de marca distintos a los del esquema, y ninguna otorgó ni discutió puntuaciones para una respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA es pequeño (repo de 0,1 GB), pero requiere cargar el modelo base Phi-3.5-mini-instruct (3.800 millones de parámetros). En fp16, el base necesita aproximadamente 8 GB de VRAM; en 4-bit, alrededor de 2-3 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en fp16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4090, A100, H100). Para la base en 4-bit, bastan 4 GB.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más para fp16 y en tarjetas con 4-6 GB para la base cuantizada a 4 bits.
- Opciones de despliegue: PEFT con Transformers (carga del adaptador sobre `unsloth/Phi-3.5-mini-instruct`), llama.cpp u Ollama si se fusiona el adaptador con el base, y vLLM o TGI para servir el modelo fusionado.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El entrenamiento se completó en 116 minutos en una T4, pero no se documentan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuantOsimo Maths Marking v1.1 | Adaptador LoRA sobre Phi-3.5-mini-instruct (3.800 M) | 512 tokens en entrenamiento | Sin benchmark; comprobación de cordura cualitativa con bucles | Apache 2.0 | Hugging Face (51 descargas) |
| Phi-3.5-mini-instruct (modelo base) | 3.800 M | 128.000 tokens (según especificaciones de Microsoft) | Benchmarks publicados por Microsoft | MIT | Hugging Face |
| Modelos de corrección automática de matemáticas de propósito general | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de corrección de matemáticas del currículo británico en la información proporcionada. La comparación con el modelo base es la más directa, ya que el adaptador se monta sobre él.

## Limitaciones y advertencias

- Bucles y salidas infieles: en la comprobación de cordura, la mayoría de las salidas entraron en bucle y muchas líneas del esquema estaban vacías o alteradas. La causa no se investigó y no se probaron otras configuraciones de generación. No debe usarse la salida en bruto como esquema de calificación ni como resultado de corrección.
- Entrada corrupta: algunas preguntas se extrajeron de PDF con ecuaciones rotas, símbolos perdidos o líneas desordenadas, especialmente en exámenes de OCR y A-Level. El mismo ruido está presente en los datos de entrenamiento y no se ha medido su efecto.
- Base incorrecta en el código de carga anterior: las versiones previas de la model card cargaban el adaptador sobre `microsoft/Phi-3.5-mini-instruct`, que fusiona las proyecciones objetivo (`qkv_proj`, `gate_up_proj`), por lo que PEFT aplica solo `o_proj` y `down_proj` (64 de los 224 módulos LoRA). Debe cargarse sobre `unsloth/Phi-3.5-mini-instruct`.
- Entrenamiento en 4-bit y carga en fp16: el adaptador se entrenó sobre una base cuantizada a 4 bits y se carga en fp16, por lo que las salidas pueden diferir ligeramente de las del momento del entrenamiento.
- Solo matemáticas y solo especificaciones del Reino Unido (AQA, Edexcel, OCR).
- No evaluado con respuestas reales o sintéticas de estudiantes; no ha demostrado capacidad de corrección.
- No debe usarse para corregir trabajo de estudiantes reales ni para tomar decisiones sobre ellos sin una evaluación propia frente a puntuaciones de examinadores.
- Riesgo de sesgo y alucinación: no documentado específicamente, pero la naturaleza de prototipo y los bucles observados implican un riesgo alto de generar contenido no fiel al esquema.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor restringe explícitamente el uso previsto a la investigación y desaconseja el uso en producción para evaluación de estudiantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Osam-2025/quantosimo-maths-marking-v1.1
- Dataset de muestra (98 ejemplos): https://huggingface.co/datasets/Osam-2025/uk-gcse-alevel-maths-markschemes-2018-2025
- Modelo base (copia de Unsloth): https://huggingface.co/unsloth/Phi-3.5-mini-instruct
- Modelo base original: https://huggingface.co/microsoft/Phi-3.5-mini-instruct
