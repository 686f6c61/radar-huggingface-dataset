# pakutoma/jasmine-yomi-4b

## Resumen

jasmine-yomi-4b es un modelo especializado en conversión de grafemas a fonemas (G2P) para japonés, desarrollado por el usuario pakutoma. Su función concreta es recibir texto japonés con mezcla de kanji y kana y devolver la lectura contextual en hiragana, resolviendo el problema clásico de la lectura ambigua de kanji según el contexto (por ejemplo, distintas lecturas on'yomi y kun'yomi para el mismo carácter). Se trata de un fine-tuning completo (full SFT) del modelo base Qwen/Qwen3.5-4B, con arquitectura transformer text-only de 32 capas y hidden_size de 2560.

El modelo forma parte de una familia (jasmine-yomi) con variantes de 0,8B, 2B y 4B parámetros, todas construidas sobre la misma receta y evaluadas con el mismo benchmark. La variante de 4B es la de mayor precisión de la familia, con un 99,29% de exactitud en el benchmark JKYB-Parakeet sobre 13.536 frases. Es relevante para pipelines de síntesis de voz (TTS), generación de furigana, indexación fonética y procesamiento lingüístico del japonés donde la lectura correcta de kanji es crítica.

A diferencia de un modelo conversacional, jasmine-yomi-4b no usa plantilla de chat: se le pasa texto crudo seguido del token especial `<sep>` y devuelve directamente la lectura. Está publicado bajo licencia Apache-2.0, con pesos en safetensors y versiones GGUF (BF16, Q8_0, Q4_K_M) para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM, text-only, 32 capas, hidden_size=2560) |
| Parametros totales | 4.841.450.496 (4,84B); la model card indica 4,21B como cifra de familia |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (los ejemplos usan max_model_len=2048 en vLLM) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (versiones GGUF); pesos base en bfloat16 |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-4B, en su variante text-only de 32 capas con hidden_size de 2560. Se ha realizado un fine-tuning supervisado completo (full SFT), actualizando todos los parámetros, con `max_pair_tokens=512` y sin truncamiento. Los pesos se distribuyen en bfloat16 y el repositorio ocupa 9,7 GB.

Los datos de entrenamiento provienen de pakutoma/reazonspeech-v2-reading (derivado de ReazonSpeech v2) y de CC-100. Las anotaciones de lectura se generaron con tres modelos auxiliares: DeepSeek-V4-Flash-0731 (MIT), Qwen3.8-27B (Apache-2.0) y Gemma 4 31B (Apache-2.0). La innovación principal no es arquitectónica sino de especificación de salida: el modelo preserva las partículas は y へ tal como se escriben (sin convertir a わ/え), expande palabras en inglés y números a hiragana, mantiene la puntuación básica (。、！？) y conserva el signo de prolongación ー. La inferencia debe hacerse en modo greedy (do_sample=False) y sin plantilla de chat, concatenando `<sep>` (token ID 248077) al texto y deteniéndose en `<|im_end|>` (token ID 248046).

## Capacidades

- Conversión contextual de kanji a lectura en hiragana (G2P), resolviendo lecturas on'yomi y kun'yomi según el contexto de la frase.
- Generación de furigana y anotaciones de lectura para texto japonés.
- Expansión de palabras en inglés y de números (incluidos kanji numéricos) a hiragana.
- Preservación de partículas は y へ según su escritura, y de la puntuación básica.
- Manejo de lecturas de apéndice (joyo_appendix_reading) y de lecturas especiales recogidas en el benchmark.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de tarea única.
- Capacidad multilingüe limitada al japonés como lengua de entrada y salida fonética.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Síntesis de voz (TTS) en japonés: el modelo genera la lectura en hiragana que alimenta el front-end fonético de un sistema TTS, resolviendo ambigüedades de kanji que los diccionarios estáticos no cubren.
- Generación de furigana para editoriales y publicaciones digitales: se procesa el texto y se obtiene la lectura por frase para añadir ruby sobre los kanji de forma automática.
- Indexación fonética de corpus japoneses: convertir documentos a lectura permite búsquedas por sonido y deduplicación de variantes de escritura.
- Preprocesado para reconocimiento de voz y alineamiento: la lectura hiragana sirve como referencia para alinear transcripciones con audio en pipelines ASR.
- Normalización de texto para asistentes de lectura y accesibilidad: convertir kanji complejos a hiragana para lectores con dificultades o para dispositivos de lectura en voz alta.
- Enseñanza de japonés: generar la lectura de frases de ejemplo para materiales didácticos y ejercicios de pronunciación.
- Anotación de datasets lingüísticos: producir etiquetas de lectura a escala sobre corpus de CC-100 o ReazonSpeech para entrenar otros modelos.

