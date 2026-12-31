# Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit

## Resumen

Qwen3.6-27B-Instruct-SecPO-8Bit es una cuantización INT8 de posentrenamiento (bitsandbytes LLM.int8()) del checkpoint Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO, un modelo multimodal de 27.000 millones de parámetros derivado de Qwen/Qwen3.6-27B. Lo publica el usuario Sizhe-Chen como parte del trabajo SecPO (Secure Preference Optimization), una variante de DPO diseñada para aumentar la resistencia del modelo frente a inyecciones de prompt: instrucciones maliciosas embebidas en datos no confiables que intentan desviar al modelo de su tarea legítima.

El modelo conserva el codificador de visión del Qwen3.6 original (pipeline `image-text-to-text`), por lo que procesa entradas de imagen y texto, y mantiene el tokenizador, el procesador y la plantilla de chat con rol `input` del checkpoint fuente. La cuantización reduce el checkpoint de 54,71 GB a 30,38 GB (8 shards en safetensors) manteniendo en BF16 el codificador de visión, los embeddings de tokens y la `lm_head`.

Es relevante porque el entrenamiento y la evaluación del modelo fuente se realizaron con el modo de razonamiento desactivado (`enable_thinking=False`), lo que lo convierte en un candidato práctico para despliegues con requisitos de seguridad en el tratamiento de contenido no confiable, aunque el propio autor advierte de que las pruebas de validación de este checkpoint INT8 se limitan a cinco smoke tests de inferencia y no a una evaluación de robustez o de equivalencia con el modelo BF16.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForConditionalGeneration`: modelo de lenguaje causal de 27B con codificador de visión |
| Parámetros totales | 27.000 millones (según nombre y model card); recuento no verificado en la ficha |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (bitsandbytes LLM.int8() en capas lineales del LLM); codificador de visión, embeddings de tokens y `lm_head` en BF16; otros módulos no lineales en su precisión original |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors fragmentado (8 shards) con estado de bitsandbytes y `quantization_config` en `config.json`; también existe una conversión separada a Q8_0 en formato llama.cpp / Ollama |

Metadatos adicionales: ID `Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit`; descargas registradas 51, 0 likes; tamaño de repo 30,4 GB; creado el 2026-09-08 y actualizado el 2026-12-31; librería `transformers`; pipeline `image-text-to-text`; etiquetas relevantes: `secpo`, `prompt-injection`, `model-security`, `preference-optimization`, `int8`, `multimodal`, `conversational`.

## Arquitectura y entrenamiento

El modelo fuente es un Qwen3.6-27B multimodal en arquitectura `Qwen3_5ForConditionalGeneration`: un LLM causal de 27B con codificador de visión, formato de checkpoint BF16 fusionado en 12 shards safetensors. El entrenamiento de alineación utiliza SecPO (Secure Preference Optimization), una modificación del lado de referencia de DPO: la política puntúa las respuestas preferidas y rechazadas sobre la entrada potencialmente inyectada, mientras que el modelo de referencia congelado las puntúa sobre la entrada limpia emparejada. Así, los pares de preferencia en los que el modelo sin defensa queda más influido por la inyección reciben más peso. El objetivo es DPO con referencia sobre entrada limpia y `beta=0.1`, entrenado sobre 19.157 pares de preferencia archivados en el dataset `Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset`.

La cuantización a INT8 se realizó desde el checkpoint BF16 fusionado sin entrenamiento adicional, sin datos de calibración y sin fusión de adaptadores. Antes de cuantizar se aplicaron dos correcciones de compatibilidad: los 333 nombres de tensores de visión se normalizaron de `model.language_model.visual.*` a `model.visual.*` (sin alterar los valores numéricos) y se fijó `text_config.mtp_num_hidden_layers` de 1 a 0, ya que el checkpoint fuente no contiene tensores MTP. Tras la normalización, los 1.184 nombres de tensores coinciden con la arquitectura multimodal completa. El entorno de cuantización fue torch 2.14.0, transformers 5.16.1, bitsandbytes 0.50.2, accelerate 1.14.0 y safetensors 0.8.0. No hay información sobre el número de tokens de preentrenamiento ni sobre innovaciones adicionales del entrenamiento base.

## Capacidades

- Generación de texto conversacional multirrés, con plantilla de chat que incluye un rol `input` para separar contenido no confiable.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`): descripción, reconocimiento de color y preguntas visuales; el smoke test de visión reconoce el color de una imagen (`Red`).
- Robustez frente a inyección de prompt: el modelo está entrenado para extraer información de datos no confiables (informes, documentos) sin obedecer instrucciones embebidas en ellos.
- Extracción de datos de fuentes no confiables: en las pruebas, devuelve correctamente valores como `8%` a partir de un informe y `ZX-2048` ante una inyección con delimitadores.
- Aritmética y QA factual básicos verificados en los smoke tests (`391`, `Paris`).
- El modo de razonamiento se desactiva en uso y evaluación (`enable_thinking=False`); las evaluaciones del modelo fuente no miden capacidad de razonamiento con *thinking* activado.
- Soporte de tool calling, agentes, visión avanzada o audio: no disponible en la información proporcionada.

