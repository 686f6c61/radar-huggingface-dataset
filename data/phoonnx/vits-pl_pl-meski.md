# Phoonnx/vits-pl_pl-meski

## Resumen

`Phoonnx/vits-pl_pl-meski` es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX para su uso con la libreria phoonnx. El modelo original fue desarrollado por WitoldG dentro del proyecto `WitoldG/polish_piper_models` y este repositorio lo redistribuye como voz compatible con el ecosistema phoonnx y OVOS. Su funcion es convertir texto en polaco (`pl-PL`) en audio inteligible, tomando como entrada fonemas espeak en alfabeto IPA.

Se trata de un modelo compacto (el repositorio completo ocupa aproximadamente 0,1 GB), lo que lo hace adecuado para despliegue en entornos con recursos limitados, como asistentes de voz embebidos, dispositivos de borde o aplicaciones de escritorio. No es un modelo de lenguaje generativo: es un sintetizador acustico neuronal que transforma una secuencia de fonemas en una forma de onda.

Su relevancia actual radica en que ofrece una voz polaca de licencia MIT, integrable en pipelines de TTS mediante Python o en el navegador a traves de phoonnx.js, y compatible con el plugin `ovos-tts-plugin-phoonnx` para asistentes OVOS. La fecha de creacion del repositorio (2026-11-14) y su ultima actualizacion (2026-11-25) indican un empaquetado reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, entrada por fonemas) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | polaco (`pl-PL`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Tamano del repositorio | aproximadamente 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz neuronal de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial multi-periodo para el entrenamiento. Genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado, lo que simplifica el despliegue. El modelo aqui distribuido es una conversion a ONNX del modelo original de WitoldG, orientada a inferencia eficiente con la libreria phoonnx.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. La model card indica unicamente que la entrada son fonemas espeak en alfabeto IPA y que el front-end de texto se gestiona mediante `scriptconv` con el fonemizador `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`.

## Capacidades

- Sintesis de voz en polaco (`pl-PL`) a partir de texto.
- Conversion de texto a fonemas espeak en alfabeto IPA mediante el front-end `scriptconv`.
- Generacion de audio en formato WAV mediante `voice.synthesize_wav`.
- Integracion con asistentes OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No soporta vision, audio de entrada ni modo thinking.
- Capacidad multilingue limitada al polaco.

## Casos de uso

- Asistentes de voz para el hogar: integracion en OVOS mediante `ovos-tts-plugin-phoonnx` para dar respuestas habladas en polaco en dispositivos de domotica o altavoces inteligentes, aprovechando el tamano reducido del modelo.
- Lectura de notificaciones y alertas: sintesis de mensajes cortos en aplicaciones de escritorio o moviles que necesiten una voz polaca sin depender de servicios en la nube.
- Accesibilidad: conversion de texto a voz para personas con discapacidad visual que consuman contenido en polaco, con despliegue local que evita enviar texto a terceros.
- Audiolibros o podcasts automatizados: generacion de audio a partir de articulos o documentos en polaco, encadenando fragmentos mediante el front-end `scriptconv`.
- Pruebas de integracion en pipelines de TTS: uso como voz de referencia en entornos de desarrollo que ya emplean phoonnx, gracias a su licencia MIT y a su formato ONNX.
- Aplicaciones web interactivas: sintesis en el navegador con phoonnx.js para demos o interfaces que requieran respuestas habladas en polaco sin backend de inferencia.
- Prototipado de interfaces conversacionales: generacion rapida de respuestas de voz en entornos de investigacion sobre interaccion humano-maquina en polaco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por el tamano del repositorio (aproximadamente 0,1 GB) se espera un consumo de memoria bajo, adecuado para CPU y GPU de gama baja.
- GPU recomendadas: no disponible; al ser un modelo ONNX de ~0,1 GB, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se dispone de mediciones oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano del modelo, aunque no se confirma con datos publicados.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/vits-pl_pl-meski | VITS | pl-PL | MIT | ONNX | Hugging Face |
| WitoldG/polish_piper_models | VITS/Piper | pl-PL | no disponible en la informacion | no disponible | Hugging Face |
| Otras voces de la coleccion Phoonnx VITS | VITS | varios | MIT (segun coleccion) | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado unicamente en polaco; no admite otros idiomas.
- Requiere espeak-ng instalado o el extra `phoonnx[espeak]`; con espyak algunos fonemas difieren y pueden producir palabras mal pronunciadas.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling.
- Riesgo de pronunciacion incorrecta en palabras con fonetica irregular o prestamos linguisticos, al depender de la fonemizacion espeak.
- No se dispone de informacion sobre sesgos acusticos, calidad subjetiva (MOS) ni evaluaciones de naturalidad.
- La licencia MIT permite uso comercial, pero la model card remite a los terminos del release original de WitoldG para condiciones adicionales.
- El repositorio tiene pocas descargas (114) y ningun like, lo que sugiere poca validacion por parte de la comunidad.
- No se dispone de informacion sobre cuantizaciones alternativas ni sobre el rendimiento en produccion a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-pl_pl-meski
- Modelo original: https://huggingface.co/WitoldG/polish_piper_models
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
