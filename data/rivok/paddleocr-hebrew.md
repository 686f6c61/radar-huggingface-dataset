# Rivok/paddleocr-hebrew

## Resumen

paddleocr-hebrew es un conjunto de modelos de reconocimiento optico de caracteres (OCR) especializado en hebreo, desarrollado por Rivok Labs. Resuelve un problema concreto: la ausencia de un motor OCR open source con licencia permisiva que funcione con fiabilidad sobre documentos reales en hebreo, incluyendo lineas bilingues que mezclan hebreo con palabras y cifras en ingles. El repositorio contiene unicamente los pesos en formato ONNX; el codigo del pipeline, la documentacion y los resultados completos se distribuyen aparte en GitHub bajo licencia Apache-2.0.

El modelo insignia es un reconocedor SVTRv2 con dos cabezas de decodificacion (CTC y NRTR), acompanado de un detector de palabras DBNet y de variantes ligeras para CPU y movil. La suite se ejecuta exclusivamente sobre ONNX Runtime (CPU, CUDA o Jetson), sin necesidad de PaddlePaddle, lo que simplifica el despliegue en produccion. El repositorio ocupa 0.4 GB e incluye modelos de entre 4.6 MB y 77 MB.

Un detalle critico del diseno es el tratamiento del orden bidireccional: el modelo emite texto hebreo en orden logico Unicode, y la conversion a orden visual mediante `python-bidi` debe aplicarse solo en el momento de renderizar, nunca antes de almacenar o evaluar. El autor lo senala como la principal fuente de resultados corruptos en integraciones. Sobre 71 paginas hebreas reales, el pipeline por defecto logra un 7.56% de CER frente al 14.20% de Tesseract.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVTRv2 (reconocedor insignia, CTC + NRTR); PPHGNetV2-B4, PPLCNetV4 y PPLCNetV3 en variantes alternativas; DBNet movil para deteccion |
| Parametros totales | no disponible (solo se publican tamanos de fichero) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo OCR linea a linea, no generativo) |
| Tipos de cuantizacion | FP32 e INT8 (cabeza CTC cuantizada: `ctc.int8.onnx`, 20 MB) |
| Idiomas soportados | hebreo (he) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (ONNX Runtime) |
| Charset | 120 caracteres, identico en todos los reconocedores (`charset_v2f.txt`, md5 `e17ce22e7b4ab8224a3dad9e4c85b6ae`) |
| Tamano del repositorio | 0.4 GB |
| Entrada | imagen o PDF |

Desglose de ficheros por carpeta:

| Carpeta | Funcion | Ficheros | Tamano |
|---|---|---|---|
| `server-svtrv2/` | Reconocedor servidor insignia (SVTRv2, CTC + NRTR) | `ctc.onnx` (o `ctc.int8.onnx`), `nrtr-encoder.onnx`, `nrtr-decstep.onnx` | 77 MB (INT8: 20 MB) + 72 MB + 27 MB |
| `light-svtrv2small/` | Reconocedor edge/CPU (estudiante NRTR por destilacion) | `nrtr-encoder.onnx`, `nrtr-decstep.onnx` | 28 MB + 27 MB |
| `server-v5/` | Reconocedor servidor alternativo a nivel de palabra (PPHGNetV2-B4) | `rec.onnx` | 73 MB |
| `server-v6/` | Reconocedor servidor alternativo a nivel de palabra (PPLCNetV4) | `rec.onnx` | 60 MB |
| `mobile-word/` | Reconocedor movil a nivel de palabra (PPLCNetV3 con destilacion) | `rec.onnx` | 7.4 MB |
| `word-det/` | Detector de palabras (DBNet movil) | `det.onnx` | 4.6 MB |
| `line-det/` | Detector de lineas (situacional) | `det.onnx` | 4.6 MB |

## Arquitectura y entrenamiento

