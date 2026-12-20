# rootxsu/surya-ocr-burmese-8bit-MLX

## Resumen

surya-ocr-burmese-8bit-MLX es un modelo de OCR de documentos en birmano (Myanmar) desarrollado por rootxsu (y publicado también bajo la cuenta pndaza), obtenido mediante fine-tuning de datalab-to/surya-ocr-2. Está especializado en documentos birmanos impresos, con especial énfasis en textos en Pāli y en el estilo de comentario nissaya (Pāli con glosa en birmano), que domina la impresión religiosa birmana. El modelo realiza OCR de página completa en el formato `high_accuracy_bbox` de surya: HTML con etiquetas `data-label` y `data-bbox` por bloque, incluyendo tablas como HTML nativo `<table>` y maquetación a varias columnas.

La versión publicada está cuantizada a 8 bits en formato MLX (pensada para Apple Silicon), con el adaptador LoRA pre-fusionado, y se distribuye como un modelo independiente. Según el autor, la cuantización 8-bit mantiene el CER idéntico a bf16 con una decodificación aproximadamente un 50 % más rápida. Es relevante porque reduce el CER en birmano de aproximadamente 1,9–2,9 % (surya-ocr-2 de serie) a aproximadamente 0,2–0,5 % en un libro birmano no visto, y porque existe una versión GGUF/llama.cpp paralela para usuarios fuera del ecosistema Apple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetado con `qwen3_5` en los tags de Hugging Face; arquitectura multimodal image-text-to-text) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (MLX); el autor indica que el CER es idéntico a bf16 |
| Idiomas soportados | birmano (my) y Pāli (pi) |
| Licencia | openrail (hereda OpenRAIL-M modificada de surya-ocr-2) |
| Formato de pesos | safetensors (MLX); existe versión GGUF en pndaza/surya-ocr-burmese-8bit-GGUF |
| Tamaño del repositorio | 0,9 GB |
| Pipeline | image-text-to-text |
| Modelo base | datalab-to/surya-ocr-2 (finetune) |
| Librería | mlx (mlx-vlm ≥ 0,6) |
| Adaptador LoRA | aproximadamente 53 MB en el directorio `adapter/` |

## Arquitectura y entrenamiento

No se dispone de detalles de la arquitectura interna en la información proporcionada; los tags de Hugging Face apuntan a `qwen3_5` y el pipeline es image-text-to-text, coherente con un modelo multimodal de visión y lenguaje adaptado a OCR de documentos. El modelo es un fine-tuning de datalab-to/surya-ocr-2 mediante LoRA, con el adaptador pre-fusionado en los pesos publicados. La salida sigue el formato de surya `high_accuracy_bbox`: HTML con un `div` por bloque, etiquetas `data-label` y `data-bbox` con coordenadas normalizadas en el rango 0–1000.

El entrenamiento combina tres fuentes: libros birmanos escaneados reales (sermones, textos Pāli y glosas nissaya, con verdad fundamental revisada manualmente) del dataset pndaza/surya-ocr-burmese-books; maquetaciones complejas reales del dataset freococo/myanmar_complex_document_layouts, convertidas automáticamente; y un corpus sintético renderizado en el que se generaron páginas de prosa, tablas y maquetación de revista con ocho fuentes birmanas y degradaciones de escaneo. Todas las páginas excluidas del entrenamiento están en los splits `validation` y `test` del repositorio de datos.

El autor publicó el 2026-12-07 un reentrenamiento que corrige dos regresiones de la versión inicial del 2026-11-25: las páginas a varias columnas (revistas, ediciones de texto paralelo) producían bloques colapsados de ancho completo con bboxes inexactas, y las imágenes de tablas podían degenerar en líneas repetidas en lugar de una salida estructurada. Ahora las columnas se delimitan correctamente y las tablas emiten HTML `<table>` nativo con todas las filas y celdas.

## Capacidades

- OCR de página completa en birmano con salida HTML estructurada: un `div` por bloque con `data-label` y `data-bbox` (coordenadas normalizadas 0–1000).
- Reconocimiento de maquetación compleja: páginas a varias columnas, maquetación de revista y ediciones de texto paralelo.
- Extracción de tablas como HTML `<table>` nativo con filas y celdas.
- Manejo específico de Pāli y de nissaya (Pāli con glosa en birmano), el estilo dominante en la impresión religiosa birmana.
- Capacidad conversacional y de seguimiento de instrucciones en el formato de prompt de chat (image-text-to-text).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión general fuera de OCR ni modo de razonamiento.

## Casos de uso

