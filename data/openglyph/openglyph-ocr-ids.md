# OpenGlyph/OpenGlyph-OCR-IDS

## Resumen

OpenGlyph-OCR-IDS es un modelo de reconocimiento óptico de caracteres (OCR) especializado en texto chino impreso de publicaciones de paleografía y filología china. Lo desarrolla el equipo OpenGlyph como ajuste fino (finetune) sobre su predecesor OpenGlyph-OCR-0, y su aportación principal es la capacidad de representar caracteres sin punto de código Unicode mediante secuencias de descripción ideográfica (IDS, del inglés Ideographic Description Sequence), además de recuperar glifos catalogados en GlyphWiki que tampoco tienen código asignado. Resuelve un problema muy concreto: los artículos académicos sobre escritura antigua china contienen caracteres raros, variantes y formas creadas por los propios autores que ningún juego de caracteres recoge, y los OCR convencionales fallan sistemáticamente en ellos.

El modelo toma como entrada una imagen de una línea de texto impreso y devuelve una cadena con tres tipos de notación: caracteres Unicode normales, referencias a glifos de GlyphWiki con la forma `<gw:nombre>` y secuencias IDS con la forma `<ids>...</ids>`. La versión IDS incorpora un segundo conjunto de pesos ("speller") que reconstruye cada carácter raro a partir de sus componentes gráficos y lo escribe como IDS, de modo que cualquier forma, incluso inventada, obtiene una representación textual.

Es relevante ahora porque buena parte de la literatura científica sobre escritura china antigua sigue siendo inaccesible para pipelines automáticos de digitalización y búsqueda: los caracteres sin código rompen la indexación y obligan a transcripción manual. OpenGlyph-OCR-IDS ofrece una vía para digitalizar esas publicaciones con una tasa de error de caracteres del 0,70 % en líneas completas de artículos reales. La información disponible no detalla el número de parámetros, la arquitectura interna ni la longitud de contexto del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal imagen-texto; base OpenGlyph-OCR-0, del que no se detalla arquitectura) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (max_tokens de generación por defecto: 2048) |
| Tipos de cuantización | no disponible (pesos en 16 bits de coma flotante según la model card) |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX; repositorio de 2,8 GB) |

## Arquitectura y entrenamiento

La información disponible no especifica la arquitectura interna del modelo base ni el volumen o composición del corpus de entrenamiento. Lo que sí se documenta es la estructura funcional del sistema: la lectura de una línea implica la participación sucesiva de cuatro conjuntos de pesos, entre ellos un lector (heredero de OpenGlyph-OCR-0) y un "speller" que segmenta el glifo en componentes y lo reconstruye como IDS. El ajuste fino se realizó sobre OpenGlyph-OCR-0, que a su vez parte del modelo Xiaomi-OCR-0, utilizado como referencia en las evaluaciones.

La innovación técnica central es el mecanismo de doble vía para caracteres raros: cuando el lector detecta un carácter sin código o un signo gráfico, el speller vuelve a componerlo a partir de la imagen; si el IDS resultante corresponde a un carácter con punto de código y la confianza es suficiente, se sustituye por dicho carácter. Además, el modelo puede emitir segundas opciones de lectura con su procedencia (lector, speller o segunda elección del lector) y una puntuación de ventaja basada en logits. No se documentan detalles sobre RLHF, DPO ni composición del dataset.

## Capacidades

- Reconocimiento de líneas de texto chino impreso, incluyendo cuerpo de texto y notas al pie de publicaciones académicas.
- Representación de caracteres sin código Unicode mediante secuencias IDS anidadas, por ejemplo `⿰亻木` para "休".
- Referencia a glifos de GlyphWiki sin código asignado mediante la notación `<gw:nombre>`.
- Reconstrucción de caracteres raros por componentes gráficos a partir de la imagen.
- Sustitución automática del IDS por el carácter Unicode cuando existe correspondencia y la confianza es alta.
- Emisión opcional de segundas opciones de lectura con procedencia y puntuación de confianza (modo `options=True`).
- Lectura de página completa en una sola pasada (función `read_page`), aunque sin las capacidades IDS ni de speller.
- Segmentación de la salida en átomos tipados (texto, glifo, IDS) mediante la función `atoms`.
- Capacidad multilingüe: únicamente chino.

## Casos de uso

