# Phoonnx/vits-en_us-sam-medium-espeak

## Resumen

vits-en_us-sam-medium-espeak es un modelo de sintesis de voz (text-to-speech) de la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX homonima. El modelo original procede del proyecto Piper de Rhasspy, concretamente de la voz `en_US/sam/medium`, y ha sido reempaquetado para funcionar con el ecosistema phoonnx, que lo integra tanto en Python como en el asistente OVOS. Su funcion principal es convertir texto en ingles estadounidense en audio inteligible, partiendo de fonemas generados por espeak-ng en alfabeto IPA.

El modelo resuelve el problema de disponer de una voz TTS ligera, de codigo abierto y ejecutable en local, sin dependencia de servicios en la nube. Con un tamano de repositorio de 0,1 GB, esta pensado para entornos con recursos limitados, como asistentes de voz embebidos, dispositivos de borde o aplicaciones de escritorio. La licencia MIT facilita su integracion en productos comerciales.

Es relevante ahora porque el propio autor indica que esta version ha sido sustituida por una version retreinada sobre los modelos base de Piper 1.5 (`Phoonnx/vits-en_us-sam-medium-espeak-v2`). Por tanto, esta ficha describe una version heredada que conviene evaluar solo por compatibilidad con despliegues existentes o por interes historico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en-US |
| Licencia | MIT |
| Formato de pesos | ONNX (libreria phoonnx) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial en un unico modelo entrenado de forma conjunta. Permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado en inferencia. En este caso, la entrada no es texto crudo sino fonemas espeak-ng en alfabeto IPA, de modo que el front-end de texto (normalizacion y fonemizacion) se delega a la libreria scriptconv.

El modelo procede de Rhasspy Piper, voz `en_US/sam/medium`, y fue empaquetado por Phoonnx para su libreria ONNX. La model card no proporciona datos sobre volumen de entrenamiento, composicion del dataset, ni sobre el uso de RLHF, DPO u otras tecnicas de alineacion; estos datos no estan disponibles. El autor senala que la version upstream fue retrenada sobre los modelos base de Piper 1.5, dando lugar a la version v2 que reemplaza a este repositorio.

## Capacidades

- Sintesis de voz a partir de texto en ingles estadounidense (en-US).
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control fino de la pronunciacion.
- Integracion con el asistente OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador a traves de phoonnx.js, con demo en vivo.
- No dispone de tool calling, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo puede integrarse en OVOS como motor TTS para leer respuestas del asistente, gracias a su licencia MIT y a su reducido tamano (0,1 GB).
- Lectura de notificaciones en aplicaciones de escritorio: se puede llamar a `synthesize_wav` para convertir mensajes del sistema en audio sin depender de la nube.
- Sintesis en dispositivos de borde: al ejecutarse sobre ONNX y ocupar poco espacio, es viable en Raspberry Pi u otros equipos con recursos limitados.
- Pruebas de accesibilidad: permite generar audiolibros o lecturas de pantalla para usuarios con discapacidad visual en entornos sin conectividad.
- Desarrollo de prototipos de voz: sirve como voz base para experimentar con el pipeline phoonnx y scriptconv antes de migrar a la version v2.
- Demos web interactivas: mediante phoonnx.js, se puede ofrecer sintesis de voz en el navegador sin backend, util para paginas de demostracion o tutoriales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo ocupa 0,1 GB en disco, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: no se especifican; al ser un modelo VITS ligero, puede ejecutarse en CPU sin problemas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-en_us-sam-medium-espeak | VITS | en-US | MIT | ONNX | Version heredada, sustituida por v2 |
| vits-en_us-sam-medium-espeak-v2 | VITS | en-US | MIT | ONNX | Version retrenada sobre Piper 1.5, reemplaza a esta |
| Otras voces Piper en_US medium | VITS | en-US | MIT | ONNX | Misma familia, distintas voces |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Version obsoleta: el autor indica que la version v2 reemplaza a este repositorio, por lo que no recibira mejoras.
- Solo soporta ingles estadounidense; no es multilingue.
- Depende de espeak-ng para la fonemizacion; si se usa el port espyak, algunos fonemas difieren y pueden producir pronunciaciones incorrectas.
- No se documentan sesgos especificos, pero al ser un modelo TTS puede reflejar sesgos del corpus de entrenamiento original de Piper.
- Riesgo de alucinacion no aplica en el sentido de texto generado, pero si puede producir artefactos o pronunciaciones erroneas en palabras fuera de dominio.
- Licencia MIT: permite uso comercial, pero conviene verificar la licencia upstream de rhasspy/piper-voices, que el autor declara como MIT.
- No apto para tareas de lenguaje, razonamiento o codigo; es exclusivamente un sintetizador de voz.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-sam-medium-espeak
- Version v2: https://huggingface.co/Phoonnx/vits-en_us-sam-medium-espeak-v2
- Upstream Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/sam/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Coleccion VITS: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
