# S0lutionTech/kafu-offline-brain

## Resumen

Kafu offline brain es un paquete de pesos GGUF para llama.cpp que sirve como motor de lenguaje en dispositivo (on-device) de Kafu (كفو), un asistente de voz en arabe e ingles para Android. No es un modelo entrenado desde cero: el autor, S0lutionTech, publica copias sin modificar de dos ficheros GGUF generados por mradermacher a partir de la variante arabe-ingles con vision de Gemma 4 E2B (ml-intern-explorers/gemma-4-e2b-arabic-english-vision), a su vez derivada de google/gemma-4-E2B-it.

El repositorio contiene el modelo de lenguaje cuantizado en Q4_K_M (2,97 GB) y un proyector multimodal mmproj en Q8_0 (227 MB) para lectura de imagenes, con lo que cubre el pipeline image-text-to-text. El objetivo practico es fijar las versiones exactas de los ficheros que la aplicacion ha probado, de modo que las descargas sean reproducibles mediante los hashes SHA-256 publicados.

Su relevancia es acotada: no aporta mejoras de arquitectura ni un nuevo entrenamiento, sino un punto de distribucion estable de un modelo multimodal de ~4.100 millones de parametros con soporte de arabe e ingles bajo licencia Apache 2.0, disenable para inferencia local en movil mediante llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4 E2B, base de google/gemma-4-E2B-it); detalles internos no disponibles |
| Parametros totales | 4.098.425.379 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (modelo de lenguaje) y Q8_0 (proyector mmproj) |
| Idiomas soportados | arabe (ar) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Ficheros incluidos:

| Fichero | Uso | Tamano | SHA-256 |
|---|---|---|---|
| gemma-4-e2b-arabic-english-vision.Q4_K_M.gguf | Modelo de lenguaje | 2.974.666.816 bytes | 82c65ff92915836bc439f4aa14096af34c6602fc6560ae062cd35e82060e7939 |
| gemma-4-e2b-arabic-english-vision.mmproj-Q8_0.gguf | Lectura de imagenes | 227.218.592 bytes | c9c79d736d2cfed0b72b610264f5fbee2041c612decaaab9aa153afd08bd3611 |

## Arquitectura y entrenamiento

La ficha del autor no describe la arquitectura interna ni el proceso de entrenamiento. Por trazabilidad de los enlaces citados, el modelo procede de Gemma 4 E2B de Google (google/gemma-4-E2B-it), adaptado a arabe e ingles con capacidades de vision por ml-intern-explorers, y convertido a GGUF y cuantizado por mradermacher. El repositorio de S0lutionTech no aplica fine-tuning, destilacion ni fusion: son copias sin modificar de los ficheros de mradermacher/gemma-4-e2b-arabic-english-vision-GGUF.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas del modelo base. El unico detalle operativo es el pipeline multimodal: el fichero mmproj-Q8_0 actua como proyector de vision que acompaña al modelo de lenguaje en Q4_K_M.

## Capacidades

- Generacion de texto conversacional en arabe e ingles (tag `conversational`).
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text, proyector mmproj Q8_0).
- Ejecucion local en dispositivo mediante llama.cpp, orientada a un asistente de voz en Android.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion.
- Capacidades de audio: no disponibles; el asistente de voz se apoya en el pipeline de voz de la aplicacion, no en el modelo.

## Casos de uso

