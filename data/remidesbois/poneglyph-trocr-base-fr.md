# Remidesbois/poneglyph-trocr-base-fr

## Resumen

Poneglyph TrOCR Base FR es un checkpoint de reconocimiento óptico de caracteres (OCR) especializado en texto de manga en francés, desarrollado por el usuario Remidesbois. Se construye sobre `microsoft/trocr-base-printed` y se ajusta para leer regiones de texto ya recortadas (bocadillos, cartelas) en imágenes de manga, en lugar de páginas completas. El modelo resuelve el problema de transcripción de texto impreso en francés dentro de un dominio muy concreto: el cómic japonés traducido, con tipografías variables, rotulación y ruido propio del escaneo.

Arquitectura `VisionEncoderDecoderModel` con un encoder ViT de 12 capas y un decoder Transformer autorregresivo de 12 capas, sumando 333.921.792 parámetros en F32. La entrada es una imagen RGB de 384×384 y la salida es texto en francés tokenizado con BPE byte-level de TrOCR (vocabulario de 50.265). El repositorio incluye pesos PyTorch (safetensors) y exportaciones ONNX.

Es relevante por su especialización: los OCR genéricos rinden peor en dominios de cómic por la mezcla de tipografías, onomatopeyas y texto rotulado. El autor reporta CER 3,74 % y WER 10,69 % sobre un split de test de 465 muestras del propio entrenamiento. La licencia es MIT y el modelo es pequeño (334 M de parámetros), lo que lo hace desplegable en hardware modesto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (ViT encoder + Transformer decoder) |
| Parámetros totales | 333.921.792 (F32 safetensors) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 posiciones máximas en el decoder (posiciones aprendidas); salida limitada a 64 tokens por defecto |
| Tipos de cuantización | no disponible (repo con safetensors F32 y ONNX; cuantizaciones adicionales no documentadas) |
| Idiomas soportados | francés (fr) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (PyTorch vía transformers) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR estándar: un encoder ViT de 12 capas, 12 cabezas, hidden 768, FFN 3072, parches de 16×16 sobre imágenes de 384×384 con 3 canales, y un decoder Transformer de 12 capas, 16 cabezas, `d_model` 1024, FFN 4096, activación GELU, posiciones aprendidas (máximo 512) y `layernorm_embedding` activado con cross-attention de dimensión 768. El vocabulario BPE es de 50.265 tokens con embeddings de palabra atados. La configuración de generación por defecto usa `num_beams=6`, `max_length=64`, `length_penalty=2.0`, `no_repeat_ngram_size=3`, `early_stopping=true` y `decoder_start_token_id=0`.

El entrenamiento se realizó con el `Trainer` de Hugging Face durante 25 épocas, con evaluación cada 300 pasos, learning rate inicial en torno a `1e-5` con decaimiento lineal hasta 0, y 78 pasos por época en la ejecución publicada (1.950 pasos de optimizador en 1.020 s). La pérdida final de entrenamiento ronda 0,006 en los últimos pasos registrados, con `train_loss` agregada de 0,3756. El dataset consta de 1.856 muestras de entrenamiento y 465 de test según `logs/training_summary.txt`; no se documenta la procedencia de las imágenes, el proceso de recorte y anotación, ni si el split es por página, volumen o capítulo (riesgo de fuga desconocido). Tampoco se documentan hiperparámetros como batch size, scheduler, warm-up o label smoothing, ni si hubo etapas de RLHF o DPO (no aplica en un modelo OCR). No se registra innovación técnica adicional más allá del ajuste fino del checkpoint base.

## Capacidades

- Reconocimiento de texto impreso en francés sobre regiones de imagen recortadas (una región por llamada).
- Transcripción de bocadillos y rotulación de manga con tipografías variables.
- Generación de texto condicionada a imagen (`image-to-text`) con beam search configurable.
- Exportación ONNX para despliegue en entornos sin PyTorch.
- Procesamiento de imagen con `ViTImageProcessor` a 384×384, reescalado 1/255 y normalización con media y desviación 0,5.
- No soporta tool calling ni function calling (es un modelo OCR puro).
- No soporta razonamiento multi-paso ni modo thinking.
- No soporta visión general más allá de la lectura de texto; no describe imágenes.
- Capacidad multilingüe limitada al francés; el tokenizer BPE es el de TrOCR y no se documenta cobertura de otros idiomas.
- No realiza detección de layout ni de burbujas: requiere entrada pre-recortada.

## Casos de uso

- Digitalización de manga en francés: el modelo transcribe cada bocadillo recortado por un detector previo, generando subtítulos o texto buscable para bibliotecas digitales. Su tamaño de 334 M permite procesar lotes grandes en una sola GPU.
- Traducción asistida de cómic: integrado en un pipeline donde un detector de burbujas recorta regiones y este modelo extrae el texto francés, que después se pasa a un traductor. La salida limpia y con CER bajo reduce la corrección manual.
- Accesibilidad para lectores con discapacidad visual: conversión de páginas de manga francés a texto que un lector de pantalla pueda reproducir, con la ventaja de que el modelo es ligero y puede ejecutarse en local.
- Archivado y búsqueda full-text de colecciones: indexación del texto extraído de miles de páginas para permitir búsquedas por diálogo o personaje, aprovechando la licencia MIT para uso interno sin restricciones.
- Control de calidad editorial: comparación automática entre el texto original y la rotulación de una edición traducida, detectando erratas u omisiones mediante diferencias de CER/WER.
- Investigación en OCR de dominio específico: servir como baseline reproducible y ajustable sobre TrOCR para estudiar el efecto de tipografías de cómic, con pesos y configuración de generación documentados.
- Despliegue en el borde: al ser un modelo de 334 M con exportación ONNX, puede ejecutarse en dispositivos con recursos limitados para aplicaciones de escaneo móvil de manga.

