# Phoonnx/vits-en_gb-alan-medium

## Resumen

vits-en_gb-alan-medium es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y reempaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo genera audio a partir de texto en ingles britanico (en-GB) y se distribuye como un unico artefacto ONNX de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos TTS ligeros aptos para ejecucion en CPU.

El problema que resuelve es la sintesis de voz local y de baja latencia sin dependencia de servicios en la nube. Al estar empaquetado para phoonnx, se integra en el ecosistema OVOS (Open Voice OS) mediante el plugin ovos-tts-plugin-phoonnx, y puede ejecutarse tambien en navegador a traves de phoonnx.js. Su relevancia actual radica en que ofrece una alternativa MIT, reproducible y offline frente a APIs comerciales de TTS.

La entrada de texto no es texto plano directo: el modelo consume fonemas en alfabeto IPA generados por espeak-ng, lo que condiciona tanto la calidad de la sintesis como los requisitos de instalacion del pipeline. La voz corresponde al hablante "alan" en calidad "medium" del catalogo de voces Piper para en_GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no autoregresivo de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | en-GB (ingles britanico) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria de inferencia | phoonnx |
| Pipeline | text-to-speech |
| Upstream | rhasspy/piper-voices/en/en_GB/alan/medium |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional sobre representaciones acusticas, un decoder generativo basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. El resultado es un modelo que produce formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado en tiempo de inferencia.

En este caso, el modelo no ha sido entrenado por Phoonnx: se trata de un reempaquetado del checkpoint original de Rhasspy para Piper, en la variante en_GB/alan/medium. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF, DPO o ajuste fino adicional. La innovacion tecnica relevante es el empaquetado en ONNX para phoonnx, que permite inferencia portable en Python, OVOS y navegador, con una capa de normalizacion de texto delegada a scriptconv y fonemizacion mediante espeak-ng.

## Capacidades

- Sintesis de voz a partir de texto en ingles britanico (en-GB), con salida en formato WAV.
- Generacion de audio a partir de fonemas IPA producidos por espeak-ng, lo que permite control fino de la pronunciacion si se preprocesa el texto.
- Integracion con OVOS mediante el plugin ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Ejecucion en navegador mediante phoonnx.js, con soporte de entrada espeak o unicode.
- Inferencia local en CPU mediante ONNX, sin dependencia de GPU ni de servicios externos.
- Normalizacion de texto y conversion de script delegadas a scriptconv.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni razonamiento multi-paso: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz locales: el modelo se integra en OVOS como motor TTS por defecto para respuestas habladas en ingles britanico, con latencia baja al ejecutarse en CPU y sin enviar texto a la nube.
- Lectura de notificaciones y alertas en sistemas embebidos: al ocupar 0,1 GB y ejecutarse en ONNX, cabe en dispositivos con recursos limitados (Raspberry Pi, mini-PC) para anuncios de sistema.
- Accesibilidad web: mediante phoonnx.js se puede leer contenido de una pagina en el navegador sin backend, usando la voz en-GB para usuarios que prefieren esa variante.
- Generacion de audiolibros o podcasts de bajo coste: sintesis por lotes de textos largos en ingles britanico, con control de pronunciacion a traves de fonemas IPA.
- Pruebas automatizadas de interfaces de voz: generar utterances de referencia en en-GB para evaluar sistemas de reconocimiento de voz o de dialog management.
- Prototipado de productos de voz: validar flujos conversacionales con una voz MIT antes de invertir en voces comerciales o en entrenamiento propio.
- Kioscos y sistemas de megafonia: anuncios pregrabados o dinamicos en entornos con conectividad limitada, donde la inferencia local es un requisito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso tipico; el modelo esta pensado para ejecucion en CPU mediante ONNX. En GPU, el consumo seria minimo (por debajo de 1 GB) dado el tamano de 0,1 GB del repositorio.
- GPU recomendadas: no disponibles; cualquier GPU con soporte ONNX Runtime puede ejecutarlo, pero no es el escenario objetivo.
- Cabe en GPU de consumo: si, en cualquier GPU moderna e incluso en CPU de gama baja.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Dependencia adicional: espeak-ng (o el port espyak mediante el extra phoonnx[espeak]); con espyak algunos fonemas difieren y pueden producir pronunciaciones incorrectas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Contexto / notas |
|---|---|---|---|---|---|
| vits-en_gb-alan-medium (este) | VITS | en-GB | MIT | ONNX | Voz Piper reempaquetada para phoonnx; 0,1 GB |
| Otras voces Piper en_GB (p. ej. variantes del catalogo rhasspy/piper-voices) | VITS | en-GB | MIT (segun upstream) | ONNX | Mismo pipeline, distinto hablante o calidad; no disponible el detalle exacto |
| Alternativas TTS comerciales (p. ej. APIs en la nube) | no disponible | Multiples | Propietaria | API | Requieren conectividad y no son offline; no comparables en licencia |

No se dispone de datos de rendimiento comparativo entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles britanico (en-GB); no es multilingue.
- Requiere espeak-ng instalado para la fonemizacion; sin el, el extra espyak puede producir pronunciaciones incorrectas por diferencias en los fonemas.
- Al ser un modelo TTS, no razona ni responde preguntas: cualquier expectativa de comprension del texto es erronea.
- Riesgo de pronunciacion incorrecta en palabras fuera de dominio, nombres propios, siglas y numeros, dependiente de la normalizacion de scriptconv y de espeak-ng.
- No se han publicado metricas objetivas (MOS, WER de sintesis) en la informacion disponible, por lo que la calidad percibida no esta cuantificada.
- Licencia MIT declarada por el upstream; conviene verificar los terminos del checkpoint original de Rhasspy/Piper antes de uso comercial a gran escala.
- El modelo tiene pocas descargas (95) y ningun like en el momento de la consulta, lo que sugiere una validacion comunitaria limitada.
- No apto para clonacion de voz ni para control de emocion o prosodia mas alla de lo que permita el texto de entrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_gb-alan-medium
- Upstream Piper (voz en_GB/alan/medium): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_GB/alan/medium
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
