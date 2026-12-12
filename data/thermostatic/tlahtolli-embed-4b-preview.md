# Thermostatic/tlahtolli-embed-4b-preview

## Resumen

Tlahtolli-Embed-4B (preview) es un modelo de embeddings cross-lingual desarrollado por Thermostatic, disenado especificamente para alineacion de texto paralelo (bitext mining) y similitud semantica entre nahuatl, espanol e ingles. Se construye sobre el backbone traductor de nahuatl del mismo autor (`neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview`), que a su vez deriva de la familia Qwen 3.5, y cuenta con 4.539 millones de parametros en formato safetensors (repo de 9,2 GB).

El problema que aborda es la escasez de herramientas de calidad para procesar corpus en nahuatl, una lengua indigena de Mexico con recursos digitales limitados. El modelo esta optimizado para recuperar pares de frases equivalentes entre nahuatl y espanol/ingles, una tarea critica para la construccion de corpus paralelos que alimenten sistemas de traduccion automatica y preservacion linguistica.

Su relevancia radica en los resultados reportados sobre el benchmark Meta BOUQuET: alcanza un 95,22% de Recall@1 con coseno y un 98,34% de MRR en el split de test bloqueado, superando ampliamente a modelos multilingues genericos como LaBSE, BGE-M3 o multilingual-e5-large. La licencia Apache 2.0 facilita su adopcion tanto en investigacion como en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen 3.5), adaptado a embeddings con pooling del ultimo hidden state no-pad |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nah (nahuatl), es (espanol), en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone traductor `Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview`, basado en la arquitectura Qwen 3.5 (transformer decoder-only de 4B parametros). Para la tarea de embeddings se utiliza pooling del ultimo hidden state no-pad del `language_model` (estrategia `pool="last"`) seguido de normalizacion L2. El uso de un backbone generativo adaptado a representaciones densas es una practica comun en modelos de embeddings de ultima generacion.

El entrenamiento emplea GradCache con tamano de batch efectivo B = 512 y una funcion de perdida Symmetric Multi-Positive InfoNCE con temperatura tau = 0.03. Entre las innovaciones destacables figuran: invariancia a la ortografia INALI del nahuatl (que normaliza variantes ortograficas), generacion de negativos duros semanticos minimos en espanol e ingles (contrafactuales), y mineria densa de negativos duros en la epoca 2. El modelo se disena para combinarse con `tlahtolli_align.py` (alineamiento DP tipo Vecalign con bandas para relaciones 1:1, 1:2, 2:1, 1:0 y 0:1) y con el modelo de quality estimation `Thermostatic/tlahtolli-qe-4b-preview`.

## Capacidades

- Generacion de embeddings de frase y documento para similitud semantica cross-lingual.
- Alineacion de texto paralelo (bitext mining) entre nahuatl, espanol e ingles.
- Recuperacion de pares de traduccion con alta precision (Recall@1 del 95,22% en BOUQuET test).
- Invariancia ortografica ante variantes INALI del nahuatl.
- Soporte de alineamiento many-to-many mediante el script complementario `tlahtolli_align.py` (1:1, 1:2, 2:1, omisiones).
- Integracion con quality estimation para filtrado de corpus de alta precision (>99%).
- Capacidades multilingues limitadas a nah, es y en.
- No se documentan capacidades de tool calling, agentes ni vision (es un modelo puramente de embeddings).

## Casos de uso

- Construccion de corpus paralelos nahuatl-espanol: el modelo recupera pares de frases equivalentes en corpus desalineados, permitiendo generar datos de entrenamiento para sistemas de traduccion automatica de lenguas indigenas.
- Preservacion linguistica digital: digitalizacion y alineacion de textos coloniales o contemporaneos en nahuatl con sus traducciones al espanol para archivos linguisticos.
- Filtrado de calidad en pipelines de ingestion: combinado con `tlahtolli-qe-4b-preview`, permite auto-ingestar corpus con precision del 99,34%, reduciendo la revision manual.
- Busqueda semantica multilingue: indexar documentos en nahuatl y permitir consultas en espanol o ingles recuperando fragmentos relevantes por similitud vectorial.
- Alineacion de documentos reales desordenados: con `tlahtolli_align.py` maneja relaciones 1:2 y 2:1 con un 12% de omisiones, adecuado para corpus con ruido estructural.
- Investigacion en linguistica computacional de lenguas de bajos recursos: evaluacion de tecnicas de negativos duros y GradCache en dominios con datos escasos.
- Deduplicacion y deteccion de parafrasis cross-lingual en corpus multilingues que incluyan nahuatl.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el benchmark Meta BOUQuET (12 splits: nhe, azz, nlv x ES/EN).

