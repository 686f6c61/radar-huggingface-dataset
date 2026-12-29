# saturngod/surya-ocr-2.5-shan

## Resumen
Surya OCR 2.5 — Shan es un modelo de visión-lenguaje ajustado (fine-tuned) para el reconocimiento óptico de caracteres del idioma shan (tai long, código ISO 639-3 `shn`), escrito en la variante shan del alfabeto birmano. Lo publica el usuario saturngod en Hugging Face como derivado de `datalab-to/surya-ocr-2.5`, un modelo de arquitectura tipo Qwen3.5 (`Qwen3_5ForConditionalGeneration`) con unos 689 millones de parámetros y pesos en bfloat16.

El problema que resuelve es concreto: el modelo base apenas reconoce texto en shan, y este ajuste lo lleva a una tasa de error de caracteres (CER) del 0,39% y de palabras (WER) del 5,19% sobre 180 imágenes de prueba no vistas durante el entrenamiento, con acierto exacto en 155 de esas 180 imágenes. Es relevante porque el shan es un idioma de bajos recursos con poca cobertura en herramientas OCR comerciales, y este modelo ofrece una alternativa abierta entrenada sobre datos sintéticos derivados de Wikipedia y Wikibooks en shan.

La ficha se centra en su uso como OCR de una sola imagen a texto, en un contexto donde la longitud de contexto del modelo no está documentada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language transformer tipo Qwen3.5 (`Qwen3_5ForConditionalGeneration`); modelo de lenguaje de 24 capas con atención híbrida (lineal y completa), hidden size 1024; encoder de visión de 12 capas, patch size 16 |
| Parametros totales | 689.356.864 (~0,7B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16); cuantizaciones derivadas (GGUF, 8-bit, 4-bit) no documentadas |
| Idiomas soportados | Shan (`shn`) |
| Licencia | `surya-ocr-license` (licencia "other"; enlace a `https://huggingface.co/datalab-to/surya-ocr-2.5`) |
| Formato de pesos | safetensors (`model.safetensors`, 1,4 GB) |
| Procesador | `Qwen3VLProcessor` |
| Tamaño del repositorio | 5,5 GB |
| Biblioteca | transformers (entrenado con `transformers==5.17.0`; se advierte que 5.18+ rompe el tokenizador) |

## Arquitectura y entrenamiento
El modelo parte de `datalab-to/surya-ocr-2.5`, una arquitectura de visión y lenguaje de estilo Qwen3.5 con un encoder de visión de 12 capas (patch size 16) y un modelo de lenguaje de 24 capas que alterna atención lineal y atención completa, con tamaño oculto de 1024. El ajuste se realizó en una única GPU Tesla T4 en Kaggle, en tres etapas de currículo con datos sintéticos generados a partir de texto shan:

- Etapa 0: `shan-ocr-v1` (Wikipedia en shan, 194.587 imágenes), pasos 0 a 347.
- Etapa 1: `shan-ocr-v2` (144.615 imágenes) más un 30% de replay de v1, pasos 347 a 1000.
- Etapa 2: `shan-ocr-v3` (Wikibooks en shan, 37.611 imágenes) más un 30% de replay de v1 y v2, pasos 1000 a 1659 (de un plan de 1200).

Hiperparámetros clave: AdamW de 8 bits, weight decay 0,01, max grad norm 1,0, learning rate 1e-4 para el modelo de lenguaje y 3e-5 para el encoder de visión (solo se entrenan las últimas 12 capas de visión), escalado por 0,5 en la etapa 1 y 0,25 en la etapa 2, warmup del 10% de los pasos planificados (máximo 300) y decaimiento coseno hasta el 10% del LR pico, batch efectivo de 32 (8 × 4 de acumulación), longitud máxima de objetivo de 1024 tokens y gradient checkpointing activado. Semilla 1234.

No se menciona en la información disponible el uso de RLHF ni de DPO. No se documenta una innovación técnica adicional más allá del ajuste sobre el modelo base.

## Capacidades
- Reconocimiento óptico de caracteres (OCR) sobre texto impreso en shan, en variante shan del alfabeto birmano.
- Generación de texto a partir de imagen (pipeline `image-text-to-text`).
- Transcripción de líneas individuales y de bloques de varias líneas.
- Manejo de tres fuentes tipográficas: Padauk, Pyidaungsu 2.5.3 y Noto Sans Myanmar, así como de imágenes limpias y aumentadas.
- Salida mantenida como texto, con capacidad conversacional según las etiquetas del Hub.
- No se documentan capacidades de tool calling, function calling, uso como agente, razonamiento multi-paso, matemáticas, visión genérica (más allá del OCR), modo de pensamiento ("thinking"), ni audio.
- No se documentan capacidades multilingües más allá del shan.

## Casos de uso
- Digitalización de libros y folletos en shan: se puede pasar cada página escaneada al modelo para obtener su transcripción y alimentar un corpus textual. En las pruebas con líneas de texto aisladas el CER es del 0,00% y el acierto exacto de 85 sobre 85 líneas.
- Extracción de contenido de Wikipedia y Wikibooks en shan a partir de capturas: aunque el entrenamiento usó datos de esos proyectos, el modelo actúa sobre imágenes y permite reconstruir texto de páginas renderizadas; conviene posterior revisión por los errores de espaciado.
- Digitalización de avisos y carteles administrativos: en el conjunto de bloques multilínea el acierto exacto es de 70 sobre 95, con CER del 0,44%, adecuado para un flujo de captura y corrección preliminar.
- Pipelines de datos para entrenamiento de modelos en idiomas de bajos recursos: permite crear corpora paralelos de imagen y texto con revisión posterior en una muestra para estimar la calidad.
- Herramientas de accesibilidad o lectura en dispositivos: al ser ~0,7B de parámetros en bfloats (1,4 GB de pesos) se puede servir en una GPU de consumo, lo que abre la opción de OCR local sin servicios en la nube.
- Análisis archivístico con revisión humana: el modelo lee correctamente el 99,6% de caracteres en imágenes de prueba, pero se debe validar en documentos reales antes de usarlo en producción.
- Construcción de índices de búsqueda sobre imágenes de texto en shan: transcripción de las imágenes a texto y posterior indexación; la ventana de contexto no está documentada, por lo que el diseño debe limitarse a fragmentos cortos.

