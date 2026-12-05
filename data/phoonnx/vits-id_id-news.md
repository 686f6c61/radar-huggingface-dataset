# Phoonnx/vits-id_id-news

## Resumen

vits-id_id-news es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por giganticlab y empaquetado por Phoonnx para su libreria de inferencia ONNX `phoonnx`. El modelo convierte texto en indonesio (id-ID) a audio, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su origen es el modelo upstream `giganticlab/piper-id_ID-news_tts-medium`, adaptado al ecosistema phoonnx.

El modelo resuelve el problema de la sintesis de voz en indonesio dentro de entornos de asistencia por voz, especialmente en el stack OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`. Su relevancia radica en que ofrece una voz en indonesio ligera (repo de 0,1 GB) y con licencia MIT, lo que facilita su uso comercial y su despliegue en dispositivos con recursos limitados.

La arquitectura VITS combina un codificador de texto, un prior variacional y un decodificador generativo adversarial, lo que permite sintesis de alta calidad sin necesidad de modelos acusticos separados. El modelo esta empaquetado en formato ONNX y se distribuye a traves de la libreria phoonnx, que gestiona la carga de voces y la sintesis a WAV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos ONNX) |
| Idiomas soportados | indonesio (id-ID) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), que integra en un unico modelo el codificador de texto, el prior variacional, el decodificador basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. Esta diseno permite generar audio directamente a partir de fonemas sin necesidad de un modelo acustico intermedio ni de un vocoder separado.

El modelo deriva del upstream `giganticlab/piper-id_ID-news_tts-medium`, que a su vez pertenece al ecosistema Piper TTS. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o fine-tuning especifico. La entrada de texto se procesa mediante el fonemizador `EspeakPhonemizer` de la libreria `scriptconv`, que normaliza el texto y lo convierte a fonemas IPA antes de pasarlo al modelo.

## Capacidades

- Sintesis de voz en indonesio (id-ID) a partir de texto.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Entrada basada en fonemas espeak-ng en alfabeto IPA, lo que permite control preciso de la pronunciacion.
- Integracion con el stack OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante `phoonnx.js` con entrada espeak o unicode.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (es un modelo exclusivamente TTS).

## Casos de uso

- Asistentes de voz en indonesio: el modelo puede integrarse en OVOS o en cualquier aplicacion que use phoonnx para generar respuestas habladas en indonesio con baja latencia, gracias a su tamano reducido (0,1 GB) y su formato ONNX optimizado para inferencia.
- Lectura de noticias y articulos: dado su origen en un modelo entrenado sobre un corpus de noticias (`id_ID-news`), es adecuado para la locucion automatizada de contenido informativo en indonesio.
- Sistemas de accesibilidad: conversion de texto a voz para personas con discapacidad visual en entornos de habla indonesia, con despliegue local sin dependencia de servicios en la nube.
- Dispositivos embebidos y de bajo consumo: su tamano compacto y formato ONNX permiten ejecutarlo en Raspberry Pi u otros dispositivos con recursos limitados dentro del ecosistema OVOS.
- Aplicaciones web de sintesis de voz: mediante `phoonnx.js` se puede ejecutar en el navegador con entrada espeak o unicode, habilitando demos interactivas y herramientas de aprendizaje de idiomas.
- Generacion de audiolibros o contenido educativo en indonesio: sintesis por lotes de grandes volumenes de texto con pronunciacion controlada mediante fonemas IPA.
- Pruebas de integracion en pipelines de TTS: util como voz de referencia en el desarrollo de sistemas de dialogo por voz que requieran un idioma adicional sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y probablemente quepa en cualquier GPU consumer con varios GB de VRAM.
- GPU recomendadas: no disponible; por su tamano, cualquier GPU moderna (incluso integradas) deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de VRAM, aunque no se especifica.
- Opciones de despliegue: phoonnx (Python y OVOS), phoonnx.js (navegador), ONNX Runtime.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano repo |
|---|---|---|---|---|---|
| vits-id_id-news (este) | VITS | id-ID | MIT | ONNX | 0,1 GB |
| giganticlab/piper-id_ID-news_tts-medium | VITS (Piper) | id-ID | no disponible | no disponible | no disponible |
| Otras voces VITS de la coleccion Phoonnx | VITS | varios | MIT (segun coleccion) | ONNX | variable |

No se dispone de datos de rendimiento comparativo (MOS, latencia) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta indonesio (id-ID); no es multilingue.
- La calidad de la sintesis depende de la precision del fonemizador espeak-ng; el uso del port espyak puede provocar pronunciaciones incorrectas en algunas palabras, segun advierte la model card.
- Requiere la instalacion de espeak-ng o del extra `phoonnx[espeak]` para el fonemizado; sin ello, el modelo no puede procesar texto.
- No se dispone de informacion sobre sesgos en el corpus de entrenamiento ni sobre el riesgo de alucinacion (no aplica en el mismo sentido que en modelos de lenguaje, pero puede generar prosodia o pronunciacion incorrecta).
- La licencia es MIT, lo que permite uso comercial, pero se recomienda verificar los terminos del modelo upstream `giganticlab/piper-id_ID-news_tts-medium`, ya que la model card indica que "the upstream release states its terms".
- No se han publicado datos de benchmarks ni de calidad subjetiva (MOS) en la informacion disponible.
- El modelo esta pensado para sintesis de voz, no para tareas de comprension o generacion de texto.

## Enlaces

- [Hugging Face: Phoonnx/vits-id_id-news](https://huggingface.co/Phoonnx/vits-id_id-news)
- [Modelo upstream: giganticlab/piper-id_ID-news_tts-medium](https://huggingface.co/giganticlab/piper-id_ID-news_tts-medium)
- [Repositorio phoonnx](https://github.com/TigreGotico/phoonnx)
- [Repositorio scriptconv](https://github.com/TigreGotico/scriptconv)
- [Repositorio phoonnx.js](https://github.com/TigreGotico/phoonnx.js)
- [Demo en vivo de phoonnx.js](https://tigregotico.pt/demo)
- [Coleccion VITS de Phoonnx](https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65)
