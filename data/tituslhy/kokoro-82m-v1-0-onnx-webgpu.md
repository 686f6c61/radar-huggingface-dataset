# tituslhy/Kokoro-82M-v1.0-ONNX-webgpu

## Resumen

Kokoro-82M-v1.0-ONNX-webgpu es una reexportacion ONNX modificada del modelo de sintesis de voz Kokoro-82M, un TTS ligero de 82 millones de parametros desarrollado originalmente por hexgrad. Esta version concreta, publicada por el usuario tituslhy, parte del export ONNX oficial de onnx-community y aplica una serie de parches de precision numerica orientados a hacer viable la inferencia en el navegador mediante ONNX Runtime Web sobre WebGPU.

El problema que resuelve es concreto y practico: el modelo fp16 oficial produce valores NaN en un 29-61% de las muestras cuando se ejecuta con ONNX Runtime Web 1.31 sobre WebGPU, tanto en Chrome como en Safari de iPhone, porque las capas AdaIN acumulan miles de valores fp16 y la reduccion desborda a Inf. Ademas, el modelo oficial genera ruido de alta frecuencia (crackles). Los parches consisten en forzar fp32 en las reducciones y en las capas finales del generador.

Es relevante para desarrolladores que quieran integrar TTS de calidad en aplicaciones web sin servidor, ejecutando la sintesis en el dispositivo del visitante. El modelo base Kokoro-82M es conocido por ofrecer una relacion calidad/tamano muy competitiva dentro de la categoria de TTS ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS2 (text-to-speech, segun tag `style_text_to_speech_2`) |
| Parametros totales | 82M (segun nombre del modelo base Kokoro-82M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | fp16 (con capas internas en fp32); fp32 disponible en el modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (modelo fp16 parcheado, 172 MB) |

## Arquitectura y entrenamiento

El modelo es un export ONNX de Kokoro-82M, que emplea una arquitectura StyleTTS2 para sintesis de voz. Los pesos son identicos a los del modelo original; la unica diferencia respecto al export fp16 oficial de onnx-community es donde se computan ciertos pasos en fp32. En concreto, todas las operaciones `ReduceMean` y `ReduceSum` se ejecutan en fp32 (cast de entrada, reduccion, cast de salida) para evitar el desbordamiento a Inf y la consiguiente generacion de NaN. Adicionalmente, las capas finales del generador (todo lo que cuelga de `/decoder/decoder/generator/` excepto `resblocks.0–2`, `ups.0`, `noise_res.0` y `noise_convs.0`) se ejecutan en fp32 para reducir el ruido de alta frecuencia, que en fp16 era aproximadamente tres veces superior al de fp32 por encima de 7 kHz.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens ni el proceso de alineacion (RLHF/DPO) en la informacion proporcionada; esos detalles corresponden al modelo original hexgrad/Kokoro-82M y no se reproducen en esta ficha. La innovacion tecnica destacable de esta variante es exclusivamente de ingenieria de despliegue: el ajuste de precision por capa para compatibilidad con WebGPU.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en ingles.
- Generacion de audio con voces predefinidas; las voces no se incluyen en este repositorio y kokoro-js las descarga desde onnx-community/Kokoro-82M-v1.0-ONNX.
- Ejecucion en navegador del cliente mediante ONNX Runtime Web con backend WebGPU.
- Compatibilidad con iPhone Safari (el modelo fp32 de 326 MB no cabe en memoria; esta version de 172 MB si esta pensada para ese escenario).
- Integracion con la libreria kokoro-js y con `@huggingface/transformers` (clase `StyleTextToSpeech2Model`).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es un modelo puramente TTS.
- Capacidad multilingue: limitada a ingles.

## Casos de uso

- Respuestas de voz en sitios web personales: es precisamente el caso de uso declarado por el autor; el modelo se ejecuta en el navegador del visitante con WebGPU y genera audio sin enviar texto a un servidor.
- Lectura de articulos y contenido textual en aplicaciones web: la sintesis local elimina costes de infraestructura y latencia de red, y el modelo de 172 MB se descarga una vez y queda en cache.
- Accesibilidad para personas con discapacidad visual: integrado en un lector web que convierte contenido en audio directamente en el dispositivo, sin depender de APIs externas de TTS.
- Asistentes conversacionales en el navegador: combinado con un LLM que corra tambien en cliente o en servidor, Kokoro aporta la capa de salida de voz manteniendo la privacidad del texto sintetizado.
- Prototipado rapido de interfaces de voz: al no requerir backend, permite a un desarrollador validar una UX de voz en una pagina estatica con kokoro-js.
- Aplicaciones educativas o de aprendizaje de ingles: al estar limitado a ingles, encaja en herramientas de practica de pronunciacion y lectura guiada.
- Demos y pruebas de concepto de TTS en WebGPU: util para evaluar el rendimiento de ONNX Runtime Web en distintos dispositivos (Chrome de escritorio, Safari de iPhone) con un modelo representativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo fp16 parcheado ocupa 172 MB en disco; el oficial fp16 ocupa 163 MB y el fp32 326 MB (descartado para iPhone Safari por memoria).
- GPU: requiere un backend WebGPU funcional; validado segun el autor en Chrome y en Safari de iPhone.
- Cabe en GPU de consumo y en dispositivos moviles; no requiere GPU de datacenter.
- Despliegue: ONNX Runtime Web con `device: "webgpu"`, `dtype: "fp16"` y `session_options: { graphOptimizationLevel: "basic" }`. La opcion "extended" vuelve a fusionar las reducciones fp32 en fp16 y reaparecen los NaN.
- Librerias: `@huggingface/transformers` (AutoTokenizer, StyleTextToSpeech2Model) y `kokoro-js` (KokoroTTS).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| tituslhy/Kokoro-82M-v1.0-ONNX-webgpu | 82M | en | ONNX fp16 parcheado | Apache-2.0 | Variante para WebGPU en navegador |
| onnx-community/Kokoro-82M-v1.0-ONNX | 82M | en | ONNX (fp16 y fp32) | Apache-2.0 | Export oficial; produce NaN en WebGPU con ORT Web 1.31 |
| hexgrad/Kokoro-82M | 82M | en | safetensors (original) | Apache-2.0 | Modelo original PyTorch |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para sintesis en castellano ni otros idiomas.
- El modelo oficial fp16 produce NaN en un 29-61% de las muestras bajo ONNX Runtime Web 1.31 sobre WebGPU; esta variante lo corrige, pero solo si se carga con `graphOptimizationLevel: "basic"`. Con "extended" el fallo reaparece.
- El ruido de alta frecuencia (crackles) se reduce con los parches, pero la informacion no cuantifica el residuo final tras la correccion.
- Las voces no estan incluidas en el repositorio; se descargan desde onnx-community/Kokoro-82M-v1.0-ONNX, lo que introduce una dependencia externa en tiempo de ejecucion.
- El modelo base Kokoro-82M puede presentar sesgos derivados de sus datos de entrenamiento; no se detallan en la informacion disponible.
- Riesgo de alucinacion en el sentido de pronunciacion incorrecta o prosodia inadecuada en textos con nombres propios, siglas o terminos poco frecuentes; no cuantificado.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original hexgrad/Kokoro-82M y de las voces utilizadas.
- El repositorio tiene un uso muy bajo (42 descargas, 1 like) y fue creado y actualizado el mismo dia (2026-11-28); no hay evidencia de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tituslhy/Kokoro-82M-v1.0-ONNX-webgpu
- Modelo base ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX
- Modelo original: https://huggingface.co/hexgrad/Kokoro-82M
- Libreria kokoro-js: no disponible en la informacion proporcionada (referenciada en la model card)
- ONNX Runtime Web: no disponible en la informacion proporcionada (referenciado en la model card)