El reconocedor principal emplea SVTRv2 con dos mecanismos de decodificacion complementarios: una cabeza CTC, rapida y sin bucle autorregresivo, y un decodificador NRTR basado en atencion. Los pares split-ONNX (`nrtr-encoder` + `nrtr-decstep`) constituyen un unico modelo logico: el bucle de decodificacion por atencion se ejecuta en el host, de modo que el grafo ONNX solo contiene el encoder y un paso de decodificacion. Las variantes alternativas usan arquitecturas mas ligeras (PPHGNetV2-B4, PPLCNetV4, PPLCNetV3) y los modelos `light` y `mobile` se obtuvieron por destilacion de conocimiento desde el modelo grande. La deteccion corre a cargo de un DBNet movil en dos configuraciones, por palabras y por lineas.

El autor indica que los datos de entrenamiento de las versiones 0.1.x no se registraron de forma completa, por lo que no es posible enumerar todas las fuentes. No se documenta el volumen de tokens ni la composicion del dataset, ni se menciona RLHF o DPO (no aplica a un modelo discriminativo de OCR). Tampoco se publican los pesos de entrenamiento en Paddle ni las configuraciones: el modelo se distribuye exclusivamente en ONNX listo para inferencia, y el fine-tuning requiere contactar con Rivok Labs. La cuantizacion INT8 de la cabeza CTC mantiene la precision dentro de 0.2 puntos de CER en todos los segmentos evaluados (10.39% frente a 10.42% global sobre 1,861 recortes de linea reales), con un cuarto del tamano.

## Capacidades

- Reconocimiento de texto hebreo impreso en paginas escaneadas, fotografias y PDF.
- Manejo de lineas bilingues que combinan hebreo con palabras y cifras en ingles.
- Salida en orden logico Unicode, apta para almacenamiento, busqueda e indexacion.
- Deteccion de palabras y de lineas como etapas separadas del pipeline.
- Reconocimiento a nivel de linea (modelo insignia) y a nivel de palabra (variantes v5, v6 y mobile).
- Perfil de inferencia configurable: servidor con GPU, edge/CPU o movil, segun la carpeta elegida.
- Ejecucion sobre ONNX Runtime en CPU, CUDA y Jetson, sin dependencia de PaddlePaddle.
- Entrada directa de imagenes y PDF a traves del paquete `paddleocr-hebrew`.
- No dispone de tool calling, razonamiento multi-paso, modo thinking, vision general ni audio: es un modelo OCR de proposito especifico.

## Casos de uso

- Digitalizacion de archivos y bibliotecas: procesar lotes de PDF escaneados en hebreo y generar una capa de texto buscable. La integracion con OCRmyPDF mediante el plugin `ocrmypdf-hebrew` permite sustituir Tesseract con `-l heb` sin reescribir el pipeline.
- Facturas y albaranes: extraer lineas de texto de documentos administrativos israelies, incluyendo importes y referencias en caracteres latinos, gracias al reconocimiento bilingue hebreo-ingles.
- Tickets y recibos: el detector de palabras DBNet (4.6 MB) mas el reconocedor ligero permiten procesar capturas de movil en entornos con recursos limitados.
- Menus y carteles: reconocimiento sobre fotografias con el modelo `light-svtrv2small` (55 MB en total) en CPU, adecuado para aplicaciones moviles o servicios sin GPU.
- Extraccion de contenido para RAG: alimentar pipelines de recuperacion aumentada con texto hebreo indexable, usando la salida en orden logico directamente en el almacen de documentos.
- Herramientas de captura de pantalla: integracion en utilidades de escritorio que necesitan leer texto hebreo en el momento, como demuestra LumineCapture desde su version 0.5.0.
- Procesamiento de formularios: combinacion del detector de lineas con el reconocedor insignia para documentos con estructura variable, donde el recorte por palabras no es fiable.
- Analisis documental con Docling: el motor `docling-hebrew-ocr` permite incorporar OCR hebreo a pipelines de conversion de documentos ya existentes.

## Benchmarks y rendimiento

| Prueba | Conjunto | SVTRv2 (NRTR) | Tesseract |
|---|---|---|---|
| CER hebreo puro limpio (GT perfecto) | no disponible (n no indicado) | 0.35% | 1.34% |
| CER bilingue real hebreo + latin | n = 233 | 2.33% (cascada/NRTR) | 16.14% |
| CER a nivel de pagina (word-DET + SVTRv2) | 71 paginas GCV | 7.56% | 14.20% |
| CER global cabeza CTC | 1,861 recortes de linea reales | 10.42% (FP32) / 10.39% (INT8) | no disponible |

