# PleIAs/Pleias-OCR

## Resumen

Pleias-OCR es un sistema de OCR modular de código abierto desarrollado por PleIAs, con 28,34 millones de parámetros en total y licencia MIT. A diferencia de los enfoques basados en modelos visión-lenguaje de gran tamaño, Pleias-OCR descompone el proceso de reconocimiento de documentos en seis etapas especializadas: orientación, detección de regiones, enrutamiento por tipo de contenido, reconocimiento de texto impreso, reconocimiento de fórmulas matemáticas y análisis de estructura y tablas.

El sistema está entrenado íntegramente desde cero sobre documentos sintéticos (parcialmente publicados en el dataset PleIAs/synth-ocr) y se distribuye en formato ONNX para inferencia en CPU y GPU, además de checkpoints en safetensors para PyTorch. Su principal atractivo es la eficiencia: con solo 8,3 millones de parámetros activos en páginas de texto impreso latino, alcanza un 74,2 % en olmOCR-bench y un 70,9 % en OmniDocBench v1.6, compitiendo con modelos de 500 a 1.000 millones de parámetros que requieren GPU.

La relevancia actual radica en su capacidad de ejecutarse en CPU a alta velocidad y en dispositivos móviles mediante ONNX Runtime, manteniendo un rendimiento competitivo en matemáticas, escritura manuscrita y layouts documentales complejos. Existe una variante extendida, Pleias-OCR-Extended, con lectores especializados para escritura no latina, partituras musicales y escrituras históricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema modular de OCR con seis etapas (orientación, detección, enrutamiento, reconocimiento, fórmulas y estructura); combina clasificadores, detectores y encoders-decoders Transformer |
| Parametros totales | 28,34 M |
| Parametros activos | 8,3 M en texto impreso latino; 19,5 M en todo el texto impreso; 28,34 M con el módulo de manuscrito cargado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 en ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | Multilingüe (latino, CJK, RTL y cobertura mundial mediante módulos de reconocimiento específicos) |
| Licencia | MIT |
| Formato de pesos | ONNX (inferencia CPU/GPU) y safetensors (12 checkpoints PyTorch) |

## Arquitectura y entrenamiento

Pleias-OCR emplea una arquitectura modular en cascada donde cada página pasa por seis etapas secuenciales. La orientación se resuelve con clasificadores de 90°, 180° y 270° (0,82 M de parámetros). La detección usa DetFast m3_p2, un detector de quads inclinados con stride 2 y 10 clases de región (0,23 M). El enrutamiento lo realiza un Transformer a nivel de página (route_v2, 0,46 M) que clasifica entre cuatro sistemas de escritura, texto no textual, manuscrito y matemáticas.

El reconocimiento de texto impreso se reparte entre cuatro módulos especializados: rec_base (2,79 M), rec_cjk (2,87 M), rec_rtl (1,26 M) y rec_world (1,46 M), sumando 8,38 M. Las fórmulas se convierten a LaTeX mediante math1d_v2, un encoder-decoder 1D con dimensión oculta 96, BPE de 2.048 piezas y KV-cache (5,05 M). La estructura y las tablas se resuelven con rel2 (RelV2Geo más decodificador log_hjml), que produce orden de lectura, bloques, roles y celdas de tabla (3,99 M). El módulo de manuscrito (rec_hw_latin de 8,84 M más linenet_v4 de 0,57 M) se carga de forma diferida solo cuando el enrutador detecta líneas manuscritas, sin coste adicional en páginas impresas.

Todos los módulos se entrenaron desde cero sobre documentos sintéticos generados por el propio equipo, con una parte del dataset publicada como PleIAs/synth-ocr. No se documentan en la información disponible detalles sobre el número exacto de tokens de entrenamiento, la composición completa del dataset ni el uso de técnicas como RLHF o DPO.

## Capacidades

- Reconocimiento de texto impreso multilingüe con módulos específicos para escritura latina, CJK, RTL y cobertura mundial.
- Reconocimiento de escritura manuscrita latina mediante carga diferida del módulo especializado.
- Reconocimiento de fórmulas matemáticas y conversión a LaTeX con soporte de KV-cache.
- Análisis de estructura documental: orden de lectura, bloques, roles y detección de encabezados, pies y números de página.
- Reconocimiento de tablas con celdas y spans, exportables a Markdown con tablas HTML.
- Detección de orientación de página y línea (90°, 180°, 270°).
- Salida estructurada en JSON con bounding boxes, roles y celdas de tabla, además de Markdown.
- Ejecución en CPU sin PyTorch (ONNX puro FP32), en GPU con ONNX Runtime CUDA y en PyTorch (CUDA/MPS/CPU).
- Inferencia por lotes entre páginas en GPU para alto rendimiento.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento.

## Casos de uso

- Digitalización masiva de archivos en servidor: con más de 50 páginas por segundo en una H100 y procesamiento por lotes entre páginas, el sistema es adecuado para convertir corpus documentales completos a Markdown y JSON estructurado en pipelines de ingesta.
- Procesamiento en el dispositivo (edge): al ejecutarse en CPU con ONNX Runtime y estar portado a ONNX para inferencia en teléfono, permite escanear documentos y extraer texto sin enviar datos a la nube, útil en aplicaciones móviles de captura documental.
- Extracción de tablas de informes financieros: el módulo rel2 produce celdas y spans de tabla exportables a HTML, lo que facilita volcar tablas contables o presupuestarias a bases de datos o hojas de cálculo.
- Conversión de artículos científicos a Markdown con LaTeX: el módulo math1d_v2 reconvierte fórmulas a LaTeX y el sistema conserva el orden de lectura, adecuado para digitalizar papers y documentación técnica.
- Digitalización de manuscritos y notas: el módulo rec_hw_latin se activa solo cuando el enrutador detecta escritura manual, de modo que procesar colecciones mixtas de impreso y manuscrito no penaliza las páginas impresas.
- Análisis de layout para archivística: la salida JSON con bounding boxes, roles y detección de encabezados, pies y números de página permite clasificar y segmentar documentos históricos o administrativos.
- OCR multilingüe en aplicaciones de traducción o búsqueda: los módulos rec_cjk, rec_rtl y rec_world cubren múltiples sistemas de escritura, útil para indexar documentos internacionales en motores de búsqueda.
- Ajuste fino por dominio: los 12 checkpoints safetensors de PyTorch pueden cargarse directamente para entrenar módulos específicos en dominios concretos, como formularios o documentos legales.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluados sin atajo de capa de texto y con el scorer oficial de cada benchmark):

