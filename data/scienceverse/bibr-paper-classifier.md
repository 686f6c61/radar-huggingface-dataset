# scienceverse/bibr-paper-classifier

## Resumen

bibr-paper-classifier (nombre interno `paper-classifier-v3-mmbert-small-kd`) es un clasificador jerarquico y multitarea de documentos academicos desarrollado por el proyecto scienceverse para la libreria bibr. El modelo predice simultaneamente tres etiquetas sobre un paper: dominio de nivel 1 de la taxonomia OECD Frascati (2015) entre 6 categorias, subdominio de nivel 2 entre 36 categorias estrictamente subordinado al nivel 1 predicho, y tipo de documento academico entre 8 clases canonicas (empirical, review, meta-analysis, case-study, commentary, corrigendum, erratum, retraction).

Se construye sobre el encoder `jhu-clsp/mmBERT-small` (aproximadamente 140,5 millones de parametros, 22 capas, hidden size 384) y se distribuye como bundle ONNX con embeddings cuantizados a INT8 (272 MB) junto a pesos PyTorch completos en safetensors como respaldo. El entrenamiento utiliza destilacion de conocimiento con soft-logits desde un profesor `mmBERT-base` sobre 135,3 mil documentos academicos multilingues. Es relevante porque resuelve la clasificacion bibliografica de papers academicos en multiples idiomas con una latencia reducida en CPU (alrededor de 100-140 ms por documento segun variante de entrada) y una jerarquia taxonomicamente estricta.

La version actual (v3) incrementa la precision OECD L2 en +4,68 puntos porcentuales respecto a la v2 manteniendo el mismo tamano del bundle ONNX de 260 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer basado en jhu-clsp/mmBERT-small (22 capas, hidden size 384) con pooling aprendido y cabezales multitarea jerarquicos |
| Parametros totales | 141.405.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (plantilla `doc_context_v2`, max_length=512) |
| Tipos de cuantizacion | INT8 en embeddings (exportacion ONNX); pesos PyTorch completos en fp32 |
| Idiomas soportados | Multilingue (no se detalla la lista completa) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx, 272 MB) + safetensors (565 MB) |

## Arquitectura y entrenamiento

El modelo es un encoder `jhu-clsp/mmBERT-small` de 140,5 millones de parametros, 22 capas y dimension oculta de 384, sobre el que se aplican dos representaciones separadas mediante pooling con mezcla ponderada aprendida de 4 capas, atencion con mascara y mean pooling: una para la tarea OECD y otra para el tipo de documento. El cabezal de nivel 2 (L2) recibe como entrada el vector OECD concatenado con los logits de nivel 1 y aplica una restriccion estricta de jerarquia padre-hijo (`constrain_l2=true`), con cero violaciones jerarquicas reportadas. Las temperaturas de calibracion por cabeza son 0,9212 para OECD L1, 1,1696 para OECD L2 y 0,8807 para tipo de documento.

El entrenamiento se realizo sobre 135,3 mil documentos academicos multilingues con destilacion de conocimiento mediante soft-logits desde un profesor `mmBERT-base` (run `v3_run3_kd`). La plantilla de entrada `doc_context_v2` admite un maximo de 512 tokens, lo que permite procesar titulo, resumen y metadatos contextuales sin superar el limite. El bundle publicado pasa verificaciones internas de esquema, SHA-256 y autotest ONNX, ademas de un escaneo de rutas privadas con 0 hallazgos.

## Capacidades

- Clasificacion de dominio OECD Frascati (2015) nivel 1 en las 6 categorias completas.
- Clasificacion de subdominio nivel 2 en las 36 subcategorias, restringida al padre de nivel 1 predicho.
- Clasificacion del tipo de paper academico entre 8 clases: empirical, review, meta-analysis, case-study, commentary, corrigendum, erratum y retraction.
- Soporte multilingue: el modelo se entrenó con corpus multilingue y reporta precision ligeramente superior a la global en documentos no ingleses (93,89% en OECD L1 para no-EN frente a 93,10% global).
- Entrada flexible: funciona con titulo y resumen (`gold_v2_ta`) o con contexto enriquecido (`gold_v2_rich`, `doc_context_v2`).
- Exportacion ONNX compatible con inferencia en CPU, sin necesidad de GPU.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido: es un modelo discriminativo de clasificacion.

## Casos de uso

- Clasificacion masiva de repositorios academicos: procesar corpus de decenas de miles de papers y anotarlos con dominio OECD y tipo de documento. La ventana de 512 tokens permite usar titulo, resumen y metadatos en una sola pasada, con ~100-140 ms por documento en CPU.
- Indexacion tematica en bases de datos cientificas: enriquecer registros de Crossref u OpenAlex con taxonomia Frascati para habilitar busquedas facetadas por dominio y subdominio con jerarquia consistente.
- Deteccion de retractaciones y erratas: la clasificacion de las clases `retraction`, `erratum` y `corrigendum` permite filtrar articulos problematicos en pipelines de editoriales o agregadores.
- Clasificacion multilingue en entornos no ingleses: el modelo reporta 93,89% de precision en L1 para documentos no ingleses, lo que lo hace util en portales academicos regionales con mix de idiomas.
- Preprocesado para revision sistematica: distinguir entre revisiones, meta-analisis y estudios empiricos para enrutar papers a los revisores o procesos adecuados.
- Servicio de clasificacion en CPU: con un bundle ONNX de 272 MB y latencias de 100-140 ms por documento, se puede desplegar en contenedores sin GPU para clasificar papers on-demand en un API interno.
- Clasificacion por lotes en bibliotecas institucionales: integrable en flujos de ingestion de repositorios de universidades, donde el coste por documento en CPU es bajo y la licencia Apache 2.0 permite uso comercial sin restricciones.

