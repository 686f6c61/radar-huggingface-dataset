# saturngod/surya-ocr-2.5-shan

## Resumen

Surya OCR 2.5 — Shan es un ajuste fino del modelo base `datalab-to/surya-ocr-2.5` publicado por el usuario saturngod en Hugging Face, especializado en reconocimiento óptico de caracteres (OCR) del idioma shan (tai long, código ISO 639-3 `shn`), escrito en la variante shan del alfabeto birmano. El modelo resuelve el problema de lectura de texto shan: el modelo base original apenas reconoce este idioma, con un CER del 59 % en validación, mientras que este ajuste alcanza un **0,70 % de CER** en un conjunto de test de 180 imágenes, con un 80,6 % de reconocimiento exacto sin errores.

Técnicamente es un modelo visión-lenguaje de arquitectura tipo Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con unos 689 millones de parámetros (aproximadamente 0,7B) en pesos bfloat16, con un codificador de visión de 12 capas, tamaño de parche 16 y un modelo de lenguaje de 24 capas con atención híbrida (lineal y completa) y dimensión oculta 1024. Se entrenó en tres fases curriculares sobre un único Tesla T4 en Kaggle, a partir de datos sintéticos renderizados con fuentes y aumentados. Es relevante porque el shan es un idioma de bajos recursos digitales y este tipo de modelos especializados cubre un hueco real en la digitalización de documentos birmanos y shan.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 visión-lenguaje (`Qwen3_5ForConditionalGeneration`), híbrida de atención lineal y completa |
| Parámetros totales | 689.356.864 (~0,7B) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | shan (`shn`), alfabeto birmano variante shan |
| Licencia | `surya-ocr-license` (otra licencia personalizada, heredada del modelo base) |
| Formato de pesos | safetensors (`model.safetensors`, 1,4 GB en bfloat16) |

Detalles adicionales de arquitectura:

| Componente | Valor |
|---|---|
| Modelo de lenguaje | 24 capas, dimensión oculta 1024 |
| Codificador de visión | 12 capas, tamaño de parche 16 |
| Procesador | `Qwen3VLProcessor` |
| Versión de transformers | 5.17.0 (5.18+ rompe el tokenizador) |
| Tamaño del repo | 4,1 GB |
| Longitud máxima objetivo | 1024 tokens |

## Arquitectura y entrenamiento

El modelo parte de `datalab-to/surya-ocr-2.5`, un modelo visión-lenguaje de conversión imagen-texto especializado en OCR, sugiriendo que la salida es HTML. Ajustado con un único prompt (`"OCR this block image to HTML."`) que debe mantenerse sin cambios al inferir. El modelo de lenguaje combina capas de atención lineal y atención completa, y el entrenamiento congeló las capas bajas del codificador de visión, entrenando las 12 últimas.

El ajuste fino se realizó sobre un Tesla T4 en Kaggle en tres fases curriculares: fase 0 con el conjunto shan-ocr-v1 (194.587 imágenes sintéticas de Wikipedia shan); fase 1 añadiendo shan-ocr-v2 (144.615 imágenes de Wikipedia shan) con un 30 % de reproducción de v1; y fase 2 añadiendo shan-ocr-v3 (37.611 imágenes de Wikibooks shan) con 30 % de reproducción de v1 y v2. Optimizador AdamW de 8 bits, weight decay 0,01, gradiente máximo 1,0; learning rate de 1e-4 para el modelo de lenguaje y 3e-5 para el codificador de visión, escalado por 0,5 en la fase 1 y por 0,25 en la fase 2; warmup del 10 % de los pasos planificados de la fase y decaimiento coseno hasta el 10 %; batch size 8 × acumulación de gradiente 4 (efectivo 32); semilla 1234. La fase 2 se detuvo en el paso 339 de los 1.200 planeados.

## Capacidades

- OCR de texto shan (variante del alfabeto birmano) renderizado con fuentes tipográficas; salida con formato HTML (por ejemplo, párrafos en `<p>`).
- Reconocimiento de líneas de texto y bloques de varias líneas.
- Manejo de tres fuentes tipográficas evaluadas: Padauk, Pyidaungsu 2.5.3 y Noto Sans Myanmar.
- Funciona mejor en recortes de líneas o párrafos; para páginas completas requiere un paso previo de detección de líneas o bloques (con los modelos de detección o layout de Surya).
- Decodificación voraz recomendada (`do_sample=False`).

## Casos de uso

- **Digitalización de documentos shan:** pipelines de OCR para artículos de Wikipedia, Wikibooks y textos impresos en shan, usando el modelo sobre recortes de líneas o párrafos detectados previamente. Adecuado por su CER del 0,08 % en líneas de texto del conjunto de test.
- **Procesamiento por lotes de archivos shan con GPUs modestas:** el tamaño de ~0,7B parámetros en bfloat16 (1,4 GB de pesos) permite ejecutarlo en hardware como un Tesla T4, como se usó en el entrenamiento.
- **Extracción de texto estructurado a HTML:** el modelo devuelve HTML nativo, lo que simplifica integrar el texto extraído en pipelines de conversión a formato enriquecido o de etiquetado posterior.
- **Investigación en idiomas de bajos recursos:** base para validar metodologías de ajuste fino currícular con datos sintéticos sobre el idioma shan y comparar contra el modelo base original.
- **Conservación de patrimonio lingüístico:** OCR de publicaciones impresas en shan para su digitalización y búsqueda posterior, siempre que las imágenes sean escaneos de calidad y fuentes próximas a las entrenadas.
- **Aprendizaje de OCR asistido con modelos Surya:** encajar este modelo como motor de reconocimiento dentro del ecosistema Surya, encadenando detección de layout → recorte → reconocimiento con este modelo.

