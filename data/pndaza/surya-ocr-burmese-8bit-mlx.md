# pndaza/surya-ocr-burmese-8bit-MLX

## Resumen

surya-ocr-burmese-8bit-MLX es un ajuste fino (fine-tune) del modelo de OCR documental datalab-to/surya-ocr-2, especializado en birmano (myanmar) y en textos pali con glosa birmana (nissaya), el estilo que domina la impresión religiosa birmana. Lo desarrolla el usuario pndaza y se distribuye en formato MLX de 8 bits, pensado para servir en hardware Apple Silicon mediante la librería mlx-vlm. El modelo resuelve el problema de que el surya-ocr-2 original, entrenado mayoritariamente con escrituras latinas, degrada su precisión sobre escritura birmana: el ajuste reduce la tasa de error por carácter (CER) de en torno al 1,9-2,9 % a aproximadamente 0,2-0,5 % sobre un libro no visto.

La arquitectura subyacente es la del modelo base surya-ocr-2, con pipeline image-text-to-text, y el repositorio declara 665.701.440 parámetros reales según los safetensors (unos 666 millones). El modelo emite OCR de página completa en el formato `high_accuracy_bbox` de surya: HTML con un `div` por bloque, cada uno con atributos `data-label` y `data-bbox` en coordenadas normalizadas de 0 a 1000, además de tablas como HTML nativo `<table>` y soporte de maquetación multicolumna.

Es relevante ahora porque cubre un hueco poco atendido (OCR de calidad para birmano y pali en ediciones impresas) y porque ofrece una versión 8-bit que, según el autor, mantiene el CER idéntico al bf16 con una decodificación aproximadamente un 50 % más rápida, con el adaptador LoRA ya fusionado en los pesos. Existe además una variante GGUF para llama.cpp publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base surya-ocr-2, pipeline image-text-to-text; tag de arquitectura qwen3_5) |
| Parametros totales | 665.701.440 (~666 M) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el autor referencia bf16 como referencia de precisión |
| Idiomas soportados | birmano (my) y pali (pi) |
| Licencia | openrail (hereda OpenRAIL-M modificada de surya) |
| Formato de pesos | safetensors (MLX, 8-bit), con adaptador LoRA de ~53 MB en el subdirectorio adapter/ |

## Arquitectura y entrenamiento

El modelo parte de datalab-to/surya-ocr-2 (Datalab) y se ajusta mediante LoRA, que en esta versión 8-bit aparece ya fusionado en los pesos. La arquitectura concreta del backbone no se detalla en la información disponible; la model card solo declara el pipeline image-text-to-text y la librería MLX, y los tags de Hugging Face incluyen `qwen3_5`. El modelo procesa una imagen de página y genera HTML estructurado bloque a bloque, con etiquetas y cajas delimitadoras normalizadas, e incluye tablas como HTML nativo.

El entrenamiento se apoya en tres fuentes: libros birmanos escaneados reales con revisión manual de la verdad de referencia (sermones, textos pali y glosas nissaya), el conjunto freococo/myanmar_complex_document_layouts con maquetaciones complejas convertidas automáticamente, y un corpus sintético propio de páginas renderizadas (prosa, tablas, revistas) con ocho fuentes birmanas y degradación de escaneo simulada. El autor documenta una actualización del 7 de diciembre de 2026 que reentrena el modelo para corregir regresiones de maquetación de la primera versión: las páginas multicolumna colapsaban en bloques de ancho completo y las tablas podían degenerar en líneas repetidas; ahora las columnas se delimitan correctamente y las tablas emiten `<table>` con todas sus filas y celdas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- OCR de página completa en birmano, con salida HTML estructurada en formato `high_accuracy_bbox` (un `div` por bloque con `data-label` y `data-bbox` en coordenadas normalizadas 0-1000).
- Reconocimiento de texto pali y de glosas nissaya (pali con glosa birmana), el estilo dominante en la impresión religiosa birmana.
- Extracción de tablas como HTML nativo `<table>`, con filas y celdas estructuradas.
- Manejo de maquetaciones multicolumna y de revistas, con delimitación correcta de columnas tras el reentrenamiento.
- Salida determinista recomendada con temperatura 0.0 y hasta 4096 tokens por página.
- Capacidad conversacional e image-text-to-text según el pipeline declarado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio o visión general más allá del OCR documental: no disponibles.

## Casos de uso

