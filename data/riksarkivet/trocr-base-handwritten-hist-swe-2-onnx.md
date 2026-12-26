# Riksarkivet/trocr-base-handwritten-hist-swe-2-onnx

## Resumen

TroCR base handwritten historical Swedish 2 ONNX es la exportación a ONNX Runtime del modelo de reconocimiento de escritura manuscrita histórica en sueco desarrollado por Riksarkivet el Archivo Nacional de Suecia. Concretamente, reproduce el modelo `Riksarkivet/trocr-base-handwritten-hist-swe-2`, entrenado para transcribir líneas manuscritas en sueco entre 1600 y 1900, y lo entrega como dos grafos ONNX (`encoder.onnx` y `decoder.onnx`) más el tokenizador en un único `tokenizer.json`.

La relevancia práctica de esta versión es que elimina la dependencia de PyTorch para la inferencia y permite ejecutar OCR sobre documentos históricos directamente en el navegador, en un portátil o en un entorno sin GPU. Es el formato utilizado por `ra-atr`, la herramienta de reconocimiento de archivos de Riksarkivet que procesa páginas completas en el navegador. En una prueba con Chrome, cuatro núcleos de un Xeon w7-3565X y páginas de 30 líneas, el sistema tarda 78 segundos por página.

La arquitectura es TrOCR base (encoder vision transformer tipo ViT-B y decoder tipo RoBERTa, ambos de 12 capas), con procesamiento línea a línea y sin cuantización: los pesos están en precisión completa. La licencia es Apache-2.0, lo que facilita su reutilización en proyectos comerciales o de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TrOCR base: encoder vision transformer (ViT-B) y decoder transformer tipo RoBERTa de 12 capas |
| Parámetros totales | No disponible de forma explícita; tamaño del repo 1,5 GB (encoder 421 MB, decoder 1,12 GB) |
| Parámetros activos | No aplica; no es MoE |
| Longitud de contexto | Entrada visual fija de 384×384 píxeles por línea; longitud máxima de secuencia de salida no disponible (ejemplo con límite de 256 tokens) |
| Tipos de cuantización | Sin cuantización; pesos en precisión completa (float32) exportados a ONNX |
| Idiomas soportados | Sueco (`sv`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder.onnx`, `decoder.onnx`) + `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR base de Microsoft, con un encoder vision transformer que convierte la imagen de una línea (384×384 píxeles) en representaciones visuales y un decoder autoregresivo tipo RoBERTa de 12 capas que genera la transcripción token a token. La exportación a ONNX reorganiza el cómputo: la parte del decoder que depende solo de la imagen se ha movido al encoder, de modo que `encoder.onnx` devuelve directamente las matrices `cross.<i>.key` y `cross.<i>.value` que el decoder consume en cada capa.

No se ha realizado ningún entrenamiento ni ajuste adicional en esta versión; los pesos son los del modelo original `Riksarkivet/trocr-base-handwritten-hist-swe-2`, que a su vez parte de `microsoft/trocr-base-handwritten`. La validación se hizo comparando las salidas de los grafos ONNX con las del modelo PyTorch original sobre las 757 líneas del conjunto `Riksarkivet/eval_htr_out_of_domain_lines`: en 756 de ellas el texto coincidió letra a letra.

## Capacidades

- Reconocimiento de escritura manuscrita en sueco histórico (siglos XVII a XX), a partir de una imagen de una línea.
- Salida de texto plano con tokenizador propio incluido en `tokenizer.json`.
- Inferencia autoregresiva por token, cacheando el estado del decoder mediante las matrices `past` y `present`.
- Funcionamiento en navegador y en entornos sin GPU siempre que haya un backend de ONNX Runtime disponible.
- Aplicación de la regla original del modelo `no_repeat_ngram_size = 3` para evitar repeticiones.
- Procesamiento por lotes implícito a nivel de página mediante `ra-atr` (lectura de páginas con múltiples líneas).
- No soporta tool calling, agentes, visión general ni razonamiento multi-paso más allá de su tarea de OCR.

## Casos de uso

- **Digitalización de archivos históricos**: transcripción masiva de documentos manuscritos suecos de los siglos XVII a XX, línea a línea, usando el pipeline de `ra-atr` sobre lotes de imágenes.
- **OCR en el navegador**: integración en aplicaciones web que lean documentos archivísticos sin enviar las imágenes a un servidor, gracias a la exportación ONNX y al bajo requisito de cómputo con ONNX Runtime Web.
- **Investigación en historia y filología**: acceso programático a transcripciones para búsqueda textual, análisis de frecuencia léxica o anotación posterior, partiendo de las líneas que ya lee el modelo.
- **Procesos de preservación documental**: generación de capas de texto oculto en PDFs escaneados de fondos de archivo, combinando la salida del OCR con la imagen original.
- **Integración en pipelines de libros**: ingestión de manuscritos en un sistema de catálogo bibliográfico con validación humana posterior, aprovechando la velocidad de 78 segundos por página de 30 líneas en CPU.
- **Aplicaciones de accesibilidad**: lectura asistida de documentos manuscritos para usuarios con discapacidad visual mediante un backend de inferencia local con ONNX Runtime.
- **Benchmarking de OCR**: empleo como referencia para evaluar otros modelos de OCR manuscrito sobre el sueco histórico valiéndose del conjunto `eval_htr_out_of_domain_lines`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única comprobación documentada es la equivalencia funcional frente al modelo original: coincidencia texto a texto en 756 de las 757 líneas del conjunto de evaluación, sin decodificación con haz.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible explícitamente; el peso total en float32 es de aproximadamente 1,5 GB, lo que sugiere un requisito de memoria en el rango de 2 a 3 GB, dependiendo del backend y del tamaño de los buffers de atención.
- **GPU recomendadas**: el modelo está pensado para ejecutarse en CPU con ONNX Runtime; en una GPU, cualquier tarjeta con más de 2 GB sería suficiente, sin datos de rendimiento publicados por modelo concreto.
- **Compatibilidad con GPU de consumo**: por el tamaño de los pesos, cabría en cualquier RTX 4090 o incluso en GPU integradas con más de 3 GB, aunque no se han publicado mediciones.
- **Opciones de despliegue**: ONNX Runtime (nativo y web), y cualquier runtime compatible con ONNX; no se distribuye convertido a GGUF ni a Ollama.
- **Latencia y throughput conocidos**: 78 segundos por página de 30 líneas en Chrome sobre cuatro núcleos de un Xeon w7-3565X (CPU, sin GPU).
- **Requisitos de proceso**: procesa una línea cada vez; las páginas completas requieren segmentación previa o el pipeline de `ra-atr`.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma/Tarea | Licencia | Disponibilidad | Formato |
|---|---|---|---|---|---|
| Riksarkivet/trocr-base-handwritten-hist-swe-2-onnx | TrOCR base, encoder ViT y decoder RoBERTa | Sueco histórico, OCR manuscrito | Apache-2.0 | Hugging Face | ONNX |
| Riksarkivet/trocr-base-handwritten-hist-swe-2 | TrOCR base | Sueco histórico, OCR manuscrito | Apache-2.0 | Hugging Face | PyTorch / safetensors |
| microsoft/trocr-base-handwritten | TrOCR base | Inglés, OCR manuscrito | MIT | Hugging Face | PyTorch |
| Riksarkivet/trocr-base-handwritten-hist-swe-1 | TrOCR base | Sueco histórico, OCR manuscrito | No disponible | Hugging Face | No disponible |

La comparación con las versiones PyTorch y con el modelo original de Microsoft muestra que este ONNX mantiene la misma arquitectura y pesos, pero con un runtime sin PyTorch pensado para despliegue ligero. Frente al modelo base de Microsoft, la diferencia está en el dominio y el idioma: uno cubre inglés moderno y el otro sueco manuscrito histórico. El modelo `-swe-1` no ofrece datos públicos en esta ficha.

## Limitaciones y advertencias

- El modelo solo reconoce sueco; cualquier texto en otro idioma o en escritura impresa fuera de dominio producirá transcripciones defectuosas.
- Está especializado en manuscritos fechados entre 1600 y 1900, lo que implica un posible sesgo de dominio hacia ese tipo de letra y soporte.
- Al ser un modelo de generación autoregresiva puede repetir secuencias; por eso el autor recomienda aplicar `no_repeat_ngram_size = 3` en cada paso de decodificación.
- El modelo original está configurado con decodificación por haz de 4; la exportación ONNX y `ra-atr` usan decodificación greedy, lo que puede degradar la calidad en casos ambiguos.
- La entrada debe ser una sola línea de 384×384 píxeles preprocesada con `TrOCRProcessor`; las páginas deben segmentarse antes.
- No hay datos publicados sobre sesgos sociales ni sobre rendimiento en manuscritos fuera de dominio que no sean el conjunto de evaluación de Riksarkivet.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales, con la obligación estándar de conservar avisos de licencia y atribución.
- La calidad de las transcripciones en documentos históricos requerirá probablemente revisión humana por la propia naturaleza de la paleografía sueca antigua.

## Enlaces

- Modelo ONNX: https://huggingface.co/Riksarkivet/trocr-base-handwritten-hist-swe-2-onnx
- Modelo original PyTorch: https://huggingface.co/Riksarkivet/trocr-base-handwritten-hist-swe-2
- Modelo base de Microsoft: https://huggingface.co/microsoft/trocr-base-handwritten
- Herramienta ra-atr: https://github.com/AI-Riksarkivet/ra-atr
- Script de exportación: https://github.com/AI-Riksarkivet/ra-atr/blob/main/tools/export-trocr/export_trocr.py
- Conjunto de evaluación: https://huggingface.co/datasets/Riksarkivet/eval_htr_out_of_domain_lines
