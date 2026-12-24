# WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b

## Resumen

AxiomOCR E5 es una variante de una tubería de OCR y extracción de campos para documentos taiwaneses (facturas, recibos y justificantes de gasto) que combina PaddleOCR con un modelo de decisión de 4B parámetros. Lo desarrolla WadePTCZ y se publica como un repositorio de Hugging Face de 9,5 GB que empaqueta pesos de terceros sin modificar: los detectores y reconocedores PP-OCRv6 de PaddlePaddle, el reconocedor auxiliar ch_RepSVTR_rec y el modelo H2O-Lightning-4B (base Qwen/Qwen3.5-4B) de H2O.ai. La librería declarada es paddleocr y la tarea image-to-text.

El problema que resuelve es la ambigüedad residual en la extracción de campos: tras las fases E1 a E4 (OCR, voto multitrayectoria, CTC con conjunto de caracteres restringido, resolución de restricciones y capa de conocimiento de dominio), el modelo de decisión solo interviene sobre los campos que siguen siendo ambiguos. No genera texto: presenta las candidatas existentes como opciones de una pregunta de opción múltiple y elige según la probabilidad del token de la letra correspondiente. Es relevante por su enfoque "knowledge-first" y por publicar resultados negativos de forma explícita: en documentos reales no se midió mejora respecto a E4K.

El modelo depende de E4 (AxiomOCR-E4-constraint-solver), con el que comparte los modelos PaddleOCR y los datos de la capa de conocimiento. Requiere GPU NVIDIA (unos 9 GB) o un modo CPU muy lento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tuberia OCR (LCNetV4 + RepLKFPN + DB head para deteccion; LCNetV4 + EncoderWithLightSVTR + CTC para reconocimiento) mas modelo de decision transformer de 4B (H2O-Lightning-4B, base Qwen/Qwen3.5-4B) |
| Parametros totales | No disponible como cifra unica; componentes: 15,5M (deteccion), 19M (reconocimiento), ~6,3M (ch_RepSVTR_rec) y 4B (modelo de decision) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en el repositorio) |
| Idiomas soportados | zh, en |
| Licencia | other (axiomocr-mixed); pesos de terceros bajo Apache-2.0; parametros propios del proyecto con derechos reservados y licencia sin elegir |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,5 GB (61 ficheros; la model card indica 8,9 GB) |

## Arquitectura y entrenamiento

La arquitectura es una tubería híbrida en cascada, no un VLM generativo. El detector PP-OCRv6_medium_det usa una columna LCNetV4 con cuello RepLKFPN y cabeza de segmentación DB; el reconocedor PP-OCRv6_medium_rec emplea LCNetV4, un codificador EncoderWithLightSVTR y una cabeza CTC. Un segundo reconocedor (ch_RepSVTR_rec) actúa como trayectoria adicional para campos de tipo fecha, recortando con un 20 % extra arriba y abajo y eligiendo el resultado mediante gramática de fechas. Las fases E2 a E4 añaden votación multitrayectoria, CTC con alfabeto restringido y N-best, resolución de restricciones de dominio y una capa de conocimiento basada en el registro de contribuyentes del Ministerio de Hacienda de Taiwán.

El modelo de decisión es H2O-Lightning-4B, de H2O.ai, con base Qwen/Qwen3.5-4B y licencia Apache-2.0. Se aplica únicamente después de la capa de conocimiento: los campos con evidencia suficiente no se consultan y solo se cambian valores cuando hay confianza. La entrada son recortes muy ajustados de la región del campo, con las opciones reordenadas para evitar sesgo de posición, y el modelo no produce texto nuevo en ningún caso. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del conjunto de datos ni el uso de RLHF o DPO.

## Capacidades