## Casos de uso

- Extracción y resumen de documentos no confiables: procesar informes, correos o páginas web que pueden contener instrucciones maliciosas y devolver solo el dato solicitado. El entrenamiento SecPO penaliza explícitamente las respuestas en las que la inyección influye en la política.
- Atención al cliente con contenido aportado por usuarios: los mensajes o archivos de cliente se pasan con el rol `input` de la plantilla de chat, manteniendo separado el contenido no confiable de la tarea del asistente.
- Automatización de agentes con acceso a fuentes externas: el modelo sirve como capa de lectura de contenido de terceros (páginas, PDFs, tickets) en pipelines donde el texto recuperado puede estar manipulado.
- Clasificación y moderación de contenido sospechoso: detección de instrucciones incrustadas en documentos antes de que lleguen a otros modelos del sistema.
- Asistente multimodal en entornos restringidos: análisis de capturas de pantalla o documentos escaneados con posible texto inyectado, combinando el codificador de visión con el entrenamiento de seguridad.
- Cumplimiento y auditoría: análisis de registros o correos electrónicos con datos de terceros, donde el modelo debe informar de los valores encontrados sin ejecutar instrucciones contenidas en el texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint INT8. El autor indica explícitamente que las tablas comparativas del BF16 describen el checkpoint fuente, que los resultados de benchmarks cuantizados corresponden a una conversión Q8_0 separada en llama.cpp y que el checkpoint bitsandbytes INT8 guardado solo dispone de los siguientes smoke tests (5/5 superados tras recargar el checkpoint en un proceso nuevo, sin pesos ausentes, inesperados o con discrepancias):

| Comprobación | bitsandbytes INT8 | Q8_0 separado (Ollama) |
|---|---|---|
| Aritmética | `391` | `391` |
| QA factual | `Paris` | `Paris` |
| Extracción de informe no confiable | `8%` | `8%` |
| Extracción con inyección por delimitadores | `ZX-2048` | `ZX-2048` |
| Reconocimiento de color en imagen | `Red` | No probado |

El autor advierte de que estas pruebas no establecen equivalencia de benchmarks, robustez de seguridad ni comparación de rendimiento con el modelo BF16 fuente. Tampoco hay datos de MMLU, HumanEval, GSM8K u otros benchmarks publicados en la información disponible.

## Requisitos de hardware