| Modelo | Parametros | Ejecucion | olmOCR-bench | OmniDocBench v1.6 | OmniParseBench |
|---|---:|---|---:|---:|---:|
| Pleias-OCR v2.0.0 | 28,3 M | CPU / GPU | 74,2 | 70,9 | 73,5 |
| OCRia-nano-1.0 | 8,1 M | CPU | 54,7 | 51,7 | 30,7 |
| Indra 1.2 | 17 M | CPU | 67,1 | 66,7 | 74,7 |
| OCRia-nano-1.5 | 32,0 M | CPU | 56,4 | 56,8 | 65,1 |
| Nemotron OCR v2 | 84 M | GPU | 29,2 | 29,8 | 24,0 |
| Granite-Docling V2 | 540 M | GPU | 72,0 | 83,2 | 63,3 |
| LightOnOCR-3 0.8B | 0,8 B | GPU | 74,3 | 88,4 | 48,4 |
| PaddleOCR-VL 1.8 | 0,99 B | GPU | 82,1 | 97,0 | 80,7 |

Pleias-OCR v2.0.0 lidera entre los sistemas OCR modulares puros por imagen en olmOCR-bench y OmniDocBench, y queda por detrás de Indra 1.2 en OmniParseBench (73,5 frente a 74,7). Frente a los modelos visión-lenguaje de referencia, iguala a Granite-Docling V2 en olmOCR-bench con una fracción de los parámetros, aunque queda por debajo en OmniDocBench y OmniParseBench.

## Requisitos de hardware

- VRAM estimada para inferencia: el sistema completo pesa 28,34 M de parámetros (el repositorio ocupa 0,2 GB), por lo que la huella en memoria es mínima; en FP32 ronda decenas de megabytes.
- GPU recomendadas: H100 para máximo rendimiento (más de 50 páginas por segundo); cualquier GPU con CUDA compatible con onnxruntime-gpu sirve para procesamiento por lotes.
- Cabe en GPU de consumo: sí, cualquier GPU consumer con soporte CUDA puede ejecutarlo; también funciona en CPU sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU y GPU), PyTorch (CUDA, MPS y CPU) y ejecución en dispositivo móvil mediante ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: más de 50 páginas por segundo en H100; no se publican cifras concretas de latencia ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | olmOCR-bench | OmniDocBench v1.6 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Pleias-OCR v2.0.0 | 28,3 M | No disponible | 74,2 | 70,9 | MIT | ONNX y safetensors |
| Indra 1.2 | 17 M | No disponible | 67,1 | 66,7 | No disponible | No disponible |
| OCRia-nano-1.5 | 32,0 M | No disponible | 56,4 | 56,8 | No disponible | No disponible |
| Granite-Docling V2 | 540 M | No disponible | 72,0 | 83,2 | No disponible | No disponible |
| PaddleOCR-VL 1.8 | 0,99 B | No disponible | 82,1 | 97,0 | No disponible | No disponible |

Entre los sistemas modulares pequeños, Pleias-OCR supera a Indra 1.2 y a los modelos OCRia-nano en olmOCR-bench y OmniDocBench, con un tamaño intermedio. Frente a los modelos visión-lenguaje de referencia, iguala a Granite-Docling V2 en olmOCR-bench con menos de una vigésima parte de los parámetros, aunque estos modelos de mayor tamaño obtienen mejores resultados en OmniDocBench y OmniParseBench. La licencia MIT de Pleias-OCR es un diferencial frente a alternativas cuyo licenciamiento no se detalla en la información disponible.

## Limitaciones y advertencias

- La evaluación se ha realizado sin atajo de capa de texto; los rendimientos en documentos reales con capas de texto embebidas pueden diferir.
- Los benchmarks publicados se centran en olmOCR-bench, OmniDocBench y OmniParseBench; no hay datos sobre otros dominios como formularios manuscritos o documentos históricos.
- El módulo de manuscrito cubre solo latín; para escritura no latina, partituras o escrituras históricas se requiere la variante Pleias-OCR-Extended.
- No se documentan detalles sobre sesgos del modelo, tasas de alucinación ni comportamiento en idiomas de baja representación.
- La longitud de contexto no está especificada, lo que dificulta estimar el límite de página o documento procesable de una sola vez.
- No se documentan procesos de RLHF o DPO ni métricas de robustez frente a documentos degradados, rotados o de baja calidad.
- El rendimiento en CPU no está cuantificado con cifras de latencia o throughput, solo se indica que es rápido.
- Aunque la licencia MIT permite uso comercial, conviene verificar la licencia de los datos sintéticos de entrenamiento (PleIAs/synth-ocr) si se planea redistribuir el modelo o sus derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/Pleias-OCR
- Variante extendida: https://huggingface.co/PleIAs/Pleias-OCR-Extended
- Dataset sintético: https://huggingface.co/datasets/PleIAs/SYNTH-OCR
