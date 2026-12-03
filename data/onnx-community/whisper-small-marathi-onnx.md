# onnx-community/whisper-small-marathi-ONNX

## Resumen

Whisper Small Marathi (ONNX) es la conversión al formato ONNX del modelo `steja/whisper-small-marathi`, un ajuste fino de OpenAI Whisper Small sobre el corpus Common Voice 11.0 en maratí. Lo publica la comunidad `onnx-community`, que se dedica a convertir modelos de Hugging Face al formato ONNX para su uso con Transformers.js y otros runtimes de inferencia. El modelo resuelve el problema del reconocimiento automático de voz (ASR) en maratí, un idioma indio con recursos limitados en comparación con el inglés.

El modelo original parte de la arquitectura encoder-decoder transformer de Whisper Small, con aproximadamente 244 millones de parámetros, y fue ajustado durante 5000 pasos sobre el split de entrenamiento del dataset Common Voice 11.0 en maratí. La conversión a ONNX permite ejecutar el modelo en el navegador mediante Transformers.js, así como en entornos de producción que requieran ONNX Runtime.

Su relevancia radica en que ofrece una vía práctica para integrar ASR en maratí en aplicaciones web y pipelines ligeros sin depender de infraestructura Python, aunque con la advertencia de que el WER reportado (18,58 %) es elevado y el modelo no ha sido validado de forma independiente.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | ~244 millones (heredados de whisper-small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (característica de Whisper) |
| Tipos de cuantizacion | no disponible (el repo contiene múltiples variantes ONNX; no se detalla en la información) |
| Idiomas soportados | maratí (mr) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo base es Whisper Small, un transformer encoder-decoder con atención multi-cabeza estándar, diseñado originalmente por OpenAI para ASR multilingüe. El ajuste fino se realizó sobre el dataset `mozilla-foundation/common_voice_11_0` en configuración `mr` (maratí), con los siguientes hiperparámetros: learning rate 1e-5, batch total de 64 (16 por dispositivo en 4 GPUs), optimizador Adam, scheduler lineal con 500 pasos de warmup y 5000 pasos de entrenamiento en precisión mixta nativa (AMP). No se reporta el número de tokens de audio ni la composición exacta del dataset más allá de Common Voice 11.0.

La conversión a ONNX se realizó automáticamente mediante el Space `onnx-community/convert-to-onnx`, sin que se documenten optimizaciones adicionales como decodificación especulativa o cuantización específica. El modelo original fue entrenado con Transformers 4.25.1 y PyTorch 1.13.0. No se menciona el uso de RLHF ni DPO, algo esperable en un modelo ASR.

## Capacidades

- Reconocimiento automático de voz (ASR) en maratí, transcribiendo audio a texto.
- Ejecución en navegador mediante Transformers.js y ONNX Runtime Web.
- Inferencia en entornos con ONNX Runtime (Python, C++, etc.).
- Procesamiento de ventanas de audio de hasta 30 segundos, con la posibilidad de encadenar ventanas para audios más largos.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta visión, audio generativo ni otras modalidades.
- Capacidad multilingüe limitada al maratí (el ajuste fino especializa el modelo en ese idioma).

## Casos de uso

- Transcripción de audio en maratí en aplicaciones web: el modelo puede ejecutarse directamente en el navegador con Transformers.js, permitiendo transcribir grabaciones de voz sin enviar datos a un servidor.
- Subtitulado automático de vídeos en maratí: integrado en pipelines de procesamiento de vídeo, puede generar subtítulos para contenido educativo o divulgativo en ese idioma.
- Asistentes de voz para maratí: como componente ASR en un sistema de dictado o asistente conversacional, alimentando el texto a un LLM posterior.
- Digitalización de archivos orales: transcripción de entrevistas, grabaciones históricas o material etnográfico en maratí para su indexación y búsqueda.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en contextos donde el maratí es la lengua principal.
- Investigación lingüística: generación de corpus transcritos en maratí para estudios fonéticos o de procesamiento del lenguaje, aunque con la cautela del WER elevado.
- Prototipado rápido en entornos sin GPU: al ser ONNX y ejecutable en CPU o navegador, sirve para validar ideas antes de invertir en infraestructura más pesada.

## Benchmarks y rendimiento

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Whisper Small Marathi | Common Voice 11.0 (mr) | test | WER | 18,5782 |
| Whisper Small Marathi | Common Voice 11.0 (mr) | validación (step 3000) | WER | 18,5782 |
| Whisper Small Marathi | Common Voice 11.0 (mr) | validación (step 1000) | WER | 20,0322 |
| Whisper Small Marathi | Common Voice 11.0 (mr) | validación (step 5000) | WER | 18,6046 |

Los resultados proceden del model-index declarado por el autor y de la tabla de entrenamiento de la model card. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~244 M de parámetros; en FP32 requiere aproximadamente 1 GB, en FP16 unos 500 MB y en cuantización INT8 alrededor de 250-300 MB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP32; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También puede ejecutarse en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en iGPU y navegador.
- Opciones de despliegue: Transformers.js (navegador), ONNX Runtime (Python/C++/JS), y potencialmente otros runtimes compatibles con ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo ASR de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER (Common Voice mr) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whisper Small Marathi (ONNX) | ~244 M | 30 s audio | 18,58 % | apache-2.0 | Hugging Face (ONNX) |
| openai/whisper-small | ~244 M | 30 s audio | no disponible | apache-2.0 | Hugging Face |
| steja/whisper-small-marathi | ~244 M | 30 s audio | 18,58 % | apache-2.0 | Hugging Face (PyTorch) |

La comparación con otros modelos ASR específicos para maratí no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El WER de 18,58 % es elevado para producción; implica que aproximadamente una de cada cinco palabras se transcribe incorrectamente.
- El modelo solo soporta maratí; no es multilingüe ni puede cambiar de idioma dinámicamente.
- Riesgo de alucinación en ASR: Whisper puede generar texto plausible pero incorrecto en segmentos con ruido o silencio.
- Sesgos potenciales derivados del dataset Common Voice 11.0, que puede no representar todos los dialectos o registros del maratí.
- La model card original indica "More information needed" en varias secciones (descripción, usos previstos, datos de entrenamiento), lo que limita la trazabilidad.
- Licencia apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del dataset Common Voice y del modelo base Whisper.
- El repositorio ONNX no documenta qué variantes de cuantización incluye ni sus métricas específicas.
- No apto para tareas distintas del ASR.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/onnx-community/whisper-small-marathi-ONNX)
- [Modelo base en PyTorch](https://huggingface.co/steja/whisper-small-marathi)
- [Modelo original Whisper Small](https://huggingface.co/openai/whisper-small)
- [Space de conversión a ONNX](https://huggingface.co/spaces/onnx-community/convert-to-onnx)
- [Documentación de Transformers.js para ASR](https://huggingface.co/docs/transformers.js/api/pipelines#module_pipelines.AutomaticSpeechRecognitionPipeline)
- [Dataset Common Voice 11.0](https://huggingface.co/datasets/mozilla-foundation/common_voice_11_0)
