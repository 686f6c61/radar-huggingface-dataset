# Phoonnx/vits-hf_community_srxz_sage-voice-pt-br

## Resumen

vits-hf_community_srxz_sage-voice-pt-br es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su uso con la libreria ONNX homonima. El modelo original procede de srxz/sage-voice-pt-br, desarrollado por el autor srxz, y esta orientado a la sintesis de voz en portugues de Brasil (pt-BR). Phoonnx se encarga de la conversion a ONNX y de la integracion con su ecosistema de inferencia, que incluye el plugin ovos-tts-plugin-phoonnx para asistentes OVOS.

El modelo resuelve el problema de la sintesis de voz local y ligera en portugues brasileno, con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en entornos con recursos limitados. La entrada de texto se convierte a fonemas espeak en alfabeto IPA antes de la sintesis, lo que exige la presencia de espeak-ng o del port espyak en el sistema.

La relevancia actual radica en su licencia MIT, su formato ONNX listo para produccion y su integracion con el ecosistema OVOS/Mycroft, lo que facilita su uso en asistentes de voz de codigo abierto sin depender de servicios en la nube. No se dispone de informacion sobre el numero de parametros ni sobre la longitud de contexto, ya que se trata de un modelo TTS y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | portugues de Brasil (pt-BR) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak (alfabeto IPA) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. VITS sintetiza forma de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales mas alla de las propias de VITS. El modelo fue empaquetado por Phoonnx a partir del release original de srxz, y la unica transformacion documentada es la conversion a ONNX para su ejecucion con la libreria phoonnx. La entrada de texto se procesa mediante scriptconv, que normaliza el texto y lo convierte a fonemas espeak en alfabeto IPA.

## Capacidades

- Sintesis de voz (text-to-speech) en portugues de Brasil a partir de texto plano.
- Conversion de texto a fonemas espeak en alfabeto IPA como paso previo a la sintesis.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el asistente OVOS/Mycroft a traves del plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js, con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- No dispone de capacidades de vision, audio de entrada ni modo thinking.

## Casos de uso

- Asistentes de voz locales en OVOS/Mycroft: el modelo se selecciona mediante el plugin ovos-tts-plugin-phoonnx en mycroft.conf, permitiendo sintesis de voz en portugues de Brasil sin conexion a servicios en la nube.
- Lectura de notificaciones y avisos en portugues: integrado en pipelines de domotica o sistemas de alertas, el modelo convierte mensajes de texto en audio WAV para su reproduccion en altavoces.
- Accesibilidad para personas con discapacidad visual: sintesis de contenido textual en portugues brasileno con un modelo ligero de 0,1 GB que puede ejecutarse en hardware modesto.
- Generacion de audiolibros o podcasts en pt-BR: el modelo permite convertir grandes volumenes de texto en audio de forma local, sin costes por peticion.
- Pruebas de integracion continua de sistemas TTS: al ser ONNX y MIT, puede incluirse en pipelines de CI/CD para validar la sintesis de voz en portugues sin dependencias externas.
- Prototipado de interfaces conversacionales en portugues: desarrolladores que necesiten un TTS rapido y local para demos o pruebas de concepto pueden usar phoonnx con este modelo sin infraestructura GPU dedicada.
- Aplicaciones web con phoonnx.js: el modelo puede ejecutarse en el navegador mediante phoonnx.js, habilitando sintesis de voz en cliente para aplicaciones web en portugues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (0,1 GB) sugiere que el modelo es muy ligero y probablemente puede ejecutarse en CPU.
- GPU recomendadas: no disponible; por el tamano, no requiere GPU dedicada y deberia funcionar en CPU.
- Cabe en GPU consumer: previsiblemente si, dado el tamano reducido del modelo, aunque no se confirma en la documentacion.
- Opciones de despliegue: libreria phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS/Mycroft, y phoonnx.js en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano |
|---|---|---|---|---|---|
| vits-hf_community_srxz_sage-voice-pt-br | VITS | pt-BR | MIT | ONNX | 0,1 GB |
| srxz/sage-voice-pt-br (upstream) | VITS | pt-BR | MIT (segun upstream) | no disponible | no disponible |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | MIT | ONNX | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta portugues de Brasil (pt-BR); no se ha documentado soporte para otros idiomas.
- La entrada debe pasar por fonemizacion espeak; si se usa espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No es un modelo de lenguaje: no soporta razonamiento, codigo, tool calling ni agentes.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (aplicable a TTS como artefactos o pronunciaciones incorrectas) ni limitaciones de contexto.
- La licencia MIT permite uso comercial, pero se recomienda verificar los terminos del release upstream (srxz/sage-voice-pt-br) antes de su explotacion.
- Requiere instalar espeak-ng en el sistema o el extra phoonnx[espeak] para el port espyak; sin esta dependencia el modelo no puede procesar texto.
- No se han publicado benchmarks ni metricas objetivas de calidad de sintesis (MOS, WER) en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_srxz_sage-voice-pt-br
- Modelo upstream: https://huggingface.co/srxz/sage-voice-pt-br
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
