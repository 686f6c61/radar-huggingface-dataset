# Subalzero/PaddleOCR-VL-1.8-ONNX

## Resumen

PaddleOCR-VL-1.8-ONNX es una conversion comunitaria a ONNX Runtime del reconocedor de regiones documentales PaddleOCR-VL-1.8, desarrollado originalmente por PaddlePaddle. El modelo tiene aproximadamente 0,9 mil millones de parametros y su tarea es recibir un recorte de imagen con texto o una tabla y devolver la transcripcion: texto plano en la tarea `ocr` y una secuencia OTSL que codifica contenido de celdas, limites de fila y celdas combinadas en la tarea `table`. No realiza deteccion de layout ni orden de lectura: para paginas completas hay que encadenar antes un detector de layout y una etapa de orden de lectura.

La relevancia de esta publicacion es practica: permite ejecutar el reconocedor en CPU x86-64 Linux sin GPU, con ONNX Runtime y sin dependencia de framework de entrenamiento. El repositorio (4,4 GB) incluye dos variantes: FP32 en la raiz (3,62 GB entre grafos y pesos) y una variante experimental mixta INT8 en `int8/` (2,54 GB, un 29,8% menos de disco) que cuantiza dinamicamente las proyecciones lineales del decodificador manteniendo el codificador visual y los embeddings de tokens en FP32.

