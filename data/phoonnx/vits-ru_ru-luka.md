# Phoonnx/vits-ru_ru-luka

## Resumen

vits-ru_ru-luka es un modelo de sintesis de voz (text-to-speech) en ruso, concretamente en la variante ru-RU, basado en la arquitectura VITS. Lo desarrolla el autor superkeka y lo empaqueta Phoonnx para su libreria de TTS sobre ONNX, de modo que pueda ejecutarse de forma portable en Python y en el ecosistema OVOS. El modelo original forma parte del proyecto piper-tts-luka y se distribuye aqui en formato ONNX con la licencia Apache 2.0.

El modelo resuelve la conversion de texto a audio en ruso a partir de fonemas generados con espeak-ng en alfabeto IPA. No se trata de un modelo de lenguaje generativo ni de un sistema multimodal: es un sintetizador acustico VITS de tamano reducido (el repositorio ocupa 0,1 GB), pensado para sintesis de voz ligera y local, sin dependencia de servicios en la nube.

Su relevancia actual radica en que permite integrar voz rusa en asistentes y aplicaciones de escritorio o embebidas mediante la libreria phoonnx, con un coste computacional bajo y una licencia permisiva. La informacion disponible no detalla el numero de parametros ni la longitud de contexto, ya que no son magnitudes aplicables a un modelo TTS de este tipo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis de voz extremo a extremo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz neuronal de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en el entrenamiento. VITS genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia. No se dispone de informacion sobre el numero de parametros, las horas de audio de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste fino o alineamiento forzado.

La innovacion practica de este empaquetado es el front-end de texto: phoonnx delega la normalizacion y la conversion a fonemas en la libreria scriptconv, que usa EspeakPhonemizer de espeak-ng para producir la entrada IPA. El modelo se distribuye en formato ONNX, lo que permite ejecucion portable con ONNX Runtime tanto en Python como en el navegador mediante phoonnx.js. No se documentan innovaciones adicionales como decodificacion especulativa ni atencion lineal.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto escrito.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Conversion de texto a fonemas IPA con espeak-ng como front-end.
- Ejecucion local en Python a traves de TTSModelManager.
- Integracion como plugin de TTS en OVOS mediante ovos-tts-plugin-phoonnx.
- Ejecucion en navegador con phoonnx.js (entrada espeak o unicode).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Asistentes de voz en ruso: el modelo se integra en OVOS configurando el plugin ovos-tts-plugin-phoonnx en mycroft.conf, de modo que el asistente sintetice respuestas habladas en ru-RU de forma local.
- Lectura de textos y articulos: se puede pasar un parrafo en ruso a voice.synthesize_wav y volcar el resultado a un fichero WAV para generar audiolibros o versiones habladas de contenido escrito.
- Accesibilidad: sintesis de voz para lectores de pantalla o aplicaciones de asistencia que necesiten pronunciar texto ruso sin conexion a internet.
- Sistemas embebidos y de bajo consumo: al ser un modelo VITS de 0,1 GB en ONNX, puede desplegarse en dispositivos con recursos limitados donde no cabe un TTS de mayor tamano.
- Prototipado de interfaces de voz: desarrolladores que construyan demos de IVR o interfaces conversacionales en ruso pueden usar el modelo para generar respuestas de audio rapidamente.
- Aplicaciones web: mediante phoonnx.js y su demo en tigregotico.pt/demo se puede ofrecer sintesis de voz rusa en el navegador sin backend.
- Generacion de avisos y notificaciones habladas: integracion en pipelines que conviertan mensajes de texto en audio para alertas o anuncios automatizados en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamano del repositorio (0,1 GB) se espera un consumo de memoria muy bajo, aunque no se documenta una cifra concreta.
- GPU recomendadas: no disponible; el modelo esta pensado para ejecucion en CPU mediante ONNX Runtime.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el reducido tamano, aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-ru_ru-luka (este) | VITS | ru-RU | ONNX | Apache 2.0 | Hugging Face, phoonnx |
| superkeka/piper-tts-luka (upstream) | VITS (Piper) | ru-RU | Piper | Apache 2.0 | Hugging Face |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | ONNX | segun modelo | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ruso (ru-RU); no es multilingue.
- La calidad de pronunciacion depende de espeak-ng: con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Requiere instalar espeak-ng o el extra phoonnx[espeak] para el front-end de fonemas.
- No se documentan sesgos especificos, pero al ser un modelo de voz puede reflejar sesgos del corpus de entrenamiento original, del que no hay informacion.
- Riesgo de alucinacion no aplica en el sentido de generacion de texto, pero si puede producir prosodia o pronunciacion incorrecta en textos fuera de dominio.
- Licencia Apache 2.0 permite uso comercial, aunque la model card indica que la licencia la declara el proyecto upstream; conviene verificar los terminos del repositorio original.
- No hay datos publicados de benchmarks ni de latencia, lo que dificulta evaluar su calidad frente a alternativas.
- El modelo fue creado y actualizado en fechas de 2026 segun los metadatos; verificar la vigencia del empaquetado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ru_ru-luka
- Repositorio upstream: https://huggingface.co/superkeka/piper-tts-luka/tree/main/ru/ru_RU/luka/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
