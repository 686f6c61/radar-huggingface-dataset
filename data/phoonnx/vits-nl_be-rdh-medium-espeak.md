# Phoonnx/vits-nl_be-rdh-medium-espeak

## Resumen

vits-nl_be-rdh-medium-espeak es un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de Rhasspy, concretamente de la voz `nl/nl_BE/rdh/medium` del repositorio piper-voices. Este repositorio es un empaquetado del modelo upstream para su uso con la libreria phoonnx, que permite ejecutar la inferencia en Python y en el ecosistema OVOS.

El modelo esta especializado en neerlandes de Belgica (nl-BE) y acepta como entrada fonemas generados por espeak-ng en alfabeto IPA. Se distribuye en formato ONNX, con un tamano de repositorio de aproximadamente 0,1 GB, lo que lo hace muy ligero y adecuado para despliegues en dispositivos con recursos limitados. La licencia es MIT.

Es relevante para desarrolladores que necesiten sintesis de voz en neerlandes de Belgica dentro de asistentes de voz open source, sistemas de lectura en voz alta o pipelines de accesibilidad. Cabe senalar que el autor indica que este repositorio ha sido reemplazado por una version retrenada sobre los modelos base de Piper 1.5: `Phoonnx/vits-nl_be-rdh-medium-espeak-v2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | neerlandes de Belgica (nl-BE) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional de extremo a extremo que combina un encoder de texto, un prior normalizing flow, un decoder generativo y un discriminador adversarial entrenado de forma conjunta. VITS produce audio de forma directa a partir de la secuencia de fonemas, sin necesidad de vocoder separado.

El modelo original fue desarrollado por Rhasspy dentro del proyecto piper-voices. Segun la model card, el autor upstream reentreno esta voz sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de RLHF o DPO. La entrada de texto se procesa mediante espeak-ng para obtener fonemas en alfabeto IPA, que constituyen la entrada del modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en neerlandes de Belgica (nl-BE) a partir de texto.
- Conversion de texto a fonemas mediante espeak-ng (alfabeto IPA) como front-end.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo de sintesis de voz.
- Capacidad multilingue limitada al neerlandes de Belgica.

## Casos de uso

- Asistentes de voz open source: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en neerlandes de Belgica en asistentes domesticos autoalojados.
- Lectura en voz alta de contenido web: dado su reducido tamano (0,1 GB) y formato ONNX, puede desplegarse en servidores modestos para convertir articulos o documentos en audio nl-BE.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en neerlandes de Belgica para lectores de pantalla y aplicaciones de apoyo.
- Sistemas de anuncios automatizados: generacion de mensajes de voz en estaciones, aeropuertos o comercios dirigidos a publico de habla neerlandesa en Belgica.
- Prototipado rapido de interfaces de voz: la instalacion via `pip install --pre phoonnx` y la API de `TTSModelManager` permiten integrar la sintesis en pocas lineas de codigo Python.
- Aplicaciones web con TTS en el navegador: mediante phoonnx.js, el modelo puede ejecutarse del lado del cliente para sintesis de voz sin backend, util en demos y aplicaciones interactivas.
- Generacion de audiolibros o contenido educativo en nl-BE: el modelo puede sintetizar frases de forma local y sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; dado el tamano del repositorio (0,1 GB), la huella de memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU moderna es suficiente; no se requiere hardware de datacenter (A100, H100) para este modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, y phoonnx.js en navegador. El modelo se distribuye en formato ONNX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-nl_be-rdh-medium-espeak (este) | VITS | nl-BE | ONNX | MIT | Hugging Face (reemplazado por v2) |
| Phoonnx/vits-nl_be-rdh-medium-espeak-v2 | VITS | nl-BE | ONNX | MIT | Hugging Face |
| rhasspy/piper-voices nl/nl_BE/rdh/medium (upstream) | VITS | nl-BE | Piper | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Este repositorio ha sido reemplazado por `Phoonnx/vits-nl_be-rdh-medium-espeak-v2`, retrenado sobre los modelos base de Piper 1.5; se recomienda usar la version v2.
- El modelo solo soporta neerlandes de Belgica (nl-BE); no es multilingue.
- Requiere espeak-ng instalado para la fonemizacion; sin el, la calidad puede degradarse. La alternativa espyak puede pronunciar mal algunas palabras porque sus fonemas difieren de los de espeak-ng.
- Riesgo de alucinacion o artefactos de audio: no se documenta en la informacion disponible, pero es un riesgo inherente a los modelos generativos de voz.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; el autor indica que la licencia upstream es MIT.
- Limitaciones de contexto o idioma: al ser un modelo TTS, no tiene ventana de contexto en el sentido de los LLM; la longitud de las frases sintetizadas puede estar limitada por el diseno del modelo, aunque no se especifica.
- Para produccion, conviene validar la pronunciacion de nombres propios y terminos tecnicos, dado el front-end basado en espeak-ng.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-nl_be-rdh-medium-espeak
- Version v2 que reemplaza a este repositorio: https://huggingface.co/Phoonnx/vits-nl_be-rdh-medium-espeak-v2
- Upstream (rhasspy/piper-voices, nl/nl_BE/rdh/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/nl/nl_BE/rdh/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