- Digitalización de revistas y monografías de paleografía china: el modelo convierte líneas escaneadas en texto con notación IDS, lo que permite indexar y buscar pasajes que contienen caracteres sin código y que de otro modo quedarían fuera de cualquier catálogo digital.
- Construcción de corpus lingüísticos históricos: al preservar la estructura de los caracteres raros como IDS, los investigadores pueden agrupar variantes gráficas por componentes y analizar su distribución sin depender de la disponibilidad de puntos de código.
- Edición crítica asistida: el modo de segundas opciones permite al editor revisar lecturas alternativas con su puntuación de confianza, agilizando la cotejo contra la imagen original en lugar de transcribir desde cero.
- Extracción de citas y referencias bibliográficas: la lectura por líneas con contexto suficiente permite procesar notas al pie y aparatos críticos de publicaciones académicas para alimentar bases de datos bibliográficas.
- Enriquecimiento de catálogos de bibliotecas y archivos: el modelo puede convertir registros impresos con topónimos y nombres propios escritos con caracteres raros en campos estructurados, manteniendo la forma original mediante IDS o referencias GlyphWiki.
- Investigación sobre representación de escritura china: el propio sistema sirve como herramienta para estudiar qué componentes se usan en la creación de caracteres nuevos, ya que cada IDS generado documenta la descomposición elegida por el modelo.
- Preprocesado para motores de búsqueda académica: la salida tipada (`text`, `ids`, `options`) facilita la normalización de variantes gráficas y la generación de índices tolerantes a formas sin código.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en noviembre de 2026 con los pesos de este repositorio y la implementación MLX. Se compara con Xiaomi-OCR-0 original y con OpenGlyph-OCR-0. "Original" se refiere a Xiaomi-OCR-0 con su propio prompt.

| Conjunto | Métrica | Xiaomi-OCR-0 | OpenGlyph-OCR-0 | OpenGlyph-OCR-IDS |
|---|---|---|---|---|
| Artículos: líneas completas (398 líneas) | Línea correcta | 68,3 % (272) | 83,4 % (332) | 87,2 % (347) |
| Artículos: líneas completas (398 líneas) | Tasa de error de carácter | 3,71 % | 0,90 % | 0,70 % |
| Artículos: fragmentos con caracteres difíciles (313 fragmentos, 4-16 caracteres) | Fragmento correcto | 71,9 % (225) | 80,5 % (252) | 88,2 % (276) |
| Artículos: fragmentos con caracteres difíciles (313 fragmentos) | Tasa de error de carácter | 5,14 % | 2,89 % | 1,88 % |
| Escaneo de libro (93 líneas, 4 páginas) | Línea correcta | 58,1 % (54) | 74,2 % (69) | 80,6 % (75) |
| Escaneo de libro (93 líneas, 4 páginas) | Tasa de error de carácter | 2,20 % | 1,12 % | 0,83 % |

Desglose por tipo de carácter:

| Conjunto | Categoría | Xiaomi-OCR-0 | OpenGlyph-OCR-0 | OpenGlyph-OCR-IDS |
|---|---|---|---|---|
| Fragmentos con caracteres difíciles (313) | Caracteres raros del bloque básico | 298/354 | 318/354 | 339/354 |
| Fragmentos con caracteres difíciles (313) | Caracteres de bloques de extensión | 0/33 | 11/33 | 21/33 |
| Escaneo de libro (93 líneas) | Caracteres de bloques de extensión | 0/13 | 3/13 | 12/13 |
| Líneas completas (398) | Caracteres raros del bloque básico | 326/402 | 355/402 | 370/402 |
| Líneas completas (398) | Caracteres de bloques de extensión | 0/31 | 13/31 | 21/31 |
| Prueba específica (300 líneas) | Caracteres raros del bloque básico | 121/300 | 73/300 | 256/300 |
| Prueba específica (300 líneas) | Caracteres de bloques de extensión | 0/300 | 15/300 | no disponible |

Notas de la model card: en el conjunto de fragmentos con caracteres difíciles, si se compara la cadena literal escrita, OpenGlyph-OCR-IDS obtiene 275 fragmentos correctos y una tasa de error de 1,94 %. En comparación por línea, hay 21 líneas que solo acierta OpenGlyph-OCR-IDS frente a 6 que solo acierta OpenGlyph-OCR-0; en fragmentos difíciles, 24 frente a 0; en el escaneo de libro, 7 frente a 1. Con la opción de segundas lecturas sobre 313 fragmentos, los caracteres raros se aciertan en primera opción el 93,0 % y considerando la segunda el 94,8 %, con una media de 0,54 segundas opciones por fragmento. En la prueba de página completa (22 líneas, 691 elementos), la lectura de una pasada cometió 8 errores (1,16 %) en 33 y 16 segundos, mientras que la lectura línea a línea cometió 5 errores (0,72 %) y acertó los 13 caracteres raros.

