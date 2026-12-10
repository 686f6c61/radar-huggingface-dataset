# WadePTCZ/AxiomOCR-E2-tta-multitrack-vote

## Resumen

AxiomOCR-E2-tta-multitrack-vote es un paquete de pesos y artefactos de inferencia para una etapa concreta (E2) de la pipeline AxiomOCR, desarrollada por el usuario WadePTCZ. No es un modelo entrenado de cero, sino un repositorio que empaqueta tres modelos oficiales de PaddleOCR (PP-OCRv6_medium_det, PP-OCRv6_medium_rec y ch_RepSVTR_rec) junto con la lógica de la etapa E2: reconocimiento multi-pista con test-time augmentation y votación por mayoría. El objetivo es la extracción de campos clave en facturas y recibos taiwaneses, con especial atención a los campos sellados con tampones rojos.

El repositorio se enmarca en una familia de siete variantes (E1 a E6) que van acumulando etapas sobre la misma pipeline base: OCR de página completa, reconocimiento por ROI, votación multi-pista, CTC con conjunto de caracteres restringido, resolución de restricciones de dominio y, opcionalmente, un modelo de decisión o un segundo lector VLM. E2 se sitúa en el tercer escalón y aporta la mejora principal en campos con sello: pasa del 62,0 % al 78,3 % en esa categoría según el autor.

La relevancia del paquete es acotada: se trata de un artefacto de 157 MB (0,2 GB de repo) con licencia Apache-2.0 para los pesos de terceros, pensado para integrarse en la pipeline AxiomOCR vía su repositorio de GitHub. No incluye parámetros propios entrenados (el apartado de parámetros del README indica "ninguno"), por lo que su valor está en la orquestación y en los pesos de OCR que redistribuye sin modificar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR: deteccion (LCNetV4 + RepLKFPN + cabeza DB) + reconocimiento (LCNetV4 + EncoderWithLightSVTR + cabeza CTC) + segundo reconocedor (SVTRv2) |
| Parametros totales | Deteccion 15,5 M + reconocimiento 19 M + segundo reconocimiento ~6,3 M (estimado por tamano de fichero); total aproximado 40,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos Paddle en precision original) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 (pesos de terceros PaddlePaddle); los parametros propios del proyecto quedan con derechos reservados y licencia sin elegir |
| Formato de pesos | Pesos Paddle (carpetas de modelo PaddleOCR); no se distribuye GGUF ni safetensors |
| Tamano del repo | 0,2 GB (157 MB, 20 ficheros) |
| Libreria | paddleocr |
| Pipeline HF | image-to-text |

## Arquitectura y entrenamiento

El paquete no entrena nada: redistribuye tres pesos oficiales de PaddlePaddle sin modificacion, cada uno con su SHA256SUMS.txt para verificacion de integridad. El detector PP-OCRv6_medium_det usa una columna LCNetV4 con RepLKFPN y cabeza DB para localizar cajas de texto. El reconocedor PP-OCRv6_medium_rec combina LCNetV4 con un encoder EncoderWithLightSVTR y cabeza CTC (en inferencia solo se usa la rama CTC). El segundo reconocedor ch_RepSVTR_rec, basado en SVTRv2 (Du et al., ICCV 2025), actua como lector adicional para campos de tipo fecha.

La innovacion de E2 no esta en los pesos sino en el procedimiento: para cada caja de campo se generan cuatro pistas de imagen (ROI ajustada, eliminacion de sello rojo, eliminacion de sello mas rejilla, binarizacion de Otsu), se ejecuta reconocimiento solo (rec-only) en cada una y se combinan las lecturas con la de E1 (con peso de 0,5 voto) mediante votacion por mayoria. Desde la fase 15, los campos de fecha anaden una pista R2 con el segundo reconocedor, recortando la caja con un 20 % extra arriba y abajo, y la eleccion final entre candidatos la hace una gramatica de fechas. No hay datos publicados sobre volumen de entrenamiento ni sobre RLHF/DPO, porque no se entrena ningun componente.

## Capacidades

- Deteccion y reconocimiento de texto en imagenes y PDF (una imagen por pagina).
- Extraccion de campos clave en facturas y recibos: fecha, total, vendedor, numero de registro fiscal y otros slots del esquema de reembolso taiwanes.
- Reconocimiento robusto en campos sellados con tampon rojo gracias a las pistas de eliminacion de sello y a la votacion multi-pista.
- Lectura de fechas con doble reconocedor y seleccion por gramatica de fechas.
- Salida JSON estructurada por pagina con width, height, fields[], lines[], cells[], summary, schema y schema_by.
- Soporte de checkboxes, upscale de imagen, QR de factura electronica y markdown VLM como campos opcionales de salida.
- Integracion con la pipeline completa E1-E6 mediante el mismo formato de JSON.
- No soporta tool calling, agentes ni razonamiento multi-paso: es un componente de vision por pipeline.

## Casos de uso

- Digitalizacion de facturas y recibos taiwaneses en un flujo contable: el paquete E2 aporta la capa de reconocimiento por campo con votacion, adecuada cuando los documentos llevan sellos que degradan el OCR de una sola pasada.
- Extraccion de campos en recibos con tampon rojo: las pistas de eliminacion de sello y la votacion elevan la tasa de acierto en campos sellados del 62,0 % al 78,3 % segun el autor, lo que lo hace util en gestoria y reembolsos.
- Procesamiento por lotes de PDF multipagina: load_document devuelve una imagen por pagina y process_page genera un JSON por pagina, lo que permite encadenar lotes sin reescribir el pipeline.
- Verificacion de integridad de pesos en despliegues regulados: cada carpeta incluye SHA256SUMS.txt para comprobar que los ficheros no se han alterado antes de cargarlos en produccion.
- Base para etapas superiores de la pipeline: al compartir el mismo JSON que E1-E6, E2 puede usarse como punto de partida y anadir despues E3 (CTC con charset restringido) o E4 (resolucion de restricciones) sin cambiar el contrato de salida.
- Demo web local para validacion manual: el comando python webapp/app.py levanta una interfaz en http://127.0.0.1:8000/demo donde se sube una imagen o PDF y se comparan las salidas de los distintos metodos.
- Investigacion sobre test-time augmentation en OCR: las cuatro pistas y la votacion documentadas permiten reproducir el experimento y medir el efecto del sello rojo en el reconocimiento.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision global en conjunto sintetico de PO taiwanes | 95,03 % |
| Campos sellados (antes de E2) | 62,0 % |
| Campos sellados (con E2) | 78,3 % |

