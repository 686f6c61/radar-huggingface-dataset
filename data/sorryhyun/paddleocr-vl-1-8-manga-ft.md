# sorryhyun/paddleocr-vl-1.8-manga-ft

## Resumen

PaddleOCR-VL-1.8 manga crop reader es un ajuste fino del modelo PaddleOCR-VL-1.8 de PaddlePaddle, publicado por el usuario sorryhyun bajo licencia Apache 2.0. Se trata de un lector de texto especializado en recortes (crops) de manga, doujin y cómics japoneses, coreanos y chinos, entrenado para transcribir tanto el texto principal de los globos de diálogo como las onomatopeyas dibujadas a mano, verticales o diagonales, con corazones y kana pequeño. El modelo se distribuye fusionado (merged), de modo que `transformers` lo carga directamente sin necesidad de descargar el modelo base ni aplicar adaptadores PEFT.

La aportación principal frente al modelo base es la incorporación de 740 tokens propios en las filas libres del vocabulario del base (que mantiene sus 103.424 filas), incluyendo caracteres Hangul, kanji, kana y símbolos como `♡` o `💢` que el tokenizador original descomponía en tokens de bytes UTF-8. Además, el procesador reduce el suelo de píxeles (`min_pixels`) de 112.896 a 37.632 px, lo que rebaja el coste computacional de la torre visual a 241 tokens por recorte en el conjunto de test de Manga109, frente a los 634 del base.

El modelo es sucesor de `sorryhyun/paddleocr-vl-1.6-manga-lora` v8, manteniendo la misma tarea, recortes y etiquetas sobre la base 1.8, pero con un tercio de los píxeles por recorte y aproximadamente el doble de recortes por segundo. Está diseñado para emparejarse con un detector de texto externo, ya que opera a nivel de recorte y no de página completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con torre visual NaViT, proyector y 18 capas de decodificador ERNIE |
| Parametros totales | no disponible (repo de 1,8 GB en bf16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | japones (ja), coreano (ko), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16), cargable con transformers |
| Tamano del repo | 1,8 GB |
| Modelo base | PaddlePaddle/PaddleOCR-VL-1.8 |
| Tokens anadidos | 740 (431 Hangul, 268 kanji, 34 kana, 5 otros, mas `♡` y `💢`) |
| Suelo de pixeles | 37.632 px (`min_pixels`, `size.shortest_edge`) |
| Techo de pixeles | 1280 x 28 x 28 px (`longest_edge`) |
| Tokens de torre por recorte | 241 (Manga109 test) |

## Arquitectura y entrenamiento

El modelo parte de PaddleOCR-VL-1.8, una arquitectura multimodal compuesta por una torre visual NaViT, un proyector y 18 capas de decodificador ERNIE. El ajuste fino aplica una LoRA de rango 64 y alpha 128 sobre la torre visual NaViT y el proyector, mientras que las 18 capas del decodificador ERNIE se ajustan de forma completa. Todo ello se fusiona en un único directorio de modelo en bf16, sin archivos de pesos adicionales ni dependencia de PEFT.

La innovación técnica más destacable es la expansión del vocabulario: se añaden 740 tokens propios cuyas filas de embedding y `lm_head` ocupan las filas libres del vocabulario base (que conserva sus 103.424 filas). Estos tokens cubren los 738 caracteres que el tokenizador base escribía en tokens de bytes UTF-8 y que las etiquetas de entrenamiento contienen 20 veces o más, más `♡` y `💢`. El resultado es una reducción notable del número de tokens por texto: por ejemplo, `ふざけるな！` pasa de 9 a 5 tokens, `괜찮겠지?` de 11 a 5 y `ㅋㅋㅋ` de 9 a 3. Además, el procesador fija el suelo de píxeles en 37.632 px, el mismo con el que se entrenó, lo que reduce el coste de la torre visual. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, más allá de que se usaron recortes de manga con etiquetas normalizadas (NFKC, saltos de línea como `\n`, normalización de puntos suspensivos y guiones ondulados).

## Capacidades

