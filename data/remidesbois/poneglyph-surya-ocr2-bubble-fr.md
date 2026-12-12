# Remidesbois/poneglyph-surya-ocr2-bubble-fr

## Resumen

Poneglyph Surya OCR 2 — French manga bubble OCR es un modelo de reconocimiento óptico de caracteres (OCR) especializado en transcribir el texto contenido en una única viñeta (bubble) de cómic o manga en francés. Lo desarrolla Remidesbois como parte de la familia Poneglyph, y consiste en un fine-tune de Surya OCR 2, que a su vez pertenece a la familia Qwen3.5 de modelos image-text-to-text. El modelo resuelve un problema muy concreto: dada una imagen recortada de una viñeta, devuelve su texto plano, sin detección de layout ni bounding boxes.

Con 665.701.440 parámetros totales y pesos nativos en BF16, es un modelo compacto orientado a producción de alto rendimiento en una tarea estrecha. Su relevancia radica en la precisión reportada: sobre 1691 viñetas de test reservadas (divididas por página), alcanza un CER de 0,465 %, un WER de 1,823 % y un 91,19 % de transcripción exacta, con una tasa de alucinación declarada del 0 % y sin ningún caso que agotara el límite de 256 tokens.

El modelo se distribuye con licencia openrail, soporta únicamente francés y incluye además una exportación ONNX/WebGPU para ejecución en navegador, aunque sin métricas publicadas propias para esa variante. Está pensado para integrarse en pipelines de digitalización de manga, traducción automática de cómics y accesibilidad, siempre que la detección y el recorte de viñetas se resuelvan con un paso previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (linear attention + full attention) de la familia Qwen3.5, `Qwen3_5ForConditionalGeneration` |
| Parametros totales | 665.701.440 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 posiciones máximas (M-RoPE intercalado, secciones 11/11/10) |
| Tipos de cuantizacion | no disponible (pesos nativos BF16; exportación ONNX/WebGPU incluida) |
| Idiomas soportados | francés (fr) |
| Licencia | openrail |
| Formato de pesos | safetensors (BF16) y ONNX |
| Vision encoder | 12 capas, hidden 768, 12 cabezas, patch 16, spatial merge 2, temporal patch 2, salida 1024 |
| Preprocesado de imagen | `Qwen2VLImageProcessor`, media/std 0,5, bicúbico, píxeles entre 65.536 y 1.048.576 |
| Precisión nativa | BF16 |
| SHA-256 de `model.safetensors` | `8fa50e74b2ae134e5a8f0269cee2f8a41cfd586096bb8891eb1f3bd676b1dca7` |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Surya OCR 2, cuyo checkpoint base se documenta como `datalab-to/surya-ocr-2`. La arquitectura combina un encoder visual de 12 capas (hidden 768, 12 cabezas, patch 16, spatial merge 2, temporal patch 2, dimensión de salida 1024) con un decoder de texto de 24 capas, hidden 1024, FFN 3584, vocabulario de 65.425 tokens y embeddings atados. El decoder usa un layout híbrido que intercala 3 capas de linear attention por cada capa de full attention (intervalo 4), con 8 cabezas de atención, 2 cabezas KV, dimensión de cabeza 256 y output gate; la linear attention emplea 16 cabezas de clave y 16 de valor de dimensión 128 con kernel de convolución 4. Incorpora M-RoPE intercalado con rotary parcial de 0,25 y theta 1e7, además de una capa MTP (multi-token prediction) declarada en la configuración.

El entrenamiento se realizó sobre anotaciones de viñetas francesas del dataset Poneglyph, con partición por página para evitar filtración entre train y test. El split de test contiene 1691 viñetas de 195 páginas. Los hiperparámetros, el hardware y el método exacto de fine-tuning no están registrados en la documentación publicada. La evaluación se hizo con Transformers en BF16 sobre CUDA, con prompt fijo en francés, decodificación greedy y `max_new_tokens` de 256.

## Capacidades

