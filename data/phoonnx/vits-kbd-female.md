# Phoonnx/vits-kbd-female

## Resumen

vits-kbd-female es un modelo de sintesis de voz (text-to-speech) basado en la arquitectura VITS, empaquetado en formato ONNX para su uso con la libreria phoonnx. El modelo original fue desarrollado por el usuario anzorq (bajo el identificador `anzorq/kbd-vits-tts-female`) y Phoonnx se encarga de su distribucion y empaquetado para el ecosistema phoonnx/OVOS. Su proposito es generar voz sintetica femenina en cabardiano (kbd), una lengua caucasica noroccidental hablada principalmente en Kabardino-Balkaria y Karachay-Cherkessia (Rusia) y en la diaspora circasiana.

El modelo resuelve un problema de nicho: la disponibilidad de TTS para lenguas de bajos recursos. A diferencia de los grandes modelos multilingues, este es un modelo pequeno y especializado (repo de 0,1 GB) que toma caracteres del texto como entrada directa (graphemes) y produce audio mediante VITS, un modelo generativo end-to-end que combina un codificador de texto, un modelo de duracion y un decodificador vocacional basado en flujo normalizador y GAN.

Es relevante para desarrolladores que construyen asistentes de voz o interfaces de accesibilidad en cabardiano, especialmente dentro del ecosistema OVOS (Open Voice OS), donde se integra como plugin de TTS. Su licencia MIT facilita su adopcion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (TTS por frases, sin contexto conversacional) |
| Tipos de cuantizacion | no disponible (pesos ONNX empaquetados) |
| Idiomas soportados | cabardiano (kbd) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |
| Pipeline | text-to-speech |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS, un sistema de sintesis end-to-end que integra en un unico modelo un codificador de texto, un predictor de duraciones, un flujo normalizador variacional y un decodificador de audio basado en GAN (HiFi-GAN). Esta arquitectura permite generar formas de onda directamente desde texto sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el despliegue.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de horas de audio utilizadas ni si se aplicaron tecnicas de RLHF o fine-tuning. El modelo original fue entrenado por anzorq y posteriormente empaquetado por Phoonnx para su ejecucion en ONNX. La entrada de texto se procesa mediante el fonemizador `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en la secuencia de caracteres que espera el modelo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz femenina en cabardiano (kbd) a partir de texto en caracteres.
- Generacion de audio en formato WAV mediante la API de phoonnx.
- Integracion como plugin de TTS en OVOS (`ovos-tts-plugin-phoonnx`).
- Normalizacion y conversion de texto mediante scriptconv.
- Ejecucion en CPU mediante ONNX Runtime (formato ONNX).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues: unicamente cabardiano.
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz en cabardiano: el modelo puede integrarse en OVOS para responder a comandos de voz y generar respuestas habladas en cabardiano, aprovechando el plugin nativo `ovos-tts-plugin-phoonnx` y su configuracion via `mycroft.conf`.
- Accesibilidad para hablantes de cabardiano: conversion de textos escritos (noticias, documentos, articulos) a audio para personas con discapacidad visual o dificultades de lectura en esta lengua.
- Lectura de notificaciones y alertas: en aplicaciones de monitorizacion o sistemas de alerta temprana que necesiten emitir mensajes hablados en cabardiano, el modelo genera audio rapidamente al ser un modelo pequeno (0,1 GB).
- Aprendizaje de idiomas: generacion de pronunciaciones de referencia para estudiantes de cabardiano, usando la sintesis de voz femenina como modelo de pronunciacion.
- Sistemas de navegacion o kioscos interactivos: emision de instrucciones habladas en cabardiano en entornos publicos o vehiculos, con despliegue en CPU gracias al formato ONNX.
- Preservacion linguistica: generacion de corpus de audio sintetico en cabardiano para documentacion, investigacion fonetica o entrenamiento de otros sistemas de voz.
- Integracion en pipelines de CI/CD para pruebas de TTS: verificacion automatizada de la calidad de sintesis en cabardiano dentro de flujos de desarrollo de asistentes de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo de 0,1 GB en ONNX, es probable que quepa en memoria de CPU sin GPU dedicada, pero no se confirma en la documentacion.
- GPU recomendadas: no disponible; al ser un modelo pequeno, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se especifica.
- Cabe en GPU consumer: si, previsiblemente, dado el tamano reducido del repositorio (0,1 GB), aunque no se documenta oficialmente.
- Opciones de despliegue: phoonnx (Python), ONNX Runtime, plugin OVOS (`ovos-tts-plugin-phoonnx`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| vits-kbd-female (este modelo) | VITS | kbd | 0,1 GB | MIT | ONNX |
| anzorq/kbd-vits-tts-female | VITS | kbd | no disponible | no disponible | no disponible |
| Otros modelos VITS de la coleccion Phoonnx | VITS | varios | variable | variable | ONNX |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- Modelo monoingue: solo genera voz en cabardiano (kbd); no soporta otros idiomas.
- Entrada basada en graphemes: al depender de caracteres del texto, puede tener dificultades con palabras extranjeras, numeros o simbolos no normalizados correctamente por scriptconv.
- Voz unica femenina: no ofrece variedad de voces ni control de estilo, emocion o velocidad mas alla de lo que permita la API de phoonnx.
- Riesgo de alucinacion acustica: como todo modelo generativo de audio, puede producir artefactos o pronunciaciones incorrectas en textos fuera de dominio.
- Sin datos de entrenamiento publicos: se desconoce la cobertura del dataset, el sesgo de los hablantes y la calidad de las grabaciones originales.
- Licencia MIT: permite uso comercial, pero se recomienda verificar los terminos del modelo upstream (`anzorq/kbd-vits-tts-female`), ya que la model card indica que "the upstream release states its terms".
- Sin benchmarks publicados: no hay metricas objetivas (MOS, WER, etc.) que permitan evaluar la calidad de sintesis frente a alternativas.
- Modelo de nicho con pocas descargas (98) y sin likes: comunidad reducida, lo que limita el soporte y la validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-kbd-female
- Modelo upstream: https://huggingface.co/anzorq/kbd-vits-tts-female
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
