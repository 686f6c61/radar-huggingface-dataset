# ohcnetwork/parayu

## Resumen

Parayu v0 es un modelo experimental de reconocimiento y traducción de voz desarrollado por Open Healthcare Network (OHC). Recibe audio de hasta 30 segundos en malayalam, inglés o mezcla de ambos (code-switching) y devuelve texto en inglés en una sola pasada: traduce el malayalam y preserva los términos en inglés, nombres de medicamentos y números. Está orientado a herramientas de dictado clínico para profesionales sanitarios que trabajan en malayalam, un problema poco cubierto por los modelos ASR comerciales, que degradan notablemente con el habla mixta.

El modelo deriva de `bodhan-ai/indic-translate` (Bodhan AI / AI4Bharat), a su vez construido sobre `google/gemma-4-E4B-it`. Los metadatos del Hub indican 7.941.100.874 parámetros y un tamaño de repositorio de 15,9 GB, lo que encaja con pesos en bf16 y una arquitectura multimodal de tipo image-text-to-text adaptada al audio. La etiqueta de pipeline es `automatic-speech-recognition`, aunque la tarea real es traducción de habla a texto.

Es relevante ahora como primer punto de partida abierto para traducción de habla médica ruido-clínica-en-malayalam con licencia Indic Open Model License v1.0, aunque se trata de una versión v0 con errores conocidos en nombres de fármacos y dosis y no constituye un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal transformer tipo image-text-to-text basada en `google/gemma-4-E4B-it` (el model card cita "gemma4"); detalles internos de capas y atención no disponibles |
| Parametros totales | 7.941.100.874 (metadatos del Hub) |
| Parametros activos | No disponible |
| Longitud de contexto | Ventana de audio de hasta 30 segundos (16 kHz mono); `--max-model-len 2048` en el ejemplo de vLLM |
| Tipos de cuantizacion | Pesos publicados en bf16; el model card recomienda fp8 (`--quantization fp8`) en vLLM; no se documentan GGUF ni AWQ |
| Idiomas soportados | Malayalam (`ml`), inglés (`en`) y mezcla malayalam+inglés |
| Licencia | Indic Open Model License v1.0 (`other`), sujeta además a los términos del modelo upstream Gemma 4 (Apache 2.0) |
| Formato de pesos | Safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

Parayu se construye sobre `bodhan-ai/indic-translate`, un modelo de traducción de indicios de Bodhan AI / AI4Bharat que toma como base `google/gemma-4-E4B-it`. El model card lo describe como un modelo multimodal (tag `image-text-to-text`) reutilizado para entrada de audio: el audio (16 kHz mono, hasta 30 segundos) se traduce a texto en inglés en una única pasada, sin etapa intermedia de transcripción más traducción. El propio autor lo etiqueta como "early experiment" y "v0".

No hay información pública en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicó RLHF, DPO o ajuste supervisado. El hecho de que el autor indique que "está construido con Indic-Translate" sugiere un fine-tuning sobre dicho modelo, pero no se especifican hiperparámetros, datos clínicos utilizados ni metodología de evaluación. Tampoco se describe ninguna innovación técnica concreta (decodificación especulativa, atención lineal, etc.) más allá del fusionado de tareas en una sola pasada.

## Capacidades

- Traducción de habla a texto en inglés desde malayalam, inglés o mezcla malayalam+inglés (code-switching).
- Preservación de términos en inglés, nombres de medicamentos y números dentro del texto de salida.
- Entrada de audio de hasta 30 segundos (16 kHz mono) por petición.
- Compatible con la API chat de OpenAI a través de vLLM (`endpoints_compatible`).
- Soporte de `--limit-mm-per-prompt '{"audio": 1}'` en vLLM, es decir, una entrada de audio por prompt.
- Uso recomendado con el prompt `Translate the following audio into English:` y `temperature 0`.
- No se documentan tool calling, capacidades de agente, visión ni modo de razonamiento explícito.

## Casos de uso

