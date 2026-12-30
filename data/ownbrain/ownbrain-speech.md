# ownbrain/ownbrain-speech

## Resumen
OwnBrain speech model es una réplica exacta de los ficheros ONNX int8 del modelo de reconocimiento automático del habla Parakeet TDT 0.6B v3 de NVIDIA, convertidos originalmente por Ilya Stupakov. La publica el proyecto ownbrain con el único objetivo de garantizar que su aplicación Android OwnBrain pueda descargar una versión inmutable y concreta de los ficheros para conversaciones de voz, notas de voz y comandos hablados, ejecutándose íntegramente en el dispositivo sin enviar grabaciones a la nube.

Técnicamente es un modelo TDT (Token-and-Duration Transducer) de 0,6 mil millones de parámetros, cuantizado a 8 bits en formato ONNX, con soporte para nueve idiomas (inglés, alemán, español, francés, sueco, danés, finés, polaco y checo) y una ventana de audio pensada para inferencia en tiempo real en hardware móvil. Su relevancia ahora radica en que demuestra un patrón de distribución de pesos de IA para móviles: versionado exacto de artefactos ONNX pequeños (~0,7 GB en total) y verificación por SHA-256, reproducible y compatible con ejecución offline.

No es un modelo entrenado por ownbrain ni introduce mejoras propias; cualquier usuario que quiera usar el ASR en sus propios proyectos debe acudir al repositorio original de NVIDIA o al de istupakov, que contienen documentación y ficheros más actuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer), encoder + decoder_joint |
| Parametros totales | 0,6 B (modelo base Parakeet TDT 0.6B v3) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de ASR por segmentos de audio; ventana concreta no especificada en la model card) |
| Tipos de cuantizacion | int8 (ONNX quantized) |
| Idiomas soportados | en, de, es, fr, sv, da, fi, pl, cs |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (`encoder-model.int8.onnx`, `decoder_joint-model.int8.onnx`, `nemo128.onnx`, `vocab.txt`) |

## Arquitectura y entrenamiento
El modelo subyacente es Parakeet TDT 0.6B v3 de NVIDIA, un sistema de reconocimiento automático del habla basado en arquitectura Transducer con decodificación Token-and-Duration (TDT). Esta variante predice simultáneamente el siguiente token y su duración, lo que permite emitir varios tokens por paso del decodificador y reduce el número de pasos de inferencia frente a un transducer clásico, algo crítico en dispositivos móviles donde el coste por paso es alto.

Los ficheros incluidos son una conversión directa a ONNX con cuantización de 8 bits realizada por Ilya Stupakov (repositorio `istupakov/parakeet-tdt-0.6b-v3-onnx`, commit `30888a17aa193ffcca9f8c9348bc03cee370bcc5`). OwnBrain no ha modificado ningún byte de los pesos. Se incluye además el extractor de características `nemo128.onnx` (139 764 bytes) y el vocabulario `vocab.txt` (93 939 bytes). No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo etapas de RLHF o DPO; esos datos corresponden a la model card original de NVIDIA, no a esta réplica.

## Capacidades
- Reconocimiento automático del habla (ASR) en nueve idiomas: inglés, alemán, español, francés, sueco, danés, finés, polaco y checo.
- Descodificación TDT con predicción conjunta de token y duración, optimizada para streaming y baja latencia.
- Ejecución íntegramente en el dispositivo (on-device) mediante runtime ONNX, sin dependencia de red.
- Integración pensada para aplicaciones Android (conversaciones de voz, notas de voz, comandos hablados).
- Verificación de integridad por SHA-256 de cada fichero, con versionado exacto que garantiza reproducibilidad.
- No soporta generación de texto libre, razonamiento, visión, tool calling ni agentes: es exclusivamente un modelo de transcripción.
- No hay modo "thinking" ni capacidades multimodales más allá del audio de entrada.