- Transcripción OCR de texto francés contenido en una única viñeta recortada de cómic o manga, devolviendo texto plano.
- Manejo de acentos franceses con CER del 0,38 % en el slice de 704 viñetas con acentos.
- Manejo de puntuación con CER del 0,42 % en 1630 viñetas con puntuación.
- Reconocimiento de texto onomatopéyico o estilizado con CER del 0,59 % en 566 viñetas de tipo onomatopeya.
- Transcripción de viñetas muy cortas: 98,52 % de exactitud en viñetas de 2 caracteres o menos y 94,10 % en viñetas de 5 caracteres o menos.
- Sin detección de layout ni bounding boxes: la entrada debe ser un recorte ya segmentado.
- Exportación ONNX/WebGPU para inferencia en navegador a partir de los mismos pesos.
- No se documentan capacidades de tool calling, agentes, visión general, audio ni modo de razonamiento extendido; el uso es estrictamente OCR de viñeta.

## Casos de uso

- Digitalización de manga y cómic francés: integrado tras un detector de viñetas, el modelo transcribe cada recorte con un CER inferior al 0,5 %, lo que permite generar guiones de texto alineados con las páginas escaneadas.
- Traducción automática de cómics: la salida de texto plano por viñeta se pasa directamente a un motor de traducción, manteniendo el orden de lectura y sin necesidad de postprocesar coordenadas.
- Accesibilidad para lectores con discapacidad visual: transcripción de viñetas a texto que puede enviarse a un sintetizador de voz, aprovechando la alta exactitud en viñetas cortas y con puntuación.
- Archivado y búsqueda de catálogos editoriales: indexación del texto de miles de páginas para búsqueda full-text sobre obras digitalizadas, con throughput de 21,07 viñetas por segundo en batch 32.
- Control de calidad editorial: comparación entre el texto OCR de una edición escaneada y el texto original del guion para detectar erratas o diferencias de maquetación.
- Aplicaciones web interactivas: la exportación ONNX/WebGPU permite ejecutar la transcripción en el navegador del usuario sin enviar imágenes a un servidor, útil para lectores de manga en línea con privacidad por diseño.
- Investigación en OCR de dominios estrechos: sirve como referencia de fine-tune sobre Surya OCR 2 para comparar estrategias de adaptación a un idioma y a un tipo de documento muy específico.

## Benchmarks y rendimiento

Resultados nativos en BF16 sobre 1691 viñetas de test (intervalos de confianza por bootstrap de clúster de página, 1000 iteraciones, 195 páginas):

| Metrica | Valor |
|---|---:|
| CER | 0,465 % (IC 95 %: 0,350–0,597 %) |
| WER | 1,823 % |
| Exact match | 91,19 % (IC 95 %: 89,37–92,72 %) |
| Levenshtein medio | 0,150 |
| CER p50 / p95 | 0 % / 3,70 % |
| Tasa de salida en blanco / multilínea / alucinación | 0 % / 0 % / 0 % |
| Casos que agotan los 256 tokens | 0 |
| Throughput (batch 32) | 21,07 viñetas/s, 701,5 tokens generados/s (80,3 s totales) |

Por longitud de referencia (caracteres):

| Longitud | Viñetas | CER | Exact match |
|---|---:|---:|---:|
| 1–3 | 223 | 0,64 % | 98,65 % |
| 4–8 | 190 | 3,51 % | 88,42 % |
| 9–20 | 289 | 0,75 % | 91,35 % |
| 21–40 | 427 | 0,48 % | 91,57 % |
| 41+ | 562 | 0,33 % | 88,79 % |

Por slices:

| Slice | Viñetas | CER | Exact match |
|---|---:|---:|---:|
| ≤ 5 caracteres | 288 | 3,95 % | 94,10 % |
| ≤ 2 caracteres | 135 | 0,99 % | 98,52 % |
| Con acentos | 704 | 0,38 % | 90,91 % |
| Con puntuación | 1630 | 0,42 % | 91,66 % |
| Tipo onomatopeya | 566 | 0,59 % | 88,69 % |