- Dictado clínico en malayalam: un médico graba notas de consulta en malayalam o malayalam+inglés y obtiene texto en inglés para el historial electrónico, con los nombres de fármacos y dosis conservados en su forma original.
- Traducción de notas de enfermería: sesiones de 30 segundos o menos divididas en fragmentos, procesadas en paralelo, para convertir notas de turno en malayalam a inglés revisable.
- Documentación de recetas y prescripciones: el modelo preserva nombres de medicamentos y números, lo que reduce el riesgo de corrupción de dosis durante la traducción, aunque el autor advierte de errores.
- Transcripción y traducción de consultas telefónicas o telemedicina: al aceptar code-switching, maneja conversaciones reales donde el paciente alterna malayalam e inglés.
- Investigación clínica cualitativa: traducción rápida de entrevistas con pacientes en malayalam a inglés para análisis posterior.
- Herramientas de accesibilidad para personal sanitario: generación de resúmenes en inglés a partir de dictados en malayalam en entornos donde el inglés es el idioma administrativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El model card no reporta métricas de WER, BLEU, chrF ni evaluaciones clínicas. Únicamente menciona cualitativamente que "es una v0, así que comete errores, incluidos con nombres de medicamentos y dosis".

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16 y ~7,94 mil millones de parámetros, el peso ronda los 15-16 GB, por lo que se recomienda GPU de 24 GB o más (indicado explícitamente en el model card).
- Con `--quantization fp8` los pesos bajan a ~8 GB, pero junto con la caché KV y el procesador de audio siguen siendo necesarias GPUs de gama alta.
- GPU recomendadas: A100, H100, L40S o RTX 4090 (24 GB). El model card indica "one GPU (24 GB or more)".
- Cabe en consumer GPU de gama alta: RTX 4090 (24 GB) o RTX 3090 (24 GB) con fp8 y `--gpu-memory-utilization 0.85`.
- Opciones de despliegue: vLLM (`vllm>=0.36`) con la configuración del model card (`--quantization fp8 --max-model-len 2048 --limit-mm-per-prompt '{"audio": 1}' --gpu-memory-utilization 0.85 --port 8000`) y cliente de ejemplo en `client_example.py`.
- No se documenta soporte para llama.cpp, Ollama, TGI ni cuantizaciones GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parayu v0 (ohcnetwork) | 7.941.100.874 | 30 s audio; max-model-len 2048 | ASR + traducción ml/en -> en | Indic Open Model License v1.0 + términos Gemma 4 | Hugging Face |
| Indic-Translate (bodhan-ai) | no disponible | no disponible | Traducción de indicios | no disponible en la información | Hugging Face |
| Gemma 4 E4B-it (google) | no disponible | no disponible | Multimodal texto/imagen | Apache 2.0 (según NOTICE citado) | Hugging Face |
| Whisper (OpenAI) | no disponible | 30 s audio | ASR (sin traducción a inglés desde malayalam con preservación de términos) | MIT (no confirmado en la información) | Ampliamente disponible |

La comparativa con Whisper se incluye solo como referencia de categoría ASR; los datos de modelo no provienen de la información proporcionada y deben verificarse. No hay alternativas open-source directamente comparables en la información disponible para traducción de habla malayalam+inglés con preservación de términos clínicos.

## Limitaciones y advertencias

- Es una versión v0 experimental; el propio autor advierte de errores, específicamente con nombres de fármacos y dosis.
- No es un dispositivo médico; su salida debe revisarse siempre antes de uso clínico.
- Ventana de audio limitada a 30 segundos: dictados más largos deben dividirse en pausas y enviarse en paralelo.
- Riesgo de alucinación en terminología clínica y números; usar `temperature 0` y revisión humana.
- No hay datos de benchmarks que permitan estimar la calidad real de la traducción.
- No se documenta el tamaño ni la composición del dataset de entrenamiento, ni si incluye datos clínicos reales.
- Licencia Indic Open Model License v1.0 con condiciones adicionales en la Sección 3 para ofrecer el modelo como API alojada; además debe cumplirse con los términos del modelo upstream Gemma 4 (Apache 2.0).
- Sesgos conocidos: no disponibles.

## Enlaces

- [Modelo en Hugging Face: ohcnetwork/parayu](https://huggingface.co/ohcnetwork/parayu)
- [Modelo base: bodhan-ai/indic-translate](https://huggingface.co/bodhan-ai/indic-translate)
- [Modelo upstream: google/gemma-4-E4B-it](https://huggingface.co/google/gemma-4-E4B-it)
- [Organización OHC](https://ohc.network)
- [Repositorio vLLM](https://github.com/vllm-project/vllm)
- Documentación de la licencia Indic Open Model License v1.0 en `LICENSE.md` del repositorio del modelo
- Aviso de términos upstream en `NOTICE` del repositorio del modelo
