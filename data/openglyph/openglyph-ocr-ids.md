# OpenGlyph/OpenGlyph-OCR-IDS

## Resumen

OpenGlyph-OCR-IDS es un modelo de reconocimiento óptico de caracteres (OCR) especializado en textos académicos de paleografía y filología china, desarrollado por OpenGlyph como un ajuste fino de OpenGlyph-OCR-0 (a su vez derivado de Xiaomi-OCR-0). Resuelve un problema específico: los caracteres raros, las variantes ortográficas, las formas de transición y los caracteres sin código Unicode no pueden representarse con caracteres estándar. Para esos casos, el modelo genera una secuencia de descripción ideográfica (IDS) que describe la composición de un carácter a partir de sus componentes (por ejemplo, `⿰亻木` para "休"), y utiliza un segundo pase de reensamblaje por componentes para los caracteres ya identificados.

El modelo está diseñado para leer líneas tipografiadas de artículos y libros impresos, no inscripciones originales sobre hueso, bronce o seda. Según la model card, en las pruebas con artículos reales, el acierto por línea completa aumentó del 83,4% (OpenGlyph-OCR-0) al 87,2%, y la tasa de error de caracteres descendió del 0,90% al 0,70%.

El modelo solo está disponible en formato MLX para Apple Silicon, con pesos de 16 bits y un tamaño de repositorio de 2,8 GB. La licencia es OpenGlyph Non-Commercial Research License 1.0 (no comercial), con restricciones para su uso en productos, API de pago, producción interna y destilación comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (MLX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (base fp16; no se indican GGUF/4-bit) |
| Idiomas soportados | zh (chino) |
| Licencia | OpenGlyph Non-Commercial Research License 1.0 (openglyph-nc-1.0) |
| Formato de pesos | safetensors (MLX) |
| Modelo base | OpenGlyph/OpenGlyph-OCR-0 (base original: Xiaomi-OCR-0) |
| Librería | mlx (mlx-vlm) |
| Tamaño del repositorio | 2,8 GB |
| Versiones de referencia | mlx 0.32.3, mlx-vlm 0.3.12, transformers 5.18.0, tokenizers 0.23.2 |

## Arquitectura y entrenamiento

OpenGlyph-OCR-IDS es un ajuste fino de OpenGlyph-OCR-0, un modelo multimodal imagen-texto. El flujo de inferencia para `read_line` emplea cuatro conjuntos de pesos que se ejecutan de forma secuencial (lector, verificador de código, verificador/conspirador de componentes y relector) y segmenta los caracteres por componentes a partir de la imagen. Se trata de una canalización híbrida de OCR más razonamiento estructural sobre glifos, no de un único paso de decodificación.

No se proporcionan datos en la model card sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo es un ajuste fino supervisado sobre OpenGlyph-OCR-0; el corpus de referencia para las pruebas IDS es `canon.json` (reemplazado el 17-12-2026 por una versión sin GPL ni CHISE con 191.660 entradas), sujeto a las condiciones de BabelStone IDS, yi-bai/ids (MIT) y GlyphWiki.

Las innovaciones destacables son: (1) el uso de IDS para representar caracteres sin código Unicode o no recogidos en GlyphWiki; (2) un segundo pase que reconstruye los caracteres raros y los convierte a IDS si la confianza es suficiente; (3) la emisión opcional de una "segunda opción" con su origen (lector, consortium o segunda mejor opción del lector) y el margen de logit.

## Capacidades

- OCR de líneas tipografiadas de artículos y libros académicos (cuerpo de texto y notas al pie), con caracteres del área de extensión, formas de transición y caracteres creados.
- Emisión de caracteres Unicode estándar.
- Emisión de `<gw:nombre>` para nombres de glifo de GlyphWiki sin código Unicode.
- Emisión de `<ids>IDS</ids>` para caracteres sin código ni nombre de GlyphWiki.
- Reensamblaje por componentes de caracteres raros a partir de la imagen.
- Segunda opción por token o segmento con origen y margen de logit.
- Lectura de página completa (opcional, sin IDS, con `read_page`).
- Detección de orientación: las imágenes más altas que anchas se interpretan como verticales, y en ese caso se desactiva IDS y se usa la lectura de OpenGlyph-OCR-0.
- Lectura de conversaciones multi-turno, llamadas a herramientas, uso de agentes, matemáticas, código o visión general: no disponibles según la información proporcionada.

## Casos de uso

- Digitalización de artículos de paleografía: procesar línea a línea une el texto OCR con `<ids>` que resuelven caracteres sin Unicode ni GlyphWiki. Es idóneo para corpus académicos sobre filología china con 4 a 16 caracteres por segmento difícil.
- Construcción de tesauros y corpus de glifos: el campo `ids` de la salida permite poblar bases de datos con secuencias estructurales para cada forma, útil en investigación tipográfica y lexicográfica.
- Edición crítica y transcripción editorial: la segunda opción (`--options`) ayuna al revisor de una propuesta alternativa con su origen y un margen de logit, agilizando la revisión de lecturas dudosas en 313 segmentos de prueba con 0,54 segundas opciones por fragmento.
- Procesamiento de libros escaneados: `read_page` permite pasar una página completa (con pruebas en una página de 22 líneas y 691 elementos) y, para mayor precisión, dividir por líneas y aplicar `read_line`.
- Generación de borradores de aparato crítico: al registrar cada `<gw:…>` o `<ids>…</ids>` con su posición (`at_text`), se obtiene un artefacto directamente integrable en ediciones digitales.
- Extracción de caracteres raros en publicaciones: para editoriales que reimprimen obras de filología, el modelo repara un error de 0,90% a 0,70% de tasa de error de caracteres frente a OpenGlyph-OCR-0.
- Anotación asistida de inventarios de caracteres: la combinación de OCR más IDS reduce iteraciones manuales en la transcripción de glosarios y centros de documentación lingüística.

## Benchmarks y rendimiento

Las pruebas se realizaron en noviembre de 2026 sobre el conjunto de pesos y MLX. "Original" es Xiaomi-OCR-0 sin cambios, con su propio procedimiento de petición. Se cuentan como acierto completo las coincidencias exactas de línea o segmento (sin espacios; los caracteres de ancho completo y ancho medio se consideran iguales). La tasa de error de caracteres es la distancia de edición dividida por el número de caracteres de la respuesta.

| Conjunto | Métrica | Xiaomi-OCR-0 | OpenGlyph-OCR-0 | OpenGlyph-OCR-IDS |
|---|---|---|---|---|
| Artículos, líneas completas (398 líneas, 4 artículos) | Acierto de línea completa | 68,3% (272) | 83,4% (332) | 87,2% (347) |
| Artículos, líneas completas (398 líneas) | Tasa de error de caracteres | 3,71% | 0,90% | 0,70% |
| Artículos, fragmentos con caracteres difíciles (313 fragmentos) | Acierto de fragmento completo | 71,9% (225) | 80,5% (252) | 88,2% (276) |
| Artículos, fragmentos con caracteres difíciles (313 fragmentos) | Tasa de error de caracteres | 5,14% | 2,89% | 1,88% |
| Páginas escaneadas de un libro (93 líneas, 4 páginas) | Acierto de línea completa | 58,1% (54) | 74,2% (69) | 80,6% (75) |

Además, en una página completa de prueba (22 líneas, 691 elementos): el modelo con `read_page` falló en 8 elementos (1,16%; 33 s y 16 s en dos mediciones) y, en 22 líneas individuales con `read_line`, falló en 5 (0,72%) con 13 de 13 caracteres raros correctos. Las figuras `figures/real-papers.png` y las de la página de la model card recogen estos experimentos.

## Requisitos de hardware

- Tipo de computación: Apple Silicon (MLX). No hay versión PyTorch para la versión IDS; la parte OpenGlyph-OCR-0 sí tiene versión `transformers`.
- VRAM/unified memory: no disponible de forma explícita; el repositorio de pesos es de 2,8 GB en safetensors fp16.
- GPU recomendadas: Apple Silicon (Mac). GPUs NVIDIA (A100, H100, RTX 4090, etc.): no disponibles en esta versión.
- Consumer GPU: en Apple Silicon, factible según el tamaño del repositorio; en GPU NVIDIA, no disponible con este formato.
- Despliegue: MLX con `hf download OpenGlyph/OpenGlyph-OCR-IDS`, `pip install -r requirements.txt` y `python -m openglyph_ocr_ids line.png` (flags `--options` y `--page`). vLLM, llama.cpp, Ollama o TGI: no disponibles.
- Latencia y throughput: para una página completa de 22 líneas y 691 elementos se han medido 16 s y 33 s en dos ejecuciones. Para líneas individuales no se dan cifras.
- Precisión: la model card advierte que con otras versiones de mlx/mlx-vlm/transformers/tokenizers los resultados pueden variar ligeramente.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGlyph-OCR-IDS (este) | OCR multimodal + IDS, MLX | no disponible | no disponible | openglyph-nc-1.0 (no comercial) | Hugging Face, MLX (Apple Silicon) |
| OpenGlyph-OCR-0 | OCR multimodal | no disponible | no disponible | Apache-2.0 según la model card | Hugging Face; versión `transformers` de la parte de OCR-0 |
| Xiaomi-OCR-0 | OCR multimodal | no disponible | no disponible | Apache-2.0 (según `base/`) | Hugging Face |

Comparación de rendimiento (datos del propio autor): líneas de artículos con acierto completo: 68,3% / 83,4% / 87,2%; tasa de error de caracteres: 3,71% / 0,90% / 0,70%. Para fragmentos con caracteres difíciles: 71,9% / 80,5% / 88,2% y 5,14% / 2,89% / 1,88%. La tabla procede de las pruebas cargadas en la model card; no se han comparado con otros modelos distintos.

## Limitaciones y advertencias

- Licencia no comercial: openglyph-nc-1.0 permite únicamente investigación académica no comercial y estudio personal; no permite productos comerciales, API/SaaS de pago, producción interna ni destilación de modelos comerciales sin autorización escrita. Los commits antiguos bajo Apache-2.0 (hasta `a9aab5ca7f2a`) siguen bajo esa licencia.
- No lee inscripciones originales: huesos oraculares, bronces, tablillas de bambú/seda y frotados fotográficos no están protegidos; lee tipografía impresa en publicaciones.
- Formato de página: no se han probado columnas múltiples, tablas ni disposición vertical. Las imágenes más altas que anchas se tratan como verticales y desactivan IDS (se recurre a la lectura de OpenGlyph-OCR-0).
- Página completa: `read_page` no usa las dos vías de reensamblaje IDS (solo las localiza a nivel de línea) y puede truncar la salida: `complete` será False si se agota `max_tokens` (por defecto 2048).
- Precisión: el benchmark es sobre 4 artículos y 4 páginas de un libro; no hay valores de referencia globales publicados ni método de evaluación independiente descrito.
- Alucinación y sesgos: no hay información publicada sobre sesgos o tasa de fabricación de caracteres en la model card. La emisión de `<gw:` e `<ids>` se documenta como opcional y puede contener lecturas alternativas en la segunda opción.
- Hardware: solo MLX (Apple Silicon). No hay versión PyTorch oficial de la versión IDS; la parte OpenGlyph-OCR-0 sí tiene versión `transformers`.
- Reproducibilidad: requiere exactamente las versiones indicadas en `requirements.txt` (mlx 0.32.3, mlx-vlm 0.3.12, transformers 5.18.0, tokenizers 0.23.2); la model card afirma 1.330 comprobaciones de coincidencia bit a bit con el modelo de medida. Está en fp16 y con versiones distintas puede variar.
- Idiomas: solo se indica chino (`zh`) como idioma.
- Procedencia de datos: `canon.json` (191.660 entradas) se reemplazó por una versión sin GPL/CHISE; su uso está sujeto a las condiciones de BabelStone IDS, yi-bai/ids (MIT) y GlyphWiki.

## Enlaces

- Hugging Face: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-IDS
- Modelo base (OpenGlyph-OCR-0): https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0
- Perfil del autor en Hugging Face: https://huggingface.co/OpenGlyph
- Sitio web de OpenGlyph: https://openglyph.cn
- Commit final bajo Apache-2.0: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-IDS/tree/a9aab5ca7f2a3232eb58a2d8df441a480664e720
- Licencia: LICENSE (en el repositorio)
- Licencia Apache-2.0 de `base/`: LICENSE-APACHE-2.0 (en el repositorio)
- Glosario de nombres de GlyphWiki: https://glyphwiki.org/wiki/
- Figura de resultados en artículos reales: `figures/real-papers.png` (en el repositorio)