No hay cifra del checkpoint base Surya OCR 2 sobre este split, y el conjunto de test de 1691 viñetas difiere del de 1501 viñetas usado por las tarjetas de Falcon y del modelo de página de Surya, por lo que los números no son directamente comparables entre tarjetas. La exportación ONNX/WebGPU no tiene métricas publicadas propias.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 1,3–1,5 GB solo para pesos, más overhead de activaciones y del encoder visual; con batch 32 conviene reservar 4–8 GB.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos 8 GB de VRAM para batch pequeño; A100, H100, L40S o RTX 4090 para throughput alto en batch 32.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes, siempre que el entorno soporte Qwen3.5 en BF16.
- Opciones de despliegue: Transformers con soporte Qwen3.5 (`AutoModelForImageTextToText`), exportación ONNX/WebGPU para navegador; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: 21,07 viñetas/s y 701,5 tokens generados/s en batch 32 con BF16 y CUDA, según la evaluación publicada; no hay datos de latencia por viñeta individual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph Surya OCR 2 bubble FR (este) | 665,7 M | 262.144 posiciones | OCR de viñeta francesa | openrail | Hugging Face, ONNX/WebGPU |
| Poneglyph Falcon-OCR bubble FR | no disponible | no disponible | OCR de viñeta francesa | no disponible | Hugging Face |
| Poneglyph LightOnOCR-2 1B bubble FR | ~1 B (por nombre) | no disponible | OCR de viñeta francesa | no disponible | Hugging Face |
| Poneglyph Surya OCR 2 page FR | no disponible | no disponible | OCR de página completa con bounding boxes | no disponible | Hugging Face |

Los modelos de la familia Poneglyph comparten el mismo dominio de aplicación pero usan test splits distintos (1501 viñetas en Falcon y en el modelo de página frente a 1691 en este), de modo que sus métricas no son directamente comparables. No se dispone de datos de benchmarks cruzados entre ellos en la información publicada.

## Limitaciones y advertencias

- Solo procesa francés; no se documenta soporte multilingüe.
- Requiere un recorte previo de la viñeta: no realiza detección de layout ni devuelve bounding boxes, por lo que necesita un detector externo en pipelines de página completa.
- El prompt de evaluación está fijado en francés y la decodificación publicada es greedy con 256 tokens; desviarse de esa configuración puede alterar los resultados.
- El rendimiento cae en viñetas de 4 a 8 caracteres (CER 3,51 %, exact match 88,42 %) y en viñetas de 5 caracteres o menos (CER 3,95 %), el punto más débil del modelo.
- La exportación ONNX/WebGPU no tiene métricas publicadas; no debe asumirse que los resultados nativos se trasladen a esa variante.
- No hay cifra del checkpoint base sobre este split, así que no puede cuantificarse la mejora atribuible al fine-tune.
- Los hiperparámetros, el hardware y el método de entrenamiento no están publicados, lo que dificulta la reproducibilidad.
- Riesgo de alucinación declarado del 0 % en el test publicado, pero medido sobre un dominio estrecho; en viñetas fuera de distribución (otros idiomas, estilos gráficos atípicos, texto manuscrito) el riesgo no está caracterizado.
- Licencia openrail: conviene revisar sus condiciones antes de uso comercial, especialmente en lo relativo a redistribución de pesos derivados.
- El repo ocupa 9,3 GB, muy por encima del tamaño de los pesos BF16, debido a la exportación ONNX incluida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr
- Exportación ONNX: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr/tree/main/onnx
- Configuración: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr/blob/main/config.json
- Configuración del procesador: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr/blob/main/processor_config.json
- Protocolo de benchmark: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-bubble-fr/blob/main/benchmark_test.json
- Modelo de página completo: https://huggingface.co/Remidesbois/poneglyph-surya-ocr2-page-fr
- Poneglyph Falcon-OCR bubble FR: https://huggingface.co/Remidesbois/poneglyph-falcon-ocr-bubble-fr
- Poneglyph LightOnOCR-2 1B bubble FR: https://huggingface.co/Remidesbois/poneglyph-lightonocr2-1b-bubble-fr
- Poneglyph LightOnOCR-3 bubble FR: https://huggingface.co/Remidesbois/poneglyph-lightonocr3-bubble-fr
- Poneglyph Indra OCR bubble FR: https://huggingface.co/Remidesbois/poneglyph-indra-ocr-bubble-fr
- Checkpoint base Surya OCR 2: https://huggingface.co/datalab-to/surya-ocr-2
