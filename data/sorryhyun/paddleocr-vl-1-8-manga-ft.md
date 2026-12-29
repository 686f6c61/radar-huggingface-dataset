# sorryhyun/paddleocr-vl-1.8-manga-ft

## Resumen

`sorryhyun/paddleocr-vl-1.8-manga-ft` es un modelo de OCR especializado en texto de manga, desarrollado por el usuario sorryhyun como fine-tuning de `PaddlePaddle/PaddleOCR-VL-1.8`. Resuelve un problema concreto: leer recortes (crops) de viñetas japonesas, coreanas y chinas —incluyendo texto vertical, onomatopeyas y furigana— con recortes cuatro veces más pequeños que los que necesita el modelo base, lo que reduce considerablemente el coste de preprocesado y acelera el pipeline de lectura.

El modelo se distribuye ya fusionado (merged) en formato `safetensors`, listo para cargarse directamente con `transformers` sin descargar el modelo base ni usar `peft`. Su interfaz se basa en dos prompts (`OCR:` para el texto principal y `OCR2:` para el texto secundario) y devuelve el furigana incrustado en etiquetas `<rt>…</rt>`. La versión actual es `v1.3`, con 818 M de parámetros tras podar el 20 % de las unidades MLP de cada capa, y se publica con licencia Apache 2.0.

