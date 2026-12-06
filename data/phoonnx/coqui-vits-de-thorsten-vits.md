# Phoonnx/coqui-vits-de-thorsten-vits

## Resumen

El modelo `coqui-vits-de-thorsten-vits`, publicado por el usuario Phoonnx en Hugging Face, es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, originalmente desarrollado por Coqui a partir de su toolkit TTS (version 0.7.0). Phoonnx lo ha empaquetado en formato ONNX para su uso con su propia libreria de inferencia `phoonnx`, lo que permite ejecutar el modelo sin depender del framework original de Coqui. El modelo sintetiza voz en aleman (`de`) a partir de texto normalizado y fonemas IPA generados mediante el fonemizador gruut.

La relevancia de esta ficha es practica: se trata de un artefacto de despliegue, no de un modelo entrenado desde cero por Phoonnx. El interes reside en que permite integrar un TTS aleman de calidad en entornos Python y en el ecosistema OVOS (Open Voice OS) mediante un plugin especifico, con una licencia Apache 2.0 declarada por el upstream. El repositorio ocupa aproximadamente 0,1 GB y acumula 82 descargas en el momento de la consulta.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto (concepto poco aplicable a TTS) ni los datos exactos de entrenamiento del modelo original. Esta ficha refleja unicamente lo documentado en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | aleman (`de`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas gruut en alfabeto IPA |
| Libreria de inferencia | phoonnx (Python) |
| Tamano del repositorio | ~0,1 GB |
| Pipeline | text-to-speech |
| Autor upstream | Coqui |
| Version upstream | TTS v0.7.0 (`tts_models--de--thorsten--vits`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un decoder de audio HiFi-GAN, entrenados de forma adversarial junto con un discriminador multi-periodo. El resultado es un modelo que genera waveform directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia. Esta ficha no incluye detalles sobre el numero de tokens de audio, la composicion del dataset Thorsten ni si hubo ajuste con RLHF, ya que la model card no los proporciona.

El empaquetado de Phoonnx convierte los pesos originales de Coqui a ONNX y delega la normalizacion de texto y la fonemizacion en la libreria `scriptconv`, usando el fonemizador `GruutPhonemizer` del modulo `scriptconv.phonemizers.mul` (extra `scriptconv[gruut]`). El modelo upstream `de-thorsten-vits` forma parte del catalogo de voces de Coqui TTS y esta asociado al corpus Thorsten, un dataset de voz alemana de dominio publico ampliamente usado en TTS. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz en aleman a partir de texto plano, con salida en formato WAV mediante `voice.synthesize_wav`.
- Fonemizacion automatica de entrada mediante gruut (IPA), lo que abstrae al usuario de la conversion texto-fonema.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en Python puro mediante la libreria `phoonnx`, sin dependencia del framework Coqui TTS en tiempo de inferencia.
- Formato ONNX, lo que facilita el despliegue en entornos con runtime ONNX y potencialmente en CPU.
- No soporta tool calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.
- Capacidad multilingue limitada a un unico idioma (`de`); no se documentan otras voces en este repositorio.

## Casos de uso

- Asistentes de voz en aleman sobre OVOS: el plugin `ovos-tts-plugin-phoonnx` permite seleccionar la voz `coqui/de-thorsten-vits` en `mycroft.conf` para que un asistente domestico responda en aleman sin infraestructura adicional.
- Lectura de articulos y documentos: integracion en pipelines de Python que convierten texto a WAV con `voice.synthesize_wav`, adecuado para generar audiolibros o versiones accesibles de contenido escrito en aleman.
- Sistemas de anuncios automatizados: generacion de locuciones para transporte publico, aeropuertos o comercios donde se requiere una voz alemana consistente y de baja latencia en CPU.
- Pruebas de integracion continua para TTS: al ser un artefacto ONNX pequeno (~0,1 GB), es viable incluirlo en tests automatizados que verifiquen la sintesis sin depender de servicios en la nube.
- Prototipado de interfaces conversacionales en aleman: desarrolladores que necesitan una voz local para validar flujos de dialogo antes de invertir en modelos comerciales.
- Educacion de idiomas: generacion de ejemplos de pronunciacion alemana a partir de frases de texto, con control sobre el texto de entrada y salida WAV reproducible.
- Despliegue en dispositivos con recursos limitados: el formato ONNX y el tamano reducido permiten ejecucion en entornos sin GPU dedicada, aunque no se publican cifras de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio pesa ~0,1 GB, por lo que la huella de memoria es reducida y probablemente ejecutable en CPU.
- GPU recomendadas: no documentadas. Por el tamano del artefacto, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) seria suficiente, pero no hay cifras oficiales.
- Cabe en GPU consumer: si, segun el tamano del repositorio, aunque no se confirma con datos de rendimiento.
- Opciones de despliegue: libreria `phoonnx` (Python), runtime ONNX, plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| coqui-vits-de-thorsten-vits (este) | VITS | de | Apache 2.0 | ONNX (phoonnx) | Empaquetado para phoonnx/OVOS |
| Coqui TTS `de-thorsten-vits` (upstream) | VITS | de | Apache 2.0 | Checkpoint Coqui | Requiere framework Coqui TTS |
| Otros VITS de la coleccion Phoonnx | VITS | varios | Apache 2.0 | ONNX | Mismo empaquetado, distinto idioma/voz |
| Modelos TTS comerciales (p. ej. servicios cloud) | no disponible | multi | propietaria | API | No comparables en licencia ni despliegue local |

No se dispone de datos de rendimiento comparativo (MOS, WER, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo monoidioma: solo aleman (`de`); no sintetiza otros idiomas.
- No se documentan sesgos especificos, pero al derivar del corpus Thorsten la voz y prosodia estan condicionadas por ese dataset.
- Riesgo de alucinacion no aplica en el sentido de LLM, pero si puede producir pronunciaciones incorrectas ante texto no normalizado o fuera de dominio.
- La licencia Apache 2.0 la declara el upstream (Coqui) en su lista de modelos; conviene verificar los terminos del corpus Thorsten antes de uso comercial a gran escala.
- El modelo depende de la libreria `phoonnx` y del extra `scriptconv[gruut]`; no es un artefacto autonomo fuera de ese ecosistema sin conversion adicional.
- No hay informacion sobre parametros, cuantizaciones disponibles ni rendimiento medido, lo que limita la planificacion de capacidad en produccion.
- La fecha de creacion indicada (2026) y la ausencia de likes/descargas altas sugieren un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-de-thorsten-vits
- Upstream Coqui TTS v0.7.0: https://github.com/coqui-ai/TTS/releases/download/v0.7.0_models/tts_models--de--thorsten--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
