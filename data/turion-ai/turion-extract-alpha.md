# turion-ai/turion-extract-alpha

## Resumen

Turion Extract alpha es un adaptador LoRA con cabezas de extracción ligera sobre el modelo base google/gemma-4-12B-it, desarrollado por Turion AI. Su propósito no es generar texto, sino resolver una tarea muy concreta: dada una lista de campos tipados y un documento, devolver un valor tipado (o `null`) por campo en un único pase directo (forward pass). Esto lo aleja del paradigma de los LLM generativos y lo acerca a un motor de extracción estructurada de baja latencia.

El modelo sigue el formato de petición del SystemOne Extract Index, con especificaciones de campo compatibles con Clairic de Cloudflare. Se distribuye como adaptador PEFT (no como pesos completos), con un tamaño de repositorio de 0,7 GB y licencia Apache 2.0. La versión alpha obtuvo 75,30 puntos en el índice de referencia, con una latencia mediana de 67 ms por petición en una única GPU RTX PRO 6000 Blackwell en BF16.

Su relevancia actual reside en que ofrece una alternativa determinista y de coste controlado a los pipelines de extracción basados en LLM generativos: cero tokens de salida, valores construidos por código a partir de punteros y cabezas especializadas, y una API alojada a 0,05 USD por millón de tokens de entrada. Es una versión temprana, con solapamiento conocido entre datos de entrenamiento y de evaluación que el autor documenta explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r32, alpha 64) sobre google/gemma-4-12B-it, con cabezas de extracción (modo, punteros start/end, signo numérico, conteo, selección de fechas, diferencia de fechas, etiquetas de lista) |
| Parametros totales | no disponible (adaptador LoRA sobre base de 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (condicionada por el contexto del modelo base) |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16) |
| Idiomas soportados | no disponible (datos de entrenamiento en inglés: SQuAD, DROP, TAT-QA, CUAD, CORD, Few-NERD; 27 locales en documentos sintéticos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

La arquitectura es un adaptador LoRA de rango 32 y alpha 64 aplicado a todas las capas lineales del modelo lingüístico Gemma 4 de 12B, más un conjunto de cabezas ligeras que operan sobre los estados ocultos finales. La disposición de la entrada es deliberada: primero la lista de campos, después el documento y finalmente una línea de consulta por campo, de modo que cada token del documento se procesa conociendo los campos solicitados. Las cabezas predicen un modo por campo (null, span, suma, conteo, selección, diferencia o lista), punteros de inicio y fin para texto, un signo por cada número detectado por un parser (para sumas y diferencias exactas), un conteo, una selección entre fechas y horas detectadas (incluyendo ambas lecturas de formatos ambiguos y fechas relativas contra `reference_date`), una diferencia entre dos fechas para duraciones y etiquetas begin/inside para listas. Los valores finales se construyen con código plano a partir de lo que señalan las cabezas, lo que garantiza respuestas bien formadas.

El entrenamiento consistió en 299 pasos de aproximadamente 65.000 tokens, una pasada sobre 39.104 documentos (19,5 millones de tokens), con tasas de aprendizaje de 1e-4 para LoRA y 1e-3 para las cabezas, durante 3 horas y 22 minutos en una RTX PRO 6000. La función de pérdida es el negativo del logaritmo de la probabilidad total de todas las derivaciones que producen el valor de referencia. Los datos provienen de los splits de entrenamiento de SQuAD 2.0, DROP, TAT-QA, CUAD, CORD v2 y Few-NERD, más 15.000 documentos de negocio sintéticos de 32 tipos y 27 locales generados por Turion AI. No se menciona RLHF ni DPO; el entrenamiento es supervisado sobre objetivos de extracción.

## Capacidades

- Extracción estructurada de campos tipados (texto, número, fecha, lista) desde un documento en un único pase directo.
- Detección de valores ausentes con probabilidad de nulo (`p_null`), con precisión del 91,4% y recall del 94,1% en el índice.
- Aritmética exacta sobre números del documento: sumas y diferencias de hasta tres números mediante cabezas de signo y conteo.
- Resolución de fechas y horas, incluyendo formatos ambiguos (ambas lecturas de `03/10/2026`) y fechas relativas contra una fecha de referencia.
- Cálculo de duraciones como diferencia entre dos fechas u horas.
- Extracción de listas de entidades (por ejemplo, contactos) mediante etiquetado begin/inside.
- Soporte de instrucciones por campo para desambiguar la semántica de la extracción.
- No genera texto libre: los tokens de salida son siempre cero.
- No se documenta soporte de tool calling, agentes, visión ni audio.

## Casos de uso

- Procesamiento de facturas y recibos: extracción de número de factura, fecha de emisión, importe total con impuestos y líneas de detalle usando los tipos `text`, `date` y `number` con decimales; el modelo resuelve totales sumando importes del documento mediante sus cabezas aritméticas.
- Gestión de contratos: extracción de partes, fechas de vigencia, cláusulas de renovación y duraciones a partir de documentos CUAD, aprovechando la cabeza de diferencia de fechas para calcular plazos.
- Enriquecimiento de tickets de soporte: dado un texto libre, extraer identificadores de pedido, nombres de contacto y fechas de incidencia con `p_null` para distinguir campos ausentes de campos presentes.
- Automatización de cuentas a pagar: lectura de recibos CORD para obtener comercio, fecha, total y artículos, con latencia de decenas de milisegundos que permite procesar lotes grandes en paralelo.
- Extracción de entidades en textos no estructurados: uso del modo lista para recuperar conjuntos de personas, organizaciones o ubicaciones en pasajes tipo Few-NERD.
- Preguntas sobre tablas y documentos financieros: extracción de métricas concretas de informes TAT-QA (ingresos, márgenes, variaciones) con operaciones de suma y diferencia exactas.
- Integración como paso previo en pipelines RAG: normalizar metadatos de documentos antes de indexarlos, llamando a la API alojada sin necesidad de GPU propia a 0,05 USD por millón de tokens de entrada.

## Benchmarks y rendimiento

| Benchmark | Turion Extract alpha |
|---|---|
| SystemOne Extract Index 0.1 | 75,30 |
| SQuAD 2.0 | 93,32 |
| CUAD | 66,34 |
| CORD | 88,63 |
| docs (documentos sintéticos) | 82,90 |
| DROP | 63,67 |
| TAT-QA | 54,25 |
| Few-NERD | 77,98 |
| Precisión de nulo | 91,4% |
| Recall de nulo | 94,1% |

Datos de ejecución: 1.997 peticiones correctas, 0 no soportadas, 0 errores; tiempo mediano de 67 ms, medio de 80 ms y p80 de 82 ms por petición en una NVIDIA RTX PRO 6000 Blackwell Workstation Edition en BF16. El autor advierte que el modelo se entrenó con los splits de entrenamiento de seis de las siete fuentes del índice y que 110 de las 1.997 peticiones aparecían en los datos de entrenamiento (82 pasajes de Few-NERD, 21 recibos CORD y 7 pasajes DROP); excluyéndolas, la puntuación del índice se mantiene en 75,30 y CORD baja a 88,2. No se han publicado comparaciones con modelos alternativos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al ser un adaptador sobre un modelo base de 12B, requiere cargar los pesos del base. En BF16, un modelo de 12B ocupa aproximadamente 24 GB solo en pesos, más el adaptador y las cabezas.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (configuración usada por el autor), A100 40/80 GB, H100; en consumer, una RTX 4090 de 24 GB queda al límite en BF16 y probablemente requiera cuantización del base.
- Cabe en consumer GPU: no confirmado; con cuantización del modelo base a 8 bits o 4 bits podría caber en GPUs de 24 GB, aunque no se documentan resultados en esos formatos.
- Opciones de despliegue: el repositorio incluye el paquete `turion_extract` con la clase `Extractor.from_dir`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no es generativo y requiere las cabezas personalizadas.
- Alternativa sin GPU: API alojada en `POST https://api.turion.ai/v1/extract` a 0,05 USD por millón de tokens de entrada.
- Latencia y throughput: mediana de 67 ms por petición en una sola GPU, una petición a la vez; no se publica throughput agregado en paralelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Turion Extract alpha | Adaptador sobre 12B | no disponible | Extracción de un pase, sin generación | Apache 2.0 | Hugging Face + API |
| LLM generativo con salida JSON (p. ej. Gemma 4 12B-it) | 12B | el del base | Generación de texto estructurado | según base | Hugging Face |
| Clairic (Cloudflare) | no disponible | no disponible | Extracción con especificaciones de campo compatibles | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada. La comparación cualitativa se limita al enfoque: frente a un LLM generativo que produce JSON, Turion Extract evita la generación libre y construye valores mediante cabezas y código, lo que reduce latencia y elimina errores de formato, a costa de limitarse a los tipos de campo soportados.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; los datos de entrenamiento son mayoritariamente en inglés y de dominios específicos (SQuAD, DROP, TAT-QA, CUAD, CORD, Few-NERD), lo que puede limitar el rendimiento en otros idiomas y dominios.
- Riesgo de alucinación: bajo por diseño, ya que los valores se construyen a partir de punteros y cabezas; sin embargo, puede seleccionar el span o número equivocado, como refleja la precisión de nulo del 91,4%.
- Limitaciones de contexto o idioma: la longitud de contexto no está documentada; los idiomas soportados no están declarados, aunque el entrenamiento es predominantemente en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-12B-it tiene su propia licencia que debe verificarse por separado.
- Caveat de evaluación: el modelo se entrenó con splits que solapan con documentos de test del índice (110 de 1.997 peticiones); el autor indica que la próxima versión excluirá esos documentos.
- Cómputo limitado: sumas y diferencias de hasta tres números; operaciones más complejas quedan fuera del alcance.
- Es una versión alpha temprana; la API y el formato pueden cambiar.
- No genera texto libre ni soporta tool calling ni agentes, por lo que no sustituye a un LLM generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turion-ai/turion-extract-alpha
- Resultados del índice: https://huggingface.co/datasets/turion-ai/turion-extract-alpha-index-results
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- SystemOne Extract Index (Space): https://huggingface.co/spaces/balys/extract-index
- Turion AI: https://turion.ai
- Plataforma de entrenamiento: https://turion.ai/training/
- Precios: https://turion.ai/models/
- Guía de modelos de extracción: https://turion.ai/docs/guides/extract-models/
- Dataset SQuAD 2.0: https://huggingface.co/datasets/rajpurkar/squad_v2
- Dataset DROP: https://huggingface.co/datasets/ucinlp/drop
- Dataset TAT-QA: https://huggingface.co/datasets/next-tat/TAT-QA
- Dataset CUAD: https://huggingface.co/datasets/theatticusproject/cuad-qa
- Dataset CORD v2: https://huggingface.co/datasets/naver-clova-ix/cord-v2
- Dataset Few-NERD: https://huggingface.co/datasets/DFKI-SLT/few-nerd
