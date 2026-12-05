# Phoonnx/vits-hf_community_colafly_piper_zh_tw

## Resumen

vits-hf_community_colafly_piper_zh_tw es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por Phoonnx para su libreria ONNX de TTS. El modelo original procede de colafly/piper_zh_tw, un checkpoint de Piper adaptado al chino tradicional de Taiwan (zh-TW) con una voz femenina. Phoonnx se limita a convertir y empaquetar los pesos en formato ONNX para que puedan ejecutarse con su runtime en Python y en el ecosistema OVOS.

El modelo resuelve la generacion de audio hablado a partir de texto en zh-TW, con una entrada intermedia de fonemas espeak en alfabeto IPA. No es un modelo de lenguaje general ni un sistema multimodal: es un sintetizador neuronal end-to-end de tamano reducido (el repositorio ocupa aproximadamente 0,1 GB), pensado para integrarse en asistentes de voz, lectores de pantalla y pipelines de audio en produccion.

Su relevancia actual es practica: ofrece una voz zh-TW lista para usar con licencia MIT, sin dependencia de servicios en la nube, y con integracion directa en OVOS mediante el plugin ovos-tts-plugin-phoonnx. La ficha se limita a los datos publicados por el autor; no hay informacion sobre arquitectura interna detallada, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (sintesis end-to-end, ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; entrada por frase) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | zh-TW (chino tradicional de Taiwan) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Libreria | phoonnx |
| Pipeline | text-to-speech |
| Tamano del repositorio | 0,1 GB |
| Voz | femenina (yt-chinese_female) |
| Autor original | colafly |
| Empaquetado | Phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decoder generativo y un discriminador adversarial en entrenamiento, con alineamiento monotono aprendido. El modelo produce formas de onda directamente a partir de fonemas, sin necesidad de un vocoder externo separado. En este caso, el checkpoint procede de colafly/piper_zh_tw y ha sido convertido a ONNX por Phoonnx para su ejecucion con su runtime.

La informacion disponible no detalla el numero de parametros, el volumen de datos de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o ajuste fino especifico. El front-end de texto no forma parte del modelo: phoonnx delega la normalizacion y la conversion a fonemas en la libreria scriptconv, que usa EspeakPhonemizer del modulo scriptconv_copyleft.phonemizers.mul, instalado con el extra scriptconv[espeak]. Es importante que los fonemas provengan de espeak-ng, ya que el port espyak puede diferir y producir errores de pronunciacion en algunas palabras.

## Capacidades

- Sintesis de voz a partir de texto en chino tradicional de Taiwan (zh-TW).
- Generacion de audio en formato WAV mediante la API voice.synthesize_wav.
- Voz femenina preentrenada (yt-chinese_female).
- Conversion de texto a fonemas espeak en alfabeto IPA como etapa previa.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en Python a traves de phoonnx y en navegador mediante phoonnx.js.
- No soporta tool calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo TTS.
- No se documentan capacidades multilingues mas alla del zh-TW.

## Casos de uso

- Asistentes de voz en OVOS: el modelo se selecciona en mycroft.conf con el plugin ovos-tts-plugin-phoonnx y la voz piper_community/colafly/zh-TW_yt-chinese_female, lo que permite dotar de voz zh-TW a un asistente domestico sin servicios externos.
- Lectura de contenido en aplicaciones web: mediante phoonnx.js se puede sintetizar texto zh-TW en el navegador, util para lectores de pantalla o articulos con accesibilidad auditiva.
- Generacion de audiolibros y podcasts: al ser un modelo local y ligero (0,1 GB), permite procesar lotes de texto por frases y generar audio sin coste por caracter.
- Avisos y notificaciones por voz: integrado en un backend Python, puede sintetizar mensajes dinamicos en zh-TW para sistemas de megafonia, transporte o alertas industriales.
- Prototipado de interfaces conversacionales: sirve para validar flujos de voz en zh-TW antes de invertir en voces comerciales, gracias a su licencia MIT y a su facil instalacion con pip.
- Sistemas embebidos y edge computing: el formato ONNX y el tamano reducido permiten desplegarlo en dispositivos con recursos limitados donde no cabe un modelo TTS de mayor tamano.
- Dooblaje de contenido educativo: sintesis de material didactico en chino tradicional para plataformas de e-learning, con control local del pipeline y sin dependencia de APIs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) es previsible que quepa en GPU consumer, pero el autor no publica cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada por el autor; el formato ONNX sugiere ejecucion en CPU o GPU sin requisitos especificos documentados.
- Opciones de despliegue: phoonnx (Python), plugin ovos-tts-plugin-phoonnx para OVOS y phoonnx.js en navegador.
- Dependencias: espeak-ng instalado en el sistema (por ejemplo, apt install espeak-ng) o el extra pip install --pre "phoonnx[espeak]" con el port espyak.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vits-hf_community_colafly_piper_zh_tw | VITS | zh-TW | MIT | ONNX | Empaquetado por Phoonnx; voz femenina |
| colafly/piper_zh_tw | VITS (Piper) | zh-TW | no disponible en la informacion | no disponible | Modelo upstream del que deriva este checkpoint |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | MIT (segun coleccion) | ONNX | Misma libreria y runtime; idiomas distintos |

No se dispone de datos de rendimiento ni de parametros para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo limitado a zh-TW; no se documenta soporte de otros idiomas ni de code-switching.
- La calidad de pronunciacion depende de espeak-ng: con el port espyak algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- No hay informacion publicada sobre sesgos, alucinaciones (en TTS, artefactos o prosodia incorrecta) ni evaluaciones de calidad subjetiva (MOS).
- La licencia MIT se declara en el empaquetado, pero la model card remite a los terminos del release upstream; conviene verificar la licencia de colafly/piper_zh_tw antes de un uso comercial.
- El repositorio tiene pocas descargas (125) y ningun like, lo que indica una validacion comunitaria escasa.
- No se documentan requisitos de hardware, latencia ni throughput, por lo que el dimensionamiento en produccion requiere pruebas propias.
- Al ser un modelo TTS, no debe emplearse para tareas de comprension, razonamiento o generacion de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_colafly_piper_zh_tw
- Modelo upstream: https://huggingface.co/colafly/piper_zh_tw
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
