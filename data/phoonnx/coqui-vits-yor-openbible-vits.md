# Phoonnx/coqui-vits-yor-openbible-vits

## Resumen

`coqui-vits-yor-openbible-vits` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la libreria `phoonnx` y el ecosistema OVOS. El modelo esta especializado en yoruba (`yo`), una lengua nigero-congolesa hablada principalmente en Nigeria y Benin, y se entrena a partir del corpus OpenBible. Su relevancia actual reside en que cubre un idioma de bajos recursos dentro del ecosistema de TTS open source, donde la mayoria de modelos comerciales no ofrecen cobertura.

El modelo no es un LLM: es un sistema TTS end-to-end que convierte texto en audio. La entrada de texto se procesa a nivel de grafemas mediante el `GraphemePhonemizer` de la libreria `scriptconv`, lo que simplifica el pipeline al no requerir un fonemizador especifico para yoruba. El repositorio pesa aproximadamente 0,1 GB, lo que refleja un modelo compacto orientado a inferencia ligera.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto (no aplica en el sentido de LLM) ni datos de entrenamiento detallados mas alla de la referencia al corpus OpenBible. La ficha se completa con los datos disponibles y se indica explicitamente cuando un dato no esta disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; la entrada es texto a nivel de grafema) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato ONNX) |
| Idiomas soportados | yoruba (`yo`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para `phoonnx`) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un encoder de texto, un prior variacional, un decoder generativo basado en normalizing flows y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. El modelo original fue entrenado por Coqui y distribuido en la release `v0.6.2_models` del repositorio `coqui-ai/TTS`. La version de Phoonnx es un reempaquetado en ONNX del checkpoint original, sin cambios en la arquitectura ni en los pesos.

El corpus de entrenamiento es OpenBible, un conjunto de grabaciones de lectura biblica en yoruba. No se dispone de informacion sobre el numero de horas de audio, la composicion exacta del dataset ni si se aplicaron tecnicas de aumento de datos o fine-tuning adicional. El front-end de texto utiliza grafemas directamente (sin fonemizacion especifica para yoruba), lo que implica que la calidad de sintesis depende de la correspondencia entre grafia y pronunciacion en el corpus de entrenamiento.

## Capacidades

- Sintesis de voz a partir de texto en yoruba (`yo`).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de `phoonnx`.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion y conversion de texto de entrada a traves de `scriptconv` (fonemizador de grafemas).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un LLM).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al yoruba; no se documentan otros idiomas.

## Casos de uso

- **Accesibilidad para hablantes de yoruba**: conversion de texto a voz para lectores de pantalla y aplicaciones de accesibilidad en yoruba, aprovechando que el modelo cubre un idioma con poca representacion en TTS comercial.
- **Asistentes de voz en OVOS**: integracion como voz de sintesis en asistentes domesticos basados en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- **Lectura automatizada de contenido biblico y religioso**: el modelo se entreno con OpenBible, por lo que es adecuado para narrar pasajes y textos de dominio religioso en yoruba.
- **Locucion de contenido educativo**: generacion de audio para materiales de aprendizaje del yoruba, dado que el front-end de grafemas facilita la entrada de texto sin transcripcion fonetica manual.
- **Prototipado de aplicaciones de voz en idiomas de bajos recursos**: al ser un modelo compacto (~0,1 GB) y ONNX, permite desplegar TTS en entornos con recursos limitados para experimentacion e investigacion.
- **Generacion de avisos y notificaciones habladas**: sintesis de mensajes cortos en yoruba para sistemas de megafonia, aplicaciones moviles o dispositivos IoT con capacidad de computo reducida.
- **Investigacion en TTS multilingue**: uso como baseline para comparar tecnicas de sintesis en yoruba frente a otros enfoques (por ejemplo, modelos multilingues o fine-tuning sobre VITS).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa ~0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en GPUs consumer de gama baja e incluso en CPU.
- GPU recomendadas: no se especifican; por el tamano del modelo, cualquier GPU con al menos 2 GB de VRAM deberia ser suficiente (estimacion orientativa, no confirmada por el autor).
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU moderna (GTX 1050 o superior) e incluso en CPU.
- Opciones de despliegue: `phoonnx` (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS, y en general cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `coqui-vits-yor-openbible-vits` (este modelo) | VITS | yoruba (`yo`) | no disponible | no aplica | CC-BY-SA 4.0 | ONNX via phoonnx |
| VITS original de Coqui (`tts_models--yor--openbible--vits`) | VITS | yoruba (`yo`) | no disponible | no aplica | CC-BY-SA 4.0 | Checkpoint Coqui TTS |
| Otros modelos VITS de Coqui para idiomas de bajos recursos | VITS | varios | no disponible | no aplica | variable | Coqui TTS / phoonnx |
| Modelos TTS multilingues comerciales | variable | multilingue | no disponible | no aplica | propietaria | APIs comerciales |

No se dispone de datos de rendimiento comparativo (MOS, WER, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- **Cobertura limitada a un solo idioma**: el modelo solo sintetiza yoruba; no es adecuado para otros idiomas.
- **Sesgo de dominio**: entrenado con OpenBible, por lo que el estilo y la prosodia pueden estar sesgados hacia el registro religioso y la lectura biblica.
- **Riesgo de alucinacion en pronunciacion**: al usar grafemas sin fonemizacion especifica, palabras con ortografia ambigua o prestamos pueden pronunciarse incorrectamente.
- **Licencia CC-BY-SA 4.0**: permite uso comercial, pero exige atribucion y que las obras derivadas se distribuyan bajo la misma licencia (share-alike). Es importante revisar las implicaciones para productos propietarios.
- **Sin datos de calidad objetivos**: no se han publicado metricas de MOS, inteligibilidad o naturalidad en la informacion disponible.
- **Dependencia del ecosistema phoonnx**: el uso esta orientado a la libreria `phoonnx` y OVOS; fuera de ese ecosistema requiere conversion o carga manual del ONNX.
- **Sin soporte de control de prosodia avanzado**: no se documentan parametros de estilo, emocion ni velocidad mas alla de los que exponga la API de `phoonnx`.
- **Fecha de creacion futura en los metadatos**: el repositorio indica fecha de creacion 2026-11-14, lo que puede deberse a un error de metadatos; conviene verificar la version y procedencia del checkpoint.

## Enlaces

- [Hugging Face: Phoonnx/coqui-vits-yor-openbible-vits](https://huggingface.co/Phoonnx/coqui-vits-yor-openbible-vits)
- [Checkpoint original de Coqui TTS (v0.6.2_models)](https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--yor--openbible--vits.zip)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion VITS de Phoonnx en Hugging Face](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
- [Repositorio Coqui TTS](https://github.com/coqui-ai/TTS)
