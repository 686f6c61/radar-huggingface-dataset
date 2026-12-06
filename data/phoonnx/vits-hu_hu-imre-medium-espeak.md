# Phoonnx/vits-hu_hu-imre-medium-espeak

## Resumen

vits-hu_hu-imre-medium-espeak es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su libreria de inferencia ONNX. El modelo genera audio a partir de texto en hungaro (hu-HU) utilizando una voz masculina identificada como "imre" en calidad media. Su proposito es ofrecer sintesis de voz ligera y ejecutable localmente, sin dependencia de servicios en la nube.

El modelo toma como entrada fonemas generados por espeak-ng en alfabeto IPA, lo que lo hace dependiente de ese motor de fonemizacion para el preprocesado del texto. Esta empaquetado en formato ONNX y se distribuye a traves de la libreria phoonnx, que gestiona la carga del modelo, la normalizacion del texto y la sintesis a WAV. Su tamano de repositorio es de aproximadamente 0,1 GB, lo que lo situa en la categoria de modelos ligeros aptos para dispositivos con recursos limitados.

Es relevante para desarrolladores que necesitan un motor TTS offline para hungaro en asistentes de voz, sistemas de accesibilidad o aplicaciones de borde (edge computing). Conviene senalar que este repositorio ha sido reemplazado por una version retreinada sobre los modelos base de Piper 1.5, publicada como vits-hu_hu-imre-medium-espeak-v2, por lo que para nuevos desarrollos deberia considerarse esa version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference text-to-speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | hungaro (hu-HU) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

VITS es una arquitectura de sintesis de voz de extremo a extremo que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial durante el entrenamiento, junto con un decoder de audio (tipicamente HiFi-GAN) que genera la forma de onda. Este modelo concreto procede de la voz "imre" de calidad media del proyecto Piper (rhasspy/piper-voices), entrenada originalmente por Rhasspy y posteriormente empaquetada por Phoonnx para su ejecucion en ONNX.

La model card indica que el autor original retreino esta voz sobre los modelos base de Piper 1.5, y que esa version retreinada sustituye a este repositorio. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en la mayoria de pipelines TTS). El front-end de texto utiliza scriptconv con el fonemizador EspeakPhonemizer, que convierte el texto hungaro en fonemas IPA mediante espeak-ng.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en hungaro, con salida en formato WAV.
- Generacion de audio con una unica voz predefinida (masculina, "imre", calidad media).
- Entrada basada en fonemas IPA generados por espeak-ng, lo que permite control fino de la pronunciacion si se proporcionan fonemas directamente.
- Ejecucion local en CPU mediante ONNX Runtime a traves de phoonnx, sin necesidad de GPU.
- Integracion con el ecosistema OVOS mediante el plugin ovos-tts-plugin-phoonnx.
- Ejecucion en navegador mediante phoonnx.js (que soporta entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales; es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz offline para hungaro: el modelo permite sintetizar respuestas habladas en un asistente domestico local (por ejemplo, sobre OVOS) sin enviar texto a servicios externos, gracias a su ejecucion en CPU y su tamano reducido.
- Accesibilidad y lectores de pantalla: integracion en aplicaciones que convierten texto hungaro en audio para personas con discapacidad visual, con latencia baja al ejecutarse localmente.
- Sistemas de anuncios y notificaciones: generacion de mensajes de voz dinamicos en aplicaciones de transporte, comercio o industria, donde se requiere sintesis rapida y determinista en hungaro.
- Prototipado de interfaces conversacionales: evaluacion rapida de flujos de voz en hungaro antes de invertir en voces de mayor calidad o servicios comerciales.
- Educacion y aprendizaje de idiomas: generacion de pronunciaciones de referencia en hungaro para materiales didacticos, con la posibilidad de ajustar fonemas de entrada.
- Aplicaciones de borde (edge computing) y dispositivos embebidos: despliegue en Raspberry Pi u otros dispositivos con recursos limitados gracias al formato ONNX y al reducido tamano del repositorio (0,1 GB).
- Generacion de audio para contenido multimedia offline: doblaje o narracion de textos hungaros en pipelines locales sin conexion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en modo CPU; en GPU el modelo es muy ligero (repositorio de 0,1 GB), por lo que cabria en cualquier GPU con al menos 1 GB de memoria, aunque no se documentan requisitos oficiales.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de calidad media, la inferencia en CPU es el modo habitual.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo moderna, aunque el uso previsto es CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a modelos TTS VITS.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-hu_hu-imre-medium-espeak (este modelo) | no disponible | no aplica | no disponible | MIT | Hugging Face, via phoonnx |
| vits-hu_hu-imre-medium-espeak-v2 | no disponible | no aplica | no disponible | MIT (heredada del upstream) | Hugging Face, via phoonnx; version retreinada que sustituye a este repositorio |
| Otras voces Piper para hungaro (hu_HU) | no disponible | no aplica | no disponible | MIT | rhasspy/piper-voices |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Repositorio obsoleto: la model card indica que la version retreinada (vits-hu_hu-imre-medium-espeak-v2) reemplaza a este modelo; para nuevos desarrollos deberia evaluarse esa version.
- Dependencia de espeak-ng: la calidad de la sintesis depende del fonemizador; si se usa el port espyak en lugar de espeak-ng, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras.
- Idioma unico: solo soporta hungaro (hu-HU); no es multilingue.
- Voz unica: no permite seleccion de hablante ni control de estilo o emocion.
- Calidad media: la voz es de calidad "medium" del catalogo Piper, inferior a modelos TTS neuronales de mayor tamano.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos, prosodia incorrecta o pronunciaciones erroneas en textos con nombres propios, siglas o prestamos linguisticos.
- Sesgos: no se documentan sesgos especificos en la informacion disponible, aunque al estar entrenado con una unica voz puede no representar adecuadamente variantes dialectales del hungaro.
- Licencia: MIT, lo que permite uso comercial, pero conviene verificar la licencia del upstream (rhasspy/piper-voices) y de los datos de entrenamiento originales.
- Sin datos de benchmarks ni de latencia: no es posible garantizar umbrales de rendimiento en produccion sin mediciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hu_hu-imre-medium-espeak
- Version retreinada: https://huggingface.co/Phoonnx/vits-hu_hu-imre-medium-espeak-v2
- Upstream (Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/hu/hu_HU/imre/medium
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