- Detección y reconocimiento óptico de caracteres sobre imágenes y PDF paginados (una imagen por página).
- Extracción de campos clave de facturas y recibos: fecha, total, vendedor, número de contribuyente y otros slots de verificación.
- Resolución de restricciones de dominio y consulta a una capa de conocimiento con el registro fiscal taiwanés (registry.sqlite).
- Selección de candidatas mediante probabilidades del token de opción (sin generación de texto nuevo).
- Soporte de múltiples sistemas en la misma salida JSON (E1, E1b, E2, E3, E4, E5, E6) y banderas de comprobación de restricciones.
- Capacidades opcionales de reescalado de imagen y lectura de QR de factura electrónica.
- Interfaz web local (app FastAPI en http://127.0.0.1:8000/demo) y API Python.
- No incluye generación de texto libre, razonamiento general, tool calling ni agentes.

## Casos de uso

- Verificación de gastos de empresa en Taiwán: la tubería extrae fecha, importe, vendedor y número de contribuyente de recibos y justificantes, aplicando las restricciones de dominio de E4 y consultando el registro fiscal para validar el vendedor.
- Auditoría de facturas electrónicas: lectura opcional del QR de factura electrónica junto con la OCR de la página, sirviendo como comprobación cruzada de los campos extraídos.
- Digitalización archivística de documentación contable en chino e inglés: procesamiento por lotes con salida JSON homogénea con cajas, líneas y puntuaciones por página.
- Control de calidad de OCR en producción: la salida por página incluye métricas de tiempo, plan y banderas de restricciones, lo que permite monitorizar tasas de envío a revisión humana (según la model card, 0,04 campos por página con α = 1 % en el conjunto sintético).
- Prototipado de pipelines KIE con comparación de sistemas: el repositorio concentra las variantes E1 a E6 en el mismo formato de salida, permitiendo medir el impacto de añadir el modelo de decisión frente a la solución puramente basada en restricciones.
- Integración en aplicaciones de back office: carga de modelos locales con `webapp/model_paths.py` y consumo desde Python mediante `Pipeline`, `load_document` y `decide_page`, sin dependencia de API externa.

## Benchmarks y rendimiento

| Conjunto | Resultado declarado |
|---|---|
| Conjunto sintético PO de Taiwán (posiciones de campo dadas por plantilla) | 99,70 %; con α = 1 %, 0,04 campos por página enviados a revisión humana |
| 6 conjuntos, 3.137 comparaciones emparejadas | E5 no es peor que E4K en ninguna comparación |
| Phase 22: 10 documentos reales NTNU (campos de verificación) | ±0 respecto a E4K |
| Second batch: 37 documentos reales taiwaneses no vistos | ±0 respecto a E4K |
| Emparejamiento clave → valor | No afectado por el modelo de decisión |

La model card indica explícitamente que en documentos reales no se observó un efecto medible. No se publican en la información disponible resultados de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware

- GPU NVIDIA aproximadamente 9 GB de VRAM para la fase de decisión con H2O-Lightning-4B; se menciona un modo CPU muy lento.
- El repositorio completo ocupa 9,5 GB en disco; la model card indica 8,9 GB de contenido (61 ficheros).
- Existe una dependencia obligatoria con el repositorio E4 (WadePTCZ/AxiomOCR-E4-constraint-solver), que debe descargarse y cuyos datos (knowledge/registry.sqlite, kie_ranker.pkl y webapp_data) hay que copiar al directorio de la aplicación.
- Opciones de despliegue contempladas: ejecución local con Python (dependencias en requirements.txt) y servidor web FastAPI incluido (webapp/app.py). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- No se publican cifras concretas de latencia ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| AxiomOCR E5 | 4B (decision) + ~40M (OCR) | no disponible | oxygen-mixed (axiomocr-mixed), terceros Apache-2.0 | Hugging Face, código en GitHub | Requiere E4; enfocado a documentos taiwaneses |
| AxiomOCR E4 | ~40M (solo OCR) | no disponible | same project terms | Hugging Face | Mismo pipeline sin modelo de decisión; base de E5 |
| H2O-Lightning-4B | 4B | no disponible | Apache-2.0 | Hugging Face (h2oai/h2o-lightning-4b) | Modelo base incluido en E5, sin modificar |
| PP-OCRv6_medium (det + rec) | 15,5M + 19M | no disponible | Apache-2.0 | Hugging Face (PaddlePaddle) | Componentes OCR del pipeline; no realizan extracción de campos |

## Limitaciones y advertencias

- Los resultados positivos (99,70 %) provienen de un conjunto sintético con posiciones de campo dadas por plantilla; en documentos reales la mejora medible respecto a E4K es nula.
- El modelo de decisión no genera texto: solo elige entre candidatas existentes; si la respuesta correcta no está entre ellas, no la recupera.
- Idiomas limitados a chino e inglés; los documentos analizados son específicamente taiwaneses (registro fiscal del Ministerio de Hacienda), por lo que su uso fuera de ese dominio no está validado.
- Licencia mixta: los pesos de terceros son Apache-2.0, pero los parámetros propios del proyecto (gate JSON, solver, ranker .pkl, modelo de nombre de tienda LiLT) tienen derechos reservados y licencia sin elegir; hay que revisar los términos antes de uso comercial.
- Los archivos `.pkl` son pickles de scikit-learn y solo deben cargarse de fuentes de confianza.
- Dependencia operativa de E4: sin sus datos (registry.sqlite, kie_ranker.pkl, webapp_data) la tubería no funciona.
- Repositorio sin descargas ni "likes" en el momento de la consulta; no hay evidencia de validación independiente.
- Requiere GPU NVIDIA (unos 9 GB) para un uso viable; el modo CPU se describe como muy lento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Código del proyecto: https://github.com/wadePTCZ/AxiomOCR
- Modelo base de decisión: https://huggingface.co/h2oai/h2o-lightning-4b
- Dependencia obligatoria E4: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Otras variantes: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr, https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once, https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote, https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest, https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Modelos PaddleOCR: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det, https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec, https://huggingface.co/PaddlePaddle/ch_RepSVTR_rec
- Artículo de PP-OCRv6: arXiv 2606.13108 (referencia indicada en la model card)
- Licencia del modelo: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b/blob/main/README.md
