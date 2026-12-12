# Remidesbois/poneglyph-firered-ocr-fr

## Resumen

Poneglyph · FireRed-OCR es un checkpoint de 2.130 millones de parámetros derivado de la familia Qwen3-VL, ajustado por Remidesbois para la transcripción de texto en manga en francés. El modelo resuelve la tarea image-to-text mediante una arquitectura vision-language con un encoder visual de 24 capas y un decoder de texto de 28 capas, y se distribuye en formato safetensors BF16 con un tamaño de repositorio de 4,3 GB.

El ajuste se realizó sobre un conjunto de 1.996 muestras de entrenamiento y 499 de test, con 5 épocas y 625 pasos de optimizador. La pérdida de evaluación final reportada es de 0,0108, aunque el autor advierte explícitamente de que no se registraron tasas de error por carácter (CER) ni por palabra (WER), por lo que ese valor no es comparable con métricas de reconocimiento real.

El modelo es relevante como ejemplo de adaptación de un VLM grande (Qwen3-VL 2B) a un dominio muy específico (OCR de manga francófono) con recursos limitados, pero su model card es incompleta en aspectos críticos: no documenta el prompt de entrenamiento, la resolución de imagen usada, el método de eficiencia de parámetros ni la licencia. Con solo 7 descargas y 0 likes en el momento de la consulta, se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (qwen3_vl), vision-language transformer |
| Parámetros totales | 2.127.532.032 (BF16, 4,26 GB) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones máximas en el decoder de texto |
| Tipos de cuantización | no disponible (solo se distribuyen pesos BF16 safetensors) |
| Idiomas soportados | francés (tokenizer multilingüe, cobertura más allá del francés no evaluada) |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3-VL con dos torres: un encoder visual de 24 capas con hidden 1.024, FFN 4.096, 16 cabezas, patch 16, merge espacial 2 y merge temporal 2, 2.304 position embeddings y DeepStack en las capas 5, 11 y 17 que proyecta a 2.048 dimensiones; y un decoder de texto de 28 capas con hidden 2.048, FFN 6.144, 16 cabezas de atención y 8 KV heads (GQA), head dim 128, SiLU, RMSNorm con eps 1e-6, vocabulario de 151.936 tokens con embeddings atados y RoPE θ = 5.000.000 con M-RoPE intercalado en secciones 24/20/20. El procesador de imagen es Qwen2VLImageProcessorFast con normalización mean = std = 0,5, remuestreo bicúbico y presupuesto de píxeles shortest_edge 65.536 → longest_edge 16.777.216.

El entrenamiento consistió en un único run de fine-tuning registrado con TensorBoard en marzo de 2026: 5 épocas, 625 pasos (125 por época), 2.050 segundos totales a 4,87 muestras/s, learning rate en torno a 2e-5 con decaimiento a 0. La pérdida de entrenamiento pasó de 9,41 en el paso 10 a 0,0014 en el paso 620, con un train_loss agregado de 0,4294. No se documenta si se usó fine-tuning completo o adaptadores, ni si se fusionaron, ni el prompt de entrenamiento, la resolución efectiva, el enmascaramiento de pérdida, la semilla o el hardware. El checkpoint inicial exacto tampoco está registrado, solo la configuración Qwen3-VL.

## Capacidades

- Transcripción de texto en imágenes (OCR) orientada a bocadillos y páginas de manga en francés.
- Generación de texto condicionada a imagen mediante chat template Qwen ChatML con marcadores vision_start / image_pad / vision_end.
- Procesamiento de imágenes RGB con el procesador Qwen3VLProcessor y presupuesto de píxeles configurable.
- Soporte de decodificación greedy o por muestreo (temperatura 0,7, top_k 20, top_p 0,8 por defecto).
- Tokenizer multilingüe heredado de Qwen3-VL, aunque la cobertura fuera del francés no se ha evaluado.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, audio ni vídeo (aunque se incluye configuración de preprocesado de vídeo).
- No se documenta salida en Markdown ni formato estructurado; el prompt y el formato de salida no están registrados.

## Casos de uso

- Digitalización de manga francófono: el modelo puede transcribir bocadillos recortados de páginas escaneadas y devolver texto plano, aprovechando el ajuste específico sobre 1.996 muestras del dominio.
- Construcción de corpus paralelos imagen-texto para investigación en OCR: sirve como generador de transcripciones iniciales que luego se revisan manualmente, dado que no hay métricas CER/WER publicadas.
- Traducción asistida de manga: integrado en un pipeline donde la salida OCR alimenta un traductor FR→ES, el contexto de 262.144 posiciones permite procesar páginas completas sin truncar.
- Indexación y búsqueda de contenido en colecciones de manga: transcribir páginas para generar índices de texto searchable en una biblioteca digital.
- Preprocesado para sistemas de lectura accesible: convertir bocadillos a texto para lectores de pantalla o audiolibros, con revisión humana obligatoria por el riesgo de alucinación.
- Prototipado e investigación de VLM: como punto de partida para experimentos de fine-tuning de Qwen3-VL 2B en dominios de OCR especializados, dado su tamaño manejable en una sola GPU.
- Evaluación comparativa de aproximaciones OCR: junto con los modelos TrOCR del mismo autor (poneglyph-trocr-base-fr, poneglyph-trocr-large-fr) y poneglyph-readernet, permite contrastar un VLM generativo frente a enfoques encoder-decoder clásicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de reconocimiento (CER, WER, exact-match) en la información disponible. El único dato registrado es la pérdida de evaluación token-level sobre el split de test de 499 muestras:

| Paso | Eval loss |
|---:|---:|
| 100 | 0,02701 |
| 200 | 0,01261 |
| 300 | 0,01096 |
| 400 | 0,01071 (mínimo) |
| 500 | 0,01081 |
| 600 | 0,01084 |
| 625 (final) | 0,01083 |

La pérdida se estabiliza a partir del paso 300, por lo que las épocas posteriores aportan poca mejora medible en este split. El autor advierte de que la eval loss no es una métrica de precisión de reconocimiento: promedia la pérdida next-token con teacher forcing y no mide errores de decodificación libre, alucinaciones ni truncamientos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,3 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 8-12 GB de VRAM para imágenes de resolución media.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para estación de trabajo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en BF16; con cuantización a 8 bits o 4 bits (no distribuida oficialmente) cabría en 6 GB o menos, pero requeriría conversión manual.
- Opciones de despliegue: transformers 4.57.6 con Qwen3VLForConditionalGeneration; no se proporciona exportación ONNX ni WebGPU. Para navegador o edge, el autor remite a los modelos TrOCR del mismo proyecto, que sí incluyen ONNX.
- Latencia y throughput: no disponibles. El único dato de velocidad es el del entrenamiento (4,87 muestras/s) y el de evaluación (21,04 muestras/s), no representativos de inferencia en producción.
- Nota: text_config.use_cache se guarda como false (artefacto de entrenamiento); hay que pasar use_cache=True a generate() para obtener velocidad práctica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| poneglyph-firered-ocr-fr | 2,13 B | 262.144 | OCR manga FR (VLM) | no disponible | Hugging Face, safetensors BF16 |
| poneglyph-trocr-base-fr | no disponible | no disponible | OCR manga FR (encoder-decoder) | no disponible | Hugging Face, incluye ONNX |
| poneglyph-trocr-large-fr | no disponible | no disponible | OCR manga FR (encoder-decoder) | no disponible | Hugging Face, incluye ONNX |
| poneglyph-readernet | no disponible | no disponible | OCR manga FR (reconocimiento) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; el autor indica explícitamente que la eval loss del modelo VLM no es comparable con los resultados de TrOCR.

## Limitaciones y advertencias

- No hay métricas de reconocimiento real (CER, WER, exact-match): la eval loss de 0,0108 no mide errores de decodificación libre, alucinaciones ni truncamientos.
- El prompt de entrenamiento, la resolución de imagen usada y el formato de salida (texto plano o Markdown, recortes o páginas completas) no están documentados, por lo que no es posible reproducir la evaluación.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; verificar antes de cualquier despliegue en producción.
- Riesgo de alucinación inherente a los VLM generativos: el modelo puede inventar texto no presente en la imagen, especialmente con imágenes de baja calidad o fuera del dominio de entrenamiento.
- Cobertura limitada al francés: aunque el tokenizer es multilingüe, no se ha evaluado el rendimiento en otros idiomas.
- No se documenta el método de eficiencia de parámetros (fine-tuning completo o adaptadores) ni si los adaptadores se fusionaron, lo que dificulta reproducir el proceso.
- No se documenta la política de split (aleatorio o disjunto por página/volumen), lo que puede inflar artificialmente la evaluación si hay fugas entre train y test.
- Dataset pequeño (1.996 muestras de entrenamiento): riesgo de sobreajuste al estilo o a las fuentes concretas del corpus.
- No se proporciona exportación ONNX ni WebGPU; el despliegue en navegador o edge no es viable con este checkpoint.
- text_config.use_cache guardado como false: olvidar activarlo en generate() degrada seriamente la velocidad de inferencia.
- Los valores por defecto de generación activan muestreo (temperatura 0,7); para OCR se recomienda decodificación greedy, ya que el muestreo introduce variabilidad no deseada en la transcripción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-firered-ocr-fr
- Modelo relacionado TrOCR base: https://huggingface.co/Remidesbois/poneglyph-trocr-base-fr
- Modelo relacionado TrOCR large: https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr
- Modelo relacionado ReaderNet: https://huggingface.co/Remidesbois/poneglyph-readernet
- ONNX del TrOCR base: https://huggingface.co/Remidesbois/poneglyph-trocr-base-fr/tree/main/onnx
- ONNX del TrOCR large: https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr/tree/main/onnx