| Suite | Modelo | xSIM Error ↓ | Margin R@1 ↑ | Cosine R@1 ↑ | R@5 ↑ | MRR ↑ |
|---|---|---:|---:|---:|---:|---:|
| BOUQuET test (3.600 frases) | multilingual-e5-large (frozen) | 66,41% | 33,59% | 22,31% | 47,54% | 40,45% |
| BOUQuET test (3.600 frases) | LaBSE (frozen) | 61,70% | 38,30% | 30,92% | 51,01% | 44,52% |
| BOUQuET test (3.600 frases) | BGE-M3 (frozen) | 59,38% | 40,62% | 35,14% | 52,42% | 46,54% |
| BOUQuET test (3.600 frases) | Tlahtolli-Embed-E5-Large (560M) | 13,75% | 86,25% | 82,29% | 94,55% | 90,01% |
| BOUQuET test (3.600 frases) | Tlahtolli-Embed-4B (este modelo) | 2,55% | 97,45% | 95,22% | 99,48% | 98,34% |
| BOUQuET dev (1.800 frases) | Tlahtolli-Embed-4B (este modelo) | 1,27% | 98,73% | 97,29% | 99,80% | 99,24% |

Benchmark de alineacion de documentos realistas (1:1, 1:2, 2:1 + 12% omisiones, 6 documentos test no vistos):

| Alineador | Precision ↑ | Recall ↑ | Link F1 ↑ |
|---|---:|---:|---:|
| LaBSE + Vecalign DP | 71,09% | 28,06% | 40,19% |
| BGE-M3 + Vecalign DP | 67,32% | 32,37% | 43,63% |
| Tlahtolli-Embed-E5-Large (560M) + Vecalign DP | 96,23% | 87,27% | 91,51% |
| Tlahtolli-Embed-4B + Vecalign DP | 95,30% | 94,20% | 94,74% |
| Tlahtolli-Embed-4B + Tlahtolli-QE-4B-v1.5 (non-rejected) | 98,43% | 80,19% | 88,31% |
| Tlahtolli-Embed-4B + Tlahtolli-QE-4B-v1.5 (auto-ingest accepted) | 99,34% | 64,65% | 78,06% |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 9 GB para los pesos (4.539M parametros x 2 bytes) mas overhead de activaciones; en BF16 similar. En cuantizacion de 8 bits, unos 4,5-5 GB; en 4 bits, unos 2,5-3 GB (estimaciones teoricas, no verificadas por el autor).
- GPU recomendadas: A100 o H100 para throughput alto en batch; RTX 4090 (24 GB) para inferencia en FP16 con batches moderados.
- Cabe en GPU consumer: si, en RTX 3090/4090 (24 GB) en FP16; en GPUs de 8-12 GB requeriria cuantizacion.
- Opciones de despliegue: no se documentan en la model card; por el formato safetensors y el backbone Qwen, es compatible con librerias de embeddings como sentence-transformers, transformers y potencialmente vLLM/TEI para servir embeddings. El script `tlahtolli_align.py` es propio del autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BOUQuET test cosine R@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tlahtolli-Embed-4B | 4.539M | no disponible | 95,22% | Apache 2.0 | Hugging Face |
| Tlahtolli-Embed-E5-Large | 560M | no disponible | 82,29% | no disponible | Hugging Face |
| BGE-M3 | no disponible en la ficha | no disponible | 35,14% | MIT (BAAI) | Hugging Face |
| LaBSE | no disponible en la ficha | no disponible | 30,92% | Apache 2.0 | Hugging Face |
| multilingual-e5-large | no disponible en la ficha | no disponible | 22,31% | MIT | Hugging Face |

## Limitaciones y advertencias

- Es una version "preview": la model card advierte de que el modelo esta en fase de vista previa y puede cambiar.
- Cobertura linguistica restringida a nahuatl, espanol e ingles; no se garantiza comportamiento en otras lenguas.
- Requiere un protocolo de uso especifico (left-pad, extraccion del ultimo hidden state no-pad, normalizacion L2); un uso incorrecto degrada gravemente el rendimiento.
- Para alineacion documental de alta precision depende de complementos externos (`tlahtolli_align.py` y `tlahtolli-qe-4b-preview`), no incluidos en este repositorio.
- Riesgo de sesgo derivado de los datos de entrenamiento del backbone traductor, no documentado en detalle.
- No se documentan tasas de alucinacion porque no es un modelo generativo, sino de representaciones.
- No se especifican la longitud de contexto ni las tecnicas de cuantizacion validadas; conviene verificar antes de desplegar en produccion.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen 3.5 conviene revisar las condiciones de la licencia original del backbone.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thermostatic/tlahtolli-embed-4b-preview
- Backbone traductor: https://huggingface.co/Thermostatic/neuraltranslate-nahuatl-qwen3.5-4b-rl11-preview
- Modelo de quality estimation: https://huggingface.co/Thermostatic/tlahtolli-qe-4b-preview
- Benchmark Meta BOUQuET: no disponible en la informacion proporcionada (paper original de Meta AI)
- Script de alineacion `tlahtolli_align.py`: no disponible como enlace directo en la informacion proporcionada