## Casos de uso
- Transcripción de notas de voz en Android: la app graba audio y lo pasa por `encoder-model.int8.onnx` + `decoder_joint-model.int8.onnx` en local, sin subir la grabación a servidores, lo que cumple con requisitos de privacidad y RGPD para datos personales.
- Comandos de voz offline: el modelo se ejecuta en el propio teléfono y permite dictar acciones (abrir apps, crear recordatorios) sin conectividad; los 0,7 GB de artefactos caben en el almacenamiento de la app.
- Conversaciones de voz en tiempo real: la variante TDT reduce el número de pasos del decodificador, algo necesario para mantener latencia baja en diálogos interactivos.
- Subtitulado local de grabaciones cortas: útil en apps de grabadora o reuniones que necesitan transcripción sin salida a internet; basta empaquetar los ficheros ONNX con el runtime correspondiente.
- Dictado multilingüe: los nueve idiomas permiten al usuario alternar entre ellos sin descargar modelos distintos, útil para usuarios bilingües en España (español/inglés/francés/alemán).
- Verificación reproducible de una versión concreta de pesos: el repositorio sirve como espejo inmutable (con hashes SHA-256 documentados) para auditorías de cadena de suministro en aplicaciones que exigen builds deterministas.
- Prototipado de ASR en bordes con recursos limitados: los ficheros int8 son la referencia directa para evaluar el rendimiento de Parakeet en SoCs ARM sin reentrenar.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada: los artefactos int8 suman ~0,67 GB (652 MB encoder + 18 MB decoder_joint + 0,14 MB nemo128 + 0,09 MB vocab), por lo que la inferencia necesita del orden de 0,7-1 GB de memoria residente, asumiendo un margen para el runtime ONNX.
- GPU recomendadas: no disponible (el modelo está pensado para CPU/NPU móvil); en escritorio puede ejecutarse en CPU o en GPU con proveedor ONNX Runtime (CUDA, ROCm, Metal), pero no se especifican cifras de rendimiento.
- Cabe en GPU de consumo: sí, en cualquier GPU con ~1 GB de VRAM libre (RTX 3060 12 GB, RTX 4090, etc.); también en Raspberry Pi o SoC móviles con 2 GB de RAM disponibles.
- Opciones de despliegue: ONNX Runtime (mobile, CPU, CUDA, CoreML, NNAPI), integración directa en Android mediante el runtime ONNX; no está preparado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un LLM ni usa GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ownbrain/ownbrain-speech (esta ficha) | 0,6 B | int8 ONNX | 9 (en, de, es, fr, sv, da, fi, pl, cs) | CC BY 4.0 | HF, ~0,7 GB |
| nvidia/parakeet-tdt-0.6b-v3 | 0,6 B | fp32/bf16 (formato original) | 9 | CC BY 4.0 | HF (modelo base) |
| istupakov/parakeet-tdt-0.6b-v3-onnx | 0,6 B | int8 y otras variantes ONNX | 9 | CC BY 4.0 | HF (conversión de referencia) |
| Whisper small (OpenAI) | ~244 M | fp16/int8 GGUF | ~99 idiomas | MIT | HF, llama.cpp, faster-whisper |

El modelo de esta ficha es funcionalmente idéntico a `nvidia/parakeet-tdt-0.6b-v3` e `istupakov/parakeet-tdt-0.6b-v3-onnx`: mismos parámetros, misma arquitectura y mismos idiomas. Frente a Whisper small, Parakeet TDT 0.6B v3 ofrece una arquitectura de transducer optimizada para latencia y streaming y soporte para nueve idiomas, mientras que Whisper cubre más idiomas y tiene un ecosistema de despliegue más amplio. No se han publicado números comparativos en la información disponible.

## Limitaciones y advertencias
- No es un modelo propio de ownbrain: la licencia CC BY 4.0 obliga a mantener la atribución a NVIDIA y a Ilya Stupakov; la model card indica explícitamente que NVIDIA y Stupakov no avalan a OwnBrain.
- Solo admite nueve idiomas; no cubre, por ejemplo, portugués, italiano, catalán, euskera o gallego, lo que limita su uso en España para hablantes de esas lenguas.
- No es un modelo de propósito general: no realiza generación de texto, resumen, traducción ni razonamiento; solo transcribe audio.
- Al ser una réplica de una versión antigua concreta (commit `30888a17...`), no incorporará mejoras ni correcciones futuras de NVIDIA o Stupakov; la propia model card recomienda usar los repositorios originales para nuevos proyectos.
- No incluye documentación sobre sesgos, tasas de error por acento, ruido o dominio; en producción conviene validar con audio real del caso de uso.
- La cuantización int8 puede degradar la precisión respecto al modelo en fp32/bf16 de NVIDIA, aunque la magnitud no está cuantificada en la información disponible.
- No hay descargas ni "likes" registrados en Hugging Face en el momento de la consulta, por lo que el soporte de la comunidad es mínimo; conviene auditar los SHA-256 antes de integrarlo en un pipeline.
- El tamaño del repo (0,7 GB) y la ausencia de un runtime incluido implican que la app debe empaquetar o descargar el runtime ONNX por separado.

## Enlaces
- Repositorio principal: https://huggingface.co/ownbrain/ownbrain-speech
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversión ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Commit exacto de la conversión: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx/tree/30888a17aa193ffcca9f8c9348bc03cee370bcc5
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/legalcode.en
