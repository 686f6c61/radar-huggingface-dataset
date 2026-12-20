# nhaZzz/khmer-trocr

## Resumen

`nhaZzz/khmer-trocr` es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita en jemer (khmer), desarrollado por el usuario nhaZzz como un ajuste fino (fine-tuning) del modelo `kcsheang/khmerclipper-trocr-khmer`. Se trata de un `VisionEncoderDecoderModel` de arquitectura TrOCR: un codificador ViT de 12 capas y un decodificador Transformer de texto de 12 capas, con un total de 334.074.368 parámetros. El modelo procesa una única línea de texto por imagen y genera la transcripción correspondiente en jemer.

Su relevancia radica en que el jemer es un idioma con relativamente pocos recursos en el ámbito del OCR, y la escritura manuscrita presenta una dificultad adicional por la variabilidad de trazos. Este modelo se entrenó sobre un conjunto de 1.606 líneas manuscritas de estudiantes del curso de Computer Vision de CADT, lo que lo hace útil para digitalización de documentos manuscritos en jemer, aunque con limitaciones claras de generalización.

El modelo se publica bajo licencia MIT, con los pesos en formato safetensors y compatible con la librería `transformers` de Hugging Face. El repositorio ocupa 1,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (TrOCR): ViT encoder de 12 capas (ancho 768, entrada 384x384, patch size 16) + Transformer decoder de 12 capas (ancho 1024, 16 cabezas) |
| Parametros totales | 334.074.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el decodificador limita las etiquetas a 128 tokens durante el entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Jemer (km) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR de Microsoft, un `VisionEncoderDecoderModel` compuesto por un codificador de visión ViT (12 capas, anchura 768, imágenes de entrada de 384x384 píxeles con parches de 16x16) y un decodificador de texto Transformer (12 capas, anchura 1024, 16 cabezas de atención) con un vocabulario de 50.414 tokens BPE a nivel de byte. El tokenizador y los ficheros de procesador son idénticos a los del modelo base `kcsheang/khmerclipper-trocr-khmer`, que a su vez desciende de `microsoft/trocr-base-printed`.

El ajuste fino se realizó con `Seq2SeqTrainer` sobre dos GPU T4, usando AdamW con tasa de aprendizaje 5e-6 y decaimiento lineal, weight decay 0.01, tamaño de lote 8 con 2 pasos de acumulación de gradiente (51 pasos por época), precisión bf16, 505 pasos de warm-up, hasta 50 épocas con early stopping (paciencia 5) y semilla 42. Las etiquetas se limitaron a 128 tokens y no se aplicó aumento de datos. El entrenamiento se detuvo tras 24 épocas (aproximadamente 2 horas). El conjunto de entrenamiento consistió únicamente en 1.606 líneas manuscritas del conjunto de la clase; no se emplearon los tres conjuntos públicos de escritura manuscrita usados en otros modelos del mismo autor.

## Capacidades

- Reconocimiento de texto manuscrito en jemer a partir de imágenes de una sola línea de texto.
- Generación de transcripciones mediante decodificación autorregresiva con búsqueda por haz (beam search; el autor reporta resultados con 4 haces).
- Procesamiento de imágenes RGB de 384x384 píxeles como entrada.
- Soporte de inferencia por lotes mediante `TrOCRProcessor` y `VisionEncoderDecoderModel` de la librería `transformers`.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general (más allá del OCR), audio ni modo de pensamiento.
- Capacidad multilingüe limitada exclusivamente al jemer (código `km`).

## Casos de uso

- Digitalización de apuntes manuscritos en jemer: el modelo puede transcribir líneas de texto manuscrito escaneadas o fotografiadas, lo que resulta adecuado para archivar cuadernos de estudiantes o documentos históricos en jemer.
- Extracción de texto en formularios manuscritos: integrado en un pipeline de preprocesado que recorta cada línea del formulario, el modelo genera la transcripción línea a línea para su posterior validación.
- Reconocimiento en aplicaciones educativas: puede emplearse para corregir o transcribir respuestas manuscritas de alumnos en jemer, aprovechando que fue entrenado con escritura de estudiantes.
- Digitalización de documentos administrativos en jemer: para documentos con texto manuscrito de una sola línea por campo, el modelo ofrece una transcripción automática que reduce la introducción manual.
- Investigación en OCR de lenguas de bajos recursos: sirve como punto de partida para experimentos de ajuste fino o comparación de arquitecturas en jemer manuscrito.
- Pipeline de OCR híbrido: combinado con un detector de líneas de texto (por ejemplo, un modelo de detección de layout), el reconocedor TrOCR procesa cada línea recortada y devuelve la transcripción completa del documento.
- Herramienta de accesibilidad: transcripción de notas manuscritas en jemer para su lectura por síntesis de voz o para su conversión a texto digital accesible.

