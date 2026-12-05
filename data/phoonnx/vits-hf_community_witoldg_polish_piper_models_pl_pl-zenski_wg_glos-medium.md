# Phoonnx/vits-hf_community_WitoldG_polish_piper_models_pl_PL-zenski_wg_glos-medium

## Resumen

Este repositorio contiene un modelo de sintesis de voz (text-to-speech) de arquitectura VITS, entrenado originalmente por WitoldG para el idioma polaco (variante `pl-PL`) y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo no es un modelo de lenguaje generativo, sino un sistema TTS condicionado por fonemas, pensado para convertir texto polaco en audio inteligible con una voz concreta (identificada como `zenski`, es decir, voz femenina).

La relevancia de esta publicacion reside en su empaquetado: convierte un modelo Piper de la comunidad en un artefacto ONNX consumible desde Python y desde el ecosistema OVOS, con un front-end fonetizador basado en espeak-ng. El repositorio ocupa aproximadamente 0,1 GB, lo que indica un modelo compacto, adecuado para inferencia en CPU y para despliegues locales o embebidos.

Al tratarse de un modelo TTS de un solo idioma y con una unica voz, su alcance es limitado: no razona, no genera codigo ni texto, y no dispone de ventana de contexto en el sentido de los LLM. Su valor es la sintesis de voz polaca de bajo coste computacional dentro de pipelines de asistentes y aplicaciones de accesibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (text-to-speech, condicionada por fonemas) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; la entrada es texto fonetizado, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | polaco (`pl-PL`) |
| Licencia | MIT |
| Formato de pesos | ONNX (repositorio de 0,1 GB) |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un codificador de texto, un prior variacional, un decodificador generativo y un discriminador adversarial entrenado de forma conjunta; el resultado es un modelo que genera formas de onda directamente a partir de fonemas, sin necesidad de un vocoder separado. En este caso la entrada no es texto crudo, sino fonemas en alfabeto IPA obtenidos mediante espeak-ng, lo que hace que la calidad dependa del fonetizador.

El modelo procede del repositorio upstream `WitoldG/polish_piper_models`, dentro del ecosistema Piper, y ha sido reempaquetado por Phoonnx para su libreria homonima. No se dispone de informacion sobre el numero de tokens, la composicion del dataset de entrenamiento, ni sobre si se aplicaron tecnicas de RLHF o ajuste fino posteriores; estos datos no estan disponibles en la informacion proporcionada. La innovacion practica del empaquetado es la integracion con `scriptconv` para normalizacion de texto y fonetizacion, y la exportacion a ONNX para inferencia portable.

## Capacidades

- Sintesis de voz a partir de texto en polaco (`pl-PL`), con salida en formato WAV.
- Fonetizacion mediante espeak-ng (o el port espyak incluido en el extra `phoonnx[espeak]`).
- Normalizacion y conversion de texto de entrada a traves de la libreria `scriptconv`.
- Una unica voz predefinida: `piper_community/WitoldG/pl-PL_zenski`.
- Integracion con OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurable en `mycroft.conf`.
- Ejecucion en navegador a traves de `phoonnx.js`, con entrada espeak o unicode.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales en polaco: el modelo puede integrarse en OVOS como modulo TTS para leer respuestas del asistente, gracias a su tamano reducido (0,1 GB) y a su inferencia en CPU.
- Lectura de contenido web o documentos: convertir articulos o notificaciones en polaco a audio para aplicaciones de accesibilidad, usando la fonetizacion espeak-ng para manejar texto no normalizado.
- Sistemas de anuncios automatizados: generar mensajes hablados en polaco en transporte publico, comercios o centralitas telefonicas, donde se requiere baja latencia y no se necesita variedad de voces.
- Prototipado de interfaces conversacionales: validar flujos de voz en polaco antes de invertir en voces comerciales, aprovechando la licencia MIT y el formato ONNX portable.
- Aplicaciones de aprendizaje de idiomas: producir pronunciaciones de referencia en polaco a partir de texto, con la salvedad de que la calidad depende del fonetizador espeak-ng.
- Despliegue en dispositivos embebidos o navegador: usar `phoonnx.js` para sintetizar voz en el cliente sin servidor, adecuado para demos y aplicaciones web ligeras.
- Generacion de audiolibros o podcasts de bajo coste: sintetizar texto largo en polaco con una voz unica, aceptando la falta de variacion prosodica entre voces.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,1 GB) es plausible la inferencia en CPU, pero no se confirma en la informacion.
- GPU recomendadas: no disponible; al ser un modelo VITS compacto, no requiere GPU dedicada en la mayoria de despliegues.
- Cabe en GPU consumer: previsiblemente si, dado el tamano, aunque no se aportan mediciones.
- Opciones de despliegue: phoonnx (Python) con `TTSModelManager`, plugin `ovos-tts-plugin-phoonnx` para OVOS, y `phoonnx.js` en navegador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (vits-pl_pl-zenski) | VITS | pl-PL | MIT | ONNX | Hugging Face, via phoonnx |
| WitoldG/polish_piper_models (upstream) | VITS / Piper | pl-PL | no disponible en la informacion | Piper (ONNX) | Hugging Face |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | variable | ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo idioma (polaco) y una sola voz; no cubre otros idiomas ni variacion de hablante.
- La calidad de pronunciacion depende del fonetizador: espeak-ng y espyak pueden diferir, y el propio autor advierte que con espyak algunas palabras pueden pronunciarse mal.
- No es un modelo de lenguaje: no genera texto, no razona y no admite instrucciones; cualquier expectativa de chatbot o agente queda fuera de su alcance.
- Riesgo de alucinacion no aplica en el sentido de los LLM, pero si existe riesgo de prosodia incorrecta o pronunciacion erronea en palabras fuera del dominio de entrenamiento.
- No se dispone de informacion sobre sesgos de genero, acento o calidad en subpoblaciones; la voz es femenina (`zenski`).
- Licencia MIT declarada, lo que en principio permite uso comercial, pero el autor remite a los terminos del release upstream, que no se detallan en la informacion.
- Requiere instalar espeak-ng o el extra `phoonnx[espeak]`; sin ese componente el pipeline de fonetizacion no funciona.
- No hay datos publicados de benchmarks, latencia ni calidad subjetiva (MOS) que permitan validar el rendimiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_WitoldG_polish_piper_models_pl_PL-zenski_wg_glos-medium
- Repositorio upstream: https://huggingface.co/WitoldG/polish_piper_models
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
