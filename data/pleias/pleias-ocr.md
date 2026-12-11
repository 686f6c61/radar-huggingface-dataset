# PleIAs/Pleias-OCR

## Resumen

Pleias-OCR es un sistema modular de reconocimiento óptico de caracteres (OCR) desarrollado por PleIAs, con un total de 28,3 millones de parámetros y licencia MIT. A diferencia de los modelos OCR basados en grandes modelos visión-lenguaje, Pleias-OCR apuesta por una arquitectura de seis etapas especializadas y ligeras: orientación, detección de regiones, enrutamiento por tipo de contenido, reconocimiento de texto impreso, reconocimiento de fórmulas matemáticas y análisis de estructura y tablas. El núcleo del sistema es un reconocedor de líneas latinas de solo 2,8 millones de parámetros, lo que permite ejecutarlo en CPU y en dispositivos de borde.

El modelo se posiciona como estado del arte dentro de la categoría emergente de modelos OCR minúsculos, con un 74,2% en olmOCR-bench y un 70,9% en OmniDocBench v1.6, superando a alternativas de tamaño similar y acercándose a modelos visión-lenguaje de cientos de millones de parámetros en algunas métricas. Destaca especialmente en matemáticas, escritura manuscrita y maquetaciones documentales complejas.

La relevancia actual reside en su eficiencia: más de 50 páginas por segundo en una GPU H100 y ejecución viable en CPU, con exportación a ONNX para inferencia en teléfonos. Todo el sistema se ha entrenado desde cero sobre documentos sintéticos, parcialmente liberados en el dataset PleIAs/SYNTH-OCR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema modular de 6 etapas (clasificadores de orientación, detector de regiones, enrutador Transformer a nivel de página, reconocedores de línea, encoder-decoder 1D para fórmulas, decodificador de estructura y tablas) |
| Parametros totales | 28,34M |
| Parametros activos | 8,3M en texto impreso latino; 19,5M en todo el texto impreso; 9,41M adicionales de escritura manuscrita cargados de forma perezosa |
| Longitud de contexto | no disponible (procesa por líneas y páginas, no es un modelo de contexto largo) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32 ONNX y safetensors) |
| Idiomas soportados | multilingüe (reconocedores separados para latino, CJK, RTL y world scripts) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32) y safetensors (12 checkpoints en torch/) |

## Arquitectura y entrenamiento

Pleias-OCR no es un transformer monolítico sino un pipeline de módulos especializados. La página pasa por seis etapas: (1) orientación con clasificadores de 90°/180°/270° (0,82M); (2) detección con DetFast m3_p2, que produce quads inclinados con stride 2 y 10 clases de región (0,23M); (3) enrutamiento mediante un Transformer a nivel de página que clasifica 4 scripts, texto no textual, manuscrito y matemáticas (0,46M); (4) reconocimiento impreso con cuatro reconocedores (rec_base 2,79M, rec_cjk 2,87M, rec_rtl 1,26M, rec_world 1,46M); (5) fórmulas con math1d_v2, un encoder-decoder 1D a LaTeX con BPE de 2.048 piezas y KV-cache (5,05M); y (6) estructura y tablas con rel2 (RelV2Geo más decodificador log_hjml) para orden de lectura, bloques, roles y spans de tabla (3,99M). El especialista en manuscrito (rec_hw_latin 8,84M más linenet_v4 0,57M) se carga solo cuando el enrutador detecta líneas manuscritas, sin coste en páginas impresas.

Todos los módulos se entrenaron desde cero sobre documentos sintéticos, parte de los cuales se han liberado en el dataset PleIAs/SYNTH-OCR. La model card no detalla el número de tokens de entrenamiento ni si se emplearon RLHF o DPO; el enfoque es puramente supervisado sobre datos sintéticos con etiquetas de layout, roles y celdas de tabla. La innovación principal es la modularidad extrema y el uso de un decodificador log_hjml para representar estructura jerárquica, además de la exportación completa a ONNX para inferencia sin PyTorch.

## Capacidades

- Reconocimiento de texto impreso multilingüe con reconocedores dedicados para latino, CJK, RTL y otros sistemas de escritura.
- Reconocimiento de escritura manuscrita latina mediante un especialista cargado de forma perezosa.
- Reconocimiento de fórmulas matemáticas y conversión a LaTeX.
- Análisis de maquetación: detección de regiones, orden de lectura, bloques y roles.
- Reconocimiento de tablas con reconstrucción de celdas y spans, exportables como tablas HTML en Markdown.
- Salida estructurada en JSON con bounding boxes, roles y celdas de tabla, además de Markdown con tablas HTML y fórmulas LaTeX.
- Manejo de elementos de página (cabeceras, pies, números de página) que se conservan en JSON y se omiten por defecto en Markdown.
- Clasificación de orientación de página y de línea (90°/180°/270°).
- Inferencia en CPU, GPU y dispositivos de borde vía ONNX, y en PyTorch sobre CUDA, MPS o CPU.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo image-to-text especializado.

## Casos de uso