## Benchmarks y rendimiento

El autor reporta el Character Error Rate (CER, menor es mejor) sobre el conjunto de líneas de su propio conjunto de datos, con búsqueda por haz de 4 haces:

| Split | CER |
|---|---:|
| val | 10,48 % |
| test | 11,37 % |

El autor indica que, dentro del cuaderno de entrenamiento, el mejor CER de validación fue del 9,89 % (época 19), pero la comprobación final de validación imprimió 10,58 % y la recarga del checkpoint advirtió de claves de codificador ausentes, por lo que los pesos guardados podrían no corresponder exactamente al checkpoint de la época 19. Los números de la tabla proceden de una evaluación separada de los pesos guardados. No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: con 334 millones de parámetros en precisión completa (fp32), los pesos ocupan aproximadamente 1,3 GB; en bf16/fp16, unos 670 MB. A ello hay que sumar la memoria de activaciones del codificador ViT y del decodificador durante la generación, por lo que se recomienda al menos 2-3 GB de VRAM para inferencia en fp16.
- GPU recomendadas: el modelo se entrenó en dos NVIDIA T4, por lo que una T4 (16 GB) es suficiente para inferencia. También funciona en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, e incluso en CPU para volúmenes pequeños.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM en fp16; en CPU es viable aunque más lento.
- Opciones de despliegue: `transformers` (biblioteca nativa del modelo), con posibilidad de exportación a ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (estas herramientas no están orientadas a modelos vision-encoder-decoder de este tipo).
- Latencia y throughput estimados: no disponibles. El autor advierte de que la decodificación es lenta en comparación con modelos CTC, porque el texto se genera token a token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nhaZzz/khmer-trocr | 334 M | 384x384, una línea, 128 tokens de salida | CER val 10,48 %, test 11,37 % | MIT | Hugging Face |
| kcsheang/khmerclipper-trocr-khmer | No disponible | No disponible | No disponible | MIT | Hugging Face |
| microsoft/trocr-base-printed | No disponible | 384x384, una línea | No disponible en la información | MIT | Hugging Face |

El modelo base `kcsheang/khmerclipper-trocr-khmer` fue entrenado por sus autores con numerosos conjuntos de jemer impreso y sintético, además de dos conjuntos públicos de escritura manuscrita (Thareah y SoyVitou 4.2k); el modelo aquí descrito añade un ajuste fino sobre 1.606 líneas manuscritas de estudiantes. `microsoft/trocr-base-printed` es el ancestro arquitectónico, orientado a texto impreso y no específico de jemer. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa líneas de texto individuales; no realiza análisis de layout ni segmentación de documentos completos.
- Entrenado con un conjunto pequeño de escritura manuscrita de estudiantes; se espera un error mayor con otros escritores, escaneos o fotografías.
- La decodificación es lenta en comparación con modelos CTC, ya que el texto se genera token a token.
- Riesgo de alucinación en la transcripción: al ser un modelo generativo autorregresivo, puede producir caracteres o palabras plausibles pero incorrectas, especialmente con entradas fuera de distribución.
- Sesgos conocidos: no se documentan sesgos específicos, pero el conjunto de entrenamiento reducido y de un único contexto (estudiantes de un curso) limita la generalización.
- Limitación de idioma: únicamente jemer (km); no soporta otros idiomas.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribución; el modelo se proporciona "tal cual", sin garantía.
- Caveat de producción: el autor advierte de que los pesos guardados podrían no corresponder exactamente al mejor checkpoint de validación (época 19), debido a una advertencia de claves de codificador ausentes al recargar; conviene validar el modelo en el dominio objetivo antes de desplegarlo.
- El repositorio no registra descargas ni likes, lo que sugiere un modelo recién publicado y sin validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhaZzz/khmer-trocr
- Modelo base: https://huggingface.co/kcsheang/khmerclipper-trocr-khmer
- Proyecto KhmerClipper: https://github.com/KimChengSHEANG/khmerclipper
- Modelo ancestro: https://huggingface.co/microsoft/trocr-base-printed
- Repositorio del proyecto con el reconocedor de la demo: https://github.com/Nhaaa4/Khmer-Handwritten-OCR
- Referencia del paper de TrOCR: Li et al., "TrOCR: Transformer-based Optical Character Recognition with Pre-trained Models"
