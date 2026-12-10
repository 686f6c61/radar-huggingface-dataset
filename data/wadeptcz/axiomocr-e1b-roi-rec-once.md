# WadePTCZ/AxiomOCR-E1b-roi-rec-once

## Resumen

AxiomOCR-E1b-roi-rec-once es un paquete de inferencia para extraccion de campos en facturas y recibos taiwaneses, publicado por el desarrollador independiente WadePTCZ dentro de la familia de pipelines AxiomOCR. No es un modelo entrenado de cero: empaqueta los pesos oficiales de deteccion y reconocimiento de texto de PaddleOCR (PP-OCRv6_medium_det y PP-OCRv6_medium_rec) junto con un fichero de parametros propio (`E1b_gate.json`) que contiene una puerta logistica de aceptacion selectiva. La variante E1b representa el paso intermedio de la escalera E1 a E6: tras el analisis de maquetacion (deteccion de lineas de tabla, celdas y asignacion de roles a etiquetas y cabeceras), cada region de campo se recorta y se reconoce una sola vez con el modelo de reconocimiento en modo CTC.

El interes practico esta en que constituye la linea base "solo OCR" mas fuerte de la familia, sin ningun modelo de lenguaje visual (VLM) en el bucle, y sirve como referencia para medir cuanto aportan las etapas posteriores (votacion multi-pista, conjuntos de caracteres restringidos, resolucion de restricciones de dominio y lectores duales). El repositorio ocupa unos 0,1 GB y esta pensado para ejecutarse localmente con la libreria PaddleOCR y el codigo del repositorio GitHub del proyecto.

La relevancia es acotada: se trata de un artefacto de investigacion y de un componente de una tuberia mayor, con licencia no estandar ("axiomocr-mixed") y sin descargas ni validacion externa en el momento de la consulta. Para produccion real conviene evaluar la tuberia completa E4 o superior, no esta pieza aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion: LCNetV4 + RepLKFPN + cabeza DB. Reconocimiento: LCNetV4 + EncoderWithLightSVTR + cabeza CTC |
| Parametros totales | 34,5 M (15,5 M deteccion + 19 M reconocimiento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, entrada por imagen o recorte de region) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | "axiomocr-mixed" (pesos de terceros Apache-2.0; parametros propios con derechos reservados y licencia sin elegir) |
| Formato de pesos | Pesos PaddleOCR (PaddlePaddle); fichero auxiliar `E1b_gate.json`; sumas SHA256 incluidas |

## Arquitectura y entrenamiento

La deteccion de texto emplea una red LCNetV4 con cuello RepLKFPN y cabeza Differentiable Binarization (DB), con 15,5 M parametros y 59,4 MB. El reconocimiento usa LCNetV4 como extractor, un encoder EncoderWithLightSVTR y una cabeza CTC (en inferencia solo se usa la rama CTC), con 19 M parametros y 73,3 MB. Ambos son pesos preentrenados oficiales de PaddlePaddle (referencia arXiv 2606.13108), descargados automaticamente por PaddleX 3.7.2, y el autor declara explicitamente que no los ha entrenado ni ajustado.

La aportacion propia del repositorio es la capa de analisis de maquetacion y la puerta selectiva: las lineas de tabla se convierten en celdas, se asignan roles a etiquetas y cabeceras para definir cajas de campo, y cada caja se recorta ajustada al original para un unico pase de reconocimiento. La puerta logistica (`E1b_gate.json`) decide si el resultado se acepta automaticamente o se deriva a revision humana. No se documentan datos de entrenamiento propios, numero de tokens ni fases de RLHF o DPO, porque el modelo no sigue un paradigma generativo.

## Capacidades

- Deteccion de regiones de texto en imagenes de documentos y paginas de PDF.
- Reconocimiento optico de caracteres en chino e ingles sobre recortes de campo.
- Analisis de maquetacion: deteccion de lineas de tabla, formacion de celdas y asignacion de roles (etiqueta, cabecera, valor).
- Extraccion de campos clave de facturas y recibos taiwaneses (fechas, totales, vendedor, numero de registro fiscal, entre otros) mediante el esquema de salida de la tuberia.
- Salida JSON estructurada por pagina con `fields`, `lines`, `cells`, `summary` y `schema`.
- Puerta selectiva de aceptacion automatica frente a derivacion a revision humana.
- Soporte de PDF multipagina y de reescalado opcional de imagen.
- No incluye razonamiento generativo, tool calling, capacidades de agente ni modalidad de audio o video.

## Casos de uso

