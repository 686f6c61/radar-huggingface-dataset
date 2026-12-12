# reclusive908/typhoon-whisper-turbo-ONNX

## Resumen

typhoon-whisper-turbo-ONNX es una exportacion ONNX del modelo de reconocimiento automatico del habla (ASR) typhoon-ai/typhoon-whisper-turbo, publicada por el usuario reclusive908. Se trata de una version cuantizada a 4 bits (weight-only) pensada para ejecutarse en el navegador mediante transformers.js, sobre WebGPU o WASM, sin necesidad de backend ni infraestructura de servidor. El modelo deriva de la familia Whisper de OpenAI, afinada por el equipo de Typhoon (SCB 10X) para tailandes e ingles.

La relevancia de esta ficha es practica: demuestra el patron de publicacion de variantes ONNX de modelos ASR para inferencia en cliente, un caso cada vez mas comun en aplicaciones web que necesitan transcripcion de audio sin enviar datos a un servidor. El repositorio ocupa 0,8 GB e incluye el encoder y el decoder fusionado en formato ONNX con cuantizacion de 4 bits por bloques de 32 (MatMulNBits).

Conviene subrayar que este repositorio no introduce un modelo nuevo: es un artefacto de despliegue. La autoria intelectual del modelo corresponde a typhoon-ai, y la licencia MIT del original se mantiene. La model card conserva el README fuente como SOURCE_README.md.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de Whisper, no confirmada en la informacion) |
| Tipos de cuantizacion | 4 bits weight-only (MatMulNBits, block 32) |
| Idiomas soportados | tailandes (th), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (encoder_model_q4.onnx, decoder_model_merged_q4.onnx) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Whisper, un transformer encoder-decoder disenado para transcripcion de audio a texto. El repositorio exporta dos grafos ONNX: un encoder y un decoder fusionado (decoder_model_merged), ambos cuantizados a 4 bits con la tecnica MatMulNBits y tamano de bloque 32. Esta cuantizacion reduce el peso del modelo para que quepa en memoria de navegador y pueda ejecutarse sobre WebGPU o WebAssembly.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada: no se detallan volumen de datos, composicion del dataset, ni si hubo etapas de RLHF o DPO. El autor de la exportacion indica que las configuraciones y el tokenizer se copian sin cambios del repositorio original, y que todo el credito del modelo corresponde a los autores originales. La innovacion tecnica de este artefacto es exclusivamente de despliegue: empaquetado ONNX listo para transformers.js.

## Capacidades

- Reconocimiento automatico del habla (ASR) en tailandes e ingles.
- Transcripcion de audio a texto en el navegador mediante transformers.js.
- Ejecucion sobre WebGPU o WASM, sin backend de servidor.
- Integracion directa con la libreria @huggingface/transformers mediante el pipeline automatic-speech-recognition.
- Cuantizacion 4 bits que permite cargar el modelo en entornos con memoria limitada.
- No se documentan capacidades de traduccion, diarizacion, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Transcripcion en el navegador con privacidad: el audio se procesa localmente en el cliente via WebGPU o WASM, de modo que no se envia a ningun servidor; adecuado para aplicaciones que manejan conversaciones sensibles.
- Subtitulado de contenido en tailandes e ingles: integracion en reproductores web o herramientas de edicion que necesitan generar subtitulos sin depender de una API externa.
- Aplicaciones web sin backend de inferencia: el modelo se carga con transformers.js y elimina la necesidad de mantener GPUs o servicios de ASR en produccion.
- Herramientas de accesibilidad: dictado y transcripcion en tiempo real en navegador para usuarios con dificultades de escritura, con un modelo de 0,8 GB de descarga.
- Prototipado rapido de funciones de voz: equipos que quieren validar una funcionalidad de voz en una demo web sin montar infraestructura, usando el pipeline de transformers.js.
- Uso en el proyecto ProfWhisper: el autor declara que la exportacion se hizo especificamente para esta aplicacion, por lo que encaja como componente ASR de la misma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 0,8 GB, por lo que la huella en memoria del modelo cuantizado a 4 bits es del orden de esa cifra, mas overhead de runtime.
- GPU recomendadas: no se especifican; el modelo esta pensado para WebGPU, por lo que depende de la GPU del navegador del usuario.
- Compatibilidad con GPU de consumo: si, al estar disenado para ejecucion en cliente; no se detallan modelos concretos.
- Opciones de despliegue: transformers.js sobre WebGPU o WASM; no se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| reclusive908/typhoon-whisper-turbo-ONNX | no disponible | no disponible | th, en | MIT | ONNX 4 bits |
| typhoon-ai/typhoon-whisper-turbo (base) | no disponible | no disponible | th, en | MIT (segun modelo base) | safetensors (presumible) |
| Whisper original de OpenAI | no disponible en esta ficha | no disponible | multilingue | MIT | safetensors, ONNX |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre tailandes e ingles; no es un modelo multilingue general.
- La cuantizacion a 4 bits puede degradar la precision de transcripcion respecto al modelo base en audio ruidoso o con acentos marcados.
- No hay benchmarks publicados que permitan estimar la perdida de calidad frente al modelo original.
- El rendimiento depende del navegador y de la GPU del cliente; WebGPU no esta disponible en todos los entornos.
- Riesgo de alucinacion tipico de los modelos Whisper en segmentos de silencio o audio de baja calidad.
- La licencia MIT permite uso comercial, pero el credito del modelo corresponde a typhoon-ai; conviene conservar la atribucion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/reclusive908/typhoon-whisper-turbo-ONNX
- Modelo base: https://huggingface.co/typhoon-ai/typhoon-whisper-turbo
- Proyecto ProfWhisper: https://github.com/iceman951/profwhisper
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
