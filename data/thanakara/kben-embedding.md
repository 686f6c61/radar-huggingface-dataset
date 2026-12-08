# thanakara/kben-embedding

## Resumen

kben-embedding es un modelo de embeddings de recuperación (retrieval) especializado en documentación técnica griega de software empresarial: nóminas y recursos humanos, fiscalidad y ERP. Lo desarrolla el usuario thanakara y parte de un ajuste fino de Snowflake/snowflake-arctic-embed-l-v2.0, un transformer XLM-RoBERTa de aproximadamente 568 millones de parámetros. Su propósito es alimentar un asistente con generación aumentada por recuperación (RAG) sobre bases de conocimiento en griego, un idioma con poca cobertura en modelos de embeddings generalistas.

La innovación principal no está en la arquitectura, sino en el procedimiento de entrenamiento: el modelo publicado es un "model soup", la media elemento a elemento de los pesos de dos ajustes finos completos que solo difieren en su semilla aleatoria. Sobre consultas de test con artículos nunca vistos en entrenamiento, el nDCG@10 pasa de 0,608 (modelo base) a 0,742, una mejora de +0,134 con intervalo de confianza del 95 % de [+0,111, +0,157] calculado por bootstrap emparejado sobre 703 consultas.

Es relevante ahora porque demuestra que un ajuste fino bien diseñado sobre datos sintéticos y negativos duros puede recuperar decenas de puntos de rendimiento en un dominio y un idioma concretos con un coste de entrenamiento modesto, y porque aborda de forma explícita el fenómeno del greeklish (griego escrito con caracteres latinos), habitual en consultas reales de usuarios y prácticamente inexistente en los corpus de entrenamiento convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), base Snowflake/snowflake-arctic-embed-l-v2.0 |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | entrenado y evaluado con pasajes de hasta 192 tokens; contexto máximo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors en bf16/fp32; compatible con text-embeddings-inference) |
| Idiomas soportados | griego (el); capacidad multilingue heredada del modelo base no evaluada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer bidireccional de la familia XLM-RoBERTa, heredado del checkpoint Snowflake/snowflake-arctic-embed-l-v2.0. La salida se normaliza, de modo que el producto escalar equivale a la similitud coseno. Las consultas llevan el prefijo `query: ` (igual que el modelo base) y los documentos no llevan prefijo. Cada pasaje se indexa con el título del artículo delante en el formato `title + "\n\n" + passage`, y el entrenamiento y la evaluación se hicieron con pasajes de como máximo 192 tokens.

Los datos de entrenamiento proceden de cuatro bases de conocimiento de un único proveedor de software empresarial: 1.234 artículos troceados en 9.278 pasajes, de los cuales 333 artículos son notas de versión que se conservan como distractores recuperables (no se generó ninguna consulta a partir de ellos). Las consultas son sintéticas, escritas por tres LLM a partir de pasajes concretos, en tres formas (pregunta, descripción de problema y palabras clave) y cada una también en greeklish. El conjunto de entrenamiento usa 2.367 consultas y 5.226 filas (2.613 pares consulta-pasaje, cada uno una vez con la consulta en griego y otra en greeklish), con hasta 4 negativos duros por fila minados del ranking del propio modelo base (pasajes con puntuación inferior al 95 % de la del positivo, con minería consciente del positivo y nunca un pasaje relevante para la consulta). Los splits se hacen por familia de artículos, de modo que los artículos de test nunca aparecen en entrenamiento.

