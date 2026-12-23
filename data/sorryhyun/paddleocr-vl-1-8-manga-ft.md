# sorryhyun/paddleocr-vl-1.8-manga-ft

## Resumen

PaddleOCR-VL-1.8 manga crop reader es un modelo de OCR especializado en texto de manga, desarrollado por el usuario sorryhyun como fine-tuning de PaddleOCR-VL-1.8 de PaddlePaddle. Resuelve un problema muy concreto: leer recortes (crops) de viñetas de manga con un cuarto de los píxeles que necesita el modelo base, devolviendo diálogo, onomatopeyas y furigana (ruby) en japonés, coreano y chino.

Técnicamente es un modelo multimodal image-text-to-text con torre de visión NaViT y un decodificador de 18 capas ERNIE, con 818 millones de parámetros en la versión v1.1 (frente a 959 M del base). La innovación principal es doble: por un lado, reduce el suelo de píxeles del procesador de 112.896 a 28.224, lo que baja el coste de la torre de visión de 634 a 192 tokens por recorte; por otro, amplía el vocabulario con 1.053 tokens propios (kana, kanji, Hangul y etiquetas de ruby) para que caracteres que el tokenizador base partía en bytes se lean como un único token.

Es relevante porque el OCR de manga es una tarea con demanda real (traducción, digitalización de doujinshi, catalogación) y este modelo ofrece una solución ligera, con licencia Apache 2.0 y desplegable en transformers sin dependencias extra.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text: torre de visión NaViT + proyector + decodificador de 18 capas ERNIE |
| Parametros totales | 818 M (v1.1); 959 M en el modelo base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bfloat16; el repo ocupa 6,9 GB) |
| Idiomas soportados | Japonés (ja), coreano (ko), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged, cargable directamente con transformers) |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL-1.8 y se fine-tunea sobre su tarea `OCR:`. La torre de visión es NaViT (4.304 unidades en el base, recortada a 3.443 en v1.1) con un proyector intermedio; el decodificador son 18 capas ERNIE completamente fine-tuneadas (3.072 unidades en el base, 2.458 en v1.1). En la versión v1 se aplicó LoRA (r 64, α 128) sobre la torre de visión y el proyector, y se añadieron 741 tokens propios reutilizando filas libres de las tablas de embedding y `lm_head` (que mantienen sus 103.424 filas). En v1.2 se añadieron 311 tokens más (1.053 en total): 132 kanji, 177 Hangul, `ヵ` y `✡`.

El entrenamiento se realizó sobre recortes de manga con etiquetas revisadas hasta el 22 de diciembre de 2026. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usó RLHF o DPO. La innovación técnica destacable es el suelo de píxeles de 28.224 (`min_pixels`, `size.shortest_edge`), un cuarto del base (112.896), que reduce el coste de la torre de visión a 192 tokens por recorte en los crops de test de Manga109. El modelo se distribuye merged, sin necesidad de descargar el base ni usar peft.

## Capacidades

