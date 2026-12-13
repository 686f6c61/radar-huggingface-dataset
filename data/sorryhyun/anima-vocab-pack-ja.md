# sorryhyun/anima-vocab-pack-ja

## Resumen

Anima CJK vocab pack (ja) es un paquete de vocabulario para el modelo de generación de imágenes Anima, desarrollado por el usuario sorryhyun sobre el checkpoint base `circlestone-labs/Anima`. No se trata de un modelo generativo completo ni de un LoRA, sino de un conjunto de 69.559 filas de embeddings de texto adicionales que se anexan al codificador T5 del stack de Anima para permitir que el modelo represente y renderice texto japonés dentro de las imágenes generadas.

El problema que resuelve es concreto: Anima es capaz de dibujar glifos CJK, pero el tokenizador T5 del modelo no tiene identificadores para caracteres japoneses, de modo que una cadena entrecomillada como "はい" nunca llega a convertirse en una dirección utilizable dentro del prompt. Este pack añade filas de tokens en el lado T5, con identificadores a partir de 32128, que se activan únicamente cuando el prompt contiene caracteres CJK que T5 no puede deletrear. Todo lo demás tokeniza exactamente igual, de forma que los prompts en inglés son idénticos bit a bit con o sin el pack.

El pack está pensado para el renderizado de texto japonés en la imagen (bocadillos, carteles), no para usar japonés como etiquetas de contenido. Incluye variantes `jp_v1` (estable, por defecto en anima_lora) y `jp_v2_preview` (preview con 1.527 filas reentrenadas). El repositorio ocupa 3,0 GB y la licencia es la no comercial de Circlestone Labs.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Pack de vocabulario sobre Anima (DiT + adaptador LLM + codificadores T5 y Qwen3 congelados) |
| Parámetros totales | 69.559 filas de embedding extra (`ext_embed [69559, 1024]`, fp32); el resto del stack permanece congelado |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el pack se distribuye en fp32; no se documentan cuantizaciones) |
| Idiomas soportados | Japonés (renderizado); coreano y chino mapean a filas de etiquetas sin entrenamiento de renderizado |
| Licencia | circlestone-labs-non-commercial-license |
| Formato de pesos | `.safetensors` más sidecar `.json` (tokenización, segmentación y regla de enrutado) |

## Arquitectura y entrenamiento

El pack no modifica la arquitectura de Anima: el DiT, el adaptador LLM y ambos codificadores de texto permanecen intactos y congelados. Qwen3 lee la caption en bruto y proporciona las claves y valores del adaptador; el flujo de identificadores T5 actúa como query. Las únicas filas entrenables son las 69.559 filas adicionales de la tabla de embeddings del adaptador (`llm_adapter.embed`), anexadas después de las 32.128 filas originales, de modo que sus identificadores comienzan en 32128. El enrutado es selectivo: el inglés conserva sus identificadores originales y cada pieza japonesa se dirige a una fila del pack.

El entrenamiento utiliza la pérdida ordinaria de flow matching, de forma que el gradiente atraviesa el DiT y el adaptador congelados y aterriza únicamente en las filas nuevas. Las imágenes de entrenamiento son composiciones de escena con texto japonés en bocadillos, y la pérdida se pondera al alza dentro de la caja de texto. La variante `jp_v1` entrena 1.573 filas (81 hiragana, 82 katakana, 1.410 kanji) más 8 de puntuación procedentes de `preview51`. La variante `jp_v2_preview` reemplaza 1.527 filas (81 hiragana, 84 katakana, 1.349 kanji, 13 marcas), entrenadas una a una sobre la lectura de un OCR de imágenes generadas con cada fila; las 68 filas de kanji que `jp_v1` entrenó y esta variante no reentrenó se conservan tal cual. Las listas de glifos entrenados se publican en `<pack>_trained.json`.

## Capacidades

- Renderizado de texto japonés en la imagen: cadenas entrecomilladas dentro de una cláusula en inglés se dibujan como texto en el resultado (por ejemplo, `Text reads as "何言ってるの?"`).
- Soporte de hiragana, katakana, kanji y marcas de puntuación mediante filas de vocabulario dedicadas.
- Preservación exacta del comportamiento en inglés: los prompts sin CJK son bit a bit idénticos con o sin el pack.
- Compatibilidad con cualquier flujo que funcione sobre Anima base, incluido el entrenamiento de LoRA (por ejemplo, LoRA de ilustración japonesa con texto OCR en las captions).
- Mapeo de tramos en coreano y chino a filas de etiquetas (sin entrenamiento de renderizado).
- Integración en ComfyUI mediante el nodo `AnimaVocabPackLoader` `(MODEL, CLIP, vocab_pack) → (MODEL, CLIP)`.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un componente de acondicionamiento de texto para text-to-image.