## Benchmarks y rendimiento

Todos los resultados provienen de 180 imágenes de test (60 de cada versión del conjunto: v1, v2 y v3), con líneas y bloques de texto, limpios y aumentados, en tres fuentes. Textos de artículos no usados en entrenamiento.

| Modelo | CER ↓ | WER ↓ | Exact match ↑ |
|---|---|---|---|
| Versión anterior (fase 1, paso 686) | 2,12 % | 13,50 % | 121 / 180 |
| **Este modelo (fase 2, paso 1339)** | **0,70 %** | **6,30 %** | **145 / 180** |

Desglose del modelo actual:

| Slice | n | CER (anterior) | CER (actual) | WER (actual) | Exact (actual) |
|---|---|---|---|---|---|
| Líneas de texto | 85 | 1,18 % | 0,08 % | 1,38 % | 83 |
| Bloques de texto (multilínea) | 95 | 2,24 % | 0,78 % | 6,98 % | 62 |
| Imágenes limpias | 91 | 1,35 % | 0,74 % | 6,37 % | 72 |
| Imágenes aumentadas | 89 | 2,88 % | 0,66 % | 6,24 % | 73 |
| Fuente Padauk | 60 | 2,43 % | 0,43 % | 6,59 % | 51 |
| Fuente Pyidaungsu 2.5.3 | 56 | 1,63 % | 0,54 % | 7,54 % | 40 |
| Fuente Noto Sans Myanmar | 64 | 2,31 % | 1,04 % | 5,02 % | 54 |
| Dataset shan-ocr-v1 | 60 | 1,53 % | 0,43 % | 4,99 % | 50 |
| Dataset shan-ocr-v2 | 60 | 2,18 % | 0,62 % | 3,68 % | 53 |
| Dataset shan-ocr-v3 (Wikibooks) | 60 | 2,59 % | 1,01 % | 10,79 % | 42 |

Validación (muestra separada de 150 imágenes): CER 2,30 %, WER 5,62 %, 136 / 150 exactos. La puntuación de validación de la versión anterior (0,55 % CER) no es comparable porque su muestra no incluía imágenes de shan-ocr-v3.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~1,4 GB de pesos en bfloat16; en la práctica debe contarse con más memoria para activaciones y contexto de hasta 1024 tokens, aunque el modelo cabe holgadamente en tarjetas de gama media.
- El autor lo entrenó en un único Tesla T4, lo que sugiere que la inferencia es viable en GPUs de gama media con al menos ~8-16 GB de VRAM; no hay datos de latencia ni throughput publicados.
- Caben en GPUs de consumo (RTX 3060, 4060, 4090) en bfloat16, dado el tamaño de ~0,7B parámetros.
- Despliegue: `transformers` (versión 5.17.0) con `AutoModelForImageTextToText`, `torch_dtype=torch.bfloat16` y `device_map="auto"` (requiere `accelerate`). No se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Precisión: el autor recomienda bfloat16 y decodificación voraz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CER en shan (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `saturngod/surya-ocr-2.5-shan` | ~0,7B | No disponible | 0,70 % | surya-ocr-license | Hugging Face (95 descargas, 2 likes) |
| Versión anterior de este ajuste (fase 1, paso 686) | ~0,7B | No disponible | 2,12 % | surya-ocr-license | No disponible como repo separado en la información |
| `datalab-to/surya-ocr-2.5` (base) | No disponible | No disponible | 59 % (validación) | surya-ocr-license | Hugging Face |

No se dispone de datos sobre otros modelos OCR especializados en shan en la información proporcionada.

## Limitaciones y advertencias

- Todo el entrenamiento y la evaluación se hicieron con datos sintéticos renderizados con fuentes y aumentados; los escaneos reales, fotos, escritura manual o fuentes poco habituales deben esperarse con mayores tasas de error.
- Los bloques multilínea son más difíciles que las líneas individuales: solo 62 de 95 bloques de test se reconocieron exactamente.
- La fase 2 se detuvo en el paso 339 de los 1.200 planeados; los resultados de validación no son comparables entre fases por cambios en la muestra.
- Requiere la versión exacta `transformers==5.17.0`: la 5.18+ rompe el tokenizador.
- El prompt de inferencia debe mantenerse tal cual (`"OCR this block image to HTML."`), ya que se ajustó con ese prompt concreto.
- La licencia `surya-ocr-license` es personalizada y heredada del modelo base; hay que revisar sus términos antes de uso comercial.
- Recomendado usar greedy decoding (`do_sample=False`); la salida es HTML y requiere postprocesado para texto plano.
- No hay información sobre sesgos, contexto máximo ni rendimiento en idiomas distintos del shan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saturngod/surya-ocr-2.5-shan
- Modelo base: https://huggingface.co/datalab-to/surya-ocr-2.5
- Licencia: https://huggingface.co/datalab-to/surya-ocr-2.5 (enlace de licencia indicado en la model card)
- Métricas de validación: `metrics.json` dentro del repositorio del modelo.