- Lectura de texto en recortes de manga, en disposición vertical u horizontal, con salida multilínea separada por `\n`.
- Dos modos de lectura mediante prompt: `OCR:` lee el texto principal (glifos más grandes, una línea por columna o fila impresa) y `OCR2:` lee el resto (texto secundario, SFX, acotaciones).
- Manejo de furigana (ruby): las lecturas se escriben como `<rt>…</rt>` tras la secuencia de kanji correspondiente; el agrupamiento sigue la impresión original.
- Reconocimiento de onomatopeyas y efectos de sonido.
- Soporte multilingüe para japonés, coreano y chino.
- Tokenizador ampliado con 1.053 tokens propios para reducir la fragmentación en bytes de caracteres frecuentes (kana, kanji, Hangul, símbolos como `♡` y `💢`).
- No es un modelo de página completa: requiere emparejarse con un detector de texto externo.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Traducción automática de manga: el modelo extrae el texto de cada recorte con furigana incluido, lo que permite alimentar un pipeline de traducción ja→es con la lectura correcta de kanji ambiguos. Es adecuado porque el ruby desambigua la lectura y el modelo trabaja a nivel de recorte, encajando con la segmentación natural de viñetas.
- Digitalización de doujinshi y archivos: para catalogar colecciones grandes, el modelo lee cada recorte a un cuarto de los píxeles del base, lo que reduce el coste computacional por página y permite procesar volúmenes completos en menos tiempo.
- Extracción de onomatopeyas para edición: el modo `OCR2:` devuelve los SFX y texto secundario, útil para editores que necesitan separar diálogo de efectos antes de redibujar o retirar texto.
- Sistemas de lectura asistida para personas con discapacidad visual: integrado en una app que detecta recortes y lee el texto en voz alta, el modelo proporciona transcripciones limpias con lectura de furigana.
- Análisis de contenido para plataformas: detección y extracción de texto en viñetas para moderación o indexación de búsqueda en cómics coreanos y chinos, aprovechando el soporte de Hangul y hanzi.
- Generación de subtítulos para vídeos de manga narrado: el modelo produce bloques multilínea con orden de lectura correcto (derecha a izquierda en columnas verticales), que se pueden sincronizar con audio.
- Investigación en OCR de bajo recurso: como modelo abierto con licencia Apache 2.0 y tokenizador extendido, sirve de base para fine-tunings en otros idiomas o estilos de impresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que v1.2 lee mejor JMangaBench_Hard que v1.1, pero no incluye cifras concretas; el resto de conjuntos no muestra diferencias significativas según un test de signos. Tampoco se reportan métricas de latencia o throughput más allá de la afirmación de "aproximadamente el doble de recortes por segundo" respecto a la versión 1.6.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 818 M de parámetros en bfloat16, el peso ocupa aproximadamente 1,6 GB; el repo completo (6,9 GB) incluye las tres versiones (v1, v1.1, v1.2).
- GPU recomendadas: no se especifican. Por tamaño, cabe en cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090), así como en A100, H100 o L4 para despliegue en servidor.
- Cabe en GPU consumer: sí, previsiblemente en cualquier modelo con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `AutoProcessor` (cargando con `dtype=torch.bfloat16` y `attn_implementation="sdpa"`). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles. La model card indica que v1.1 procesa aproximadamente el doble de recortes por segundo que la versión 1.6, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sorryhyun/paddleocr-vl-1.8-manga-ft | 818 M (v1.1) | No disponible | ja, ko, zh | Apache 2.0 | Hugging Face, transformers |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | 959 M | No disponible | No disponible | No disponible | Hugging Face |
| sorryhyun/paddleocr-vl-1.6-manga-lora | No disponible | No disponible | No disponible | No disponible | Hugging Face (LoRA) |

El modelo se posiciona como sucesor de la versión 1.6 con LoRA, con la misma tarea pero sobre el base 1.8, un cuarto de los píxeles por recorte y el doble de recortes por segundo. Frente al base, reduce parámetros (818 M vs 959 M) y coste de visión (192 vs 634 tokens por recorte), a cambio de especializarse en manga y perder generalidad. No se dispone de datos de benchmarks para comparar rendimiento numéricamente con alternativas.

## Limitaciones y advertencias

- El modelo lee recortes, no páginas completas: requiere un detector de texto externo para funcionar sobre imágenes de página entera.
- Especializado en manga: su rendimiento en documentos, formularios o texto impreso genérico no está documentado y probablemente sea inferior al del base.
- Sesgos conocidos: no se documentan, pero el entrenamiento sobre manga introduce sesgo hacia estilos de impresión, fuentes y disposiciones propias del cómic japonés, coreano y chino.
- Riesgo de alucinación: no se cuantifica; en OCR, los errores de lectura de kanji o Hangul poco frecuentes son un riesgo plausible, especialmente en caracteres fuera del vocabulario ampliado.
- Limitaciones de idioma: solo japonés, coreano y chino; no soporta castellano ni otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución; no obstante, el modelo base PaddleOCR-VL-1.8 tiene licencia no disponible en la información proporcionada, por lo que conviene verificarla antes de un uso comercial.
- Caveats para producción: el tokenizador ampliado con 1.053 tokens propios puede complicar la interoperabilidad con herramientas que asuman el vocabulario estándar; la salida con etiquetas `<rt>` requiere post-procesado para texto plano; el suelo de píxeles de 28.224 está fijado y debe respetarse para reproducir el comportamiento entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Modelo base PaddleOCR-VL-1.8: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Versión anterior (LoRA): https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora
- Imagen de ejemplo: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft/resolve/main/assets/ocr_main_sub.png