La comparativa interna contra el checkpoint original en Transformers muestra paridad exacta de tokens en la variante FP32 sobre seis recortes de OmniDocBench y cuatro casos de regresion adicionales, mientras que la INT8 introduce diferencias en caracteres aislados (por ejemplo, `级` en lugar de `級`) y espacios extra en tablas grandes con celdas combinadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo vision-lenguaje (image-text-to-text) con codificador visual y decodificador autorregresivo; exportado a cuatro grafos ONNX |
| Parametros totales | Aproximadamente 0,9 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (referencia) y mixta INT8 dinamica en las proyecciones lineales del decodificador, incluida la cabeza de salida; codificador visual y embeddings en FP32 |
| Idiomas soportados | No disponible (los tests cubren chino tradicional, chino simplificado e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX con pesos externos (cuatro grafos por variante) |

## Arquitectura y entrenamiento

El modelo subyacente es PaddleOCR-VL-1.8 de PaddlePaddle, un modelo vision-lenguaje de unos 0,9B de parametros orientado a reconocimiento de regiones documentales. La conversion a ONNX mantiene la estructura original: codificador visual en precision alta y decodificador autoregresivo con proyecciones lineales que, en la variante mixta, se cuantizan dinamicamente a INT8. La exportacion FP32 expande los pesos BF16 originales a FP32. La decodificacion es greedy con tamano de lote igual a uno en ambas variantes.

No se dispone de informacion sobre datos de entrenamiento (numero de tokens, composicion del corpus) ni sobre tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones de inferencia especulativa ni mecanismos de atencion lineal. Si se detalla que la conversion anade verificaciones de paridad numerica: el decodificador FP32 pasa su chequeo numerico y el error relativo L2 del codificador visual respecto a la salida oficial oscila entre 3,76 × 10⁻⁵ y 8,87 × 10⁻⁵ en tres rejillas de prueba, por encima del umbral de 1 × 10⁻⁵.

## Capacidades

- Reconocimiento de texto (OCR) sobre recortes de imagen mediante la tarea `ocr`, devolviendo texto plano.
- Reconocimiento de tablas mediante la tarea `table`, devolviendo una secuencia OTSL con contenido de celdas, limites de fila y celdas combinadas.
- Transcripcion multilingue; los conjuntos de prueba incluyen chino tradicional, chino simplificado e ingles.
- Ejecucion en CPU x86-64 Linux con ONNX Runtime (`CPUExecutionProvider`), sin GPU.
- Inferencia offline una vez descargados el repositorio y las dependencias de ejecucion.
- Decodificacion controlada por limite de tokens (`max-new-tokens`) y senal de parada (`stopped_on_eos`).
- No incluye deteccion de layout ni orden de lectura: requiere etapas previas para paginas completas.
- Sin soporte de tool calling, agentes, multimodalidad de audio o modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de tablas financieras: la tarea `table` emite una secuencia OTSL que describe filas, celdas y fusiones, adecuada para reconstruir hojas de calculo o bases de datos a partir de PDFs escaneados.
- Extraccion de lineas de texto en entornos sin GPU: el modelo se ejecuta con ONNX Runtime sobre CPU x86-64, lo que permite desplegar OCR en servidores compartidos o equipos portatiles con recursos limitados.
- Pipeline de extraccion documental por etapas: combinado con un detector de layout y un ordenador de lectura externos, cubre el OCR de regiones dentro de un flujo de parseo de documentos completo.
- Verificacion de integridad de artefactos antes de desplegar: el repositorio incluye `SHA256SUMS` y un script `infer.py` con tarea configurable, util para builds reproducibles en CI.
- Balanceo de disco frente a precision: la variante INT8 reduce el espacio un 29,8%, adecuada en entornos con cuota de almacenamiento donde se toleren errores aislados de caracteres.
- Analisis de documentos historicos en chino: la capacidad con chino tradicional permite procesar recortes de publicaciones antiguas, con la advertencia de posibles confusiones con caracteres simplificados cuando se usa INT8.

## Benchmarks y rendimiento

| Motor | CER texto | Coincidencias exactas de texto | TEDS de tabla | TEDS solo estructura |
|---|---:|---:|---:|---:|
| PP-OCRv6 Small | 6,94% (12/173) | 1/6 | — | — |
| Upstream VL 1.8, Transformers FP32 | 4,05% (7/173) | 3/6 | 0,9428 | 1,0000 |
| ONNX FP32 | 4,05% (7/173) | 3/6 | 0,9428 | 1,0000 |
| ONNX mixto INT8 | 4,62% (8/173) | 3/6 | 0,9428 | 1,0000 |

Latencia en CPU, sobre una imagen de 620 × 160 en chino tradicional, Intel Core Ultra 5 125H, dos CPUs logicas y dos hilos de inferencia, con cinco repeticiones alternas por motor:

| Experimento | Motor | Mediana | Minimo–maximo |
|---|---|---:|---:|
| Baseline OCR | PP-OCRv6 Small | 1,125 s | 0,978–1,143 s |
| Baseline OCR | ONNX FP32 | 6,986 s | 6,925–10,052 s |
| Cuantizacion del decodificador | ONNX FP32 | 7,452 s | 7,042–8,109 s |
| Cuantizacion del decodificador | ONNX mixto INT8 | 6,757 s | 6,593–9,316 s |

El conjunto de texto cubre seis regiones de seis paginas de OmniDocBench (dos en chino tradicional, dos en chino simplificado, dos en ingles) con 173 caracteres de referencia tras normalizacion. La prueba de tabla usa una tabla de periodico en ingles de cinco filas y dos columnas. La latencia incluye inicializacion del motor, preprocesado de imagen y reconocimiento; no mide arranque del proceso ni importaciones.

## Requisitos de hardware

- Inferencia en CPU x86-64 Linux con ONNX Runtime y `CPUExecutionProvider`; probado con Python 3.12 y ONNX Runtime 1.24.4.
- FP32 ocupa 3,62 GB de grafos y pesos; la variante mixta INT8 ocupa 2,54 GB.
- VRAM estimada: no disponible. El modelo esta verificado en CPU y el uso en GPU no se ha probado en esta release.
- GPUs recomendadas: no disponibles; el codigo de referencia emplea CPU. El autor indica expresamente que la ejecucion en GPU, el reconocimiento de formulas, los graficos, los sellos y la localizacion de texto no estan verificados.
- Opciones de despliegue: ONNX Runtime con el runner incluido (`infer.py`), decodificacion greedy con lote uno.
- Latencia observada en CPU: mediana de 6,986 s (FP32) y 6,757 s (INT8) para un recorte de 620 × 160 con dos hilos.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER texto | Licencia | Ejecucion |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-ONNX | ~0,9B | No disponible | 4,05% (FP32) / 4,62% (INT8) | Apache-2.0 | CPU x86-64 con ONNX Runtime |
| PP-OCRv6 Small | No disponible | No disponible | 6,94% | No disponible | No disponible |
| PaddleOCR-VL-1.8 (upstream) | ~0,9B | No disponible | 4,05% | Apache-2.0 | Transformers, CPU FP32 |

El modelo ONNX replica la precision del upstream en FP32 y mantiene las mismas metricas de tabla (TEDS 0,9428). Frente a un OCR clasico como PP-OCRv6 Small es mas preciso en texto, pero considerablemente mas lento en CPU (mediana de 6,986 s frente a 1,125 s). No se dispone de comparativa con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sin deteccion de layout ni orden de lectura: para paginas completas hay que anadir etapas externas antes del reconocimiento.
- La variante INT8 puede alterar caracteres individuales: en un recorte en chino tradicional produjo `级` (simplificado) donde la referencia tenia `級`.
- En tablas grandes con celdas combinadas, la variante INT8 inserto dos espacios; todas las variantes transcribieron `211,493` como `211493`, error de contenido que el TEDS solo de estructura no penaliza.
- La evaluacion se ha hecho sobre muestras pequenas (seis recortes de texto y una tabla), insuficiente para conclusiones de produccion generalizadas.
- No se han probado en esta release: ejecucion en GPU, reconocimiento de formulas, graficos, sellos y localizacion de texto.
- El error relativo L2 del codificador visual (3,76 × 10⁻⁵ a 8,87 × 10⁻⁵) supera el umbral de 1 × 10⁻⁵, aunque la salida textual coincida con la referencia.
- La decodificacion greedy con lote uno limita el throughput en escenarios de alto volumen.
- Idiomas soportados no documentados oficialmente; la cobertura se limita a lo visto en los tests (chino tradicional, chino simplificado, ingles).
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de una conversion comunitaria conviene revisar la licencia y la documentacion del modelo base antes de desplegar en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible, especialmente en recortes ambiguos o de baja calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Subalzero/PaddleOCR-VL-1.8-ONNX
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Dataset OmniDocBench (revision usada): https://huggingface.co/datasets/opendatalab/OmniDocBench/tree/aa1ee96d106dbe53d0ae59474d75c6e6d9b53fec
- Paper referenciado (arXiv): https://arxiv.org/abs/2612.04209
