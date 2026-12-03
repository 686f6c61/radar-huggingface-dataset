# svonava/edda-v0.2-da-onnx

## Resumen

Edda v0.2 DA ONNX es una conversión al formato ONNX del modelo de reconocimiento automático del habla `danish-foundation-models/edda-v0.2`, desarrollado originalmente por el Alexandra Institute en el marco del proyecto CoRal y publicado por Danish Foundation Models. El modelo base es un ajuste fino de `openai/whisper-large-v3-turbo` especializado en danés, y esta versión ONNX lo empaqueta para inferencia en navegador mediante Transformers.js y ONNX Runtime Web, con variantes para WebGPU y WebAssembly/CPU.

El problema que resuelve esta conversión es la ausencia de un export ONNX cuantizado listo para navegador del modelo original. El autor fragmenta los pesos externos en trozos de menos de 256 MB para facilitar el almacenamiento en caché del navegador y respetar sus límites de memoria, e incluye dos perfiles de precisión: `q4f16` para WebGPU y `uint8` (encoder) más `q4` (decoder) para CPU/WASM. Se preservan las salidas de atención cruzada en las capas 2 y 3 del decoder para habilitar marcas de tiempo a nivel de palabra.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue, no de un modelo nuevo. Su utilidad reside en ejecutar transcripción de voz en danés íntegramente en el cliente, sin enviar audio a un servidor. El repositorio ocupa 1,6 GB y acumula 54 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), exportado a ONNX |
| Parametros totales | no disponible (el modelo base Whisper large-v3-turbo ronda los 809 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no especificada en la model card) |
| Tipos de cuantizacion | q4f16 (WebGPU), uint8 (encoder WASM), q4 (decoder WASM) |
| Idiomas soportados | danes (da) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (con ficheros de datos externos fragmentados) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3-turbo, un transformer encoder-decoder con atención estándar diseñado para transcripción de audio. El modelo original `edda-v0.2` es un ajuste fino de ese checkpoint sobre datos en danés, realizado por el Alexandra Institute dentro del proyecto CoRal. No se dispone en la información proporcionada de detalles sobre el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO; la model card de esta conversión no los reproduce.

La innovación técnica de este repositorio es exclusivamente de despliegue: la conversión a ONNX con fragmentación de pesos externos por debajo de 256 MB, la doble variante de cuantización para WebGPU y WASM, y la conservación de las salidas de atención cruzada en las capas 2 y 3 del decoder para producir marcas de tiempo por palabra. No hay modificaciones en los pesos ni en los términos de licencia respecto al modelo original.

## Capacidades

- Reconocimiento automático del habla (ASR) en danés, con tarea de transcripción configurable.
- Generación de marcas de tiempo a nivel de palabra gracias a la preservación de la atención cruzada en las capas 2 y 3 del decoder.
- Inferencia en navegador mediante WebGPU (perfil `q4f16`) o WebAssembly/CPU (perfil `uint8` + `q4`).
- Integración con la librería `@huggingface/transformers` (Transformers.js) mediante el pipeline `automatic-speech-recognition`.
- Entrada de audio como `Float32Array`; no se documentan otras modalidades.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento multimodal más allá del audio.

## Casos de uso

- Transcripción de reuniones en danés directamente en el navegador: el modelo procesa el audio en el cliente con WebGPU, evitando enviar grabaciones a un servidor y reduciendo el riesgo de exposición de datos confidenciales.
- Subtitulado de vídeo con marcas de tiempo por palabra: la conservación de la atención cruzada en las capas 2 y 3 permite generar subtítulos sincronizados a nivel de palabra para contenido en danés.
- Dictado por voz en aplicaciones web: integrado mediante Transformers.js, permite convertir voz a texto en formularios y editores sin backend de ASR.
- Herramientas de accesibilidad: transcripción en tiempo real de audio para personas con dificultades auditivas en páginas web en danés, ejecutándose localmente en el dispositivo.
- Aplicaciones de escritorio o extensiones con WASM: en entornos sin GPU, el perfil `uint8` + `q4` permite transcripción en CPU dentro del navegador o en runtimes WASM.
- Procesamiento por lotes de archivos de audio en un servicio web estático: al no requerir servidor de inferencia, se puede desplegar como aplicación estática que transcribe ficheros localmente.
- Prototipado rápido de pipelines de voz en danés: la disponibilidad de un export ONNX listo para usar reduce el trabajo de conversión y cuantización previo a la experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los ficheros ONNX suman aproximadamente 1,2 GB entre encoder y decoder en sus variantes, por lo que la huella en memoria ronda ese orden de magnitud según el perfil elegido.
- GPU recomendadas: cualquier GPU compatible con WebGPU en el navegador; no se especifican modelos concretos (A100, H100, RTX 4090) en la información proporcionada.
- Compatibilidad con GPU de consumo: sí, en la medida en que el navegador exponga WebGPU; el perfil `uint8` + `q4` está pensado para CPU/WASM sin GPU.
- Opciones de despliegue: Transformers.js con ONNX Runtime Web (WebGPU o WASM). No se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| svonava/edda-v0.2-da-onnx | no disponible | no disponible | da | Apache 2.0 | ONNX |
| danish-foundation-models/edda-v0.2 | no disponible | no disponible | da | Apache 2.0 | safetensors (presumible, no confirmado) |
| openai/whisper-large-v3-turbo | no disponible | no disponible | multilingue | MIT | safetensors, entre otros |

La comparación relevante es con el modelo original `edda-v0.2`, del que esta conversión hereda pesos y licencia pero añade cuantización y formato ONNX para navegador. Frente a Whisper large-v3-turbo, la diferencia principal es la especialización en danés del ajuste fino. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta danés; no debe esperarse un rendimiento fiable en otros idiomas.
- Al ser una conversión cuantizada (q4f16, uint8, q4), puede existir una degradación de precisión respecto al modelo original en fp32/fp16, aunque no se cuantifica en la información disponible.
- Riesgo de alucinación inherente a los modelos Whisper, especialmente en audio con ruido, silencios largos o habla solapada; no se documentan medidas específicas de mitigación.
- No se documentan sesgos conocidos del modelo base ni del ajuste fino en danés.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los términos del modelo original y del checkpoint Whisper subyacente (MIT) para atribuciones.
- El tamaño del repositorio (1,6 GB) y la fragmentación en múltiples ficheros pueden complicar el almacenamiento en caché en navegadores con límites estrictos.
- No hay garantías de soporte de WebGPU en todos los navegadores ni en todos los dispositivos; el perfil WASM es la alternativa, con mayor latencia previsible.
- El modelo tiene 54 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svonava/edda-v0.2-da-onnx
- Modelo original: https://huggingface.co/danish-foundation-models/edda-v0.2
- Checkpoint base de Whisper: https://huggingface.co/openai/whisper-large-v3-turbo
- Documentación de Transformers.js: https://huggingface.co/docs/transformers.js