## Benchmarks y rendimiento

Evaluación sobre JKYB-Parakeet (Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet), 13.536 frases, jkyb-eval 0.2.0, comando g2p, greedy:

| Metrica | jasmine-yomi-4b |
|---|---|
| Accuracy (exacta) | 99,29% (13.440 / 13.536) |
| Relaxed accuracy | 99,33% |
| Target kana-CER (raw / @1) | 0,70% / 0,61% |
| Sentence kana-CER | 3,14% |
| on_yomi (7.056 casos) | 99,48% |
| kun_yomi (6.108 casos) | 99,15% |
| joyo_appendix_reading (372 casos) | 98,12% |

Nota de la model card: el Sentence kana-CER incluye la diferencia entre la referencia del benchmark (que escribe las partículas は y へ como ワ y エ) y la salida del modelo, que las mantiene según su escritura.

## Requisitos de hardware

- VRAM estimada en BF16: en torno a 9,7 GB de pesos, más overhead de activaciones y KV cache; se recomienda 12-16 GB para inferencia cómoda.
- VRAM estimada en Q8_0: aproximadamente 5-6 GB; en Q4_K_M: aproximadamente 3-4 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con vLLM; RTX 4090 o RTX 3090 para BF16 en local.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con BF16 y en tarjetas de 6-8 GB con cuantización Q4_K_M o Q8_0.
- Opciones de despliegue: transformers (dtype bfloat16, device_map auto), vLLM (max_model_len=2048 en los ejemplos, stop_token_ids=[248046]) y llama.cpp mediante los GGUF publicados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Base | Parametros | JKYB-Parakeet Acc | Target CER (raw/@1) | Licencia | GGUF |
|---|---|---|---|---|---|---|
| jasmine-yomi-4b | Qwen3.5-4B | 4,21B (4,84B safetensors) | 99,29% | 0,70% / 0,61% | Apache-2.0 | sí |
| jasmine-yomi-2b | Qwen3.5-2B | 1,88B | 99,05% | 0,89% / 0,80% | Apache-2.0 | sí |
| jasmine-yomi-0.8b | Qwen3.5-0.8B | 0,75B | 99,01% | 1,03% / 0,89% | Apache-2.0 | sí |

No se dispone de datos de otros modelos G2P japoneses comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de tarea única: no es un chatbot ni un modelo de propósito general; no soporta plantilla de chat ni tool calling.
- No debe usarse con plantilla de chat: la entrada debe ser texto crudo más `<sep>`, sin BOS, y la decodificación debe ser greedy.
- El Sentence kana-CER (3,14%) está inflado por la convención del benchmark sobre las partículas は y へ; no refleja errores reales de lectura en esos casos.
- La cobertura se limita al japonés; no se han publicado evaluaciones en otros idiomas.
- Riesgo de alucinación en lecturas de nombres propios, kanji poco frecuentes o terminología especializada fuera de los datasets de entrenamiento (ReazonSpeech v2 y CC-100).
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones de los datasets de origen (ReazonSpeech v2 y CC-100) y de los modelos anotadores utilizados para generar las lecturas.
- El contexto máximo no está documentado; los ejemplos de vLLM usan max_model_len=2048, por lo que frases muy largas podrían requerir truncamiento o segmentación previa.
- El modelo preserva las partículas は y へ tal como se escriben, lo que puede no encajar con pipelines que esperen la transcripción fonética (わ/え).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pakutoma/jasmine-yomi-4b
- Versión GGUF: https://huggingface.co/pakutoma/jasmine-yomi-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 0.8B: https://huggingface.co/pakutoma/jasmine-yomi-0.8b
- Variante 0.8B GGUF: https://huggingface.co/pakutoma/jasmine-yomi-0.8b-GGUF
- Variante 2B: https://huggingface.co/pakutoma/jasmine-yomi-2b
- Variante 2B GGUF: https://huggingface.co/pakutoma/jasmine-yomi-2b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/pakutoma/reazonspeech-v2-reading
- Dataset CC-100: https://huggingface.co/datasets/statmt/cc100
- Benchmark JKYB-Parakeet: https://huggingface.co/datasets/Parakeet-Inc/joyo-kanji-yomi-benchmark-parakeet
- Modelo anotador DeepSeek-V4-Flash-0731: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Modelo anotador Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo anotador Gemma 4 31B: https://huggingface.co/google/gemma-4-31B-it
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Perfil del autor: https://huggingface.co/pakutoma
