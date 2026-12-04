# pakutoma/jasmine-yomi-4b-GGUF

## Resumen

jasmine-yomi-4b-GGUF es la conversión a formato GGUF del modelo pakutoma/jasmine-yomi-4b, un modelo especializado en la asignación automática de lecturas (yomi) a kanjis en texto japonés, una tarea conocida como grapheme-to-phoneme (G2P) o generación de furigana. El modelo deriva del Qwen/Qwen3.5-4B de Alibaba Cloud, sobre el que el autor ha realizado un ajuste fino orientado a una única tarea: producir la lectura en kana de cada kanji de una frase japonesa. Con 4.841 millones de parámetros, es un modelo compacto pensado para integrarse en pipelines de procesamiento de lengua japonesa donde la lectura correcta de kanjis es un paso previo imprescindible.

La relevancia de este modelo radica en su especialización y en su alto rendimiento en la tarea: según la model card, alcanza un 99,29% de precisión exacta en el benchmark JKYB-Parakeet (13.536 frases), con un CER de kana de tan solo 0,70%. Esto lo sitúa como una herramienta práctica para síntesis de voz (TTS), alineación fonética, anotación de corpus y sistemas de lectura asistida, donde los enfoques genéricos suelen fallar por la ambigüedad de las lecturas de los kanjis según el contexto.

Esta versión GGUF incluye tres cuantizaciones (BF16, Q8_0 y Q4_K_M) para su uso con llama.cpp, lo que permite desplegar el modelo en hardware modesto, incluido CPU. Es importante señalar que el modelo no está diseñado para conversación: debe usarse mediante el endpoint `/completions` de llama-server o la herramienta llama-completion, concatenando el token `<sep>` al final del prompt, sin plantilla de chat.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parámetros totales | 4.841.450.496 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantización | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura transformer densa de Qwen3.5-4B, con 4.841 millones de parámetros, y ha sido ajustado específicamente para la tarea de asignación de lecturas a kanjis. La model card no detalla la composición exacta del dataset de ajuste ni el número de tokens empleados, pero sí indica las fuentes de datos: pakutoma/reazonspeech-v2-reading (derivado de ReazonSpeech v2) y CC-100 (statmt/cc100). Las anotaciones de lectura se generaron con varios modelos auxiliares: DeepSeek-V4-Flash-0731 (MIT), Qwen3.8-27B (Apache-2.0) y Gemma 4 31B (Apache-2.0).

El modelo no emplea un modo conversacional ni plantilla de chat. Su interfaz es de tipo completion: se introduce el texto japonés seguido del token especial `<sep>` (ID 248077) y el modelo genera la lectura correspondiente. La conversión a GGUF se realizó con la opción `--no-nextn` y un `eos_token_id` de 248046. No se especifica en la información disponible si hubo fases de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de lecturas (yomi) en kana para texto japonés con kanjis, incluyendo furigana.
- Desambiguación contextual de lecturas de kanjis, tarea en la que los modelos genéricos suelen fallar.
- Salida determinista con temperatura 0,0, adecuada para pipelines de producción.
- Procesamiento de frases completas (el benchmark emplea 13.536 frases de evaluación).
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No es un modelo conversacional: no debe usarse con plantilla de chat ni con `/v1/chat/completions`.
- Capacidad multilingüe limitada al japonés.
- No dispone de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Síntesis de voz (TTS) en japonés: el modelo proporciona la lectura en kana de cada kanji, paso imprescindible para convertir texto a fonemas antes de la síntesis. Su 99,29% de precisión exacta reduce los errores de pronunciación en nombres propios y términos poco frecuentes.
- Anotación de corpus y generación de furigana: permite enriquecer textos japoneses con lecturas para materiales educativos, libros infantiles o contenido para estudiantes de japonés, procesando lotes de frases de forma automática.
- Lectura asistida y accesibilidad: integrado en aplicaciones de lectura, puede mostrar la pronunciación de kanjis desconocidos para personas con dificultades de lectura o para aprendices de japonés.
- Alineación fonética y reconocimiento de voz: las lecturas generadas sirven como referencia para alinear transcripciones con audio en pipelines de ASR, usando el modelo como componente de normalización textual.
- Procesamiento de documentos escaneados (OCR + lectura): tras el OCR de documentos japoneses, el modelo añade la lectura correcta, útil en digitalización de archivos, facturas o formularios.
- Búsqueda y indexación fonética: convertir kanjis a kana permite construir índices de búsqueda que funcionen con consultas en kana o romaji, mejorando la recuperación en catálogos y bases de datos japonesas.
- Despliegue en CPU o hardware modesto: gracias a la cuantización Q4_K_M (2.955 MiB), puede ejecutarse en servidores sin GPU para tareas de procesamiento por lotes.

