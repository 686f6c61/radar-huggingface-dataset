# rroke/PaddleOCR-VL-1.8-manga-ft-GGUF

## Resumen

PaddleOCR-VL-1.8-manga-ft (GGUF) es una conversión a formato GGUF del modelo `sorryhyun/paddleocr-vl-1.8-manga-ft` (variante `v1-preview`), un ajuste fino de `PaddlePaddle/PaddleOCR-VL-1.8` orientado a la lectura de texto en viñetas de manga. El modelo está especializado en globos de diálogo, cajas de narración y onomatopeyas dibujadas en japonés, coreano y chino, con separación nativa entre texto principal (`OCR:`) y subtexto/furigana (`OCR2:`).

El ajuste fino introduce dos cambios técnicos relevantes respecto a la versión anterior `1.6-manga-v6`: reduce el suelo de píxeles de visión de 112.896 a 37.632 (aproximadamente un tercio de los tokens visuales por recorte) y añade 740 tokens dedicados a manga (corazones, símbolos como `💢`, kana, kanji y hangul frecuentes) en los slots de vocabulario `101316..102055`.

La conversión la publica el usuario `rroke` en tres ficheros GGUF: el decodificador de lenguaje en `Q8_0` (recomendado) y `BF16`, más el codificador visual NaViT y proyector en `BF16` (`mmproj`), listos para `llama.cpp` mediante `llama-server` o `llama-mtmd-cli`. El modelo es de tamaño reducido (466,7 M de parámetros) y está pensado para ejecutarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de lenguaje + torre de visión NaViT con proyector `paddleocr`) |
| Parametros totales | 466.654.208 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso emplea `-c 4096` |
| Tipos de cuantizacion | Q8_0, BF16 (el `mmproj` solo se distribuye en BF16) |
| Idiomas soportados | ja, ko, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo combina un decodificador de lenguaje de tipo transformer con una torre de visión NaViT y un proyector (`clip.projector_type = paddleocr`). La conversión GGUF preserva metadatos clave: el suelo de resolución visual `clip.vision.image_min_pixels = 37632` y el techo `clip.vision.image_max_pixels = 1003520`, además de los 740 tokens de manga añadidos con tipo `USER_DEFINED` dentro de un vocabulario de 103.424 entradas.

El ajuste fino upstream fue entrenado por `sorryhyun` sobre las anotaciones de Manga109-s y COO (Comic Onomatopoeia), más recortes de páginas traducidas por fans. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La innovación principal es la reducción del coste visual por recorte y la ampliación del vocabulario con símbolos y caracteres propios del manga. La normalización de salida aplicada en los objetivos de entrenamiento incluye NFKC Unicode, colapso de puntos medios a `…`, unificación de guiones ondulados y de prolongación, y preservación separada de corazones relleno (`♥`) y contorno (`♡`).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) a nivel de recorte de viñeta o globo de diálogo.
- Separación entre texto principal (`OCR:`) y subtexto/furigana (`OCR2:`).
- Lectura de onomatopeyas dibujadas y efectos de sonido.
- Soporte multilingüe en japonés, coreano y chino.
- Salida con saltos de línea entre columnas verticales o filas horizontales.
- Normalización de salida (puntos medios, guiones, corazones, símbolos).
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización y traducción de manga: el modelo lee recortes de globos y devuelve el texto principal por separado del furigana, lo que facilita pipelines de traducción asistida que necesitan distinguir ambos niveles.
- Catalogación de doujinshi y archivos de fans: permite extraer texto de viñetas de forma automatizada para indexación y búsqueda, con soporte de japonés, coreano y chino.
- Preservación de onomatopeyas: al reconocer efectos de sonido dibujados, resulta útil para ediciones que quieren conservar o traducir el SFX original.
- Lectura accesible: integrado con un detector de globos, puede convertir viñetas en texto plano para lectores con discapacidad visual o para síntesis de voz.
- Análisis académico de corpus de manga: la separación `OCR:`/`OCR2:` y la normalización de salida permiten generar transcripciones consistentes para estudios lingüísticos.
- Despliegue en hardware modesto: con 466,7 M de parámetros y cuantización Q8_0, puede ejecutarse en `llama-server` sobre GPU de consumo para tareas de OCR por lotes.
- Preprocesado en pipelines de visión: sirve como etapa de extracción de texto antes de un modelo mayor de traducción o resumen.

## Benchmarks y rendimiento

La model card reporta una prueba interna sobre 93 recortes de globos reales mediante `llama-server` con CUDA:

| Metrica | Resultado |
|---|---|
| Coincidencia Q8_0 vs BF16 | 93/93 (100%) |
| Reduccion de tamano de descarga (Q8_0 vs BF16) | 417 MiB |
| Reduccion de VRAM (Q8_0 vs BF16) | ~324 MiB |
| Aceleracion de inferencia vs 1.6-manga-v6 | ~1,69x |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el decodificador Q8_0 ocupa 498.309.152 bytes y el `mmproj` BF16 881.769.760 bytes; en total, en torno a 1,4 GB de pesos, más overhead de contexto y activaciones.
- GPU recomendadas: cualquier GPU con al menos ~2-3 GB de VRAM libre; el ejemplo de uso emplea `-ngl 99 --mmproj-offload` con CUDA.
- Cabe en GPU de consumo: sí, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050 o superiores) siempre que se reserve VRAM para el contexto.
- Opciones de despliegue: `llama.cpp` mediante `llama-server` (API compatible con OpenAI) o `llama-mtmd-cli`.
- Latencia y throughput: no se publican cifras absolutas; solo la aceleración relativa de ~1,69x frente a `1.6-manga-v6`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| PaddleOCR-VL-1.8-manga-ft (GGUF) | 466,7 M | no disponible | ja, ko, zh | Apache 2.0 | GGUF |
| PaddleOCR-VL-1.8 (base) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors |
| PaddleOCR-VL-1.6-manga-v6 | no disponible | no disponible | ja, ko, zh | no disponible | no disponible |

El modelo se posiciona como una variante especializada y cuantizada del OCR multimodal de PaddlePaddle, con menor coste visual por recorte y vocabulario ampliado frente a la versión 1.6. No se dispone de datos de benchmarks comparativos con otros modelos de OCR de manga en la información proporcionada.

## Limitaciones y advertencias

- Entrenado para recortes ajustados de texto o globos (con ~4 px de margen), no para páginas completas de manga; requiere emparejarlo con un detector de globos.
- Puede repetir caracteres en recortes cortos o ambiguos; se recomienda acotar `max_tokens` (96-128) y aplicar una guarda de repetición en el cliente.
- Solo cubre japonés, coreano y chino; no se documenta soporte de otros idiomas.
- Los datos de entrenamiento incluyen recortes de páginas traducidas por fans y las condiciones de Manga109-s prohíben la redistribución de imágenes del dataset; el repositorio no incluye imágenes de entrenamiento.
- Riesgo de alucinación y de errores en glifos poco frecuentes u onomatopeyas estilizadas no vistas en entrenamiento.
- No se documentan sesgos específicos, pero al derivar de un corpus de manga pueden aparecer sesgos propios del material original.
- La licencia Apache 2.0 permite uso comercial de los pesos, pero la atribución de datos de entrenamiento debe respetarse según los términos de Manga109-s y COO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rroke/PaddleOCR-VL-1.8-manga-ft-GGUF
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Ajuste fino upstream: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de Manga109-v2026 citado en la model card: no disponible como enlace directo en la informacion proporcionada.