## Benchmarks y rendimiento

Los datos publicados son únicamente de la propia ejecución del autor; no se midió ningún baseline externo ni zero-shot, y el rendimiento de `microsoft/trocr-base-printed` sin ajustar sobre estos datos no está disponible.

Ejecución publicada (2026-02-27), conjunto de evaluación de 465 muestras:

| Paso | Eval loss | CER | WER |
| ---: | ---: | ---: | ---: |
| 300 | 0,6246 | 0,08405 | 0,20728 |
| 600 | 0,4036 | 0,05156 | 0,14076 |
| 900 | 0,3766 | 0,04778 | 0,13414 |
| 1.200 | 0,3314 | 0,04156 | 0,11834 |
| 1.500 | 0,3278 | 0,04024 | 0,11172 |
| 1.800 (final, reportado) | 0,3310 | 0,03739 | 0,10695 |

Ejecución anterior (2026-02-16), tamaño de datos no documentado; evaluación final en el paso 1.625: eval loss 0,3558, CER 0,03765, WER 0,11487.

Comparación con el modelo grande: `poneglyph-trocr-large-fr` reporta CER 0,01164 y WER 0,04188 sobre un split de test distinto y mayor (963 muestras), por lo que no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia en F32: en torno a 1,3-1,5 GB para los pesos (334 M × 4 bytes) más activaciones y buffers de beam search; en la práctica cabe en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. En A100/H100 el cuello de botella será el preprocesado de imagen y el beam search, no la memoria.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en iGPU con suficiente memoria compartida usando ONNX.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (exportaciones incluidas), y potencialmente `optimum` para ONNX; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo visión-texto de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada. Con `num_beams=6` y `max_length=64`, la generación es secuencial y el coste dominante es el decoder; en una RTX 4090 se espera un throughput alto por lote, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / salida | CER / WER reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph TrOCR Base FR | 334 M | 512 posiciones, salida 64 tokens | 3,74 % / 10,69 % (split propio, 465 muestras) | MIT | Hugging Face |
| Poneglyph TrOCR Large FR | no disponible (modelo large de TrOCR) | no disponible | 1,16 % / 4,19 % (split propio, 963 muestras) | no disponible | Hugging Face |
| microsoft/trocr-base-printed | 334 M | 512 posiciones | no disponible sobre este dominio | MIT | Hugging Face |
| Poneglyph FireRed OCR FR | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Poneglyph Readernet | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación directa con `trocr-base-printed` no es posible porque el autor no midió el baseline sin ajustar sobre el mismo conjunto. El modelo grande reporta mejores métricas, pero sobre un split distinto y mayor, por lo que la comparación no es concluyente.

## Limitaciones y advertencias

- El modelo solo lee regiones pre-recortadas; no detecta layout, burbujas ni páginas completas. Requiere un detector previo en cualquier pipeline real.
- `max_length=64` y `no_repeat_ngram_size=3` por defecto pueden truncar textos largos o alterar diálogos con repeticiones legítimas; conviene revisar la configuración de generación en producción.
- El split de test es el mismo conjunto de monitorización usado durante el entrenamiento; no hay benchmark separado ni protocolo de selección de modelo documentado, por lo que las métricas pueden estar optimistas.
- No se documenta la procedencia de las imágenes, el proceso de anotación ni si el split es por página o volumen; el riesgo de fuga de datos es desconocido.
- No se documenta la cobertura de caracteres franceses específicos (acentos, puntuación, ligaduras), lo que puede afectar a la calidad en textos con diacríticos.
- Solo soporta francés; el uso con otros idiomas no está validado.
- Riesgo de alucinación: como todo modelo generativo, puede producir texto plausible que no aparece en la imagen, especialmente en regiones borrosas o con tipografías inusuales.
- Sesgos conocidos: no documentados por el autor; al entrenarse sobre un corpus no descrito, puede heredar sesgos de las fuentes.
- Licencia MIT permite uso comercial sin restricciones, pero el modelo base `microsoft/trocr-base-printed` también es MIT, por lo que no hay conflicto conocido.
- El repositorio ocupa 12,2 GB, lo que incluye pesos F32 y exportaciones ONNX; conviene descargar solo los archivos necesarios.
- No hay garantía de mantenimiento ni de soporte por parte del autor; el modelo tiene 6 descargas y 0 likes en el momento de la ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-trocr-base-fr
- Modelo base: https://huggingface.co/microsoft/trocr-base-printed
- Modelo grande relacionado: https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr
- Modelo relacionado FireRed OCR FR: https://huggingface.co/Remidesbois/poneglyph-firered-ocr-fr
- Modelo relacionado Readernet: https://huggingface.co/Remidesbois/poneglyph-readernet