- Lectura de texto principal en recortes de manga mediante el prompt `OCR:`, devolviendo una línea por columna impresa (de derecha a izquierda) o por fila, separadas por `\n`.
- Lectura de texto secundario mediante el prompt `OCR2:`: furigana, globos pequeños, onomatopeyas y textos auxiliares, en orden de lectura, o cadena vacía si no hay ninguno.
- Reconocimiento de onomatopeyas dibujadas a mano, verticales o diagonales, incluyendo corazones y kana pequeño.
- Soporte multilingüe para japonés, coreano y chino en el mismo modelo.
- Tokenización eficiente de caracteres Hangul, kanji, kana y símbolos gráficos gracias a los 740 tokens añadidos.
- Procesamiento por lotes con ordenación por área del recorte para optimizar el throughput.
- No se menciona soporte de tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Digitalización y traducción de manga: el modelo lee los recortes de globos de diálogo detectados por un detector de texto externo y devuelve el texto en japonés, coreano o chino listo para pasar por un pipeline de traducción automática.
- Extracción de onomatopeyas para edición de doujin: permite separar el texto principal (`OCR:`) del resto de texto del recorte (`OCR2:`), lo que facilita el trabajo de limpieza y rotulación en herramientas de scanlation.
- Catalogación de archivos de manga: procesamiento por lotes de miles de recortes con un throughput de hasta 98,8 recortes/s en el test de Manga109 (con cierre temprano de lotes), adecuado para indexar grandes colecciones.
- Reconocimiento de furigana para aprendizaje de japonés: el prompt `OCR2:` extrae la lectura de los caracteres principales, útil en aplicaciones de estudio de vocabulario y kanji.
- Análisis de cómics coreanos (manhwa) y chinos (manhua): el soporte nativo de Hangul y hanzi, junto con la tokenización eficiente, permite transcribir diálogos y efectos de sonido en estos idiomas.
- Integración en pipelines de OCR de documentos con layout complejo: al operar a nivel de recorte, puede combinarse con cualquier detector de texto (por ejemplo, DBNet o similares) para construir un sistema de OCR modular.
- Preprocesado para sistemas de texto a voz o audiolibros de manga: la salida estructurada en líneas facilita la síntesis de voz por globo de diálogo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente menciona métricas de throughput: el cierre temprano de lotes (StoppingCriteria) elevó la lectura del test de Manga109 de 84,5 a 98,8 recortes/s y cambió 2 de 5.117 lecturas. También se indica que el suelo de píxeles de 37.632 px reduce los tokens de torre por recorte a 241 frente a 634 del base en el test de Manga109.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo pesa 1,8 GB en bf16, por lo que se necesita al menos esa cantidad más el overhead de activaciones y del procesador de imagen.
- GPU recomendadas: no se especifican en la información disponible; por el tamaño del modelo, es probable que quepa en GPUs de consumo con suficiente VRAM, aunque no se confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor`, usando `attn_implementation="sdpa"` y `dtype=torch.bfloat16`. El ejemplo de la model card usa `model.generate` con `use_cache=True` (el `generation_config.json` del base desactiva la caché por defecto).
- Latencia y throughput: hasta 98,8 recortes/s en el test de Manga109 con cierre temprano de lotes y lotes de 64 recortes; 84,5 recortes/s sin cierre temprano. El modelo procesa 241 tokens de torre por recorte en lugar de 634.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| sorryhyun/paddleocr-vl-1.8-manga-ft | no disponible (1,8 GB bf16) | no disponible | ja, ko, zh | Apache 2.0 | Lector de recortes de manga, merged, 740 tokens añadidos, 37.632 px de suelo |
| sorryhyun/paddleocr-vl-1.6-manga-lora | no disponible | no disponible | ja, ko, zh | no disponible | Predecesor v8; misma tarea con el base 1.6, LoRA no fusionada, el triple de píxeles por recorte y la mitad de throughput |
| PaddlePaddle/PaddleOCR-VL-1.8 | no disponible | no disponible | multilingüe (no detallado) | no disponible | Modelo base general de OCR; el ajuste fino lo especializa en manga y reduce el coste visual |

## Limitaciones y advertencias

- El modelo lee recortes, no páginas completas: requiere emparejarse con un detector de texto externo para localizar las regiones de texto.
- Puede repetir un glifo sin detenerse en algunos recortes cortos, igual que el modelo base; se recomienda limitar la longitud de salida o añadir una guarda de repetición.
- El `generation_config.json` del base desactiva la caché de generación por defecto; es necesario pasar `use_cache=True` explícitamente.
- Los sesgos conocidos no se detallan en la información disponible; al entrenarse con recortes de manga, puede reflejar los estilos y convenciones de ese dominio.
- Riesgo de alucinación no cuantificado en la información disponible.
- La salida sigue reglas de normalización específicas (NFKC, `\n` entre líneas, normalización de puntos suspensivos y guiones ondulados), lo que puede requerir postprocesado para otros formatos.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base PaddleOCR-VL-1.8 por si impone restricciones adicionales.
- Solo se declaran los idiomas ja, ko y zh; no hay soporte declarado para otros idiomas.
- El modelo se publica como vista previa (`v1-preview`), lo que sugiere que puede haber cambios en versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Predecesor: https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora
- Imagen de ejemplo de la model card: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft/resolve/main/assets/ocr_main_sub.png
