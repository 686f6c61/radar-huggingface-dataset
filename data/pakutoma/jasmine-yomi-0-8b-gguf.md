# pakutoma/jasmine-yomi-0.8b-GGUF

## Resumen

jasmine-yomi-0.8b-GGUF es la versión cuantizada en formato GGUF del modelo pakutoma/jasmine-yomi-0.8b, un modelo especializado en la conversión de grafemas a fonemas (G2P) del japonés, concretamente en la asignación de lecturas kana a kanji (yomi) y en la generación de furigana. Lo desarrolla el usuario independiente pakutoma y deriva del modelo base Qwen/Qwen3.5-0.8B de Alibaba Cloud, afinado específicamente para esta tarea lingüística.

El modelo resuelve un problema clásico del procesamiento del lenguaje natural en japonés: la ambigüedad de lectura de los kanji, que pueden tener múltiples pronunciaciones según el contexto. Con 752.393.024 parámetros totales (aproximadamente 0,75 mil millones), es un modelo compacto diseñado para ser desplegado con llama.cpp, lo que permite ejecutarlo en hardware modesto.

Esta versión GGUF incluye tres cuantizaciones (BF16, Q8_0 y Q4_K_M) y está pensada para inferencia local mediante llama.cpp, sin plantilla de chat. Su relevancia radica en que ofrece una precisión muy alta (99,01% de exactitud estricta en el benchmark JKYB-Parakeet sobre el modelo original) en una tarea concreta de producción, con un coste computacional muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso emplea `-c 2048`) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-0.8B, afinado para la tarea de asignación de lecturas (yomi) a texto japonés. La conversión a GGUF se realizó con la opción `--no-nextn`, con `eos_token_id = 248046` y un token especial `<sep>` con ID 248077 que se usa como delimitador al final del prompt. El modelo no emplea plantilla de chat ni modo conversacional: la entrada debe ser el texto seguido directamente de `<sep>`, y la salida es la lectura correspondiente.

El entrenamiento se apoya en dos conjuntos de datos: pakutoma/reazonspeech-v2-reading, derivado de ReazonSpeech v2 (bajo licencia CDLA-Sharing-1.0 y el artículo 30-4 de la ley de derechos de autor japonesa), y CC-100 (statmt/cc100) bajo los términos de uso de Common Crawl. Las anotaciones de lectura se generaron con modelos auxiliares: DeepSeek-V4-Flash-0731 (MIT), Qwen3.8-27B (Apache-2.0) y Gemma 4 31B (Apache-2.0). No se detalla en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

## Capacidades

- Conversión de grafemas a fonemas (G2P) del japonés: asignación de lectura kana a kanji en contexto.
- Generación de furigana a partir de texto japonés.
- Resolución de lecturas ambiguas de kanji según el contexto de la frase.
- Procesamiento de texto japonés de longitud moderada (el ejemplo de uso fija `n_predict` en 384 tokens).
- Inferencia determinista con `temperature = 0.0` en los ejemplos de uso.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al japonés.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Generación de furigana para textos educativos: el modelo recibe una frase japonesa y devuelve la lectura kana de cada kanji, lo que permite anotar materiales para estudiantes de japonés o para lectores con dificultades.
- Preprocesamiento para síntesis de voz (TTS): la lectura kana generada sirve como entrada fonética para sistemas de conversión texto-a-voz en japonés, resolviendo la ambigüedad de los kanji antes de la síntesis.
- Normalización de texto para motores de búsqueda: convertir kanji a kana permite indexar y buscar por pronunciación, mejorando la recuperación de documentos japoneses.
- Anotación lingüística de corpus: el modelo puede etiquetar automáticamente grandes volúmenes de texto con lecturas, útil para construir corpus anotados o para investigación en lingüística computacional japonesa.
- Accesibilidad y lectores de pantalla: integrado en pipelines de accesibilidad, permite generar lecturas correctas para usuarios que dependen de la síntesis de voz o de la lectura asistida.
- Diccionarios y aplicaciones de aprendizaje de idiomas: el modelo puede enriquecer entradas de diccionario con lecturas contextuales, mejorando la precisión frente a reglas heurísticas.
- Despliegue local en hardware modesto: gracias a sus cuantizaciones (Q4_K_M de 509,9 MiB), puede ejecutarse en portátiles o servidores pequeños mediante llama.cpp, sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

Los datos de benchmark corresponden al modelo original pakutoma/jasmine-yomi-0.8b en bfloat16, evaluado sobre el conjunto Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet (13.536 frases, jkyb-eval 0.2.0). No se proporcionan resultados específicos para las versiones GGUF.

| Metrica | jasmine-yomi-0.8b (modelo original) |
|---|---:|
| Accuracy (exactitud estricta) | 99,01% (13.402 / 13.536) |
| Relaxed Accuracy | 99,06% |
| Target Kana-CER (raw / @1) | 1,03% / 0,89% |
| Sentence Kana-CER | 3,18% |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M (509,9 MiB), 0,76 GB con Q8_0 (774,2 MiB) y 1,41 GB con BF16 (1.446,5 MiB).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; también funciona en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp mediante `llama-server` (endpoint `/completions` con `--special`) o `llama-completion`. No debe usarse el modo chat ni `/v1/chat/completions`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el modelo base original es Qwen/Qwen3.5-0.8B (Apache-2.0, aproximadamente 0,8 mil millones de parámetros), del que este modelo hereda la arquitectura y sobre el que aplica un afinado específico para G2P japonés.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jasmine-yomi-0.8b-GGUF | 752.393.024 | No disponible | G2P japones / yomi | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-0.8B | ~0,8B | No disponible | Modelo general | Apache-2.0 | Hugging Face |
| Otros modelos G2P japoneses | No disponible | No disponible | G2P | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en japonés; no es adecuado para otros idiomas.
- No debe usarse con plantilla de chat ni en modo conversacional: es necesario concatenar `<sep>` al final del prompt y usar el endpoint `/completions` con `--special`.
- Riesgo de alucinación en lecturas de kanji poco frecuentes o en contextos muy especializados, aunque la precisión reportada es alta.
- La evaluación se realizó sobre el modelo original en bfloat16; las cuantizaciones Q4_K_M y Q8_0 pueden degradar ligeramente la precisión, aunque no se aportan datos al respecto.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones del modelo original, del modelo base Qwen3.5-0.8B y de las fuentes de datos (ReazonSpeech v2 y CC-100), según se detalla en el archivo NOTICE.
- Los datos de entrenamiento incluyen CC-100 (Common Crawl), lo que puede introducir sesgos presentes en la web.
- El modelo no soporta tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para tareas de ese tipo.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/pakutoma/jasmine-yomi-0.8b-GGUF
- Modelo original: https://huggingface.co/pakutoma/jasmine-yomi-0.8b
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de evaluación JKYB-Parakeet: https://huggingface.co/datasets/Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet
- Dataset de entrenamiento reazonspeech-v2-reading: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset ReazonSpeech v2: https://huggingface.co/datasets/reazon-research/reazonspeech
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Modelo de anotación DeepSeek-V4-Flash-0731: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo de anotación Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo de anotación Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Términos de uso de Common Crawl: https://commoncrawl.org/terms-of-use
