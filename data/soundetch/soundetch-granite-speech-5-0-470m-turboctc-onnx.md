# soundetch/soundetch-granite-speech-5.0-470m-turboctc-onnx

## Resumen

SoundEtch Granite Speech 5.0 TurboCTC ONNX es una exportación cuantizada en formato ONNX del modelo de reconocimiento automático del habla (ASR) multilingüe IBM Granite Speech 5.0 TurboCTC de 470 millones de parámetros. El paquete lo publica el usuario soundetch bajo licencia Apache 2.0 y no contiene un modelo entrenado desde cero: es una conversión del export q4f16 que IBM distribuye en su Space de navegador `granite-speech-streaming-webgpu`, con modificaciones en el grafo para añadir marcas de tiempo a nivel de token (timing).

El modelo base es un CTC Conformer multilingüe que transcribe audio mono de 16 kHz en inglés, francés, alemán, español, portugués, italiano y japonés, produciendo texto con mayúsculas y puntuación. La relevancia de esta ficha radica en que permite ejecutar ASR multilingüe de forma local en el navegador mediante ONNX Runtime Web con backend WebGPU o WebAssembly, sin depender de un endpoint de inferencia alojado.

El bundle ocupa aproximadamente 0,6 GB e incluye el grafo ONNX modificado (`granite_timing_v3_q4f16.onnx`), los pesos externos cuantizados a 4 bits con activaciones fp16 (`ctc_conformer_q4f16.onnx.data`, unos 311 MB), el vocabulario SentencePiece (`vocab.json`) y los ficheros de frontend (filtros mel y ventana STFT).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CTC Conformer (encoder convolucional + atención, cabeza CTC) |
| Parametros totales | 470 millones (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantizacion | q4f16 (pesos 4 bits, activaciones fp16) |
| Idiomas soportados | en, fr, de, es, pt, it, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo + pesos externos `.onnx.data`) |

## Arquitectura y entrenamiento

El modelo base es un CTC Conformer: un encoder que combina bloques convolucionales y de auto-atención, seguido de una cabeza de Connectionist Temporal Classification (CTC) para alineamiento secuencial sin necesidad de decodificador autorregresivo. El export q4f16 cuantiza los pesos a 4 bits y mantiene activaciones en fp16, lo que reduce el tamaño del artefacto a unos 311 MB de pesos externos.

Esta exportación no ha sido entrenada ni afinada por soundetch: se deriva del grafo `onnx-ctc/ctc_conformer_q4f16.onnx` del Space de IBM en la revisión fijada `c3f59960a21ecac56964cf3e01dd01945c3bf173`. Las modificaciones de soundetch se limitan al grafo de timing (`granite_timing_v3_q4f16.onnx`), que expone salidas adicionales para alineamiento temporal; los pesos de inferencia originales no cambian. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

Una innovación destacable del bundle es la exposición de cuatro salidas: `frame_ids` (IDs por fotograma), `token_ids` (tokens de texto tras colapsar repeticiones CTC), `ctc_scores` (puntuaciones para timing condicionado por transcripción) y `vocab_log_probs` (log-probabilidades normalizadas sobre los 16 384 tokens de texto). El vocabulario usa SentencePiece con 255 tokens especiales (ID 0 es el blank CTC) y 256 piezas de byte-fallback.

## Capacidades

- Reconocimiento automático del habla multilingüe en inglés, francés, alemán, español, portugués, italiano y japonés.
- Transcripción con mayúsculas y puntuación (texto "cased, punctuated").
- Salida CTC con alineamiento por fotograma y puntuaciones para timing condicionado por transcripción.
- Inferencia local en navegador mediante ONNX Runtime Web con backend WebGPU o WebAssembly.
- Integración con frontend de audio específico: audio mono a 16 kHz, 80 bins log-mel, deltas, apilado y padding según `frontend_config.json`.
- Soporte de cuantización q4f16 para reducir huella de memoria.
- No incluye tool calling, function calling, agentes, visión ni modo de razonamiento: es un modelo estrictamente ASR.

## Casos de uso