- Digitalización de libros y sermones birmanos: el modelo convierte páginas escaneadas en HTML con bloques y bboxes, lo que permite reconstruir la estructura del documento y no solo el texto plano; su CER de aproximadamente 0,2–0,5 % en un libro no visto lo hace adecuado para corpus de investigación.
- Ediciones de nissaya y textos Pāli: el fine-tuning está orientado específicamente a este tipo de impresión religiosa, con glosas en birmano, donde los modelos OCR genéricos fallan con frecuencia.
- Extracción de tablas en documentos administrativos o académicos birmanos: la salida `<table>` nativa permite posteriores pipelines de parseo a CSV o bases de datos.
- Procesamiento de revistas y publicaciones a varias columnas: la versión reentrenada delimita correctamente columnas y bboxes, lo que habilita la reconstrucción del orden de lectura.
- Servicio local de OCR en Apple Silicon: con mlx-vlm server se puede exponer un endpoint HTTP (`python -m mlx_vlm.server --model ... --port 8901`) y procesar páginas a unos 6,5 s por página densa, con aproximadamente 260 tok/s de decodificación en series M.
- Integración en pipelines de digitalización masiva en entornos no Apple: mediante la versión GGUF/llama.cpp (pndaza/surya-ocr-burmese-8bit-GGUF) se puede desplegar en CPU o GPU estándar.
- Continuación del entrenamiento: el directorio `adapter/` contiene el LoRA de aproximadamente 53 MB para quien quiera seguir afinando sobre el modelo base.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER) en un libro birmano no visto (split de test del repositorio de datos de entrenamiento), decodificación greedy con 4096 tokens:

| Modelo | CER |
|---|---|
| surya-ocr-2 de serie | ~1,9–2,9 % |
| surya-ocr-burmese-8bit | ~0,2–0,5 % |

Rendimiento reportado por el autor: aproximadamente 260 tok/s de decodificación en Apple Silicon serie M y aproximadamente 6,5 s por página densa de extremo a extremo. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB en 8-bit, por lo que la inferencia cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (series M). Para otras plataformas, usar la versión GGUF.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon; no se especifican requisitos para GPU NVIDIA o AMD en la información disponible.
- Opciones de despliegue: mlx-vlm (servidor HTTP con `python -m mlx_vlm.server` y uso programático con `mlx_vlm.load`/`generate`), y llama.cpp mediante la versión GGUF.
- Latencia y throughput: aproximadamente 260 tok/s de decodificación y aproximadamente 6,5 s por página densa en series M (datos del autor).

## Comparativa con modelos similares

| Modelo | Enfoque | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| surya-ocr-burmese-8bit-MLX | OCR birmano/Pāli, salida HTML con bboxes | my, pi | openrail (OpenRAIL-M modificada) | Hugging Face (MLX) |
| surya-ocr-2 (base) | OCR multilingüe general de documentos | no disponible | OpenRAIL-M modificada (Datalab) | Hugging Face |
| surya-ocr-burmese-8bit-GGUF | Misma fine-tuning en GGUF | my, pi | openrail | Hugging Face |

El modelo base surya-ocr-2 obtiene un CER de aproximadamente 1,9–2,9 % en el mismo libro birmano no visto, frente al 0,2–0,5 % de esta fine-tuning, lo que supone una reducción de aproximadamente un orden de magnitud en el error. La versión GGUF ofrece el mismo modelo para llama.cpp. No se dispone de datos de otros modelos OCR específicos de birmano en la información proporcionada.

## Limitaciones y advertencias

- Licencia OpenRAIL-M modificada heredada de surya-ocr-2: uso gratuito para investigación, uso personal y pequeñas startups; el uso comercial más amplio requiere una licencia de Datalab.
- El modelo está especializado en birmano y Pāli; no se documenta soporte para otros idiomas.
- Riesgo de alucinación en OCR: como modelo generativo, puede producir texto plausible pero incorrecto en páginas degradadas o con fuentes no vistas.
- La versión inicial (2026-11-25) tenía regresiones en páginas a varias columnas y tablas; quien la descargara debe volver a descargar los pesos actualizados (2026-12-07).
- No se han publicado detalles de arquitectura, parámetros ni longitud de contexto, lo que dificulta estimar límites de páginas muy largas o densas.
- El formato de salida está ligado al esquema de surya (`data-label`, `data-bbox` normalizado 0–1000); consumidores que esperen otro formato necesitan post-procesado.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Sesgos conocidos: no se documentan en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rootxsu/surya-ocr-burmese-8bit-MLX
- Versión GGUF/llama.cpp: https://huggingface.co/pndaza/surya-ocr-burmese-8bit-GGUF
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2
- Dataset de libros birmanos: https://huggingface.co/datasets/pndaza/surya-ocr-burmese-books
- Dataset de maquetaciones complejas: https://huggingface.co/datasets/freococo/myanmar_complex_document_layouts