## Benchmarks y rendimiento

Métricas publicadas sobre 180 imágenes de prueba no usadas en entrenamiento (60 por versión de dataset, líneas y bloques, limpias y aumentadas, tres fuentes):

| Modelo | CER ↓ | WER ↓ | Exact match ↑ |
|---|---|---|---|
| Versión anterior (etapa 2, paso 1339) | 0,70% | 6,30% | 145 / 180 |
| **Esta versión (etapa 2, paso 1659)** | **0,39%** | **5,19%** | **155 / 180** |
| Modelo base (sobre validación) | 59% CER | No disponible | No disponible |

Desglose por segmento (versión actual):

| Segmento | n | CER | WER | Exact |
|---|---|---|---|---|
| Líneas de texto | 85 | 0,00% | 0,00% | 85 |
| Bloques multilínea | 95 | 0,44% | 5,90% | 70 |
| Imágenes limpias | 91 | 0,28% | 5,90% | 78 |
| Imágenes aumentadas | 89 | 0,51% | 4,52% | 77 |
| Fuente Padauk | 60 | 0,43% | 7,69% | 52 |
| Fuente Pyidaungsu 2.5.3 | 56 | 0,28% | 4,91% | 47 |
| Fuente Noto Sans Myanmar | 64 | 0,47% | 3,40% | 56 |
| Dataset shan-ocr-v1 | 60 | 0,26% | 3,38% | 53 |
| Dataset shan-ocr-v2 | 60 | 0,47% | 2,40% | 56 |
| Dataset shan-ocr-v3 (Wikibooks) | 60 | 0,45% | 10,42% | 46 |

Otras mediciones del propio entrenamiento: sobre una muestra de 300 imágenes de prueba, CER 0,35%, WER 3,59% y 265 de 300 exactos. Sobre 150 imágenes de validación, CER 0,18%, WER 2,91% y 139 de 150 exactos (versión anterior: 2,30%, 5,62% y 136 de 150). No hay datos de MMLU, HumanEval, GSM8K ni benchmarks generales de visión.

## Requisitos de hardware
- Pesos en bfloat16 de 1,4 GB; con entorno típico de inferencia se puede ejecutar en GPU con 8 GB de VRAM o menos si se hace batching moderado, aunque no hay medición documentada del pico de memoria.
- Recomendado para servir en una GPU consumidor como RTX 3060/4060 (≥8 GB), RTX 4070/4080 o superiores; también funciona en GPUs de datacenter (A10, L4, A100, H100) si se necesita concurrencia.
- Cabe en GPU de consumo con holgura: el modelo completo es ~0,7B parámetros y el repositorio ocupa 5,5 GB.
- Opciones de despliegue: la model card solo documenta `transformers` (con `device_map="auto"` y `accelerate`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER (shan) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Surya OCR 2.5 — Shan (este) | ~689M | No disponible | 0,39% (test) / 0,18% (val) | `surya-ocr-license` | Hugging Face |
| datalab-to/surya-ocr-2.5 | No disponible (Qwen3.5 VL) | No disponible | 59% CER en validación (muy inferior) | `surya-ocr-license` | Hugging Face |
| Otros modelos OCR para shan en Hugging Face | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican en la información disponible otros modelos comparables de OCR específicos para shan.

## Limitaciones y advertencias
- Todos los datos de evaluación proceden de imágenes sintéticas renderizadas por ordenador con tres fuentes; no se ha medido el rendimiento en escaneos y fotografías reales, donde los errores serán mayores.
- De las 25 imágenes con algún error en el test, 14 presentaban solo un espacio faltante o sobrante con todas las letras correctas; el WER penaliza ese tipo de fallo. En los bloques multilínea el WER es del 5,90% y en el dataset de Wikibooks del 10,42%.
- La puntuación WER es sensible al espaciado y puede sobreestimar la gravedad de los errores.
- El modelo base tenía un CER del 59%, por lo que su utilidad práctica depende por completo del ajuste; en idiomas distintos del shan no es fiable.
- La licencia es `surya-ocr-license` (estándar "other"): debe revisarse el texto de la licencia del modelo base antes de cualquier uso comercial, distribución o servicio alojado.
- Se requiere `transformers==5.17.0`; versiones 5.18+ rompen el tokenizador, y con `device_map="auto"` es necesario tener `accelerate` instalado.
- No hay documentación sobre sesgos, tasa de alucinación, longitud de contexto ni capacidades de tool calling, muy relevantes si se piensa integrar en un pipeline automatizado sin supervisión humana.
- La evaluación se hizo en una única GPU T4 en Kaggle con datos sintéticos, sin validación cruzada en condiciones variadas de ruido y escaneo.

## Enlaces
- [Modelo en Hugging Face](https://huggingface.co/saturngod/surya-ocr-2.5-shan)
- [Modelo base datalab-to/surya-ocr-2.5](https://huggingface.co/datalab-to/surya-ocr-2.5)
- [Licencia surya-ocr-license (referenciada al modelo base)](https://huggingface.co/datalab-to/surya-ocr-2.5)
- Repositorios de datos y métricas citados en la model card: `metrics.json` (dentro del repositorio del modelo); no se han encontrado más enlaces en la información proporcionada.
