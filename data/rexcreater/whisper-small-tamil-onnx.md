# Rexcreater/whisper-small-tamil-onnx

## Resumen

Whisper Small Tamil ONNX es una conversión del modelo de reconocimiento automático de voz (ASR) `vasista22/whisper-tamil-small` al formato ONNX, empaquetada específicamente para su ejecución en el navegador mediante Transformers.js con backends WebGPU y WASM. El modelo original es un ajuste fino de Whisper Small de OpenAI sobre el idioma tamil (código ISO `ta`), y esta versión mantiene la licencia Apache-2.0 del modelo base.

La relevancia de esta ficha radica en que permite desplegar transcripción de voz en tamil directamente en el cliente, sin servidor ni subida de audio a la nube, algo crítico para aplicaciones de privacidad, accesibilidad y bajo consumo de red. El repositorio pesa aproximadamente 0,6 GB y combina un encoder en fp32 con un decoder cuantizado a 4 bits, una asimetría pensada para reducir el coste de memoria del decodificador autoregresivo sin degradar en exceso la representación acústica.

El modelo hereda la arquitectura y el tamaño de Whisper Small (un transformer encoder-decoder de aproximadamente 244 millones de parámetros) y está especializado exclusivamente en tamil. No se dispone de información publicada sobre el proceso de ajuste fino, los datos de entrenamiento ni métricas de evaluación en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Small) |
| Parametros totales | no disponible (Whisper Small tiene ~244 M en su version original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper procesa ventanas de audio de 30 s) |
| Tipos de cuantizacion | Encoder fp32; decoder 4-bit (`decoder_model_merged_q4.onnx`) |
| Idiomas soportados | Tamil (`ta`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `decoder_model_merged_q4.onnx`) |

## Arquitectura y entrenamiento

El modelo es una conversión ONNX del ajuste fino `vasista22/whisper-tamil-small`, que a su vez se basa en la arquitectura Whisper Small de OpenAI: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado originalmente para transcripción y traducción de voz multilingüe. La conversión separa el encoder (fp32) y el decoder (cuantizado a 4 bits y fusionado en un único grafo `decoder_model_merged_q4.onnx`), una estructura típica de los despliegues de Whisper en Transformers.js que permite ejecutar el modelo en WebGPU o WASM.

No se dispone en la información proporcionada de datos sobre el número de tokens de audio utilizados en el ajuste fino, la composición del dataset tamil, ni si se aplicaron técnicas de RLHF, DPO u otras. Tampoco se documentan innovaciones técnicas adicionales más allá de la cuantización del decoder y la fusión del grafo para inferencia en navegador.

## Capacidades

- Reconocimiento automático de voz (ASR) en tamil: transcripción de audio a texto.
- Ejecución en navegador mediante Transformers.js con backends WebGPU y WASM.
- Inferencia local sin servidor, lo que permite procesar audio sin enviarlo a la nube.
- Modelo especializado en un único idioma (tamil), sin capacidades multilingües declaradas.
- No se documenta soporte de traducción, diarización de hablantes, timestamps a nivel de palabra ni tool calling.
- No se documentan capacidades de razonamiento, código, matemáticas o visión (es un modelo exclusivamente de audio).

## Casos de uso

- Subtitulado en vivo de contenido audiovisual en tamil: el modelo puede transcribir flujos de audio de hasta 30 segundos por ventana directamente en el navegador del usuario, eliminando la necesidad de infraestructura de servidor.
- Aplicaciones de accesibilidad para personas con discapacidad auditiva: integración en páginas web que transcriban conferencias o vídeos en tamil en tiempo real mediante WebGPU.
- Asistentes de voz para atención al cliente en tamil: despliegue en el cliente para dictado de consultas sin exponer el audio del usuario a terceros.
- Herramientas de productividad con dictado por voz: extensiones de navegador o editores web que permitan redactar texto en tamil hablado, aprovechando la inferencia local.
- Archivado y búsqueda de grabaciones en tamil: transcripción por lotes en el navegador de entrevistas, reuniones o notas de voz para generar índices de texto buscables.
- Aplicaciones educativas de aprendizaje de tamil: ejercicios de pronunciación o lectura asistida que transcriban la voz del estudiante y la comparen con el texto esperado.
- Prototipado rápido sin backend: investigadores y desarrolladores pueden validar pipelines de ASR en tamil con solo un navegador, gracias a la distribución ONNX y a la integración con Transformers.js.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repositorio ocupa 0,6 GB, por lo que la huella en memoria es moderada gracias al decoder en 4 bits y al encoder fp32.
- GPU recomendadas: cualquier GPU con soporte WebGPU en el navegador (por ejemplo, integradas recientes de Intel, AMD o Apple Silicon) para el backend WebGPU; el backend WASM permite ejecución en CPU sin GPU dedicada.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de GPUs de consumo modernas y en equipos con gráfica integrada, dado el tamaño reducido del modelo.
- Opciones de despliegue: Transformers.js (WebGPU/WASM) es el destino principal; al ser ONNX, también podría ejecutarse con ONNX Runtime u otros runtimes compatibles, aunque no se documenta oficialmente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Rexcreater/whisper-small-tamil-onnx | no disponible (~244 M en Whisper Small) | ventanas de 30 s de audio | tamil | Apache-2.0 | ONNX | Hugging Face, Transformers.js |
| vasista22/whisper-tamil-small (modelo base) | no disponible (~244 M) | ventanas de 30 s de audio | tamil | no disponible en la informacion | safetensors/PyTorch (presumible) | Hugging Face |
| Whisper Small de OpenAI (original) | ~244 M | ventanas de 30 s de audio | multilingue | MIT (en el repositorio original de OpenAI) | PyTorch, ONNX, GGUF (comunidad) | OpenAI, Hugging Face |

La comparativa con otros modelos ASR específicos para tamil no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado únicamente en tamil; no debe esperarse un rendimiento correcto en otros idiomas.
- Al ser una conversión ONNX de un ajuste fino, la calidad de transcripción depende enteramente del modelo base `vasista22/whisper-tamil-small`, cuyas métricas no se documentan aquí.
- La cuantización a 4 bits del decoder puede introducir degradación adicional en la precisión de la transcripción frente al modelo original en fp32 o fp16.
- Riesgo de alucinación típico de Whisper en segmentos con silencio, ruido o audio de baja calidad; no se documentan mitigaciones específicas.
- No se documentan sesgos conocidos, pero al tratarse de un modelo entrenado sobre datos de habla tamil, puede presentar sesgos dialectales o de registro no evaluados.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base original antes de producción.
- El soporte de WebGPU depende del navegador y del sistema operativo del usuario final; el fallback a WASM puede reducir significativamente el rendimiento.
- No se dispone de información sobre el proceso de entrenamiento, los datos utilizados ni evaluaciones formales, lo que limita la confianza para despliegues críticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rexcreater/whisper-small-tamil-onnx
- Modelo base: https://huggingface.co/vasista22/whisper-tamil-small
- Transformers.js: https://github.com/huggingface/transformers.js
- Whisper (OpenAI): https://github.com/openai/whisper
