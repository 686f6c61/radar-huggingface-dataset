# Thermostatic/tlahtolli-embed-e5-large-preview

## Resumen

Tlahtolli-Embed-E5-Large (Preview) es un modelo de embeddings cross-lingual desarrollado por Thermostatic, especializado en alineación de textos paralelos (bitext mining) entre nahuatl, espanol e ingles. Parte de la base de `intfloat/multilingual-e5-large` (arquitectura XLM-RoBERTa con 559,89 millones de parametros) y ha sido afinado especificamente para variedades vivas del nahuatl mexicano (`nhe`, `azz`, `nlv`, `ncx`, `nhw`, `nci`, entre otras).

El problema que resuelve es concreto: los modelos de embeddings multilingues genericos rinden muy mal en lenguas de bajos recursos como el nahuatl. Segun los datos de la model card, sobre el benchmark bloqueado BOUQuET test (3.600 frases), el modelo base congelado obtiene un 33,59% de R@1 por margen, mientras que este modelo afinado alcanza un 86,25%. En alineacion de documentos reales con ruido (omisiones del 12%, relaciones 1:1, 1:2 y 2:1), el Link F1 sube del 40,19% de LaBSE al 91,51%.

Es relevante ahora porque el nahuatl cuenta con mas de un millon y medio de hablantes y una tradicion escrita escasa en formato digital paralelo; herramientas que automaticen la mineria de corpus paralelos facilitan la documentacion linguistica, la traduccion asistida y la creacion de recursos para variedades que apenas tienen datos alineados. El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), afinado desde `intfloat/multilingual-e5-large` |
| Parametros totales | 559.890.432 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de XLM-RoBERTa, hasta 512 tokens) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos safetensors en fp32/fp16) |
| Idiomas soportados | nahuatl (nah, multiples variedades), espanol (es), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible en la informacion proporcionada |
| Pooling | mean pooling enmascarado + normalizacion L2 |
| Prefijo requerido | `"query: "` en ambos lados del par |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa, inicializado desde `intfloat/multilingual-e5-large` y afinado como embedder bi-encoder para similitud semantica y mineria de bitextos. La salida se obtiene mediante mean pooling enmascarado seguido de normalizacion L2, siguiendo la convencion oficial de E5.

El entrenamiento se realizo sobre 78.291 pares paralelos autenticos de nahuatl vivo, estrictamente sin fuga de datos (zero-leakage) hacia los conjuntos de evaluacion. La funcion de perdida es una InfoNCE simetrica multi-positiva con temperatura `tau = 0.025`, entrenada mediante GradCache con tamano de lote efectivo `B = 1024`. Entre las innovaciones tecnicas destacan: invariancia de ortografia segun la norma del INALI (para absorber las variantes ortograficas del nahuatl), generacion de negativos duros semanticos contrafactuales minimos en espanol e ingles, y mineria densa de negativos duros. No se menciona uso de RLHF ni DPO, algo esperable en un modelo de embeddings.

## Capacidades

- Generacion de embeddings de frases para similitud semantica cross-lingual entre nahuatl, espanol e ingles.
- Mineria de bitextos (bitext mining): identificacion automatica de pares de frases traducidas en corpus no alineados.
- Alineacion de documentos paralelos, incluyendo escenarios ruidosos con relaciones 1:1, 1:2 y 2:1 y omisiones de contenido.
- Invariancia ortografica ante variantes del nahuatl conforme a la norma INALI.
- Recuperacion semantica (retrieval) mediante similitud coseno.
- Soporte de multiples variedades de nahuatl vivo (`nhe`, `azz`, `nlv`, `ncx`, `nhw`, `nci`, etc.).
- No soporta tool calling, agentes ni generacion de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Mineria de corpus paralelos nahuatl-espanol: dado un corpus de textos en nahuatl y otro en espanol sin alinear, el modelo permite emparejar frases mediante similitud coseno y recuperar pares de traduccion con un R@1 del 82,29% en el benchmark bloqueado.
- Alineacion de documentos legales o administrativos bilingues: con Vecalign DP sobre los embeddings del modelo se obtiene un Link F1 del 91,51% en documentos con ruido, adecuado para producir ediciones bilingues de boletines, actas o material oficial.
- Documentacion linguistica: extraccion automatica de ejemplos de traduccion desde archivos de audio transcritos o textos historicos digitalizados para construir diccionarios y gramaticas de variedades concretas.
- Traduccion asistida por recuperacion (translation memory): integrado en un sistema de memoria de traduccion para sugerir segmentos ya traducidos en nahuatl a partir de una frase en espanol.
- Creacion de datasets de entrenamiento: generar pares paralelos de alta calidad que alimenten modelos de traduccion automatica neuronal para nahuatl, lengua con escasisimos recursos paralelos.
- Busqueda semantica multilingue: indexar un archivo documental en nahuatl y permitir consultas en espanol o ingles recuperando los pasajes relevantes por similitud vectorial.
- Verificacion de traducciones existentes: detectar desalineaciones o errores en corpus paralelos ya publicados comparando la similitud coseno de cada par.