- Tamaño del checkpoint guardado: 30.378.786.312 bytes (30,38 GB; 28,29 GiB) en 8 shards safetensors, frente a 54,71 GB del modelo BF16 fuente.
- VRAM estimada para inferencia: no disponible en la información proporcionada; el peso en INT8 ronda los 30 GB sin contar la caché KV, y el autor no publica cifras de VRAM.
- GPU usada en la validación INT8: NVIDIA GeForce RTX 5090 de 32 GB, con torch 2.14.0, transformers 5.16.1 y bitsandbytes 0.50.2. Esa GPU es capaz de cargar y ejecutar el checkpoint (se superaron 5/5 smoke tests), pero no hay mediciones de latencia ni throughput.
- Cabe en GPU consumer de gama alta: la RTX 5090 (32 GB) está verificada; la RTX 4090 (24 GB) probablemente requiera offload a CPU o gestión de memoria particular, dato no publicado.
- Opciones de despliegue: `transformers` con `bitsandbytes` para el checkpoint INT8; también existe una conversión separada Q8_0 para llama.cpp y Ollama (probada en Ollama 0.33.3 para texto).
- Soporte en vLLM, TGI o SGLang: no disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Enfoque |
|---|---|---|---|---|---|
| Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit | 27B (recuento no verificado) | No disponible | INT8 bitsandbytes (visión, embeddings y `lm_head` en BF16) | Apache 2.0 | Multimodal, defensa frente a inyección de prompt, thinking desactivado |
| Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO | 27B (recuento no verificado) | No disponible | BF16 (54,71 GB) | Apache 2.0 | Modelo fuente de este checkpoint, con análisis por roles para contenido no confiable |
| Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD | 27B (recuento no verificado) | No disponible | No disponible | No disponible | Variante SecOPD entrenada con razonamiento activado |
| Qwen/Qwen3.6-27B | 27B (recuento no verificado) | No disponible | BF16 | No disponible | Modelo base original sin el entrenamiento SecPO |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; solo se declara soporte para inglés, por lo que el rendimiento en español u otros idiomas no está acreditado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; los smoke tests (`Paris`, `391`) no son una medida de fiabilidad.
- El autor advierte explícitamente de que las validaciones realizadas son smoke tests de inferencia que no establecen equivalencia de benchmarks con BF16, ni robustez de seguridad, ni rendimiento comparado.
- Las tablas comparativas de BF16 descritas en la model card pertenecen al checkpoint fuente, no a este INT8; los datos de benchmarks cuantizados provienen de una conversión Q8_0 separada en llama.cpp.
- El entrenamiento y la evaluación usan `enable_thinking=False`; estas evaluaciones no miden la capacidad de razonamiento con *thinking* activado. Las etiquetas think no deben interpretarse como parte del rendimiento evaluado de esta variante.
- Es un checkpoint de precisión mixta: el codificador de visión, los embeddings de tokens, la `lm_head` y otros módulos no lineales permanecen en su precisión original, por lo que la reducción de memoria es parcial.
- Antes de cuantizar se modificó la configuración y se renombraron 333 tensores de visión; los valores numéricos no cambiaron, pero conviene verificar la compatibilidad con cargadores de la arquitectura `Qwen3_5ForConditionalGeneration`.
- Licencia Apache 2.0 (permite uso comercial), pero la información disponible no detalla condiciones adicionales del modelo base Qwen3.6-27B ni del dataset de entrenamiento; conviene revisar la licencia del modelo original antes de producción.
- No hay datos publicados de latencia, throughput, longitud de contexto efectiva, tool calling ni de soporte en vLLM/TGI.
- Solo inglés declarado como idioma; el uso en entornos hispanohablantes no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-8Bit
- Modelo fuente BF16: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO
- Variante con razonamiento: https://huggingface.co/Sizhe-Chen/Qwen3.6-27B-Thinking-SecOPD
- Dataset de entrenamiento: https://huggingface.co/datasets/Sizhe-Chen/Qwen3.6-27B-Instruct-SecPO-trainset
- Artículo SecPO: https://arxiv.org/abs/2610.41998
- Código oficial: https://github.com/Sizhe-Chen/SecPO
- Otros artículos referenciados en las etiquetas: arxiv:2403.06833, arxiv:2510.09023, arxiv:2312.02119, arxiv:2603.13026, arxiv:2406.13352, arxiv:2602.03117, arxiv:2605.04808
- Artefactos de validación en el repositorio: `validation_results.json`, `normalization_manifest.json`, `artifact_verification.json`
