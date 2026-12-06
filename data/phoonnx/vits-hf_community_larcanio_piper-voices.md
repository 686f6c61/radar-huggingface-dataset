# Phoonnx/vits-hf_community_larcanio_piper-voices

## Resumen

Phoonnx/vits-hf_community_larcanio_piper-voices es un empaquetado del modelo de sintesis de voz VITS originalmente publicado por el usuario larcanio en el repositorio larcanio/piper-voices. El modelo concreto empaquetado es vits-es_ar-daniela-espeak, una voz en espanol de Argentina que convierte texto en audio mediante fonemas generados con espeak-ng. El autor del empaquetado es Phoonnx, el proyecto responsable de la libreria ONNX de text-to-speech del mismo nombre, mantenida por TigreGotico.

El modelo resuelve el problema de la sintesis de voz local y ligera en espanol rioplatense: al estar exportado a ONNX, puede ejecutarse sin GPU y sin dependencias de frameworks pesados, lo que lo hace apto para asistentes de voz embebidos, sistemas domoticos y aplicaciones de escritorio. Su integracion con el ecosistema OVOS (Open Voice OS) y con el plugin ovos-tts-plugin-phoonnx permite desplegarlo como modulo TTS en asistentes de codigo abierto.

La relevancia actual del modelo es acotada: se trata de un empaquetado de inferencia, no de un modelo entrenado desde cero, con 103 descargas y sin likes en el momento de la consulta. Su interes reside en la licencia MIT, el tamano reducido del repositorio (0,1 GB) y la posibilidad de ejecucion en CPU, mas que en innovaciones arquitectonicas. No se dispone de informacion sobre el numero de parametros ni sobre la longitud de contexto, ya que VITS no opera con contexto de texto en el sentido de los modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto de texto extenso) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX; el empaquetado no documenta variantes cuantizadas) |
| Idiomas soportados | espanol de Argentina (es-AR) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz end-to-end que combina un codificador de texto, un prior variacional condicionado por alineamiento monotono y un decodificador generativo entrenado con aprendizaje adversarial, junto con un discriminador multiperiodo. El modelo empaquetado recibe fonemas en alfabeto IPA generados por espeak-ng y produce formas de onda de audio directamente, sin etapa intermedia de mel-espectrograma separada en la inferencia. El repositorio no documenta el numero de parametros, el volumen de datos de entrenamiento ni la composicion del corpus utilizado por larcanio.

El empaquetado de Phoonnx anade una capa de integracion: la normalizacion y conversion de texto se delega en la libreria scriptconv, que aplica el fonemizador EspeakPhonemizer del modulo scriptconv_copyleft.phonemizers.mul. La model card advierte de que los fonemas producidos por espeak-ng y por espyak (el port en Python que se instala con el extra phoonnx[espeak]) pueden diferir, lo que puede provocar errores de pronunciacion en algunas palabras si no se instala espeak-ng de forma nativa. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Sintesis de voz a partir de texto en espanol de Argentina (es-AR), con salida en formato WAV.
- Generacion de audio a partir de fonemas IPA mediante espeak-ng, con normalizacion de texto previa a cargo de scriptconv.
- Ejecucion en CPU mediante ONNX Runtime, sin requerir GPU.
- Integracion como plugin TTS en OVOS mediante ovos-tts-plugin-phoonnx, configurable en mycroft.conf.
- Uso en navegador a traves de phoonnx.js, con entrada por espeak o unicode.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales de vision o audio de entrada.
- No soporta cambio de idioma: la voz esta limitada a es-AR.

## Casos de uso

- Asistentes de voz domoticos con OVOS: el modelo se instala como modulo TTS mediante el plugin ovos-tts-plugin-phoonnx y se selecciona la voz piper_community/larcanio/es-AR_daniela en mycroft.conf, lo que permite respuestas habladas en espanol rioplatense en dispositivos de bajos recursos sin GPU.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ejecutarse sobre ONNX Runtime en CPU, puede sintetizar mensajes cortos con baja latencia y sin depender de servicios en la nube, lo que reduce costes y evita enviar texto a terceros.
- Generacion de audiolibros o contenido narrado en espanol de Argentina: la voz permite convertir lotes de texto en ficheros WAV mediante la API de phoonnx, adecuada para pipelines de publicacion de contenido en lote.
- Accesibilidad para personas con discapacidad visual: integrado en lectores de pantalla o aplicaciones de escritorio, el modelo ofrece una voz local en es-AR con licencia MIT, lo que facilita su inclusion en distribuciones de software libre.
- Pruebas automatizadas de interfaces de voz: los equipos pueden generar respuestas sinteticas reproducibles en es-AR para validar sistemas de reconocimiento de voz o de dialogos sin depender de grabaciones humanas.
- Demos web de sintesis de voz: mediante phoonnx.js, el modelo puede ejecutarse en el navegador con entrada espeak o unicode, lo que permite ofrecer una demo de TTS en espanol rioplatense sin backend.
- Prototipado de asistentes telefonicos o IVR en es-AR: el modelo puede generar avisos y menus de voz en un servidor sin GPU, aunque para produccion a gran escala seria necesario evaluar el throughput y la calidad frente a alternativas comerciales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta exportado a ONNX y esta pensado para ejecucion en CPU. No se documenta el uso de memoria en GPU.
- GPU recomendadas: no disponible; no se requiere GPU para la inferencia basica.
- Cabe en GPU de consumo: si, aunque no es su modo de despliegue previsto; el repositorio ocupa 0,1 GB, por lo que el modelo y sus dependencias caben holgadamente en cualquier GPU de consumo moderna.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos TTS de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/vits-hf_community_larcanio_piper-voices (este modelo) | VITS | no disponible | es-AR | MIT | ONNX | Hugging Face, 103 descargas |
| larcanio/piper-voices (upstream) | VITS (Piper) | no disponible | multiple, incluye es-AR | no disponible en esta ficha | no disponible | Hugging Face |
| Otras voces VITS de la coleccion Phoonnx | VITS | no disponible | varias | MIT (segun la coleccion) | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta espanol de Argentina (es-AR); no es multilingue y no se debe usar para otros idiomas o variantes sin evaluacion previa.
- La pronunciacion puede ser incorrecta si se usa espyak en lugar de espeak-ng nativo, segun advierte la propia model card, por diferencias en los fonemas generados.
- Al ser un modelo TTS, no razona ni genera texto; no debe evaluarse con criterios de modelos de lenguaje (MMLU, HumanEval, GSM8K).
- No se documentan sesgos especificos, pero al ser una voz entrenada con datos de larcanio, puede reflejar sesgos de prosodia, acento o estilo presentes en el corpus original, que no se detalla.
- Riesgo de alucinacion en el sentido de pronunciacion erronea o entonacion inadecuada en textos con abreviaturas, numeros o palabras extranjeras, ya que la normalizacion depende de scriptconv y espeak-ng.
- La licencia MIT permite uso comercial, pero la model card remite a los terminos del release upstream (larcanio/piper-voices), que no se detallan en la informacion disponible; conviene verificar esa licencia antes de un despliegue comercial.
- El modelo tiene un uso muy bajo (103 descargas, 0 likes) y no se han publicado benchmarks ni evaluaciones de calidad, por lo que su robustez en produccion no esta validada.
- La fecha de creacion indicada (2026-11-14) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio; conviene verificarlo antes de citar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_larcanio_piper-voices
- Upstream: https://huggingface.co/larcanio/piper-voices
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