## Casos de uso

- Generación de ilustraciones con bocadillos de diálogo en japonés: se escribe la frase entre comillas dentro de una cláusula en inglés y el pack enruta cada glifo a su fila, permitiendo escenas de manga o cómic con texto legible.
- Creación de carteles y rótulos en japonés: útil para mockups de señalética, portadas o material promocional donde el texto debe aparecer renderizado en la imagen y no como etiqueta semántica.
- Entrenamiento de LoRA de ilustración japonesa: al estar el DiT y el adaptador congelados, se puede entrenar un LoRA con captions que incluyan texto OCR y combinarlo con el pack sin romper el pipeline existente.
- Pruebas de tipografía y legibilidad en modelos de difusión: la variante `jp_v2_preview` permite medir la tasa de glifos correctos en palabras cortas de dos o tres caracteres (0,62 → 0,70 sobre 24 palabras, 16 imágenes cada una, modelo destilado de 4 pasos).
- Flujos de trabajo en ComfyUI para artistas que necesitan texto japonés sin salir del nodo: el cargador específico aplica el pack junto al modelo y el CLIP en una sola operación.
- Investigación sobre extensión de vocabularios en codificadores de texto congelados: el diseño de filas extra enrutadas selectivamente sirve como referencia para añadir otros alfabetos sin reentrenar el modelo completo.
- Producción de viñetas y webcomics con diálogo japonés en escenas controladas: adecuado cuando el texto es corto y se acepta revisión manual, dado que la variante preview puede duplicar algún glifo dentro de una palabra.

## Benchmarks y rendimiento

| Métrica | `jp_v1` (filas previas al pase de hiragana) | `jp_v2_preview` |
|---|---|---|
| Glifos correctos en posiciones consultadas (palabras cortas de 2-3 glifos, 24 palabras, 16 imágenes cada una, modelo destilado de 4 pasos) | 0,62 | 0,70 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; no aplican a un pack de vocabulario de text-to-image.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el pack; depende del checkpoint Anima completo sobre el que se aplica y de su cuantización.
- GPU recomendadas: no disponible en la información proporcionada; el requisito vendrá determinado por el modelo Anima base.
- Compatibilidad con GPU de consumo: no disponible; el repositorio ocupa 3,0 GB, pero el coste de inferencia lo marca el modelo base.
- Opciones de despliegue: ComfyUI con el nodo `AnimaVocabPackLoader` (versión ≥ 3.14.0) del repositorio ComfyUI-Anima_lora-Adapter, y la herramienta anima_lora. Un cargador LoRA convencional no puede cargar este pack.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anima-vocab-pack-ja (este) | Pack de vocabulario T5 para Anima | 69.559 filas de embedding extra | No disponible | No comercial (Circlestone Labs) | Hugging Face |
| Anima base (`circlestone-labs/Anima`) | Modelo text-to-image | No disponible | No disponible | No comercial (Circlestone Labs) | Hugging Face |
| LoRA de estilo o personaje para Anima | Adaptador de bajo rango | No disponible | No aplica | Según el autor | Hugging Face / ComfyUI |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El pack está entrenado solo para renderizado de texto japonés: usar japonés como etiquetas de contenido (`猫耳`, `銀髪`) no es el uso previsto; deben escribirse en inglés (`cat ears`, `silver hair`).
- La variante `jp_v2_preview` es inestable: un glifo dentro de una palabra puede dibujarse dos veces (`こんににちは`). Para flujos que dependan de un pack fijo se recomienda `jp_v1`.
- Coreano y chino solo mapean a filas de etiquetas; su renderizado no está entrenado.
- Un LoRA entrenado con `jp_v1` queda marcado con el digest de ese pack; al combinarlo con `jp_v2_preview`, sus captions japonesas encuentran filas distintas.
- Licencia no comercial de Circlestone Labs: el uso comercial requiere revisar los términos del enlace de licencia del modelo base.
- El pack no funciona con un cargador LoRA estándar; requiere el nodo y la versión mínima de ComfyUI indicados.
- Los archivos `.safetensors` y `.json` deben colocarse juntos y con el mismo nombre base.
- No se documentan sesgos específicos ni tasas de alucinación; al ser un componente de acondicionamiento, los riesgos de contenido dependen del modelo Anima subyacente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorryhyun/anima-vocab-pack-ja
- Modelo base: https://huggingface.co/circlestone-labs/Anima
- Licencia del modelo base: https://huggingface.co/circlestone-labs/Anima/blob/main/LICENSE.md
- Repositorio ComfyUI-Anima_lora-Adapter: https://github.com/sorryhyun/ComfyUI-Anima_lora-Adapter
- Artículo técnico "Waking Anima up to read Japanese": https://sorryhyunblog.vercel.app/posts/waking-anima-up-to-read-japanese