El ajuste fino es completo, con `CachedMultipleNegativesRankingLoss` (escala 20), lotes de 64 consultas con sus negativos duros, tasa de aprendizaje 1e-5, 10 % de warmup y decaimiento lineal, bf16 y hasta 5 épocas. Dos detalles técnicos destacables: los lotes son conscientes de grupo (ninguna fila de una misma consulta ni ninguna fila cuyos pasajes sean relevantes para la consulta de otra comparten lote, para que los negativos in-batch no empujen lejos respuestas correctas) y se conserva la mejor época según nDCG@10 de desarrollo (épocas 3 y 4 para las dos semillas). El soup promedia los pesos de los dos ajustes (semillas 1 y 11, lotes independientes) y se publicó según una regla fijada de antemano: solo si no empeora respecto a la mejor semilla en desarrollo, donde empata (+0,0004 con IC 95 % de [-0,0051, +0,0058]).

## Capacidades

- Generación de embeddings de texto para recuperación de pasajes (feature extraction y sentence similarity).
- Búsqueda semántica sobre documentación técnica griega de nóminas, RR. HH., fiscalidad y ERP.
- Robustez ante superficies de consulta degradadas: sin acentos, todo en mayúsculas, con erratas y en greeklish.
- Consultas en greeklish sin normalizador externo: nDCG@10 de test de 0,522 frente a 0,096 del modelo base.
- Codificación asimétrica consulta/documento mediante `encode_query` y `encode_document`, con prefijo `query: ` solo en la consulta.
- Integración con sentence-transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es exclusivamente un encoder de recuperación.

## Casos de uso

- Asistente RAG de soporte interno: indexar las cuatro bases de conocimiento (9.278 pasajes) y recuperar los fragmentos relevantes para preguntas de empleados sobre nóminas, retenciones o módulos del ERP; el modelo está entrenado exactamente con ese formato título + pasaje.
- Buscador de ayuda en producto: los usuarios finales escriben a menudo en mayúsculas, sin acentos o con erratas; el modelo mantiene nDCG@10 de test de 0,667 en mayúsculas y 0,727 con erratas frente a 0,481 y 0,560 del base.
- Atención al cliente en griego informal: la consulta en greeklish es frecuente en canales de chat; el modelo la resuelve con 0,522 de nDCG@10 de test sin normalizador previo, lo que evita construir y mantener un transliterador.
- Localización de artículos normativos y fiscales: para preguntas de tipo "¿cómo se calcula el aguinaldo de Navidad para trabajadores por horas?", el modelo recupera el pasaje con recall@1 de test de 0,553 frente a 0,425 del base.
- Deduplicación y enlazado de documentación: usar los embeddings normalizados para detectar artículos solapados entre bases de conocimiento o entre notas de versión y artículos principales, con similitud coseno directa.
- Enrutado de tickets: clasificar consultas entrantes hacia la base de conocimiento correcta (nóminas, fiscal o ERP) comparando el embedding de la consulta con centroides por base; el modelo mejora entre +0,095 y +0,170 de nDCG@10 en cada base por separado.
- Evaluación de pipelines de recuperación: servir como baseline específico de griego frente a embeddings multilingües genéricos en experimentos de ablation de chunking o de tamaño de pasaje.

## Benchmarks y rendimiento

Recuperación de pasajes sobre los 9.278 pasajes completos; un pasaje es relevante si contiene la evidencia con la que se escribió la consulta (grado 2, o 1 si está en una nota de versión). Desarrollo: 702 consultas; test: 703 consultas de un único generador, puntuado una sola vez tras fijar todas las decisiones.

| Consultas `text` | dev, base | dev, este modelo | test, base | test, este modelo |
|---|---|---|---|---|
| nDCG@10 | 0,734 | 0,823 | 0,608 | 0,742 |
| recall@1 | 0,567 | 0,665 | 0,425 | 0,553 |
| MRR@10 | 0,694 | 0,786 | 0,561 | 0,699 |
| recall@10 | 0,880 | 0,947 | 0,770 | 0,888 |
| recall@20 | 0,933 | 0,966 | 0,829 | 0,937 |

Mejora en test por forma de consulta: pregunta +0,129 [+0,090, +0,168], descripción de problema +0,117 [+0,074, +0,159], palabras clave +0,155 [+0,118, +0,194].

