# sandandstonesdev/crnn-ocr-pl

## Resumen

crnn-ocr-pl es un reconocedor OCR de líneas de texto basado en arquitectura CRNN (red convolucional recurrente) con decodificación CTC, desarrollado por el autor sandandstonesdev (Pawel Aksiutowicz). Está diseñado específicamente para la transcripción de líneas individuales de impresos históricos polacos (siglo XIX), no para OCR de página completa. El modelo cuenta con 7.261.334 parámetros y se distribuye en formato safetensors con licencia MIT.

El modelo se entrenó exclusivamente sobre el conjunto sintético `sandandstonesdev/pl-lines-synth`, generado mediante paseos de Markov sobre n-gramas de textos de dominio público renderizados con fuentes OFL y un pipeline de degradación. La entrada son imágenes de línea ya detectadas y enderezadas (dewarping), en escala de grises y con altura 32 píxeles. Su relevancia radica en que forma parte de un pipeline de digitalización de colecciones bibliotecarias históricas, aunque sus resultados en escaneos reales fuera de distribución son todavía muy pobres.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificación CTC |
| Parametros totales | 7.261.334 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a texto, no autorregresivo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint `best.safetensors`, best epoch 6, early stopping) |
| Entrada | imagen de línea en escala de grises, altura 32 píxeles |
| Decodificación | greedy (recomendada) o beam search CTC (k=10) |
| Pipeline Hub | image-to-text |

## Arquitectura y entrenamiento

El modelo es un CRNN clásico con decodificación CTC para reconocimiento de secuencias de texto a partir de imágenes de línea. La arquitectura combina capas convolucionales para extracción de características visuales con capas recurrentes para modelar la secuencia de caracteres, y utiliza la pérdida CTC para alinear la salida con la transcripción sin necesidad de segmentación a nivel de carácter. No se dispone de detalles adicionales sobre el número de capas convolucionales o recurrentes, el tipo de celda (LSTM/GRU) ni la dimensión de los estados ocultos.

El entrenamiento se realizó únicamente con datos sintéticos del dataset `sandandstonesdev/pl-lines-synth`, generado a partir de un corpus de n-gramas polacos mediante paseos de Markov sobre textos de dominio público, renderizados con fuentes con licencia OFL (incluida la familia DejaVu) y un pipeline de degradación. El entrenamiento se ejecutó en `device=cuda`, con semilla 21450 y modo determinista, el 13 de diciembre de 2026, con un archivo de log de la versión `ocr-v1.0.3`. El modelo de GPU (L40S) proviene de una nota del propietario, no del log de entrenamiento, y el autor declara explícitamente esta laguna de procedencia. No se menciona el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo OCR.

## Capacidades

- Reconocimiento de texto (OCR) sobre imágenes de líneas individuales de impresos polacos históricos.
- Decodificación CTC en modo greedy (por defecto y recomendado) y beam search (k=10).
- Procesamiento de imágenes en escala de grises con altura 32 píxeles, previamente detectadas y enderezadas.
- Soporte exclusivo del alfabeto de entrenamiento; los caracteres fuera del charset se descartan en el preprocesado.
- No realiza segmentación ni análisis de layout de páginas completas.
- No soporta escritura manuscrita, documentos contemporáneos, pantallas ni idiomas distintos del polaco.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Digitalización de colecciones bibliotecarias históricas: el modelo se integra como etapa final de un pipeline (detección de líneas → dewarping → reconocimiento CRNN) para transcribir impresos polacos del siglo XIX en proyectos de preservación digital. Su ventaja es el tamaño reducido (7,26 M de parámetros), que permite ejecutarlo en CPU o GPU modestas a gran escala.
- Transcripción masiva con verificación humana opcional: dado su bajo coste computacional, puede procesar grandes volúmenes de líneas y marcar aquellas con baja confianza para revisión manual, aunque los CER actuales en escaneos reales (0,6446) limitan su utilidad práctica sin un reentrenamiento.
- Generación de datos de entrenamiento para modelos mayores: las transcripciones sintéticas o las salidas del modelo pueden servir como pseudoetiquetas para ampliar datasets de OCR histórico, siempre que se filtre por confianza.
- Investigación en OCR de bajo recurso: el modelo y su dataset sintético reproducible (semilla 21450, sha256 de pesos documentado) sirven como línea base para estudiar el gap entre datos sintéticos y escaneos reales en lenguas con pocos recursos.
- Evaluación comparativa de pipelines OCR: permite medir el impacto de distintas etapas de preprocesado (dewarping, binarización) sobre el CER final, al ser un componente aislado y ligero.
- Prototipado de herramientas de acceso a archivos: para desarrolladores que quieran construir demos de búsqueda sobre fondos históricos polacos, el modelo ofrece una pieza OCR ligera bajo licencia MIT, aunque con la advertencia de que la calidad en escaneos reales es todavía insuficiente para producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (CER, cuanto más bajo mejor):

