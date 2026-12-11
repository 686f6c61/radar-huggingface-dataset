# thanakara/kben-embedding

## Resumen

kben-embedding es un modelo de embeddings de recuperación (retrieval) especializado en documentación técnica en griego para software empresarial (nóminas y recursos humanos, fiscalidad y ERP). Lo desarrolla el usuario de Hugging Face thanakara y se publica bajo licencia Apache 2.0. Resuelve un problema concreto: la recuperación de pasajes relevantes en un asistente aumentado por recuperación (RAG) sobre bases de conocimiento en griego, un idioma con poca cobertura en los modelos de embeddings generalistas.

Técnicamente es un ajuste fino (fine-tune) completo de Snowflake/snowflake-arctic-embed-l-v2.0, un transformer basado en XLM-RoBERTa con 567.754.752 parámetros. El modelo publicado es un "model soup": la media elemento a elemento de los pesos de dos ajustes finos idénticos salvo por la semilla aleatoria. La innovación principal es el tratamiento del griego escrito en caracteres latinos (greeklish), una superficie de consulta muy frecuente en la práctica y que los modelos base manejan mal.

La relevancia actual radica en su rendimiento medido: sobre consultas de test con artículos nunca vistos en entrenamiento, el nDCG@10 pasa de 0,608 (modelo base) a 0,742 con este modelo, una mejora de +0,134 con intervalo de confianza del 95 % de [+0,111, +0,157] mediante bootstrap pareado sobre 703 consultas. El modelo está pensado para pasajes de hasta 192 tokens con el título del artículo antepuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), fine-tune de Snowflake/snowflake-arctic-embed-l-v2.0 |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como límite formal; entrenado y evaluado con pasajes de hasta 192 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | Griego (el); entrenado con consultas en griego y en greeklish |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de Snowflake/snowflake-arctic-embed-l-v2.0, un encoder transformer de la familia XLM-RoBERTa con 567 millones de parámetros, y aplica un ajuste fino completo. La función de pérdida es CachedMultipleNegativesRankingLoss con escala 20, lote de 64 consultas con sus negativos duros, tasa de aprendizaje 1e-5, calentamiento del 10 % seguido de decaimiento lineal, precisión mixta bf16 (pesos en float32) y hasta 5 épocas. Se conserva la mejor época según nDCG@10 de desarrollo (épocas 3 y 4 para las dos semillas). Una decisión técnica destacable son los lotes conscientes de grupo: ninguna fila de una misma consulta ni ninguna fila cuyos pasajes sean relevantes para la consulta de otra fila comparten lote, para evitar que los negativos en lote empujen lejos las respuestas correctas.

Los datos de entrenamiento proceden de cuatro bases de conocimiento de un único proveedor de software empresarial (nóminas y RR. HH., fiscalidad, ERP), no redistribuidas. El corpus son 1.234 artículos cortados en 9.278 pasajes; 333 de los artículos son notas de versión, conservadas como distractores buscables y sin consultas asociadas. Las consultas son sintéticas, escritas por tres LLM a partir de pasajes de los artículos, ancladas al pasaje de origen, en tres formas (pregunta, descripción de problema y palabras clave) y cada una también en greeklish. Se usan 2.367 consultas para entrenamiento y las particiones se hacen por familia de artículos, de modo que los artículos de test nunca se ven en entrenamiento. En total hay 5.226 filas de entrenamiento (2.613 pares consulta-pasaje, cada uno una vez con la consulta en griego y otra con su greeklish), con hasta 4 negativos duros por fila extraídos del ranking del propio modelo base (puntuación inferior al 95 % de la del positivo, minería consciente del positivo y nunca un pasaje relevante para la consulta). El modelo final es la media ponderada elemento a elemento de dos ajustes finos con semillas 1 y 11, elegida mediante una regla fijada de antemano: se publica si no es peor que la mejor semilla en desarrollo, donde empata (+0,0004 con IC [+0,0051, +0,0058]).

## Capacidades

- Generación de embeddings de texto para recuperación de pasajes y similitud semántica de frases.
- Recuperación de documentación técnica en griego sobre nóminas, RR. HH., fiscalidad y ERP.
- Manejo de consultas en tres formas: pregunta, descripción de problema y palabras clave.
- Robustez ante superficies de consulta degradadas: sin acentos, todo en mayúsculas, con erratas y en greeklish (griego escrito en letras latinas).
- Soporte de prompts asimétricos: las consultas llevan el prefijo `query: ` y los documentos no llevan prefijo; los vectores se normalizan, por lo que el producto escalar equivale al coseno.
- Compatibilidad con text-embeddings-inference y con endpoints de Hugging Face (etiqueta endpoints_compatible).
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso

- Asistente RAG sobre documentación de nóminas y RR. HH.: el modelo recupera el pasaje exacto que responde a preguntas como el cálculo de la paga extra para trabajadores por horas, con recall@10 de 0,888 en test frente a 0,770 del modelo base.
- Búsqueda interna en bases de conocimiento de ERP: indexar los 9.278 pasajes y servir consultas de empleados con recuperación de los 10 mejores pasajes, aprovechando el nDCG@10 de 0,742 medido sobre artículos no vistos.
- Atención al cliente en griego con consultas informales: la mejora en consultas con erratas (nDCG@10 de 0,727 en test frente a 0,560 del base) y en mayúsculas (0,667 frente a 0,481) lo hace adecuado para textos escritos por usuarios reales.
- Normalización de consultas en greeklish: con un normalizador externo que translitera a griego y restaura acentos, el modelo alcanza 0,736 de nDCG@10 en test (frente a 0,597 del base); sin normalizador, la mejora sobre el base es aún mayor (0,522 frente a 0,096), lo que permite atender a usuarios que escriben en caracteres latinos.
- Deduplicación y agrupación de artículos de ayuda: usar los embeddings normalizados para detectar pasajes casi duplicados entre notas de versión y artículos, apoyándose en la similitud coseno.
- Filtrado de distractores en pipelines de documentación: las notas de versión incluidas como distractores permiten calibrar umbrales de relevancia y descartar resultados de baja puntuación antes de pasarlos al generador.
- Enrutado de consultas a la base de conocimiento correcta (nóminas, fiscalidad o ERP): las mejoras por base de conocimiento en test van de +0,095 a +0,170 en nDCG@10, lo que permite clasificar la consulta por la puntuación de recuperación de cada base.