## Benchmarks y rendimiento

Resultados del modelo original (bfloat16) en el benchmark JKYB-Parakeet (13.536 frases, jkyb-eval 0.2.0), según la model card:

| Métrica | jasmine-yomi-4b (modelo original) |
|---|---:|
| Accuracy (exacta) | 99,29% (13.440 / 13.536) |
| Relaxed accuracy | 99,33% |
| Target kana-CER (raw / @1) | 0,70% / 0,61% |
| Sentence kana-CER | 3,14% |

No se han publicado resultados de benchmarks de las cuantizaciones GGUF en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con Q4_K_M, 5 GB con Q8_0 y 9,3 GB con BF16 (tamaños de archivo de 2.955 MiB, 4.918,9 MiB y 9.246,6 MiB respectivamente).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q8_0 (RTX 3060, RTX 4060, RTX 4090); para BF16 se recomienda al menos 12 GB (RTX 4070 Ti, RTX 4090, A100, H100).
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M funciona en GPUs con 4 GB o más; también puede ejecutarse en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` (endpoint `/completions` con `--special`) o `llama-completion`. No debe usarse el modo chat ni `/v1/chat/completions`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| jasmine-yomi-4b-GGUF | 4,84 B | no disponible | G2P japonés (yomi) | Apache-2.0 | GGUF |
| Qwen/Qwen3.5-4B (base) | ~4 B | no disponible | Propósito general | Apache-2.0 | safetensors |
| Modelos G2P genéricos (p. ej. SudachiPy, MeCab) | no disponible | no aplica | Análisis morfológico y lectura | varias | librerías |

La comparación con alternativas específicas de G2P japonés no está disponible en la información proporcionada. El modelo base Qwen3.5-4B es de propósito general y no está especializado en yomi, por lo que su precisión en esta tarea sería previsiblemente inferior.

## Limitaciones y advertencias

- Solo soporta japonés; no es útil para otros idiomas.
- No es un modelo conversacional: usar plantilla de chat o `/v1/chat/completions` produce resultados incorrectos según el autor.
- Requiere concatenar el token `<sep>` al final del prompt y usar `--special` en llama-server.
- Riesgo de alucinación en lecturas de kanjis poco frecuentes, nombres propios o texto fuera de dominio; el 0,70% de CER implica errores residuales.
- Los sesgos del corpus de entrenamiento (ReazonSpeech v2 y CC-100) pueden reflejar distribuciones lingüísticas concretas y no cubrir variantes dialectales o terminología especializada.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones de los datasets de origen (CDLA-Sharing-1.0, Common Crawl Terms of Use) y las atribuciones del NOTICE.
- El contexto máximo no está documentado; el ejemplo de uso limita a 2048 tokens, por lo que frases muy largas podrían truncarse.
- No se han publicado benchmarks de las versiones cuantizadas, por lo que el rendimiento de Q4_K_M puede diferir del modelo original en bfloat16.

## Enlaces

- Modelo GGUF: https://huggingface.co/pakutoma/jasmine-yomi-4b-GGUF
- Modelo original: https://huggingface.co/pakutoma/jasmine-yomi-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Dataset ReazonSpeech v2: https://huggingface.co/datasets/reazon-research/reazonspeech
- Benchmark JKYB-Parakeet: https://huggingface.co/datasets/Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet
- Modelo de anotación DeepSeek-V4-Flash-0731: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo de anotación Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de anotación Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Términos de Common Crawl: https://commoncrawl.org/terms-of-use