- Digitalización masiva de archivos documentales: el sistema procesa más de 50 páginas por segundo en una H100 y puede escalar en clústeres GPU para convertir fondos escaneados en Markdown estructurado con tablas y fórmulas.
- Extracción de datos de facturas y formularios: la etapa rel2 reconstruye celdas y spans de tabla, lo que permite mapear campos a JSON estructurado para pipelines contables.
- Procesamiento en el borde y aplicaciones móviles: la exportación ONNX FP32 permite ejecutar OCR en teléfonos sin conexión, útil para escanear documentos in situ.
- Digitalización de artículos científicos y documentación técnica: math1d_v2 convierte fórmulas a LaTeX, lo que facilita la reutilización en publicaciones y repositorios.
- Archivo de manuscritos y documentos históricos: el especialista rec_hw_latin y la versión Extended con lectores para escrituras no latinas permiten transcribir material manuscrito.
- Atención al cliente con documentación adjunta: el modelo puede extraer texto y estructura de PDFs e imágenes enviados por usuarios para alimentar sistemas de tickets o RAG.
- Enriquecimiento de corpus para entrenamiento de LLM: la salida JSON con orden de lectura y roles permite generar datasets de alta calidad a partir de documentos heterogéneos.
- Digitalización de documentos multilingües: los reconocedores CJK, RTL y world cubren casos de internacionalización sin cambiar de sistema.

## Benchmarks y rendimiento

| Modelo | Params | Ejecución | olmOCR-bench | OmniDocBench v1.6 | OmniParseBench |
|---|---:|---|---:|---:|---:|
| Pleias-OCR v2.0.0 | 28,3M | CPU / GPU | 74,2 | 70,9 | 73,5 |
| OCRia-nano-1.0 | 8,1M | CPU | 54,7 | 51,7 | 30,7 |
| Indra 1.2 | 17M | CPU | 67,1 | 66,7 | 74,7 |
| OCRia-nano-1.5 | 32,0M | CPU | 56,4 | 56,8 | 65,1 |
| Nemotron OCR v2 | 84M | GPU | 29,2 | 29,8 | 24,0 |
| Granite-Docling V2 | 540M | GPU | 72,0 | 83,2 | 63,3 |
| LightOnOCR-3 0.8B | 0,8B | GPU | 74,3 | 88,4 | 48,4 |
| PaddleOCR-VL 1.8 | 0,99B | GPU | 82,1 | 97,0 | 80,7 |

Las filas modulares se evalúan sin atajo de capa de texto y con el scorer oficial de cada benchmark, según la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el sistema completo ocupa 0,2 GB en disco; en GPU el consumo es mínimo (por debajo de 1 GB en FP32), ya que el modelo activo en texto impreso latino es de 8,3M de parámetros.
- GPU recomendadas: H100 para alto throughput (más de 50 páginas por segundo); cualquier GPU con soporte CUDA para onnxruntime-gpu; también funciona en MPS (Apple Silicon) vía PyTorch.
- Cabe en cualquier GPU consumer: RTX 4090, RTX 3060 e incluso iGPU, dado el reducido tamaño.
- Opciones de despliegue: onnxruntime (CPU), onnxruntime-gpu (CUDA), PyTorch con safetensors (CUDA/MPS/CPU), paquete `pleias-ocr` instalable desde GitHub, y scripts `infer_cpu.py`, `infer_gpu.py` e `infer_torch.py`.
- Latencia y throughput: más de 50 páginas por segundo en H100; en CPU funciona con hilos configurables (`--threads 4`) y está pensado para ejecución en tiempo real en dispositivos de borde.

## Comparativa con modelos similares

| Modelo | Params | Contexto | olmOCR-bench | OmniDocBench | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Pleias-OCR | 28,3M | no disponible | 74,2 | 70,9 | MIT | Hugging Face, ONNX y safetensors |
| Indra 1.2 | 17M | no disponible | 67,1 | 66,7 | no disponible | Hugging Face |
| OCRia-nano-1.5 | 32,0M | no disponible | 56,4 | 56,8 | no disponible | Hugging Face |
| LightOnOCR-3 0.8B | 0,8B | no disponible | 74,3 | 88,4 | no disponible | Hugging Face |

Frente a los modelos modulares pequeños, Pleias-OCR lidera en olmOCR-bench y OmniDocBench con un tamaño intermedio. Frente a los modelos visión-lenguaje de 0,5-1B, pierde en OmniDocBench pero ofrece un coste computacional entre uno y dos órdenes de magnitud menor y ejecución en CPU.

## Limitaciones y advertencias

- El reconocimiento de manuscrito se limita al alfabeto latino en la versión base; otros sistemas de escritura manuscrita requieren Pleias-OCR-Extended.
- El reconocimiento de fórmulas está orientado a LaTeX 1D; fórmulas bidimensionales muy complejas pueden degradarse.
- No es un modelo generativo general: no responde preguntas ni razona sobre el contenido, solo transcribe y estructura.
- Al entrenarse sobre datos sintéticos, puede presentar sesgos hacia las distribuciones de fuentes y maquetaciones presentes en SYNTH-OCR; documentos muy atípicos pueden fallar.
- Riesgo de alucinación en la reconstrucción de tablas y fórmulas cuando la imagen es de baja calidad o el layout es ambiguo.
- El rendimiento en idiomas distintos del latino depende de reconocedores separados (CJK, RTL, world) cuyo detalle de cobertura no se especifica en la model card.
- Licencia MIT permite uso comercial sin restricciones, pero conviene verificar las licencias de los datasets sintéticos subyacentes si se redistribuyen derivados.
- No se han publicado datos sobre latencia en CPU ni sobre consumo de memoria en dispositivos de borde más allá de la afirmación cualitativa de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/Pleias-OCR
- Versión extendida: https://huggingface.co/PleIAs/Pleias-OCR-Extended
- Dataset sintético: https://huggingface.co/datasets/PleIAs/SYNTH-OCR
- Repositorio de inferencia y fine-tuning: https://github.com/Pleias/synth-ocr
