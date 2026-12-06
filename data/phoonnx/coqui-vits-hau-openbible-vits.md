# Phoonnx/coqui-vits-hau-openbible-vits

## Resumen

El modelo `coqui-vits-hau-openbible-vits`, publicado por Phoonnx bajo el identificador `Phoonnx/coqui-vits-hau-openbible-vits`, es un sistema de sintesis de voz (text-to-speech) basado en la arquitectura VITS y entrenado originalmente por Coqui para el idioma hausa (`ha`). Phoonnx lo ha reempaquetado en formato ONNX para que pueda ejecutarse con su libreria de inferencia `phoonnx`, lo que permite su integracion en entornos Python y en el asistente de voz OVOS mediante el plugin `ovos-tts-plugin-phoonnx`. El modelo procede del paquete original `tts_models--hau--openbible--vits` publicado en la version v0.6.2 del repositorio de Coqui TTS.

La relevancia de esta ficha radica en que cubre un idioma de bajos recursos como el hausa, para el que existen pocos sistemas TTS abiertos y funcionales. Al estar empaquetado en ONNX, el modelo puede desplegarse sin depender del framework completo de Coqui, lo que reduce la huella de dependencias y facilita su uso en produccion. El repositorio ocupa aproximadamente 0,1 GB y acumula 84 descargas en Hugging Face en el momento de la consulta.

No se dispone de informacion publica sobre el numero de parametros, la longitud de contexto (no aplica en TTS) ni los detalles exactos del dataset de entrenamiento mas alla del nombre `openbible`, que sugiere un corpus basado en la Biblia abierta en hausa. La licencia declarada es CC-BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | hausa (`ha`) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | ONNX (empaquetado para la libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador generativo basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de adversario y de reconstruccion espectrograma. El modelo genera formas de onda directamente a partir de caracteres, sin necesidad de un vocoder externo. En este caso, la entrada de texto se procesa mediante el `GraphemePhonemizer` de la libreria `scriptconv`, que normaliza el texto y lo convierte en la secuencia de grafemas que espera el modelo, sin pasar por un fonemizador basado en fonemas.

El modelo fue entrenado originalmente por Coqui y publicado en su repositorio de modelos v0.6.2. El nombre `openbible` indica que el corpus de entrenamiento proviene de una Biblia de dominio abierto en hausa. No se dispone de informacion publica sobre el numero de horas de audio, el numero de tokens de texto ni si se aplicaron tecnicas de RLHF o DPO (no habituales en TTS clasico). Phoonnx se limita a convertir los pesos originales a ONNX y a empaquetarlos para su inferencia con su propia libreria.

## Capacidades

- Sintesis de voz a partir de texto en hausa, con salida en formato WAV.
- Entrada basada en grafemas (caracteres), sin necesidad de transcripcion fonetica manual.
- Generacion end-to-end de forma de onda, sin vocoder separado.
- Integracion con la libreria `phoonnx` en Python mediante `TTSModelManager` y `voice.synthesize_wav`.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Normalizacion y conversion de texto delegadas a `scriptconv`.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- **Lectura de textos en hausa para accesibilidad**: el modelo puede convertir articulos, documentos o mensajes en voz para usuarios con discapacidad visual o dificultades de lectura, gracias a su entrada por grafemas que simplifica la preparacion del texto.
- **Asistente de voz en OVOS**: mediante el plugin `ovos-tts-plugin-phoonnx` y la configuracion en `mycroft.conf`, se puede dotar a un asistente domotico de una voz en hausa para responder consultas y confirmar acciones.
- **Locucion automatizada de contenido religioso o educativo**: dado que el corpus de entrenamiento proviene de OpenBible, el modelo es especialmente adecuado para narrar pasajes biblicos o material didactico en hausa con una prosodia coherente con ese dominio.
- **Generacion de audiolibros y podcast en hausa**: se puede segmentar un texto largo en frases y sintetizar cada una con `voice.synthesize_wav`, concatenando los WAV resultantes para producir audio de larga duracion.
- **Sistemas de anuncios y avisos publicos**: integrado en una aplicacion de megafonia o notificaciones, el modelo puede generar avisos en hausa de forma local sin depender de servicios en la nube.
- **Prototipado de interfaces conversacionales en hausa**: al ejecutarse sobre ONNX y con una huella de repositorio de 0,1 GB, es viable desplegarlo en entornos de desarrollo y maquetas de producto para validar experiencias de voz antes de invertir en modelos mayores.
- **Investigacion en TTS de bajos recursos**: sirve como linea base reproducible para comparar tecnicas de sintesis en hausa, al estar disponible publicamente con licencia CC-BY-SA 4.0 y en formato ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y la naturaleza de VITS, es previsible que quepa en GPU consumer con pocos GB de VRAM, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; el formato ONNX sugiere que puede ejecutarse en CPU y en GPU de gama media, pero no se aportan datos concretos.
- Opciones de despliegue: libreria `phoonnx` (Python) y plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|---|
| `Phoonnx/coqui-vits-hau-openbible-vits` | VITS | hausa (`ha`) | no disponible | no aplica | CC-BY-SA 4.0 | ONNX |
| Modelos VITS de Coqui para otros idiomas (coleccion Phoonnx) | VITS | varios | no disponible | no aplica | variable segun modelo | ONNX |
| Modelos TTS multilingues de gran escala | no disponible | varios | no disponible | no aplica | variable | variable |

No se dispone de datos de rendimiento comparativo entre este modelo y alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta hausa (`ha`); no se ha validado para otros idiomas.
- Al estar entrenado sobre un corpus tipo OpenBible, el dominio y el estilo prosodico pueden estar sesgados hacia texto religioso, con posible degradacion en registros coloquiales o tecnicos.
- Riesgo de alucinacion acustica: en TTS, esto se manifiesta como pronunciaciones erroneas, omisiones o artefactos en palabras fuera del vocabulario de entrenamiento.
- La licencia CC-BY-SA 4.0 obliga a compartir las obras derivadas bajo la misma licencia y a atribuir al autor original; es necesario revisar las condiciones antes de un uso comercial.
- No se dispone de informacion sobre sesgos de genero, edad o dialecto dentro del hausa.
- El modelo depende de la libreria `phoonnx` y de `scriptconv`; su integracion en produccion requiere mantener estas dependencias.
- No se han publicado metricas objetivas (MOS, WER, latencia) que permitan evaluar su calidad frente a alternativas.
- La fecha de creacion del repositorio (2026-11-14) y la de actualizacion (2026-11-16) son las registradas en Hugging Face; conviene verificar su vigencia antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-hau-openbible-vits
- Repositorio original de Coqui TTS (modelo v0.6.2): https://github.com/coqui-ai/TTS/releases/download/v0.6.2_models/tts_models--hau--openbible--vits.zip
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion de modelos VITS empaquetados para phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