## Benchmarks y rendimiento

Resultados en el benchmark bloqueado BOUQuET test (3.600 frases, 12 splits: `nhe`, `azz`, `nlv` × ES/EN):

| Suite | Modelo | xSIM Error ↓ | Margin R@1 ↑ | Cosine R@1 ↑ | R@5 ↑ | MRR ↑ |
|---|---|---:|---:|---:|---:|---:|
| BOUQuET test bloqueado | multilingual-e5-large (congelado) | 66,41% | 33,59% | 22,31% | 47,54% | 40,45% |
| BOUQuET test bloqueado | LaBSE (congelado) | 61,70% | 38,30% | 30,92% | 51,01% | 44,52% |
| BOUQuET test bloqueado | BGE-M3 (congelado) | 59,38% | 40,62% | 35,14% | 52,42% | 46,54% |
| BOUQuET test bloqueado | Tlahtolli-Embed-E5-Large | 13,75% | 86,25% | 82,29% | 94,55% | 90,01% |
| BOUQuET dev zero-leakage (1.800 frases) | Tlahtolli-Embed-E5-Large (epoca 10) | 9,28% | 90,72% | 87,20% | 97,22% | 93,63% |

Resultados en el benchmark de alineacion de documentos reales con ruido (6 documentos de test no vistos, relaciones 1:1, 1:2 y 2:1, 12% de omisiones):

| Alineador | Precision ↑ | Recall ↑ | Link F1 ↑ | Tiempo (6 docs) |
|---|---:|---:|---:|---:|
| LaBSE + Vecalign DP | 71,09% | 28,06% | 40,19% | 12,0 s |
| BGE-M3 + Vecalign DP | 67,32% | 32,37% | 43,63% | 13,7 s |
| Tlahtolli-Embed-E5-Large + Vecalign DP | 96,23% | 87,27% | 91,51% | 13,6 s |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp16 (559,89 M parametros) y alrededor de 1,1 GB en cuantizacion de 8 bits; el repo ocupa 1,1 GB en safetensors.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o L4 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090), e incluso en CPU para volumenes moderados.
- Opciones de despliegue: `sentence-transformers` (via `SentenceTransformer`), Hugging Face `transformers` con mean pooling manual, `text-embeddings-inference` (TEI), `vLLM` en modo embeddings y `infinity`. No se menciona soporte GGUF/llama.cpp en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El benchmark de alineacion reporta 13,6 s para 6 documentos con Vecalign DP, comparable a LaBSE (12,0 s) y BGE-M3 (13,7 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@1 coseno (BOUQuET test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tlahtolli-Embed-E5-Large | 559,89 M | no disponible | 82,29% | Apache 2.0 | Hugging Face |
| intfloat/multilingual-e5-large | 559,89 M (misma base) | 512 tokens | 22,31% | MIT | Hugging Face |
| LaBSE | 471 M aprox. | 256 tokens | 30,92% | Apache 2.0 | Hugging Face |
| BGE-M3 | 568 M aprox. | 8.192 tokens | 35,14% | MIT | Hugging Face |

La ventaja del modelo es especifica del dominio nahuatl: en tareas generales multilingues su rendimiento seria practicamente identico al de `multilingual-e5-large`, del que deriva. La mejora de 22,31% a 82,29% en R@1 coseno sobre BOUQuET test refleja el afinamiento focalizado, no una superioridad general.

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto, no razona y no soporta tool calling ni agentes.
- El afinamiento esta focalizado en nahuatl, espanol e ingles; su comportamiento en otros idiomas puede degradarse respecto al modelo base.
- El rendimiento en variedades de nahuatl no representadas en el entrenamiento (o con ortografias alejadas de la norma INALI) no esta documentado.
- Riesgo de falsos positivos en mineria de bitextos cuando los textos comparten vocabulario prestado del espanol (numeros, nombres propios, terminos administrativos).
- Los benchmarks BOUQuET son internos al autor y de tamano moderado (3.600 frases de test); conviene validar en corpus propios antes de desplegar en produccion.
- Aunque la licencia Apache 2.0 permite uso comercial, la procedencia y los derechos de los corpus paralelos de entrenamiento no se detallan en la informacion disponible; conviene revisar implicaciones legales si se redistribuyen derivados.
- La model card recomienda prefijar `"query: "` en ambos lados y aplicar mean pooling enmascarado con normalizacion L2; omitir este preprocesado degrada los resultados.
- No se especifica la dimension del vector de embedding ni la longitud maxima de secuencia soportada; debe verificarse en el repositorio antes de integrar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-embed-e5-large-preview
- Modelo flagship 4B mencionado: https://huggingface.co/Thermostatic/tlahtolli-embed-4b-preview
- Cross-encoder verificador 4B mencionado: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Benchmark BOUQuET: no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