## Benchmarks y rendimiento

Recuperación de pasajes sobre los 9.278 pasajes completos. Un pasaje es relevante cuando contiene la evidencia con la que se escribió la consulta (grado 2, o 1 si está en una nota de versión). Desarrollo (702 consultas) sirvió para elegir épocas; test (703 consultas, un generador, las tres formas) se puntuó una sola vez tras fijar todas las decisiones.

| Consultas `text` | Dev, base | Dev, este modelo | Test, base | Test, este modelo |
|---|---|---|---|---|
| nDCG@10 | 0,734 | 0,823 | 0,608 | 0,742 |
| recall@1 | 0,567 | 0,665 | 0,425 | 0,553 |
| MRR@10 | 0,694 | 0,786 | 0,561 | 0,699 |
| recall@10 | 0,880 | 0,947 | 0,770 | 0,888 |
| recall@20 | 0,933 | 0,966 | 0,829 | 0,937 |

Superficies de consulta (nDCG@10). `no-accents`, `caps` y `typos` se calculan a partir de cada consulta; `greeklish` se genera; `greeklish/n` es el greeklish tras un normalizador que lo translitera a griego y restaura acentos (no forma parte de este repositorio).

| Superficie | Dev, base | Dev, este modelo | Test, base | Test, este modelo |
|---|---|---|---|---|
| `text` | 0,734 | 0,823 | 0,608 | 0,742 |
| `no-accents` | 0,704 | 0,804 | 0,576 | 0,730 |
| `caps` | 0,556 | 0,748 | 0,481 | 0,667 |
| `typos` | 0,695 | 0,807 | 0,560 | 0,727 |
| `greeklish` | 0,131 | 0,586 | 0,096 | 0,522 |
| `greeklish/n` | 0,713 | 0,805 | 0,597 | 0,736 |

En test, todas las formas de consulta y todas las bases de conocimiento mejoran: pregunta +0,129 [+0,090, +0,168], problema +0,117 [+0,074, +0,159], palabras clave +0,155 [+0,118, +0,194]; por base de conocimiento, de +0,095 a +0,170.

## Requisitos de hardware

- VRAM estimada para inferencia: con 567 millones de parámetros en float32, unos 2,3 GB de pesos; en float16/bf16, aproximadamente 1,2 GB. El repo ocupa 2,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en precisión reducida; A100, H100 o L4 para indexación por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares con 6 GB o más de VRAM.
- Opciones de despliegue: sentence-transformers (librería nativa), text-embeddings-inference (etiqueta text-embeddings-inference), endpoints de Hugging Face (endpoints_compatible) y cualquier servidor compatible con modelos de embeddings de sentence-transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | nDCG@10 en test (este benchmark) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thanakara/kben-embedding | 567 M | pasajes de hasta 192 tokens | 0,742 | Apache 2.0 | Hugging Face |
| Snowflake/snowflake-arctic-embed-l-v2.0 (base) | 567 M | no disponible | 0,608 | no disponible en la información | Hugging Face |
| Otros modelos de embeddings multilingües | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos medidos en la información proporcionada es frente al modelo base, que pierde 0,134 puntos de nDCG@10 en test y mejora de forma especialmente marcada en greeklish (0,096 frente a 0,522). No se dispone de resultados de otros modelos de embeddings sobre este mismo benchmark.

## Limitaciones y advertencias

- Dominio restringido: entrenado sobre documentación de un único proveedor de software empresarial en griego; el rendimiento fuera de ese dominio o de ese idioma no está medido.
- Consultas sintéticas: las consultas de entrenamiento y evaluación las escribieron tres LLM, no usuarios reales, lo que puede inflar el rendimiento respecto a consultas humanas.
- Sesgo de desarrollo: las épocas se eligieron con el conjunto de desarrollo (702 consultas), por lo que esas cifras son optimistas; las de test se puntuaron una sola vez y son la referencia fiable.
- Dependencia de un normalizador externo para greeklish: la mejor cifra en greeklish (0,736 en test) requiere un normalizador que translitera a griego y restaura acentos, que no forma parte del repositorio; sin él, el rendimiento en greeklish es de 0,522.
- Riesgo de alucinación: como modelo de embeddings no genera texto, pero un RAG construido sobre él puede recuperar pasajes irrelevantes cuando la puntuación de similitud es baja; conviene aplicar umbrales y validar los pasajes recuperados.
- Longitud limitada: entrenado y evaluado con pasajes de hasta 192 tokens con el título antepuesto; pasajes más largos pueden degradar la calidad de la representación.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia del modelo base debe verificarse de forma independiente, ya que no se detalla en la información proporcionada.
- Datos no redistribuidos: el corpus de entrenamiento no se publica, por lo que la reproducibilidad completa del ajuste no es posible.
- Cobertura de idiomas: solo griego (y greeklish); no se ha evaluado su comportamiento en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thanakara/kben-embedding
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