- Digitalizacion de facturas y recibos taiwaneses en papel: el pipeline detecta la maquetacion, aisla cada campo y lo reconoce una vez, produciendo JSON estructurado listo para un ERP. Es adecuado porque evita el coste de un VLM y mantiene latencia baja.
- Linea base de evaluacion interna: sirve para medir la mejora marginal de las variantes E2 a E6 sobre el mismo conjunto de documentos, ya que todas comparten los mismos pesos de PaddleOCR.
- Revision asistida con triaje humano: la puerta logistica separa los campos de alta confianza de los dudosos, de modo que solo se revisan manualmente los que superan el umbral de riesgo.
- Extraccion de datos de tickets para conciliacion contable: el esquema de salida incluye slots fijos (fecha, total, vendedor) que se pueden volcar directamente a una base de datos.
- Procesamiento por lotes en servidor local: al ocupar unos 133 MB y no requerir GPU de gran tamano, se puede ejecutar en un equipo de oficina o en un contenedor pequeno para digitalizar archivos historicos.
- Preprocesado para sistemas posteriores: las lineas OCR y las cajas detectadas pueden alimentar un motor de busqueda documental o un clasificador de documentos.
- Prototipado de tuberias OCR en investigacion: permite reproducir el escalon E1b de forma aislada antes de incorporar las etapas de votacion o de resolucion de restricciones.

## Benchmarks y rendimiento

El autor reporta un unico resultado agregado sobre un conjunto de referencia sintetico de facturas taiwanesas (PO): 92,78 % de acierto, con 10,07 campos derivados a revision humana por pagina cuando el umbral alfa es del 1 %. No se publican desgloses por metrica estandar (precision, recall, F1 por campo) ni comparaciones numericas con modelos alternativos en la informacion disponible.

| Metrica | Valor | Conjunto |
|---|---|---|
| Acierto global | 92,78 % | Benchmark sintetico PO (Taiwan) |
| Campos enviados a humano por pagina | 10,07 (alfa = 1 %) | Benchmark sintetico PO (Taiwan) |
| MMLU, HumanEval, GSM8K | No aplica | Modelo no generativo |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB para los pesos (133 MB en disco); el consumo real depende del tamano de imagen y del lote.
- GPU recomendadas: cualquier GPU con soporte CUDA o ROCm compatible con PaddlePaddle; no se requiere A100 ni H100.
- Cabe en GPU de consumo: si, incluidas GTX 1060, RTX 2060, RTX 3060 y superiores; tambien funciona en CPU para volumenes moderados.
- Opciones de despliegue: PaddleOCR y PaddleX 3.7.2 con el codigo del repositorio GitHub; aplicacion web local incluida (`python webapp/app.py`, por defecto en `http://127.0.0.1:8000/demo`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el JSON de salida incluye un bloque `summary.timing` que permite medirlos en cada ejecucion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxiomOCR-E1b (este) | 34,5 M (det + rec) | No aplica | OCR + maquetacion + puerta selectiva | axiomocr-mixed | Hugging Face, 0 descargas |
| AxiomOCR-E1-fullpage-ocr | Mismos pesos PaddleOCR | No aplica | OCR de pagina completa | axiomocr-mixed | Hugging Face |
| AxiomOCR-E4-constraint-solver | Mismos pesos PaddleOCR + solver | No aplica | OCR + restricciones de dominio | axiomocr-mixed | Hugging Face |
| PP-OCRv6_medium (PaddlePaddle) | 15,5 M + 19 M | No aplica | Deteccion y reconocimiento genericos | Apache-2.0 | Hugging Face, ampliamente usado |

La comparacion con modelos de lenguaje de gran tamano no resulta pertinente: E1b no genera texto libre ni razona, sino que transcribe y estructura. Frente a PP-OCRv6_medium en bruto, anade la capa de maquetacion y la puerta de aceptacion, pero pierde la licencia permisiva del original.

## Limitaciones y advertencias

- No es un modelo generativo: no admite instrucciones en lenguaje natural, tool calling ni razonamiento multi-paso.
- Cobertura linguistica limitada a chino e ingles, con sesgo hacia documentos taiwaneses (terminologia fiscal local, formato de numeros de registro).
- El resultado de 92,78 % procede de un conjunto sintetico; el rendimiento en documentos reales con ruido, rotaciones o sellos puede ser inferior.
- Licencia no estandar y no finalizada: los parametros propios (puerta, solver, ranker, modelo LiLT de nombres de comercio) tienen derechos reservados y licencia sin elegir, lo que impide un uso comercial claro sin consultar al autor.
- El fichero `E1b_gate.json` y los `.pkl` de scikit-learn asociados a la familia deben cargarse solo desde fuentes de confianza.
- Riesgo de error en campos con caracteres manuscritos, tipografias decorativas o tablas sin lineas visibles.
- Sin descargas ni validacion de la comunidad en el momento de la consulta; el soporte y el mantenimiento no estan garantizados.
- La fecha de creacion del repositorio (2026-12-09) es posterior a la fecha habitual de referencia, lo que conviene verificar antes de integrarlo en un sistema en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- Repositorio de codigo: https://github.com/wadePTCZ/AxiomOCR
- Variante E1: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- Variante E2: https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- Variante E3: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- Variante E4: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Variante E5: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Variante E6: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Pesos de deteccion: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Pesos de reconocimiento: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Organizacion PaddlePaddle: https://huggingface.co/PaddlePaddle
- Paper de referencia: arXiv 2606.13108
- Documentacion de resultados del proyecto: `findings.md` en el repositorio GitHub