Es relevante ahora porque el volumen de material doujin y manga digitalizado en japonés, chino y coreano sigue creciendo, y los pipelines de traducción y digitalización necesitan lectores que funcionen a escala de crop (no de página completa) y que respeten la estructura tipográfica japonesa (ruby, verticalidad, onomatopeyas), algo que el modelo base no cubre por sí solo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer multimodal (base `PaddlePaddle/PaddleOCR-VL-1.8`, fine-tuning de la tarea `OCR:`) |
| Parametros totales | 818 M (v1.1/v1.3, tras podar un 20 % de las unidades MLP por capa); 959 M antes de la poda |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el código de ejemplo usa `torch.bfloat16` |
| Idiomas soportados | japonés (`ja`), coreano (`ko`), chino (`zh`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (merged, con carpetas por versión; repo total 8,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `PaddlePaddle/PaddleOCR-VL-1.8` y aplica fine-tuning sobre su tarea `OCR:`. Según la model card, se entrenó sobre recortes de texto de manga con etiquetas normalizadas (NFKC, saltos de línea conservados como `\n`, agrupación de furigana según lo impreso) y un procedimiento de normalización documentado en la sección "Normalization". La versión `v1.1` poda un 20 % de las unidades MLP de cada capa, reduciendo el modelo de 959 M a 818 M de parámetros.

El entrenamiento trabaja a un suelo de resolución de 28.224 píxeles, un cuarto del mínimo de 112.896 píxeles del modelo base, y añade 1.053 tokens nuevos al tokenizador en total (311 en v1.2), incluyendo `<rt>`, `</rt>`, `♡`, `💢` y caracteres que el tokenizador base descompone en bytes UTF-8 (por ejemplo, `괜찮겠지?` pasa de 11 a 5 tokens). En `v1.3` se incorporaron más textos de doujinshi japoneses y coreanos, con mejoras concretas en dakuten sobre kana que no los admiten (46 de 56 líneas en doujin, frente a 21 de v1.2). No hay información pública sobre el número de tokens de entrenamiento ni sobre si se empleó RLHF o DPO.

## Capacidades

- OCR de texto principal en recortes de manga, con soporte de texto vertical (columnas de derecha a izquierda) y horizontal.
- Lectura de furigana/furigana incrustado en etiquetas `<rt>…</rt>` tras cada secuencia de kanji, con agrupación según lo impreso y kana estándar en pequeño (`一緒<rt>いっしょ</rt>`).
- Modo `OCR2:` para texto secundario: bocadillos más pequeños, onomatopeyas (SFX), anotaciones al margen y texto auxiliar; devuelve cadena vacía si no hay texto.
- Soporte multilingüe: japonés (con y sin furigana), coreano y chino.
- Salida multlínea con `\n` entre líneas.
- Compatible con `AutoModelForImageTextToText` y `AutoProcessor` de `transformers`.
- Recomendación de `use_cache=True` (el `generation_config.json` del modelo base lo desactiva por defecto).
- Batching de recortes con `images_kwargs={"size": ...}` y `padding_side="left"`.

## Casos de uso

- Digitalización de colecciones doujin y manga: detectar cajas con un detector de texto y pasar cada crop por `OCR:` y `OCR2:` para extraer diálogo y onomatopeyas, devolviendo texto estructurado listo para traducción o indexación.
- Traducción automática de manga: el lector preserva el furigana y la separación de líneas, lo que permite alimentar un traductor japonés→español o japonés→inglés con el texto principal limpio (`re.sub(r"<rt>.*?</rt>", "", text)`) y conservar el furigana como metadato.
- Procesado de onomatopeyas y texto vertical: `OCR2:` cubre SFX y texto auxiliar que los OCR genéricos suelen ignorar o desordenar, útil en apps de lectura con recreación tipográfica.
- Pipeline de extracción a escala: con un suelo de 28.224 píxeles por crop (cuatro veces menos que el base), es viable procesar miles de páginas en un servidor con una GPU consumer o media, manteniendo latencia baja (84,5→98,8 crops/s en Manga109 con la estrategia de batching descrita).
- Lectura de furigana para estudios lingüísticos o anotación de corpus: la salida con `<rt>` permite extraer alineaciones kanji–lectura de forma directa.
- Integración en herramientas de lectura como `anime_tools`: la model card menciona que esta librería ya usa el lector; útil como ejemplo de integración de detección + reconocimiento en un editor de manga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card sí aporta dos métricas internas del propio autor, no comparables con benchmarks estándar:
- Velocidad en Manga109 (lectura de test): 84,5 crops/s con batching estándar, 98,8 crops/s aplicando `StoppingCriteria` (cerrar el batch cuando queden ≤4 filas escribiendo y reintentarlas juntas). Ese cambio alteró 2 de 5.117 lecturas.
- Dakuten en kana sin dakuten en doujin: 46/56 líneas en v1.3 frente a 21 en v1.2.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 818 M de parámetros en `bfloat16`, el peso ronda ~1,6 GB, más overhead de activaciones y KV-cache; el ejemplo de la model card usa `batch_size=64` en una sola GPU CUDA.
- GPU recomendadas: no se especifican; por tamaño encaja en RTX 3090/4090, A10, L4, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con ≥8 GB de VRAM para inferencia por lotes pequeños o medianos.
- Opciones de despliegue: `transformers` (`AutoModelForImageTextToText`, `AutoProcessor`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~84–99 crops/s en Manga109 (según batching), con `max_new_tokens=96` y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sorryhyun/paddleocr-vl-1.8-manga-ft` (v1.3) | 818 M (podado) | no disponible | 98,8 crops/s en Manga109; 46/56 dakuten doujin | Apache 2.0 | HF (repo 8,6 GB) |
| `PaddlePaddle/PaddleOCR-VL-1.8` (base) | no disponible | no disponible | modelo base; requiere crops 4× mayores | no disponible | HF |
| `sorryhyun/paddleocr-vl-1.6-manga-lora` (v8) | no disponible | no disponible | predecesor; mismo task y labels sobre 1.6 | no disponible | HF (LoRA) |

No se han identificado en la información disponible otros modelos comparables de OCR de manga con furigana y onomatopeyas; los datos de parámetros y contexto del modelo base y del predecesor no están en la ficha.

## Limitaciones y advertencias

- Sesgos: entrenado sobre material doujin y manga japonés/coreano; su cobertura de estilos tipográficos fuera de ese dominio no está documentada.
- Alucinación y repetición: la model card advierte de que, como el modelo base, puede repetir un glifo sin detenerse en algunos recortes cortos; recomienda limitar `max_new_tokens` o añadir un guard de repetición.
- Idiomas: solo japonés, coreano y chino; no hay soporte documentado para español ni otros idiomas.
- Restricción de licencia: Apache 2.0, uso comercial permitido; sin embargo, el material de entrenamiento y el base pueden tener condiciones propias que conviene revisar antes de uso comercial.
- Advertencia operativa: el `generation_config.json` del modelo base desactiva la caché; si no se pasa `use_cache=True`, la inferencia será innecesariamente lenta.
- Normalización: las salidas siguen reglas NFKC y de agrupación de furigana documentadas; consumidores que esperen otro formato deben aplicar limpieza (`re.sub(r"<rt>.*?</rt>", "", text)`).
- Al recibir un crop sin furigana, no se inventa etiqueta `<rt>`; el markup solo aparece si está impreso.
- No se documenta un detector de texto incluido en el repo: es un lector a nivel de crop y debe emparejarse con uno (la sección "Detection" de la model card no está incluida en la información disponible).
- No se proporcionan benchmarks exhaustivos ni métricas de calidad comparadas con modelos estándar (MMLU, CER, WER).

## Enlaces

- Hugging Face: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- Predecesor (LoRA): https://huggingface.co/sorryhyun/paddleocr-vl-1.6-manga-lora
- Imagen de ejemplo de la model card: https://huggingface.co/sorryhyun/paddleocr-vl-1.8-manga-ft/resolve/main/assets/ocr_main_sub.png
