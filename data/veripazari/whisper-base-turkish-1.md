# veripazari/whisper-base-turkish-1

## Resumen

whisper-base-turkish-1 es un ajuste fino (fine-tuning) del modelo openai/whisper-base orientado al reconocimiento automático del habla (ASR) en turco. Lo desarrolló originalmente el usuario ysdede y la cuenta veripazari lo ha rearchivado y documentado en turco para la comunidad. Se distribuye bajo licencia Apache 2.0 y se integra en el ecosistema transformers con pesos en safetensors.

El modelo parte de la arquitectura encoder-decoder de Whisper (transformer) con 72.593.920 parámetros totales, un tamaño compacto que permite inferencia en GPUs de consumo. Su propósito es transcribir audio en turco con un coste computacional bajo, lo que lo hace adecuado para prototipos, pipelines de transcripción y despliegues con recursos limitados.

La relevancia actual radica en que cubre un idioma con menor representación en los modelos ASR multilingües generalistas, ofreciendo una alternativa ligera y de código abierto para transcripción en turco. El autor reporta una pérdida de validación de 0,2586 tras 40.000 pasos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 72.593.920 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper base: 30 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de openai/whisper-base: un transformer encoder-decoder diseñado para ASR, con entrada de audio convertida a espectrograma mel y salida de tokens de texto. El ajuste fino se realizó sobre múltiples conjuntos de datos (el autor no detalla la composición ni el número de tokens), partiendo de los pesos preentrenados de Whisper base.

Los hiperparámetros de entrenamiento reportados son: learning rate de 5e-05, batch size de entrenamiento 32, batch size de evaluación 16, semilla 42, optimizador Adam con betas (0,9, 0,999) y epsilon 1e-08, scheduler coseno con warmup ratio de 0,1, 40.000 pasos de entrenamiento y precisión mixta nativa (AMP). El entrenamiento se ejecutó con Transformers 4.45.2, PyTorch 2.5.1+cu124, Datasets 3.2.0 y Tokenizers 0.20.3. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automático del habla (ASR) en turco: transcripción de audio a texto.
- Pipeline de automatic-speech-recognition compatible con la librería transformers.
- Compatible con endpoints de inferencia del Hub (tag endpoints_compatible).
- No se documentan capacidades de traducción, diarización de hablantes, timestamps por palabra ni tool calling.
- No se documenta soporte multilingüe más allá del turco.
- No se documentan modos de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas en turco: el modelo convierte grabaciones de audio en texto para actas o búsqueda posterior, con un coste bajo gracias a sus 72,6 M de parámetros.
- Subtitulado de vídeo en turco: integrado en un pipeline que segmenta el audio en ventanas de hasta 30 s y genera subtítulos automáticos.
- Atención al cliente con voz: transcripción de llamadas entrantes para alimentar sistemas de análisis de sentimiento o clasificación de incidencias.
- Archivado de contenido audiovisual: digitalización de grabaciones históricas o podcasts en turco para indexación y búsqueda textual.
- Prototipado de asistentes de voz: componente ASR en aplicaciones de voz en turco que requieren despliegue en hardware modesto.
- Evaluación comparativa de ASR: modelo de referencia ligero para comparar frente a modelos multilingües más grandes en tareas específicas de turco.

## Benchmarks y rendimiento

El model-index del autor no incluye resultados de benchmarks (lista vacía). El único dato de rendimiento reportado es la pérdida de validación final de 0,2586 tras 40.000 pasos. No se han publicado resultados de benchmarks (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (72,6 M de parámetros); aproximadamente 300-500 MB en fp16.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en CPU para uso puntual.
- Cabe en GPU de consumo: sí, en tarjetas como GTX 1050, RTX 3050, RTX 4090 o incluso en CPU con latencia mayor.
- Opciones de despliegue: transformers (pipeline automatic-speech-recognition), endpoints de Hugging Face; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-base-turkish-1 | 72,6 M | audio 30 s | turco | Apache 2.0 | Hugging Face |
| openai/whisper-base | 74 M | audio 30 s | multilingüe | MIT | Hugging Face |
| openai/whisper-small | 244 M | audio 30 s | multilingüe | MIT | Hugging Face |
| whisper-base-turkish-1 (original ysdede) | 72,6 M | audio 30 s | turco | Apache 2.0 | Hugging Face |

El modelo se compara directamente con su base openai/whisper-base, del que hereda arquitectura y tamaño, pero especializado en turco. Frente a whisper-small, ofrece menor coste computacional a cambio de menor capacidad. No se dispone de datos de rendimiento comparativo (WER) en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse en turco, puede presentar sesgos propios de los datos de entrenamiento no especificados.
- Riesgo de alucinación: los modelos Whisper pueden generar texto plausible en segmentos de silencio o ruido; no se documenta mitigación específica.
- Limitaciones de contexto o idioma: solo turco; ventana de audio de 30 s por segmento (característica de Whisper base); no se documenta manejo de audio más largo sin segmentación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y conservación de avisos; el modelo base openai/whisper-base es MIT.
- Caveats para producción: la model card está incompleta (secciones de descripción, usos y datos marcadas como "Daha fazla bilgi gerekiyor" / se necesita más información); no hay benchmarks de WER ni evaluación formal; el repositorio tiene solo 31 descargas y 0 likes, lo que indica escasa validación comunitaria; el autor original es ysdede y veripazari solo rearchiva y traduce la documentación.

## Enlaces

- Hugging Face: https://huggingface.co/veripazari/whisper-base-turkish-1
- Modelo original: https://huggingface.co/ysdede/whisper-base-turkish-1
- Modelo base: https://huggingface.co/openai/whisper-base
- Plataforma del compilador: https://veripazari.com.tr
