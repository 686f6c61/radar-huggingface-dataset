# readmeout/kitten-tts-nano-0.8-ExecuTorch

## Resumen

Kitten TTS nano 0.8 ExecuTorch es una conversion del modelo de sintesis de voz KittenML/kitten-tts-nano-0.8-fp32 al formato ExecuTorch, realizada por el usuario readmeout. El modelo original es un TTS ligero (arquitectura tipo Kokoro KModel, con hidden size 128 y un decodificador de 256 canales) pensado para sintesis de voz en ingles a partir de fonemas IPA generados con espeak-ng. Esta version concreta reempaqueta los pesos en el esquema Kokoro de react-native-executorch para que puedan cargarse mediante `createKokoroTextToSpeech` con rutas de modelo y voces personalizadas.

La relevancia de esta ficha radica en que permite ejecutar sintesis de voz en entornos React Native mediante ExecuTorch con cuantizacion int8 dinamica (XNNPACK qd8) en los pesos de capas lineales y convolucionales, manteniendo en fp32 el generador del vocoder y el predictor de prosodia. Incluye ocho voces empaquetadas como filas float32 little-endian de 256 dimensiones (400 filas por voz), nombradas segun los alias del modelo original.

El modelo esta orientado exclusivamente al ingles, se distribuye bajo licencia Apache 2.0 y su tamano de repositorio es practicamente nulo (0.0 GB reportado), lo que refleja su naturaleza de artefacto de despliegue movil mas que de modelo de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Kokoro KModel (hidden size 128, decodificador de 256 canales), exportado a ExecuTorch |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto textual) |
| Tipos de cuantizacion | int8 dinamico (XNNPACK qd8) en pesos lineales y convolucionales; generador del vocoder y predictor de prosodia en fp32 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ExecuTorch (carpeta `xnnpack/int8-q2/`); voces en float32 little-endian de 256 dimensiones (400 filas por voz) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura KModel de Kokoro, con un tamano oculto de 128 y un decodificador de 256 canales. La exportacion a ExecuTorch utiliza el esquema Kokoro de react-native-executorch, con ExecuTorch 1.4.1. Las caracteristicas se rellenan con ceros de 256 a 640 dimensiones para adaptarse al esquema. La cuantizacion aplicada es int8 dinamica (XNNPACK qd8) sobre los pesos de capas lineales y convolucionales, mientras que el generador del vocoder y el predictor de prosodia permanecen en fp32 para preservar calidad.

El entrenamiento original de Kitten se realizo sobre fonemas IPA generados con espeak-ng, por lo que el modelo espera fonemas como entrada (`phonemize: false`). Para usarlo correctamente hay que reescribir los simbolos de misaki a los de espeak y multiplicar la velocidad por los `speed_priors` del modelo original (0.8; 0.9 para la voz Hugo). No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a partir de fonemas IPA.
- Ocho voces predefinidas empaquetadas como filas float32, nombradas segun los alias del modelo original.
- Integracion con react-native-executorch mediante `createKokoroTextToSpeech` con `modelPaths` y `voices` personalizados.
- Ejecucion en dispositivos moviles mediante ExecuTorch con backend XNNPACK.
- Control de velocidad mediante `speed_priors` (0.8 por defecto, 0.9 para Hugo).
- No soporta tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso.
- No es multilingue: solo ingles.

## Casos de uso

- Lectura de notificaciones en apps React Native: el modelo puede sintetizar mensajes cortos en ingles en el dispositivo sin depender de servicios en la nube, gracias a su tamano reducido y a la integracion con ExecuTorch.
- Accesibilidad en aplicaciones moviles: conversion de texto a voz para usuarios con discapacidad visual, con ocho voces seleccionables y control de velocidad ajustable.
- Asistentes de voz offline: integracion en apps que necesitan respuestas habladas sin conexion, usando el backend XNNPACK para inferencia local en el telefono.
- Contenido educativo interactivo: narracion de lecciones o ejercicios en ingles dentro de apps moviles, aprovechando la ligereza del modelo (hidden size 128) para minimizar el consumo de recursos.
- Prototipado de interfaces conversacionales: evaluacion rapida de TTS en React Native antes de migrar a un modelo mayor, gracias a la compatibilidad con el esquema Kokoro de react-native-executorch.
- Generacion de avisos y alertas en ingles: sintesis de mensajes breves en sistemas embebidos o moviles donde no es viable cargar un modelo TTS de gran tamano.
- Pruebas de calidad de voces: comparacion de las ocho voces empaquetadas para elegir la mas adecuada en cada producto, ajustando `speed_priors` segun la voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en dispositivo movil con ExecuTorch y XNNPACK, no para GPU de servidor.
- GPU recomendadas: no aplica; el despliegue objetivo es CPU movil mediante XNNPACK.
- Cabe en consumer GPU: no aplica como requisito principal; el modelo es de tamano reducido (hidden size 128) y esta cuantizado a int8 en lineales y convolucionales.
- Opciones de despliegue: ExecuTorch 1.4.1 con backend XNNPACK; react-native-executorch mediante `createKokoroTextToSpeech`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS en formato ExecuTorch.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| readmeout/kitten-tts-nano-0.8-ExecuTorch | no disponible | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face |
| KittenML/kitten-tts-nano-0.8-fp32 | no disponible | no aplica (TTS) | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Kokoro (KModel) | no disponible | no aplica (TTS) | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base y a la arquitectura Kokoro de referencia, ya que no se dispone de datos de rendimiento ni de parametros de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no es multilingue.
- Requiere entrada en fonemas IPA generados con espeak-ng (`phonemize: false`); es necesario reescribir los simbolos de misaki a espeak y aplicar los `speed_priors` (0.8; 0.9 para Hugo).
- La cuantizacion int8 en lineales y convolucionales puede introducir perdida de calidad respecto al modelo fp32 original.
- El generador del vocoder y el predictor de prosodia permanecen en fp32, lo que incrementa el tamano frente a una cuantizacion completa.
- Las caracteristicas se rellenan con ceros de 256 a 640 dimensiones, lo que anade computo innecesario.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion (no aplica en TTS, pero si posible mala pronunciacion) ni latencia en produccion.
- Licencia Apache 2.0 permite uso comercial, pero debe consultarse el NOTICE incluido en el repositorio.
- El repositorio reporta 0 descargas y 0 likes, y un tamano de 0.0 GB, lo que sugiere un artefacto recien publicado o de verificacion pendiente.

## Enlaces

- Hugging Face: https://huggingface.co/readmeout/kitten-tts-nano-0.8-ExecuTorch
- Modelo base: https://huggingface.co/KittenML/kitten-tts-nano-0.8-fp32
- Revision del modelo base: e73cfb095bd949c786ccdcf3b8ab04eb36c47442
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