El articulo del autor senala un hallazgo sobre la comparativa CTC frente a atencion; los detalles metodologicos completos estan en el repositorio de GitHub y en la publicacion de Rivok Labs.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los modelos son pequenos (el reconocedor insignia completo suma unos 176 MB en FP32 y unos 119 MB en INT8 con la cabeza CTC cuantizada), por lo que la huella de memoria es muy reducida.
- GPU recomendadas: cualquier GPU compatible con CUDA sirve; el autor menciona soporte explicito para CPU, CUDA y Jetson. No se publican modelos concretos ni cifras de latencia.
- GPU de consumo: si, cabe holgadamente en cualquier GPU de consumo con soporte CUDA, e incluso en CPU sola. El cuaderno de Colab ejecuta el pipeline completo en un runtime gratuito de CPU.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA), paquete `paddleocr-hebrew`, plugin `ocrmypdf-hebrew`, motor `docling-hebrew-ocr`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Rendimiento (CER) |
|---|---|---|---|---|---|
| paddleocr-hebrew (SVTRv2) | OCR especializado | he, en | Apache-2.0 | ONNX | 7.56% a nivel de pagina; 2.33% bilingue |
| Tesseract | OCR generalista | multilingue | Apache-2.0 | binario propio | 14.20% a nivel de pagina; 16.14% bilingue |
| PaddleOCR estandar | OCR generalista | multilingue | Apache-2.0 | Paddle / ONNX | no disponible para hebreo en la informacion proporcionada |
| EasyOCR | OCR generalista | multilingue | Apache-2.0 | PyTorch | no disponible para hebreo en la informacion proporcionada |

La comparacion directa disponible se limita a Tesseract, unico motor con cifras publicadas por el autor en el mismo conjunto de evaluacion. El articulo de Rivok Labs anuncia una comparativa de 11 motores OCR gratuitos sobre hebreo, cuyos resultados completos no se recogen en la model card.

## Limitaciones y advertencias

- Los datos de entrenamiento de las versiones 0.1.x no se registraron por completo, lo que impide auditar la composicion del corpus y evaluar sesgos de dominio.
- Riesgo de alucinacion en el sentido de sustituciones y omisiones de caracteres en documentos degradados; el CER a nivel de pagina es del 7.56%, no despreciable para usos que exijan exactitud literal.
- El orden bidireccional es la principal fuente de errores de integracion: aplicar `get_display()` antes de almacenar o evaluar produce texto corrupto. La conversion debe hacerse solo al renderizar.
- Cobertura limitada a hebreo e ingles; no se documenta soporte para otros idiomas ni para escrituras mixtas distintas.
- El modelo se distribuye solo en ONNX: no hay pesos de entrenamiento ni configuraciones Paddle, por lo que el fine-tuning con datos propios requiere contactar con el autor.
- No se publican cifras de latencia, throughput ni requisitos de VRAM, lo que dificulta el dimensionamiento previo de infraestructura.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias explicitas sobre exactitud en dominios no evaluados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rivok/paddleocr-hebrew
- Codigo y documentacion en GitHub: https://github.com/RivoksLab/paddleocr-hebrew
- Articulo y benchmarks: https://rivoklabs.com/research/hebrew-ocr
- Comparativa de 11 motores OCR gratuitos sobre hebreo: https://rivoklabs.com/research/hebrew-ocr-benchmark
- Rivok Labs: https://rivoklabs.com/
- Cuaderno de inicio rapido en Colab: https://colab.research.google.com/github/RivoksLab/paddleocr-hebrew/blob/main/examples/colab_quickstart.ipynb
- Plugin para OCRmyPDF: https://github.com/RivoksLab/ocrmypdf-hebrew
- Motor OCR hebreo para Docling: https://github.com/RivoksLab/docling-hebrew-ocr
- LumineCapture (proyecto de terceros que usa los modelos): https://github.com/Netflate/LumineCapture
- Contacto: ronen@rivoklabs.com