| Benchmark | CER | Notas |
|---|---|---|
| B1 — conjunto de validación (greedy, n=4573) | 0.0002507 | Datos sintéticos en distribución |
| B2 — Polona, escaneos históricos (greedy, n=103) | 0.6446 | Fuera de distribución |
| B2 — Polona, contraste beam (beam k=10, n=103) | 0.6979 | Contraste: beam degrada frente a greedy en OOD |
| B4 — referencia Tesseract (split test, n=4460) | 0.01898 | Línea base en distribución sintética |

El autor advierte explícitamente de que el resultado en escaneos reales (B2) está muy lejos del rendimiento en distribución sintética, y que el beam search empeora el CER fuera de distribución. Tesseract con `lang=pol` y `psm=7` obtiene 0.01898 CER en el split sintético, lo que sitúa al modelo por detrás de un OCR estándar en escaneos OOD.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 7,26 M de parámetros, el modelo es muy pequeño y cabe holgadamente en cualquier GPU consumer (estimación orientativa: menos de 1 GB en fp32).
- GPU recomendadas: no se especifican; el entrenamiento se realizó en una NVIDIA L40S según nota del propietario. Para inferencia, cualquier GPU con CUDA es suficiente, e incluso CPU es viable.
- Cabe en GPU consumer: sí, con amplio margen (RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo CRNN en safetensors, se cargaría con PyTorch y un script de inferencia propio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto/Entrada | CER en escaneos reales | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| crnn-ocr-pl | 7,26 M | CRNN + CTC | Imagen de línea, altura 32 | 0.6446 (Polona, greedy) | MIT | Hugging Face |
| Tesseract (lang=pol, psm=7) | no disponible | OCR clásico (LSTM) | Página o línea | 0.01898 en split sintético (referencia del autor) | Apache 2.0 | Open source |
| Modelos OCR transformer (p. ej. TrOCR) | no disponible en la información | Transformer encoder-decoder | Imagen de línea | no disponible | no disponible | no disponible |

La única comparación directa aportada por el autor es con Tesseract, que obtiene un CER de 0.01898 en el split sintético frente al 0.0002507 del modelo en validación, pero no hay comparación directa en escaneos reales de Polona en la información disponible.

## Limitaciones y advertencias

- Gap severo entre distribución sintética y escaneos reales: CER de 0.0002507 en validación frente a 0.6446 en escaneos de Polona (n=103). El modelo no vio escaneos reales durante el entrenamiento.
- Beam search (k=10) degrada el rendimiento fuera de distribución (CER 0.6979 frente a 0.6446 con greedy); se recomienda greedy para escaneos reales.
- No es un OCR end-to-end: requiere un detector de líneas y un dewarper previos; sin ellos la calidad cae drásticamente.
- No soporta segmentación ni layout de páginas completas.
- No reconoce escritura manuscrita, documentos contemporáneos ni pantallas.
- Solo polaco; los caracteres fuera del charset de entrenamiento se descartan en el preprocesado, incluidos signos de época.
- Licencia MIT: permite uso comercial sin restricciones, pero el rendimiento actual no es competitivo con OCR estándar en escaneos OOD.
- Lagunas de procedencia declaradas: el modelo de GPU del entrenamiento (L40S) proviene de una nota del propietario, no del log, y los runs de evaluación no registran `gpu_name`, versión de torch ni CUDA.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de transcripciones incorrectas sistemáticas en dominios OOD.
- El conjunto de evaluación PPE-v1 es eval-only y sus imágenes no se publican, lo que limita la reproducibilidad externa de esa parte de la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/sandandstonesdev/crnn-ocr-pl
- Dataset de entrenamiento: https://huggingface.co/datasets/sandandstonesdev/pl-lines-synth
- Polona (fuente de escaneos de evaluación): https://polona.pl
- Repositorios de agradecimientos mencionados en la model card:
  - https://github.com/kwikiel/
  - https://github.com/PiotrStyla/
  - https://github.com/Elwenor/
  - https://github.com/LoIlita/
  - https://github.com/Maggio333/
  - https://github.com/slayerlabs
