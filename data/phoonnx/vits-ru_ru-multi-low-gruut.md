# Phoonnx/vits-ru_ru-multi-low-gruut

## Resumen

vits-ru_ru-multi-low-gruut es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Mycroft AI para su sistema de voces Mimic3 y empaquetado posteriormente por Phoonnx en formato ONNX para su libreria de TTS. El modelo esta especializado en la sintesis de voz en ruso (ru-RU) y forma parte de la coleccion de voces VITS que Phoonnx distribuye a traves de Hugging Face.

El modelo resuelve el problema de la sintesis de voz offline en ruso con un consumo de recursos reducido, al estar disenado como una voz de tamano "low" (baja huella). Su integracion con phoonnx y scriptconv permite su uso tanto en Python como en el ecosistema OVOS (Open Voice OS), lo que lo hace relevante para asistentes de voz embebidos y aplicaciones de TTS en tiempo real que necesitan funcionar sin conexion.

El repositorio ocupa aproximadamente 0,1 GB y el modelo utiliza fonemas gruut en alfabeto IPA como entrada de texto, lo que proporciona una representacion fonetica estandarizada para el ruso. Su licencia CC-BY-SA-4.0 permite uso comercial con atribucion y compartir bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos ONNX; el sufijo "low" indica variante de baja huella) |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de reconstruccion y adversariales. Este enfoque permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

El modelo original fue entrenado por Mycroft AI para el sistema Mimic3, dentro del directorio `voices/ru_RU/multi_low`, lo que indica una voz multilingue o multi-hablante de tamano reducido para ruso. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a TTS). La innovacion principal en este empaquetado es la conversion a ONNX y la integracion con el front-end de texto de scriptconv mediante el fonemizador Gruut, que normaliza el texto y lo convierte a fonemas IPA antes de la sintesis.

## Capacidades

- Sintesis de voz en ruso (ru-RU) a partir de texto plano.
- Conversion de texto a fonemas IPA mediante el fonemizador Gruut integrado en scriptconv.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion offline sin dependencia de servicios en la nube.
- Modelo de baja huella (variante "low") adecuado para entornos con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision (es un modelo TTS puro).
- Capacidad multilingue limitada al ruso; no se documentan otros idiomas.

## Casos de uso

- Asistentes de voz embebidos en ruso: el modelo puede integrarse en OVOS o en aplicaciones Python para sintetizar respuestas habladas en ruso sin conexion, gracias a su formato ONNX y su baja huella de almacenamiento (0,1 GB).
- Lectura de notificaciones y alertas: en sistemas de monitorizacion o domotica que operen en ruso, el modelo puede convertir mensajes de texto en audio para alertas por voz con latencia baja.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en ruso para lectores de pantalla o aplicaciones de lectura de documentos, ejecutandose localmente en el dispositivo.
- Sistemas de atencion telefónica automatizada (IVR) en ruso: generacion de prompts de voz pregrabados dinamicamente para menus telefonicos, con la ventaja de no requerir servicios de TTS en la nube.
- Prototipado rapido de interfaces de voz: desarrolladores que necesiten validar una experiencia de voz en ruso pueden usar el modelo con pocas lineas de codigo mediante phoonnx, sin incurrir en costes de API.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de ejemplo en ruso para aplicaciones de aprendizaje, aprovechando la representacion fonetica IPA del front-end Gruut.
- Integracion en pipelines de CI/CD para pruebas de audio: el modelo puede generar audios de referencia en pruebas automatizadas de sistemas de voz, al ser determinista y ejecutable en contenedores ligeros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo VITS de baja huella empaquetado en ONNX (repo de 0,1 GB), es probable que quepa en CPU y en GPUs de gama baja, pero no se proporcionan cifras concretas.
- GPU recomendadas: no disponible; por el tamano del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si, dado el tamano reducido del repositorio, pero no se especifica.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y ejecucion via ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamano repo |
|---|---|---|---|---|---|
| vits-ru_ru-multi-low-gruut (Phoonnx) | VITS | ru-RU | CC-BY-SA-4.0 | ONNX | 0,1 GB |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | variable | ONNX | variable |
| Voces Mimic3 originales (Mycroft AI) | VITS | varios | CC-BY-SA-4.0 | varios | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- El modelo solo soporta ruso (ru-RU); no es util para otros idiomas sin un modelo especifico.
- Al ser una voz de tamano "low", la calidad de sintesis puede ser inferior a la de voces VITS de mayor tamano; no se proporcionan metricas de calidad (MOS) para confirmarlo.
- Riesgo de errores de pronunciacion en palabras fuera del vocabulario o en nombres propios, comun en sistemas TTS basados en fonemas.
- La licencia CC-BY-SA-4.0 exige atribucion y que las obras derivadas se compartan bajo la misma licencia, lo que puede ser restrictivo para productos comerciales cerrados.
- No se documentan sesgos especificos, pero al ser un modelo entrenado por Mycroft AI, puede reflejar las caracteristicas del dataset original (no disponible).
- La fecha de creacion del repositorio (2026-11-16) es posterior a la fecha actual en muchos contextos; verificar la disponibilidad real del modelo.
- No se proporcionan datos sobre el numero de parametros ni sobre el proceso de entrenamiento, lo que limita la evaluacion tecnica profunda.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-ru_ru-multi-low-gruut
- Repositorio upstream (MycroftAI/mimic3-voices): https://github.com/MycroftAI/mimic3-voices/tree/master/voices/ru_RU/multi_low
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
