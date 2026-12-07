# Phoonnx/vits-hu_hu-diana_majlinger-low-espeak

## Resumen

vits-hu_hu-diana_majlinger-low-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su suite de voces Mimic3 y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo convierte texto en hungaro (hu-HU) a audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA.

El modelo resuelve la necesidad de disponer de una voz TTS ligera y ejecutable en local para el idioma hungaro, sin depender de servicios en la nube. Su empaquetado como ONNX y su integracion con phoonnx y el ecosistema OVOS lo orientan a asistentes de voz embebidos, automatizacion de escritorio y aplicaciones de accesibilidad.

La relevancia actual del modelo es limitada pero concreta: cubre un hueco de cobertura linguistica (hungaro) dentro de un ecosistema open source de TTS, con un tamano de repositorio de solo 0,1 GB y licencia CC-BY-SA-4.0. No es un modelo de proposito general ni compite con sistemas TTS neuronales de gran escala, sino que ofrece una voz concreta integrable en pipelines existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | hungaro (hu-HU) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Autor original | Mycroft AI |
| Empaquetado | Phoonnx |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis de voz neuronal de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder generativo y un discriminador adversarial entrenado conjuntamente. VITS produce audio de forma directa a partir de fonemas sin necesidad de un vocoder separado en tiempo de inferencia, lo que reduce la latencia y simplifica el despliegue.

No se dispone de informacion sobre el numero de horas de audio de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. La model card solo indica que la voz original procede del repositorio mimic3-voices de Mycroft AI, ruta hu_HU/diana-majlinger_low, y que el autor del empaquetado es Phoonnx. La innovacion tecnica destacable es el empaquetado en ONNX para ejecucion multiplataforma y la integracion con el front-end de texto scriptconv, que normaliza el texto y lo convierte a fonemas espeak-ng.

## Capacidades

- Sintesis de voz a partir de texto en hungaro (hu-HU), con salida en formato WAV.
- Conversion de texto a fonemas mediante espeak-ng (alfabeto IPA) como paso previo a la sintesis.
- Ejecucion local en CPU o GPU a traves de ONNX Runtime, sin dependencia de servicios externos.
- Integracion con la libreria phoonnx en Python y con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio de entrada.
- Cobertura multilingue limitada exclusivamente al hungaro.

## Casos de uso

- Asistentes de voz embebidos en OVOS: el modelo se selecciona como voz TTS en mycroft.conf mediante el plugin ovos-tts-plugin-phoonnx, permitiendo respuestas habladas en hungaro en asistentes domoticos locales.
- Accesibilidad para usuarios hungaroparlantes: lectura de textos, notificaciones y documentos en voz alta en aplicaciones de escritorio o moviles, con ejecucion local que evita enviar contenido a la nube.
- Automatizacion de escritorio y scripts: generacion de avisos de voz en hungaro dentro de pipelines de automatizacion, usando la API de phoonnx para sintetizar frases cortas a WAV.
- Prototipado de interfaces conversacionales en hungaro: desarrollo de demos de IVR o chatbots de voz sin coste de API, gracias al tamano reducido del modelo (0,1 GB) y a su licencia abierta.
- Aplicaciones web con TTS en navegador: uso de phoonnx.js para sintetizar voz hungara en el cliente, con la demo disponible en tigregotico.pt/demo, sin backend de sintesis.
- Investigacion en TTS de bajos recursos: el modelo sirve como linea base para experimentos de sintesis en hungaro, comparacion de voces Mimic3 y evaluacion de front-ends fonemicos (espeak-ng frente a espyak).
- Generacion de audiolibros o contenido educativo en hungaro a pequena escala, siempre que se respete la licencia CC-BY-SA-4.0 en las obras derivadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB), el modelo es muy ligero y probablemente quepa en memoria de CPU sin GPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX pequeno, cualquier GPU moderna (RTX 3060 o superior, A100, H100) puede ejecutarlo, aunque no es necesario.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con unos pocos cientos de MB de memoria; tambien en CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador); requiere espeak-ng instalado en el sistema o el extra phoonnx[espeak] con el port espyak.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-hu_hu-diana_majlinger-low-espeak | VITS | hu-HU | 0,1 GB | CC-BY-SA-4.0 | ONNX | Hugging Face / phoonnx |
| Otras voces Mimic3 de Mycroft AI | VITS | multiples | variable | CC-BY-SA-4.0 (segun voz) | varios | mimic3-voices (GitHub) |
| Modelos TTS neuronales multilingues de gran escala | variable (p. ej. transformer) | multiples | varios GB | variable | safetensors/ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia, WER) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Cobertura linguistica exclusiva del hungaro; no sintetiza otros idiomas.
- Dependencia de espeak-ng para la fonemizacion; si se usa el port espyak, algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- Riesgo de pronunciacion incorrecta en palabras extranas, siglas o neologismos no cubiertos por las reglas de espeak-ng.
- No se dispone de datos sobre sesgos acusticos, calidad perceptual (MOS) ni robustez ante textos largos o ruidosos.
- Licencia CC-BY-SA-4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo para productos propietarios.
- El modelo es una voz concreta (diana-majlinger_low); no es un sistema TTS general ni un modelo de lenguaje, por lo que no debe evaluarse con benchmarks de razonamiento o codigo.
- No hay informacion sobre el numero de parametros ni sobre el proceso de entrenamiento, lo que limita la reproducibilidad.
- Para produccion, conviene validar la calidad de sintesis con el texto real del dominio y verificar la compatibilidad de la version de espeak-ng.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hu_hu-diana_majlinger-low-espeak
- Repositorio upstream (MycroftAI/mimic3-voices, voz hu_HU/diana-majlinger_low): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/hu_HU/diana-majlinger_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