| Superficie de consulta (nDCG@10) | dev, base | dev, este modelo | test, base | test, este modelo |
|---|---|---|---|---|
| `text` | 0,734 | 0,823 | 0,608 | 0,742 |
| `no-accents` | 0,704 | 0,804 | 0,576 | 0,730 |
| `caps` | 0,556 | 0,748 | 0,481 | 0,667 |
| `typos` | 0,695 | 0,807 | 0,560 | 0,727 |
| `greeklish` | 0,131 | 0,586 | 0,096 | 0,522 |
| `greeklish/n` | 0,713 | 0,805 | 0,597 | 0,736 |

No se han publicado resultados de benchmarks estándar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 2,3 GB en fp16/bf16 (568 M de parámetros), aproximadamente 1,2 GB en int8 y en torno a 0,6-1,2 GB en cuantizaciones de 4 bits.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM sirve para fp16; para indexación por lotes a gran escala conviene una A100, H100 o L40S por throughput. Una RTX 4090, RTX 3090 o incluso una RTX 3060 de 12 GB son suficientes para servir el modelo.
- Cabe holgadamente en GPU de consumo, incluidas portátiles con 6-8 GB, y puede ejecutarse en CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference (el repo declara compatibilidad con endpoints), y exportación a ONNX o GGUF para llama.cpp/Ollama mediante herramientas de conversión de sentence-transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada; con pasajes de 192 tokens el coste por lote es bajo, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kben-embedding | 568 M | 192 tokens (entrenamiento) | griego | Apache 2.0 | nDCG@10 de test 0,742 en su dominio; especializado en documentación empresarial griega |
| Snowflake/snowflake-arctic-embed-l-v2.0 | 568 M | contexto del base no disponible | multilingue | Apache 2.0 | Modelo base; nDCG@10 de test 0,608 en el mismo corpus; mejor cobertura general, peor en griego técnico |
| Embeddings multilingües genéricos (p. ej. familia BGE-M3 o E5) | variable | variable | multilingue | variable | No evaluados en este corpus en la información disponible; se espera un rendimiento inferior en greeklish y jerga fiscal griega, pero no hay cifras publicadas |

La comparación cuantitativa solo es posible frente al modelo base, porque la model card no incluye resultados de terceros sobre este corpus.

## Limitaciones y advertencias

- Dominio estrecho: entrenado con documentación de un único proveedor de software (nóminas, fiscal, ERP); el rendimiento fuera de ese vocabulario o de otros sectores no está evaluado.
- Idioma único: solo griego; el uso con consultas en castellano u otros idiomas no se ha validado, aunque el modelo base sea multilingüe.
- Longitud limitada: entrenado y evaluado con pasajes de hasta 192 tokens; pasajes más largos pueden degradar la recuperación y requerir troceado adicional.
- Consultas sintéticas: las consultas de entrenamiento y test las escribieron LLM, no usuarios reales; el sesgo de estilo respecto a consultas humanas reales es una incógnita.
- Riesgo de alucinación del sistema completo: el modelo solo recupera; cualquier respuesta generada por el LLM que lo acompañe puede inventar contenido aunque la recuperación sea correcta.
- Sesgos: no se documentan análisis de sesgo; al derivar de un corpus empresarial griego, puede infrarrepresentar terminología de pymes, sectores informales o variantes dialectales.
- Datos no redistribuidos: el corpus de entrenamiento no se publica, lo que impide reproducir el ajuste fino con los mismos datos.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribución; no se especifican restricciones adicionales, pero conviene revisar la licencia del modelo base.
- Madurez: 50 descargas y 0 likes en el momento de la consulta; es un modelo reciente y con poca validación externa, por lo que se recomienda evaluarlo en el corpus propio antes de producción.
- El normalizador de greeklish (`greeklish/n`) no forma parte del repositorio; los resultados de esa fila requieren una herramienta externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thanakara/kben-embedding
- Modelo base: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