Los datos proceden del resumen del README del autor y se refieren a un conjunto sintetico; el detalle de dataset, criterio de puntuacion y limitaciones esta en findings.md del repositorio de GitHub. No se han publicado resultados comparativos con MMLU, HumanEval, GSM8K ni otros benchmarks de texto, porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~40,8 M de parametros totales en los tres modelos, el peso en memoria es del orden de decenas de MB en precision original y no deberia superar 1-2 GB con activaciones y buffers de Paddle.
- GPU recomendadas: cualquier GPU con soporte CUDA y PaddlePaddle; para lotes grandes se recomienda una A100 o H100, aunque el modelo es lo bastante pequeno para GPUs de gama media.
- Cabe en GPU de consumo: si, en tarjetas tipo RTX 3060, RTX 4060 o superiores; tambien puede ejecutarse en CPU para volumenes moderados.
- Opciones de despliegue: PaddleOCR/PaddleX 3.7.2 (carga por nombre desde cache o por directorio), webapp/app.py incluida en el repositorio y la pipeline Python del proyecto; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; el JSON de salida incluye un bloque summary con timing por pagina, que permite medirlo en el despliegue concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AxiomOCR-E2 (este) | ~40,8 M (3 modelos) | No aplica | OCR + votacion multi-pista para facturas taiwanesas | Apache-2.0 (pesos de terceros) | Hugging Face + GitHub |
| AxiomOCR-E1-fullpage-ocr | No disponible | No aplica | OCR de pagina completa con PaddleOCR | Apache-2.0 | Hugging Face |
| AxiomOCR-E1b-roi-rec-once | No disponible | No aplica | Una sola lectura por campo (baseline OCR puro) | Apache-2.0 | Hugging Face |
| AxiomOCR-E4-constraint-solver | No disponible | No aplica | Resolucion de restricciones de dominio, sin VLM | Apache-2.0 | Hugging Face |

Las variantes E3, E5 y E6 del mismo autor completan la familia, pero no se dispone de sus especificaciones detalladas en la informacion proporcionada. No se han identificado en la informacion disponible modelos externos comparables con datos verificables.

## Limitaciones y advertencias

- El paquete no entrena ni ajusta pesos: cualquier mejora atribuida a E2 depende del procedimiento de votacion, no de un modelo nuevo.
- El alcance linguistico se limita a chino e ingles, y el dominio declarado es la factura y el recibo taiwanes; su uso fuera de ese dominio no esta validado.
- Los resultados (95,03 % global, 78,3 % en campos sellados) proceden de un conjunto sintetico y del propio autor; no hay evaluacion independiente.
- Los parametros propios del proyecto (JSON de compuertas, parametros del solver, ordenador .pkl, modelo LiLT de nombres de comercio) quedan con derechos reservados y licencia sin elegir, lo que puede limitar su reutilizacion comercial.
- El fichero .pkl es un pickle de scikit-learn: solo debe cargarse desde fuentes de confianza por riesgo de ejecucion de codigo.
- La licencia Apache-2.0 cubre los pesos de PaddlePaddle, no necesariamente el codigo de la pipeline ni los artefactos propios.
- Riesgo de alucinacion: al ser un pipeline OCR, el riesgo se traduce en lecturas erroneas o campos mal asignados, especialmente en documentos con sellos densos o baja resolucion; conviene validar los campos criticos con las compuertas y comprobaciones del esquema.
- No dispone de soporte de tool calling ni de razonamiento multi-paso; no debe presentarse como sustituto de un VLM para tareas de comprension.

## Enlaces

- Hugging Face: https://huggingface.co/WadePTCZ/AxiomOCR-E2-tta-multitrack-vote
- Repositorio GitHub: https://github.com/wadePTCZ/AxiomOCR
- Variante E1: https://huggingface.co/WadePTCZ/AxiomOCR-E1-fullpage-ocr
- Variante E1b: https://huggingface.co/WadePTCZ/AxiomOCR-E1b-roi-rec-once
- Variante E3: https://huggingface.co/WadePTCZ/AxiomOCR-E3-charset-ctc-nbest
- Variante E4: https://huggingface.co/WadePTCZ/AxiomOCR-E4-constraint-solver
- Variante E5: https://huggingface.co/WadePTCZ/AxiomOCR-E5-decider-h2o-lightning-4b
- Variante E6: https://huggingface.co/WadePTCZ/AxiomOCR-E6-dual-reader-ocria1
- Pesos base PP-OCRv6_medium_det: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_det
- Pesos base PP-OCRv6_medium_rec: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
- Pesos base ch_RepSVTR_rec: https://huggingface.co/PaddlePaddle/ch_RepSVTR_rec
- Organizacion PaddlePaddle en Hugging Face: https://huggingface.co/PaddlePaddle
- Paper PP-OCRv6: arXiv 2606.13108
- Paper SVTRv2 (Du et al., ICCV 2025): no disponible enlace directo en la informacion proporcionada
