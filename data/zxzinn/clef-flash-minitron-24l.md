# zxzinn/clef-flash-minitron-24l

## Resumen

clef-flash-minitron-24l es un derivado podado en profundidad y destilado del modelo Cloudflare/clef-flash, desarrollado por el usuario zxzinn. Se trata de un modelo híbrido de decisión (pipeline image-text-to-text) construido sobre la arquitectura Qwen3.5, que combina capas GatedDeltaNet con capas de atención completa en una proporción exacta 3:1. El proceso de poda reduce la pila de decodificadores a 24 capas (6 grupos de 3x GatedDeltaNet + 1x FullAttention), pasando de 9,41B a 7,68B parámetros totales, una reducción del 18,39%.

El modelo se ha destilado en dominio general sobre 3.200 registros sin etiquetar de múltiples dominios (MultiNLI, SQuAD v2, AG News, SciQ y tarjetas multimodales de contabilidad, seguridad, enrutamiento y OCR) durante 2 épocas, con un total de 4.022.780 tokens. La destilación combina KL sobre logits del profesor de 9B con alineamiento coseno de estados ocultos de 4096 dimensiones, y el autor verifica explícitamente ausencia de filtración de benchmarks (assert_zero_leakage).

Su relevancia radica en que preserva la compatibilidad completa con el esquema FastJointSchemaHead y el contrato Clef, permitiendo sustituir directamente al modelo base con menos parámetros y soporte de cuantización FP8 por fila (SM89+), caché de prefijo híbrida y empaquetado varlen. Está orientado a toma de decisiones estructuradas (salidas noul, choice y score) más que a generación de texto abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 con grupos 3:1 de GatedDeltaNet + FullAttention (24 capas, 6 grupos) |
| Parametros totales | 7.679.923.312 (7,68B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 por fila nativa (dynamic_per_row, torchao, SM89+); BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido derivado de Qwen3.5 que intercala capas GatedDeltaNet (atención lineal con estado recurrente y convolucional) con capas de atención completa en una proporción invariante 3:1. La poda de profundidad Minitron elimina los grupos de decodificadores [5, 6], dejando 6 grupos de 4 capas cada uno (3 GatedDeltaNet + 1 FullAttention), para un total de 24 capas. Se conserva la dimensión completa de 4096 en la cabeza FastJointSchemaHead, lo que garantiza compatibilidad total con el cargador estándar joint_schema_model.py y con el ecosistema clef-turbo.

El entrenamiento de destilación se realizó sobre 3.200 registros no etiquetados de múltiples dominios (MultiNLI, SQuAD v2, AG News, SciQ, más tarjetas multimodales de contabilidad, seguridad, enrutamiento, contratos largos y OCR), durante 2 épocas y 4.022.780 tokens. La pérdida combina KL sobre logits del profesor de 9B y alineamiento coseno de estados ocultos de 4096 dimensiones. El autor verifica mediante assert_zero_leakage que no hay filtración de los benchmarks de evaluación. Como innovaciones técnicas destacan el soporte de empaquetado varlen con cu_seqlens (que elimina NaN e inversiones de FP8 en lotes multi-petición), la HybridPrefixCache que reutiliza estados recurrentes y convolucionales de GDN más la KV de FullAttention para prefijos de sistema o política compartidos, y la eliminación opcional de los pesos del lm_head (248k de vocabulario) mediante LexicalOptionCache.

## Capacidades

- Toma de decisiones estructuradas en tres modalidades: noul (sí/no), choice (selección entre opciones) y score (puntuación numérica).
- Procesamiento image-text-to-text (multimodal) para tarjetas y documentos con OCR.
- Razonamiento sobre estados estructurados (por ejemplo, validación de campos de factura: subtotal, impuestos, total).
- Destilación de dominio general que cubre clasificación de noticias, respuesta a preguntas extractivas, inferencia de lenguaje natural y preguntas de ciencia.
- Soporte de cuantización FP8 por fila en GPU SM89 o superior, con empaquetado varlen para lotes.
- Caché de prefijo híbrida para reutilización de contexto de sistema o política.
- Capacidades multilingües limitadas a inglés y chino.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Validación automática de facturas y documentos contables: el modelo recibe el estado estructurado (subtotal, impuestos, total) y responde con decisiones noul para verificar coherencia, como muestra el ejemplo de la model card.
- Enrutamiento de tickets de soporte: clasificación choice entre categorías predefinidas usando las tarjetas de enrutamiento del entrenamiento, con la HybridPrefixCache reutilizando la política de enrutamiento como prefijo compartido.
- Extracción y verificación de documentos con OCR multimodal: procesamiento de imágenes de contratos o formularios para decidir si los campos extraídos son válidos, aprovechando la modalidad image-text-to-text.
- Moderación y clasificación de contenido: puntuación score de riesgo sobre textos entrantes, con la ventaja de que el modelo produce una decisión calibrada (ECE de 0,0735 en el benchmark out-of-domain) en lugar de texto libre.
- Preguntas de comprensión sobre contratos largos: la arquitectura híbrida con GatedDeltaNet mantiene estados recurrentes que permiten procesar documentos extensos con menor coste de memoria que la atención completa, respondiendo con decisiones choice o noul.
- Despliegue en GPU de consumo con FP8: la variante dynamic_per_row reduce el uso de VRAM de 13.183,7 MiB a 8.273,7 MiB, lo que permite servir el modelo en tarjetas de 12-16 GB para pipelines de decisión de alto volumen.
- Evaluación de calidad de respuestas generadas por otros modelos: uso como juez ligero (score) sobre pares pregunta-respuesta, sustituyendo al profesor de 9B con una concordancia del 97,33% en el benchmark multi-dominio.

## Benchmarks y rendimiento

Evaluación en dominio general retenido (60 casos, concordancia con el profesor de 9B):

| Variante | Concordancia | KL medio | noul | choice | score | Dif. máx. prob. |
|---|---|---|---|---|---|---|
| Poda 24L zero-shot | 96,51% (166/172) | 0,03316 | 65/67 | 59/60 | 42/45 | 0,2421 |
| Destilado 24L BF16 | 98,84% (170/172) | 0,00281 | 65/67 | 60/60 | 45/45 | 0,184 |
| Destilado 24L + dynamic_per_row (b=1) | 95,93% (165/172) | 0,00288 | 65/67 | 58/60 | 42/45 | 0,1604 |

Benchmark público multi-dominio no visto (300 decisiones sobre MultiNLI, SQuAD v2, AG News, SciQ):

| Variante | Concordancia | KL medio | Dif. máx. prob. |
|---|---|---|---|
| Poda 24L zero-shot | 96,67% (290/300) | 0,02486 | 0,2512 |
| Destilado 24L BF16 | 97,33% (292/300) | 0,00335 | 0,2118 |
| Destilado 24L + dynamic_per_row | 95,33% (286/300) | 0,00443 | 0,2331 |

Benchmark estrictamente fuera de dominio (v4_ocr_hybrid, sin etiquetas duras vistas):

| Variante | VRAM (MiB) | all_100 exacto | original_68 exacto | ECE (10bin) |
|---|---|---|---|---|
| Destilado 24L BF16 | 13.183,7 | 90/100 (211/228) | 65/68 (147/152) | 0,0735 |
| Destilado 24L + dynamic_per_row (b=1) | 8.273,7 | 90/100 (210/228) | 65/68 (147/152) | 0,0722 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13.183,7 MiB en BF16 y 8.273,7 MiB con cuantización FP8 dynamic_per_row (medido en NVIDIA RTX PRO 6000 Blackwell Server Edition).
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell para BF16; GPUs con soporte SM89 o superior (Ada Lovelace, Hopper, Blackwell) para FP8 por fila.
- Cabe en GPU de consumo: sí, en tarjetas de 16 GB o más en BF16, y potencialmente en 12 GB con FP8 (8,3 GB de pesos más overhead).
- Opciones de despliegue: clef-turbo (recomendado, con HybridPrefixCache y empaquetado varlen) o el cargador estándar joint_schema_model.py de transformers sin dependencias extra.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| clef-flash-minitron-24l | 7,68B | No disponible | Apache-2.0 | 24 capas, híbrido 3:1, destilado |
| Cloudflare/clef-flash (profesor) | 9,41B | No disponible | Apache-2.0 | Modelo base, 100% de concordancia de referencia |
| Modelos de decisión comparables | No disponible | No disponible | No disponible | No se identifican alternativas directas en la información disponible |

La comparativa con modelos de la misma categoría (modelos de decisión estructurada con esquema joint) no está disponible en la información proporcionada; el único punto de referencia documentado es el profesor de 9,41B frente al que se mide la concordancia.

## Limitaciones y advertencias

- El modelo está especializado en decisiones estructuradas (noul, choice, score) y no en generación de texto abierta; su uso fuera de ese contrato puede dar resultados pobres.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Riesgo de alucinación en las decisiones: la diferencia máxima de probabilidad frente al profesor alcanza 0,2421 en zero-shot y 0,184 tras destilación, lo que indica casos con incertidumbre relevante.
- La cuantización FP8 reduce la concordancia frente a BF16 (de 98,84% a 95,93% en dominio general y de 97,33% a 95,33% en multi-dominio), por lo que en producción conviene validar el umbral de aceptación.
- La calibración en dominio estrictamente distinto es moderada (ECE de 0,0735), lo que exige umbrales conservadores o calibración posterior en dominios nuevos.
- La poda elimina los grupos de decodificadores [5, 6]; aunque se preserva la invariante 3:1, no se documenta el impacto en tareas fuera del conjunto de evaluación del autor.
- Solo 41 descargas y 0 likes en el momento de la ficha: ecosistema de validación externa muy limitado.
- Licencia Apache-2.0 permite uso comercial, pero al ser un derivado conviene conservar la atribución a Cloudflare/clef-flash.
- El autor verifica ausencia de filtración de benchmarks, pero la evaluación se realizó en una única configuración de hardware (RTX PRO 6000 Blackwell) y con conjuntos de tamaño reducido (60, 300 y 100 casos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zxzinn/clef-flash-minitron-24l
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio clef-turbo: https://github.com/zxzinn/clef-turbo