## Benchmarks y rendimiento

| Benchmark | OECD L1 Acc | OECD L2 Acc / Macro-F1 | Paper Type Acc / Macro-F1 | Latencia (CPU) |
|---|---:|---:|---:|---:|
| `gold_v2_rich` (n=1.249) | 93,10% (no-EN 93,89%) | 86,04% / 83,83% (missing-4: 91,51%, no-EN: 88,89%) | 92,07% / 93,16% | 140,7 ms/paper |
| `gold_v2_ta` (titulo+resumen, n=1.249) | 91,65% | 83,07% | 90,39% | 100,5 ms/paper |
| `phaseA` (n=1.500) | 87,53% | — | — | 200,3 ms/paper |

La comparacion frente a la v2 (`a1d0b7f2`) sobre `gold_v2_rich` muestra una mejora de +4,68 pp en la exactitud OECD L2 manteniendo el mismo tamano ONNX de 260 MB.

## Requisitos de hardware

- VRAM/A memoria para inferencia: el bundle ONNX ocupa 272 MB en disco; en memoria de trabajo con INT8 de embeddings puede ejecutarse en CPU con pocos cientos de MB de RAM. Los pesos PyTorch completos (safetensors, 565 MB) requieren alrededor de 0,6 GB en fp32.
- GPU: no requiere GPU; el modelo esta pensado para CPU ONNX. Si se usa GPU, cualquier GPU con al menos 1-2 GB de memoria libre es suficiente, pero no hay cifras publicadas.
- Cabe en GPU consumer (RTX 3050, 4060, 4090, etc.) y en portatiles integrados, aunque no es su caso de uso objetivo.
- Despliegue: libreria ONNX Runtime (recomendado segun el autor), ademas de opciones derivadas de safetensors via transformers/PyTorch. La libreria `bibr_training` incluye un bundle de validacion y autotest ONNX. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica a un encoder de clasificacion de 140M).
- Latencia: 100,5 ms/paper con titulo+resumen y 140,7 ms/paper con contexto enriquecido en CPU; 200,3 ms/paper en `phaseA`. No hay cifras de throughput agregado publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| bibr-paper-classifier (este) | 141,4 M | 512 tokens | Clasificacion jerarquica OECD Frascati + tipo de paper, multilingue | Apache 2.0 | Hugging Face (scienceverse) |
| jhu-clsp/mmBERT-small (base encoder) | 140,5 M | 512 tokens (segun configuracion) | Encoder multilingue generico, sin cabeza de clasificacion cientifica | no disponible en esta ficha | Hugging Face (jhu-clsp) |
| Clasificadores scikit-learn/TF-IDF sobre titulo+resumen | no disponible | no aplica | Clasificacion de temas, sin jerarquia OECD ni tipos canonicos | variable | fuentes multiples |
| Modelos encoder multilingues tipo XLM-R base | ~278 M (base) | 512 tokens | Encoder generico; la cabeza debe entrenarse a medida | MIT (XLM-R) | Hugging Face |

La comparativa detallada frente a otros clasificadores especificos de papers academicos con taxonomia OECD Frascati no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto limitada a 512 tokens: el modelo funciona sobre titulo, resumen y metadatos, no sobre el texto completo. Orientaciones metodologicas que solo aparecen en el cuerpo del articulo no se capturan.
- Rendimiento dependiente del idioma: los resultados reportan buen rendimiento en no ingles dentro del conjunto de evaluacion, pero no hay distribucion completa por idioma ni garantias para idiomas de bajos recursos.
- Riesgo de alucinacion: al ser un clasificador discriminativo, no genera texto, pero puede asignar etiquetas erroneas cuando el titulo y el resumen son ambiguos o incompletos. Se recomienda umbral de confianza y revision humana en flujos criticos.
- Sesgos de la taxonomia: la clasificacion OECD Frascati hereda las limitaciones y sesgos del esquema 2015 y del corpus de entrenamiento (135,3 mil documentos, sin detalle de composicion por disciplina, pais o idioma). No se reportan analisis de sesgo adicionales.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene revisar las condiciones de la licencia del modelo base `jhu-clsp/mmBERT-small`, no confirmadas en esta ficha.
- Modelo poco rodado: 0 descargas y 0 likes en el momento de la consulta, y fecha de creacion 2026-07-10; no hay evidencia de uso amplio en produccion.
- El paquete PyTorch en safetensors (565 MB) no coincide con el tamano del bundle ONNX cuantizado (272 MB); el autor no publica comparativa de rendimiento entre ambas variantes.
- La latencia reportada es por documento individual en CPU; el comportamiento con lotes de gran tamano o en entornos GPU no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/scienceverse/bibr-paper-classifier
- Repositorio bibr: https://github.com/scienceverse/bibr
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