- Digitalización de fondos bibliográficos birmanos: el modelo convierte páginas escaneadas de libros en HTML estructurado con bloques y coordenadas, lo que permite reconstruir el orden de lectura y las regiones de cada página en pipelines de preservación digital.
- OCR de textos religiosos pali y nissaya: al estar entrenado específicamente sobre sermones, textos pali y glosas nissaya con verdad de referencia revisada manualmente, es adecuado para digitalizar ediciones religiosas birmanas que los modelos genéricos transcriben con errores frecuentes.
- Extracción de tablas de documentos birmanos: la salida `<table>` nativa permite alimentar bases de datos o hojas de cálculo a partir de tablas impresas, evitando postprocesado de líneas degeneradas.
- Procesamiento de revistas y publicaciones multicolumna: el reentrenamiento corrige el colapso de columnas, de modo que el modelo sirve para maquetaciones complejas con bloques paralelos.
- Archivística y búsqueda full-text: al generar bloques etiquetados y con cajas, se puede indexar el texto por región y construir buscadores sobre colecciones escaneadas sin reescaneo.
- Despliegue local en Mac para investigación: con mlx-vlm y un servidor local en el puerto indicado, un investigador puede ejecutar OCR sobre lotes de páginas en un Apple Silicon sin depender de servicios en la nube, con un rendimiento declarado de unos 260 tokens/s y unos 6,5 s por página densa.
- Prototipado de pipelines documentales: la existencia de una variante GGUF para llama.cpp permite integrar el modelo en entornos no Apple y comparar resultados con la versión MLX.

## Benchmarks y rendimiento

El autor publica una única métrica, la tasa de error por carácter (CER) en decodificación greedy con 4096 tokens, sobre un libro birmano no visto (split de test del repositorio de datos de entrenamiento):

| Modelo | CER |
|---|---|
| surya-ocr-2 original | ~1,9-2,9 % |
| surya-ocr-burmese-8bit | ~0,2-0,5 % |

Rendimiento declarado: aproximadamente 260 tokens/s de decodificación en Apple Silicon de la serie M y unos 6,5 s por página densa de extremo a extremo. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 1,7 GB y los pesos son de 8 bits sobre ~666 M de parámetros, por lo que la huella de memoria es reducida y apta para equipos de consumo.
- GPU recomendadas: el formato MLX está orientado a Apple Silicon (serie M); no se documentan requisitos para GPU NVIDIA.
- Cabe en GPU de consumo: sí, por tamaño y cuantización; en el ecosistema Apple se ejecuta en memoria unificada de equipos M-series.
- Opciones de despliegue: mlx-vlm (versión 0.6 o superior) con `python -m mlx_vlm.server`; para llama.cpp existe la variante GGUF en pndaza/surya-ocr-burmese-8bit-GGUF.
- Latencia y throughput: ~260 tokens/s de decodificación y ~6,5 s por página densa completa en M-series, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (birmano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| surya-ocr-burmese-8bit-MLX | ~666 M | no disponible | ~0,2-0,5 % | OpenRAIL-M modificada | MLX 8-bit y GGUF |
| surya-ocr-2 (base) | no disponible | no disponible | ~1,9-2,9 % | OpenRAIL-M modificada | safetensors originales |
| surya-ocr-burmese-8bit-GGUF | ~666 M (mismo ajuste) | no disponible | mismo ajuste | OpenRAIL-M modificada | GGUF para llama.cpp |

La comparación con otros modelos de OCR multilingüe de la misma categoría no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el ajuste está centrado en birmano y pali; su comportamiento fuera de esos idiomas no está documentado y probablemente herede el sesgo del corpus de entrenamiento hacia materiales religiosos y libros escaneados.
- Riesgo de alucinación: como modelo generativo de OCR, puede producir texto plausible no presente en la imagen, especialmente en tablas y maquetaciones complejas; la primera versión ya mostró degeneración en tablas, corregida en el reentrenamiento del 7 de diciembre de 2026.
- Limitaciones de contexto o idioma: la longitud de contexto no se declara; el autor recomienda 4096 tokens por página, lo que puede ser insuficiente para páginas muy densas.
- Restricciones de licencia: hereda la OpenRAIL-M modificada de surya; es libre para investigación, uso personal y pequeñas startups, pero el uso comercial más amplio requiere una licencia de Datalab.
- Caveat de producción: si se descargó la versión inicial del 25 de noviembre de 2026, hay que volver a descargar los pesos para obtener las correcciones de maquetación; además, el despliegue MLX requiere mlx-vlm 0.6 o superior.
- El adaptador LoRA de ~53 MB en el subdirectorio adapter/ solo es necesario para continuar el entrenamiento sobre el modelo base, no para la inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pndaza/surya-ocr-burmese-8bit-MLX
- Variante GGUF: https://huggingface.co/pndaza/surya-ocr-burmese-8bit-GGUF
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2
- Dataset de libros birmanos: https://huggingface.co/datasets/pndaza/surya-ocr-burmese-books
- Dataset de maquetaciones complejas: https://huggingface.co/datasets/freococo/myanmar_complex_document_layouts
