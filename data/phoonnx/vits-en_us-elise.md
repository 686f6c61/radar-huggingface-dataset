# Phoonnx/vits-en_us-elise

## Resumen

vits-en_us-elise es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original fue desarrollado por redromnon y publicado como parte del ecosistema Piper TTS; Phoonnx lo redistribuye en formato ONNX junto con la integracion necesaria para ejecutarlo en Python y en el asistente OVOS. La voz resultante sintetiza habla en ingles estadounidense (en-US) a partir de texto normalizado y convertido a fonemas espeak.

El modelo resuelve el problema de disponer de una voz TTS ligera, de codigo abierto y ejecutable en CPU, integrable en asistentes de voz y aplicaciones de sintesis en tiempo real. Su relevancia radica en el formato ONNX y la licencia MIT, que facilitan el despliegue en produccion sin dependencias de GPU ni de servicios en la nube. El repositorio ocupa aproximadamente 0,1 GB, lo que sugiere un modelo compacto orientado a inferencia rapida.

La ficha se basa en la informacion disponible en Hugging Face y en la model card; los datos no publicados se indican explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en-US (ingles estadounidense) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un modelo generativo de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial durante el entrenamiento. VITS produce audio de forma directa a partir de fonemas, sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline de inferencia. La entrada de texto se convierte a fonemas espeak en alfabeto IPA mediante la libreria scriptconv, que normaliza el texto y lo transforma al formato esperado por el modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las propias de VITS. El modelo upstream es redromnon/piper-tts-elise, y Phoonnx lo empaqueta en ONNX para su ejecucion con su libreria.

## Capacidades

- Sintesis de voz en ingles estadounidense (en-US) a partir de texto.
- Entrada de texto basada en fonemas espeak en alfabeto IPA.
- Ejecucion en CPU mediante ONNX, sin requerir GPU.
- Integracion con Python a traves de phoonnx y con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Generacion de audio WAV mediante la API `synthesize_wav`.
- Soporte de normalizacion y conversion de texto mediante scriptconv.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se integra como plugin TTS y permite sintetizar respuestas habladas en ingles dentro de un asistente domestico, gracias a su formato ONNX y su ejecucion en CPU.
- Lectura de notificaciones y alertas: se puede usar para convertir mensajes de texto en audio en aplicaciones de monitorizacion o sistemas de alerta, con baja latencia y sin dependencia de servicios externos.
- Accesibilidad: sintesis de voz para lectores de pantalla o aplicaciones de apoyo a personas con discapacidad visual, ejecutable localmente y con licencia MIT.
- Generacion de audiolibros o contenido narrado: el modelo permite convertir texto largo en audio de forma por lotes, aunque la calidad y naturalidad no se han documentado.
- Pruebas y prototipado de pipelines TTS: al ser un modelo ligero en ONNX, sirve para validar integraciones de sintesis en aplicaciones antes de migrar a modelos mayores.
- Integracion en aplicaciones web mediante phoonnx.js: la version JavaScript permite ejecutar la voz en el navegador con entrada espeak o unicode, segun la documentacion del proyecto.
- Sistemas de respuesta interactiva de voz (IVR): sintesis de mensajes pregrabados o dinamicos en ingles para centralitas telefonicas, con despliegue en servidores sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecucion en CPU mediante ONNX.
- GPU recomendadas: no disponibles; no se requiere GPU para su funcionamiento.
- Cabe en GPU consumer: no aplica, al ser un modelo ONNX de aproximadamente 0,1 GB orientado a CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Parametros | Contexto |
|---|---|---|---|---|---|---|
| vits-en_us-elise (Phoonnx) | VITS | en-US | MIT | ONNX | no disponible | no aplica |
| redromnon/piper-tts-elise | VITS | en-US | no disponible | no disponible | no disponible | no aplica |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | MIT (segun coleccion) | ONNX | no disponible | no aplica |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al ser un modelo entrenado con datos no especificados, puede presentar sesgos de pronunciacion o prosodia.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la sintesis puede producir pronunciaciones incorrectas en palabras fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo soporta en-US; no se documentan otros idiomas. La entrada debe ser texto en ingles y pasar por el fonemizador espeak.
- Dependencia de espeak-ng: sin espeak-ng instalado, la calidad de la sintesis puede degradarse; el uso de espyak puede producir errores de pronunciacion en algunas palabras, segun la model card.
- Restricciones de licencia: licencia MIT, que permite uso comercial, pero se recomienda revisar los terminos del modelo upstream redromnon/piper-tts-elise, ya que la model card indica que la version upstream establece sus propios terminos.
- Caveats para produccion: no se han publicado benchmarks de calidad (MOS, WER) ni datos de latencia; se recomienda evaluar la inteligibilidad y naturalidad antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-elise
- Modelo upstream: https://huggingface.co/redromnon/piper-tts-elise
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Arquitectura VITS (referencia en la coleccion): https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
