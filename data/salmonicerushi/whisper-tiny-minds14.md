# salmonicerushi/whisper-tiny-minds14

## Resumen

`whisper-tiny-minds14` es un ajuste fino (fine-tuning) de `openai/whisper-tiny` realizado por el usuario salmonicerushi sobre el conjunto de datos `PolyAI/minds14`, una colección de grabaciones de audio de dominio financiero y bancario orientadas a tareas de comprensión de intenciones y reconocimiento automático del habla. El objetivo del modelo es la transcripción de audio (pipeline `automatic-speech-recognition`) en el dominio específico de minds14, aprovechando el conocimiento previo del checkpoint base de Whisper en lugar de entrenar desde cero.

El checkpoint base emplea la arquitectura encoder-decoder tipo transformer de la familia Whisper, con aproximadamente 37,76 millones de parámetros en sus pesos. El ajuste se llevó a cabo con 200 pasos de entrenamiento (6,9 épocas), tasa de aprendizaje 1e-5, scheduler lineal con 25 pasos de warmup, batch de entrenamiento de 16 y precisión mixta nativa (AMP), y alcanzó un WER de 0,3064 en el conjunto de evaluación.

Su relevancia es limitada pero acotada: se trata de un modelo experimental, con 0 descargas y 0 likes en el Hub, publicado el 31 de diciembre de 2026, sin model card descriptiva (el propio autor no completó las secciones de descripción, usos y datos). Es útil como referencia para quien quiera evaluar el efecto del fine-tuning de Whisper-tiny en el corpus minds14, pero no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 37.760.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s; no especificado en la informacion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-tiny`: un transformer encoder-decoder con 37,76 millones de parámetros, diseñado originalmente para reconocimiento automático del habla y traducción de voz. El entrenamiento se realizó mediante la librería `transformers` 5.24.1, PyTorch 2.14.1+cu130, `datasets` 5.0.1 y `tokenizers` 0.23.3.

Los hiperparámetros registrados en la model card son: `learning_rate` 1e-5, `train_batch_size` 16, `eval_batch_size` 8, semilla 42, optimizador `ADAMW_TORCH_FUSED` con betas (0,9, 0,999) y epsilon 1e-8, scheduler lineal, 25 pasos de warmup, 200 pasos de entrenamiento y precisión mixta nativa (Native AMP).

Evolución durante el entrenamiento (datos declarados por el autor):

| Training loss | Epoca | Paso | Validation loss | Wer Ortho | Wer |
|---|---|---|---|---|---|
| 0,4919 | 1,7241 | 50 | 0,5214 | 0,3442 | 0,3495 |
| 0,2550 | 3,4483 | 100 | 0,4948 | 0,3023 | 0,3064 |
| 0,1579 | 5,1724 | 150 | 0,5057 | 0,3109 | 0,3152 |
| 0,1108 | 6,8966 | 200 | 0,5092 | 0,3023 | 0,3064 |

La pérdida de entrenamiento desciende de forma sostenida (de 0,4919 a 0,1108), pero la pérdida de validación se estanca alrededor de 0,49-0,52 y el WER no mejora más allá de 0,3064, lo que sugiere cierto sobreajuste en la fase final del ajuste. No se documenta si se aplicó RLHF, DPO ni ninguna técnica de alineación adicional.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en el dominio del conjunto `PolyAI/minds14`.
- Inferencia mediante la pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- No se documenta soporte de tool calling, function calling, agentes, multi-step reasoning ni capacidades multilingües específicas.
- No se documentan modos especiales como thinking, visión ni audio más allá de la ASR básica.

## Casos de uso

- Transcripción de llamadas de atención al cliente en el dominio bancario: el modelo puede convertir grabaciones de audio de consultas financieras en texto, aprovechando su ajuste sobre `PolyAI/minds14`, un corpus orientado a intenciones bancarias.
- Prototipado de sistemas de comprensión de intenciones (NLU) sobre audio: como el dataset minds14 se asocia habitualmente a clasificación de intenciones, la transcripción obtenida sirve como entrada a un clasificador posterior.
- Evaluación comparativa de fine-tuning de Whisper: útil como referencia experimental para medir cuánto mejora (o no) un ajuste sobre minds14 frente al checkpoint base `openai/whisper-tiny`.
- Pipeline de preprocesado de corpus de voz en investigación: transcripción masiva de grabaciones de dominio financiero para generar datasets de texto anotado.
- Pruebas de integración de la pipeline ASR en entornos de bajo recurso: al ser un modelo de 37,76 M de parámetros, permite validar flujos de inferencia en CPU o GPUs modestas.
- Demos educativas de fine-tuning con `transformers` y `Trainer`: el modelo ilustra un flujo completo de entrenamiento (200 pasos, AMP, scheduler lineal) documentado en su model card.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`model-index`), no verificados (`verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Automatic Speech Recognition | PolyAI/minds14 | WER | 0,3064 (0,30637544273907913) |
| Automatic Speech Recognition | PolyAI/minds14 | WER Ortho | 0,3023 |
| Automatic Speech Recognition | PolyAI/minds14 | Validation loss | 0,4948 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 37,76 millones de parámetros, el modelo en fp32 ocupa aproximadamente 151 MB de pesos, y en fp16 alrededor de 75 MB, más el overhead de activaciones y buffers de audio; estas cifras son estimaciones derivadas del número de parámetros, no datos declarados.
- GPU recomendadas: no disponible; por tamaño, el modelo cabe en GPUs de consumo como una RTX 4090, aunque no se documentan pruebas.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos unos pocos GB de VRAM (no confirmado por el autor).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`, confirmado por la librería declarada). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `salmonicerushi/whisper-tiny-minds14` | 37,76 M | no disponible | WER 0,3064 en PolyAI/minds14 (no verificado) | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `openai/whisper-tiny` (modelo base) | 37,76 M | no disponible | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face (checkpoint oficial de OpenAI) |
| Otros fine-tunes de Whisper-tiny | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no está completada: las secciones de descripción, usos previstos, limitaciones y datos de entrenamiento indican "More information needed".
- Los resultados de benchmarks están marcados como no verificados (`verified: false`) y no se han reproducido de forma independiente.
- El WER de 0,3064 sobre `PolyAI/minds14` es alto en términos absolutos y además está restringido al conjunto de evaluación de ese corpus, por lo que no debe extrapolarse a otros dominios ni a otras lenguas.
- El modelo declara el campo de idiomas como no disponible; no se ha documentado qué lenguas cubre el ajuste.
- La pérdida de validación se estanca y empeora ligeramente en los pasos 150-200 (de 0,4948 a 0,5092), lo que apunta a sobreajuste.
- No hay evidencias publicadas de sesgos; no disponible.
- La licencia apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero las condiciones del conjunto `PolyAI/minds14` deben revisarse por separado.
- En producción, la falta de documentación y de descargas registradas aconseja tratar este checkpoint como experimental y no como base fiable sin evaluación adicional.
- El modelo no incorpora mecanismos de alineación documentados, por lo que el riesgo de alucinación en transcripciones (especialmente en segmentos ambiguos o con ruido) no está caracterizado.

## Enlaces

- Hugging Face: https://huggingface.co/salmonicerushi/whisper-tiny-minds14
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Dataset: https://huggingface.co/datasets/PolyAI/minds14
