# Phoonnx/vits-fi_fi-harri_tapani_ylilammi-low

## Resumen

vits-fi_fi-harri_tapani_ylilammi-low es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su ecosistema de voces Mimic 3 y empaquetado por Phoonnx en formato ONNX para su libreria de TTS. El modelo sintetiza voz en finlandes (fi-FI) a partir de texto convertido previamente a fonemas espeak en alfabeto IPA, y corresponde a una variante de baja calidad ("low") de la voz harri-tapani-ylilammi.

El modelo resuelve la necesidad de disponer de una voz finlandesa ligera y ejecutable localmente dentro de pipelines de sintesis de voz en Python y en el asistente OVOS. Su tamano de repositorio de 0,1 GB y su formato ONNX lo hacen adecuado para despliegues con recursos limitados, frente a modelos TTS neuronales de mayor tamano.

Es relevante ahora porque Phoonnx esta reempaquetando el catalogo historico de voces VITS de Mimic 3 en formato ONNX moderno, lo que permite reutilizar voces entrenadas hace anos en librerias actuales sin depender del stack original de Mycroft. La ficha refleja exclusivamente la informacion disponible en la model card y los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech end-to-end) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | finlandes (fi-FI) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Autor original | Mycroft AI |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz neuronal end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en entrenamiento, y que genera la forma de onda directamente a partir de la representacion fonetica. La model card no detalla el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino adicional; esa informacion no esta disponible.

La particularidad tecnica del empaquetado es que la entrada no es texto plano sino fonemas espeak en alfabeto IPA, obtenidos mediante `EspeakPhonemizer` de la libreria `scriptconv`. El front-end de texto normaliza y convierte la entrada antes de pasarla al modelo. La model card advierte que el uso del port `espyak` en lugar de `espeak-ng` puede provocar errores de pronunciacion en algunas palabras, ya que algunos fonemas difieren entre ambas implementaciones.

## Capacidades

- Sintesis de voz en finlandes (fi-FI) a partir de texto.
- Generacion de audio en formato WAV mediante `voice.synthesize_wav(text, wav_file)`.
- Integracion con el asistente OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en Python mediante la libreria phoonnx y en navegador mediante phoonnx.js.
- Entrada basada en fonemas espeak en alfabeto IPA, con normalizacion previa por scriptconv.
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.
- No dispone de capacidades multilingues: solo finlandes.

## Casos de uso

- Asistente de voz local en finlandes: el modelo se integra en OVOS mediante `ovos-tts-plugin-phoonnx` y permite sintetizar respuestas habladas en fi-FI sin depender de servicios en la nube, gracias a su formato ONNX y su reducido tamano.
- Lectura de contenido en aplicaciones de accesibilidad: se puede usar para convertir texto a voz en finlandes en lectores de pantalla o aplicaciones de accesibilidad que requieran una voz ligera ejecutable en local.
- Generacion de avisos y locuciones automatizadas: adecuado para producir mensajes de voz pregrabados en finlandes para sistemas de megafonia, IVR o notificaciones, dado su bajo coste computacional.
- Prototipado de interfaces conversacionales en finlandes: util para desarrolladores que necesiten validar rapidamente un flujo de voz en fi-FI antes de invertir en un modelo TTS de mayor calidad.
- Sintesis en navegador con phoonnx.js: la voz puede ejecutarse en el cliente mediante el demo de TigreGotico, lo que permite aplicaciones web de TTS en finlandes sin backend.
- Investigacion y evaluacion de voces VITS historicas: sirve como referencia para comparar el rendimiento y la calidad de voces Mimic 3 reempaquetadas frente a modelos TTS mas recientes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el tamano del repositorio (0,1 GB) sugiere un modelo muy ligero que probablemente cabe en cualquier GPU consumer, aunque no se confirma.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: probable por el tamano, pero no confirmado por el autor.
- Opciones de despliegue: libreria phoonnx en Python, plugin `ovos-tts-plugin-phoonnx` para OVOS y phoonnx.js en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo TTS.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-fi_fi-harri_tapani_ylilammi-low | VITS | fi-FI | no aplica | CC-BY-SA-4.0 | ONNX | Hugging Face (Phoonnx) |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | no aplica | variable | ONNX | Hugging Face (coleccion VITS) |
| Voces originales de Mycroft Mimic 3 | VITS | varios | no aplica | variable | formato Mimic 3 | GitHub MycroftAI/mimic3-voices |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta finlandes (fi-FI); no es multilingue.
- La calidad es la variante "low" de la voz, por lo que cabe esperar una fidelidad inferior a la de voces de mayor calidad.
- El uso de `espyak` en lugar de `espeak-ng` puede provocar pronunciaciones erroneas en algunas palabras, segun advierte la model card.
- Requiere espeak-ng instalado en el sistema o el extra `phoonnx[espeak]` para el front-end fonetico.
- Riesgo de alucinacion acustica o artefactos en la sintesis, inherente a los modelos TTS; no cuantificado en la informacion disponible.
- La licencia CC-BY-SA-4.0 permite uso comercial pero exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integracion en productos propietarios.
- No se detallan sesgos conocidos ni limitaciones de contexto; no aplica contexto en el sentido de LLM.
- La fecha de creacion del repositorio (2026-11-14) y el bajo numero de descargas (99) sugieren un modelo reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fi_fi-harri_tapani_ylilammi-low
- Repositorio upstream (MycroftAI/mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/fi_FI/harri-tapani-ylilammi_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