- Asistente de voz en Android sin conexion: el modelo en Q4_K_M (2,97 GB) se carga con llama.cpp en el dispositivo y responde en arabe o ingles a peticiones dictadas por voz, sin enviar datos a la nube.
- Dictado y transcripcion con correccion: tras la transcripcion de voz, el modelo reformula, puntua y corrige el texto en arabe o ingles manteniendo el contexto conversacional.
- Lectura de imagenes en movil: con el proyector mmproj-Q8_0, el usuario puede fotografiar un documento o cartel y pedir un resumen, una traduccion o una explicacion en cualquiera de los dos idiomas.
- Traduccion bidireccional arabe-ingles: el modelo atiende peticiones de traduccion de frases y parrafos cortos en ambos sentidos, aprovechando su entrenamiento bilingue.
- Notas y recordatorios por voz: conversion de una orden hablada en una nota estructurada o un recordatorio con fecha, dentro de la aplicacion Kafu.
- Distribucion reproducible en produccion: el repositorio fija los ficheros exactos con hashes SHA-256, de modo que la app descarga siempre la version validada en lugar de depender de un repo de terceros que podria cambiar.
- Despliegue de bajo coste en servidor: al ser GGUF compatible con llama.cpp y con endpoints, puede servirse en una maquina modesta para pruebas de integracion del asistente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 3 GB para el modelo Q4_K_M mas unos 230 MB del proyector mmproj-Q8_0; con overhead de llama.cpp, entre 3,5 y 4 GB.
- GPU recomendadas: no se especifican; el caso de uso declarado es CPU en Android. En escritorio, cualquier GPU con 4 GB o mas de VRAM puede alojar el modelo.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas de VRAM (por ejemplo, GTX 1650 4 GB, RTX 3050 6 GB, RTX 4060 8 GB); tambien en CPU con 4 GB de RAM libre.
- Opciones de despliegue: llama.cpp (formato nativo del repo), Ollama y servidores compatibles con GGUF; el tag `endpoints_compatible` indica compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| S0lutionTech/kafu-offline-brain (este) | 4.098.425.379 | no disponible | ar, en | Apache 2.0 | GGUF |
| ml-intern-explorers/gemma-4-e2b-arabic-english-vision | no disponible | no disponible | ar, en | no disponible | safetensors (base) |
| mradermacher/gemma-4-e2b-arabic-english-vision-GGUF | no disponible | no disponible | ar, en | no disponible | GGUF |
| google/gemma-4-E2B-it | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa es de trazabilidad, no de rendimiento: este repositorio es una copia de los ficheros de mradermacher, que a su vez derivan de la variante arabe-ingles de ml-intern-explorers sobre Gemma 4 E2B de Google. No se dispone de datos de benchmarks ni de contexto para comparar capacidades.

## Limitaciones y advertencias

- El repositorio no introduce mejoras propias: cualquier limitacion del modelo base Gemma 4 E2B y de su adaptacion arabe-ingles se hereda tal cual.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado mayoritariamente en ingles y arabe, el rendimiento fuera de esos idiomas no esta garantizado.
- Riesgo de alucinacion: no se documenta; en un asistente de voz en dispositivo conviene validar cualquier dato factico antes de actuar sobre el.
- La cuantizacion Q4_K_M introduce perdida de precision frente a los pesos originales, mas perceptible en tareas de vision y razonamiento fino.
- Licencia Apache 2.0: permite uso comercial, pero el autor declara que la pagina no esta afiliada ni respaldada por Google, ml-intern-explorers ni mradermacher; conviene revisar las condiciones de los modelos base antes de redistribuir.
- Repositorio con 0 descargas y 0 likes: no hay evidencia publica de uso ni de validacion por terceros.
- El contexto maximo no esta documentado en la ficha, lo que impide planificar conversaciones largas con garantias.
- Solo se publican dos ficheros (modelo y proyector); no hay variantes de cuantizacion mas agresivas ni pesos sin cuantizar en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/S0lutionTech/kafu-offline-brain
- Modelo base (variante arabe-ingles con vision): https://huggingface.co/ml-intern-explorers/gemma-4-e2b-arabic-english-vision
- GGUF original de mradermacher: https://huggingface.co/mradermacher/gemma-4-e2b-arabic-english-vision-GGUF
- Modelo original de Google: https://huggingface.co/google/gemma-4-E2B-it
- llama.cpp: https://github.com/ggml-org/llama.cpp