## Requisitos de hardware

- El repositorio ocupa 2,8 GB y los pesos están en 16 bits de coma flotante; la VRAM necesaria para inferencia no está documentada.
- Requiere Apple Silicon: la implementación disponible es exclusivamente MLX (mlx 0.32.3, mlx-vlm 0.3.12). No hay versión PyTorch de este ajuste.
- GPU recomendadas: no disponible. Por la dependencia de MLX, el despliegue está orientado a equipos Mac con chip de la serie M.
- No se documenta compatibilidad con GPU de consumo NVIDIA ni con CUDA.
- Opciones de despliegue: paquete `openglyph_ocr_ids` con interfaz de línea de comandos (`python -m openglyph_ocr_ids`) y API de Python (`load`, `read_line`, `read_page`, `atoms`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: en la prueba de página completa, 33 segundos y 16 segundos en dos mediciones para 22 líneas y 691 elementos. No se publica throughput por línea ni latencia de lectura individual.
- Dependencias de preprocesado: torch y torchvision solo para el tratamiento de imagen, necesarios para reproducir exactamente los resultados medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Capacidad IDS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenGlyph-OCR-IDS | OCR imagen-texto, ajuste fino | chino | Sí, con speller y segundas opciones | Apache 2.0 | Hugging Face, solo MLX |
| OpenGlyph-OCR-0 | OCR imagen-texto (modelo base) | chino | Parcial (referencias GlyphWiki) | no disponible en la información | Hugging Face, con versión transformers |
| Xiaomi-OCR-0 | OCR imagen-texto (referencia) | chino | No | no disponible en la información | no disponible en la información |

No se dispone de datos de parámetros, contexto ni benchmarks de otros modelos OCR de chino clásico en la información proporcionada, por lo que la comparación se limita a los tres sistemas evaluados en la model card.

## Limitaciones y advertencias

- Solo procesa chino; no se documenta soporte de otros idiomas.
- No lee materiales originales: inscripciones en hueso, bronce, bambú o seda, ni fotografías o calcos, quedan fuera de su alcance. Está diseñado para texto impreso en publicaciones académicas.
- El texto vertical y la escritura manual no se han evaluado. Las imágenes más altas que anchas se tratan como verticales y se leen sin IDS ni speller, solo con el comportamiento de OpenGlyph-OCR-0.
- La lectura de página completa no aprovecha las capacidades IDS ni el speller, porque estos localizan caracteres por posición dentro de una línea. Para obtener la representación completa hay que segmentar en líneas.
- Solo se ha probado la lectura de página completa en una única página de una columna y texto horizontal; no se han evaluado páginas a varias columnas, tablas ni texto vertical.
- La implementación depende de versiones muy concretas de mlx, mlx-vlm, transformers y tokenizers. Con otras versiones los resultados numéricos pueden diferir y no reproducirse exactamente.
- Solo existe versión MLX; no hay implementación PyTorch de este ajuste, lo que limita el despliegue a hardware Apple.
- Riesgo de alucinación en la generación de IDS: el modelo puede producir descomposiciones plausibles pero incorrectas para caracteres que no reconoce. El modo de segundas opciones mitiga parcialmente este riesgo, pero no lo elimina.
- La tasa de acierto en caracteres de bloques de extensión sigue siendo baja en términos absolutos (21/33 en fragmentos difíciles y 21/31 en líneas completas), por lo que la revisión humana sigue siendo necesaria en contextos críticos.
- La licencia Apache 2.0 permite uso comercial, pero la model card no detalla condiciones adicionales sobre los datos de entrenamiento ni sobre las fuentes utilizadas.
- El modelo se publicó con 0 descargas y 1 me gusta en el momento de la consulta, lo que indica una validación comunitaria todavía inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-IDS
- Modelo base: https://huggingface.co/OpenGlyph/OpenGlyph-OCR-0
- GlyphWiki (consulta de nombres de glifo): https://glyphwiki.org/wiki/
- No se han encontrado en la información proporcionada otros enlaces a artículos, repositorios o demostraciones.