- Transcripción en el navegador sin servidor: aplicaciones web que transcriben audio del micrófono o de ficheros subidos ejecutando el grafo ONNX localmente con WebGPU, evitando enviar audio a un backend y reduciendo latencia de red.
- Subtitulado multilingüe en tiempo casi real: usando las salidas `frame_ids` y `ctc_scores` junto con la lógica de alineamiento de SoundEtch para generar marcas temporales por palabra en vídeos o reuniones en los siete idiomas soportados.
- Dictado por voz en aplicaciones de productividad: integración en editores o formularios web que convierten voz a texto con puntuación y mayúsculas, funcionando offline una vez descargado el bundle.
- Búsqueda y indexación de audio: transcripción por lotes de archivos de audio para alimentar índices de búsqueda textual, aprovechando la salida `vocab_log_probs` para filtrar segmentos de baja confianza.
- Accesibilidad en contenidos audiovisuales: generación de transcripciones en directo para personas con discapacidad auditiva en plataformas web, con soporte multilingüe sin cambiar de modelo.
- Análisis de llamadas o entrevistas: procesamiento local de grabaciones en centros con requisitos de privacidad, ya que la inferencia no requiere salida a red y el bundle es de código abierto bajo Apache 2.0.
- Prototipado de pipelines ASR: uso como referencia cuantizada para comparar latencia y calidad frente a otros backends (vLLM, whisper.cpp) antes de decidir un despliegue en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el bundle pesa unos 0,6 GB en disco; los pesos cuantizados ocupan unos 311 MB, por lo que la huella en memoria es del orden de 0,5-1 GB incluyendo buffers de activación, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no se especifican modelos concretos; el backend WebGPU de ONNX Runtime Web funciona en GPU integradas y dedicadas compatibles con WebGPU.
- Cabe en GPU de consumo: sí, por tamaño (sub-1 GB), aunque el rendimiento depende del backend WebGPU/WebAssembly del navegador.
- Opciones de despliegue: ONNX Runtime Web 1.26.0 (WebGPU o WebAssembly) según la documentación del autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| SoundEtch Granite Speech 5.0 TurboCTC ONNX | 470 M | no disponible | 7 idiomas | Apache 2.0 | ONNX q4f16 |
| IBM Granite Speech 5.0 TurboCTC (base) | 470 M | no disponible | 7 idiomas | Apache 2.0 | pesos originales |
| Whisper large-v3 | 1 550 M | 30 s de audio | ~99 idiomas | MIT | safetensors, GGUF |
| Whisper small | 244 M | 30 s de audio | ~99 idiomas | MIT | safetensors, GGUF |

La comparativa con Whisper se ofrece como referencia de categoría (ASR multilingüe); no se dispone de datos de rendimiento comparativos en la información proporcionada.

## Limitaciones y advertencias

- Es una exportación cuantizada, no un modelo nuevo: la calidad depende del modelo base IBM Granite Speech 5.0 TurboCTC y de la cuantización q4f16.
- El grafo modificado no es un reemplazo directo garantizado para Transformers ni Transformers.js; requiere la lógica de decodificación y alineamiento de SoundEtch para obtener marcas temporales por palabra.
- El frontend debe usar exactamente `mel_filters.bin`, `stft_window.bin` y `frontend_config.json` del bundle; sustituir tablas de otro modelo puede degradar la transcripción.
- Los archivos de commits anteriores (versión solo en inglés, `granite_timing_v2_q4f16.onnx`) no son compatibles con esta release; mezclar revisiones rompe el contrato de integración.
- El bundle no incluye la UI del Space, el grafo original, los binarios de ONNX Runtime ni Silero VAD.
- El modelo base declara idiomas multilingües, pero la metadata de Hugging Face lista solo `en`; conviene verificar el comportamiento en el resto de idiomas antes de producción.
- Riesgo de alucinación y errores en audio ruidoso o con acentos no cubiertos: no se han publicado evaluaciones al respecto.
- La atribución a IBM no implica respaldo del proyecto SoundEtch.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de modificaciones (ver `NOTICE`).

## Enlaces

- Hugging Face: https://huggingface.co/soundetch/soundetch-granite-speech-5.0-470m-turboctc-onnx
- Modelo base: https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc
- Space de IBM (origen del export): https://huggingface.co/spaces/ibm-granite/granite-speech-streaming-webgpu
- Revisión fijada del Space: https://huggingface.co/spaces/ibm-granite/granite-speech-streaming-webgpu/tree/c3f59960a21ecac56964cf3e01dd01945c3bf173/onnx-ctc
- Discusión sobre licencia: https://huggingface.co/spaces/ibm-granite/granite-speech-streaming-webgpu/discussions/2#6acd6c17d02d2f46a7b4ae77
