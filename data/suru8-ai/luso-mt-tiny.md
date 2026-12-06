# suru8-ai/luso-mt-tiny

## Resumen

luso-mt-tiny es un modelo de traduccion automatica neuronal encoder-decoder de tipo T5 v1.1 desarrollado por Rexplore Research Labs (Lilongwe, Malaui), bajo la autoria de Byamasu Patrick Paul. Resuelve la traduccion entre ingles y chichewa (ny) y entre ingles y tumbuka (tum), dos lenguas bantues de Malaui con escasisima cobertura en sistemas de traduccion convencionales, en un unico checkpoint de solo 19,9 millones de parametros.

El modelo se ha entrenado desde cero mediante destilacion de conocimiento a nivel de secuencia a partir de MADLAD-400 3B afinado sobre el corpus propio del autor, y esta disenado explicitamente para inferencia totalmente offline en cualquier telefono. Con 79,5 MB en fp32 y 40,5 MB con cuantizacion int8 dinamica, es relevante ahora por su combinacion de tamano minimo, licencia Apache-2.0 permisiva y soporte de dos lenguas de bajos recursos en un solo artefacto desplegable en dispositivo.

Forma parte de la familia luso-mt, que incluye tambien luso-mt-small y luso-mt-3b, y se presenta como alternativa ligera a sistemas de mayor tamano como NLLB-200 o MADLAD-400 para escenarios de conectividad limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder, forma T5 v1.1 (RMSNorm, gated-GELU, posiciones relativas), encoder profundo / decoder superficial |
| Parametros totales | 19.873.600 (19,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamica (40,5 MB); fp32 (79,5 MB) |
| Idiomas soportados | ingles (en), chichewa (ny), tumbuka (tum) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Detalles de dimensionado: d_model 320, 5 cabezas de 64 dimensiones, d_ff 1024, 8 capas de encoder y 2 capas de decoder, con embeddings de entrada y salida compartidos. Vocabulario de 16.000 piezas SentencePiece unigram compartidas por las tres lenguas.

## Arquitectura y entrenamiento

Se trata de un transformer encoder-decoder con la formulacion T5 v1.1: normalizacion RMSNorm, activacion gated-GELU y embeddings de posicion relativos. La asimetria encoder profundo (8 capas) / decoder superficial (2 capas) reduce el coste de generacion manteniendo capacidad de codificacion. El vocabulario unificado de 16.000 piezas SentencePiece unigram cubre ingles, chichewa y tumbuka, lo que evita fragmentacion excesiva en las lenguas bantues.

El entrenamiento se realizo desde cero por destilacion de conocimiento a nivel de secuencia, usando como profesor MADLAD-400 3B afinado sobre los datos del autor. Los datos incluyen texto web malaui de chichewa (noticias, blogs, Wikipedia; 90.441 pares con ingles generado por traduccion automatica con Gemini 3.8 Flash y Gemma 3 27B), Wikipedia y sitios de noticias en tumbuka (unos 50.000 pares con ingles via Gemini 3.8 Flash), traducciones profesionales de SMOL (Google, CC-BY-4.0) y las traducciones del profesor sobre las mismas fuentes (285.952). Cada par se usa en ambas direcciones y las frases fuente generadas por maquina se etiquetan. Se excluyo la particion restringida (usada solo en luso-mt-3b) y se eliminaron las frases de test y desarrollo, asi como cualquier par de entrenamiento que compartiera una ventana de 8 palabras con ellas. El dataset no se publica. La lengua destino se indica con una etiqueta al inicio de la entrada (`<2en>`, `<2ny>`, `<2tum>`); no se necesita indicar la lengua origen.

## Capacidades

- Traduccion bidireccional en-ingles y ny-ingles, y en-tum y tum-en, con una unica etiqueta de lengua destino al inicio de la entrada.
- Generacion de texto condicionada a la tarea de traduccion mediante decodificacion por beam search (beam 4 en la evaluacion oficial).
- Manejo de tres lenguas con un vocabulario compartido, sin modelos separados por par de lenguas.
- Inferencia totalmente offline en CPU, apta para dispositivos moviles.
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito; es un modelo puramente de traduccion seq2seq.
- Capacidades multilingues limitadas a las tres lenguas declaradas (en, ny, tum).

## Casos de uso

- Traduccion offline en telefono para personal sanitario: el modelo traduce frases del ingles al chichewa o tumbuka sin conexion, gracias a sus 40,5 MB en int8 y su velocidad de casi 12 frases por segundo en 8 vCPU, lo que permite usarlo en dispositivos de gama baja en zonas rurales.
- Atencion al cliente en lenguas locales: integrado en un chatbot o formulario, traduce consultas entre ingles y chichewa o tumbuka en tiempo real; su tamano permite desplegarlo en el propio servidor de la organizacion sin dependencia de la nube.
- Traduccion de noticias y contenidos web: conversion de articulos de noticias en chichewa o tumbuka al ingles (y viceversa) para su publicacion bilingue, aprovechando que el modelo fue entrenado con texto periodistico malaui.
- Subtitulado y transcripcion asistida: traduccion de subtitulos o transcripciones de entrevistas entre ingles y las lenguas locales en entornos con conectividad intermitente.
- Educacion y materiales didacticos: traduccion de materiales escolares o avisos comunitarios del ingles al chichewa o tumbuka, con la ventaja de la licencia Apache-2.0 para su redistribucion en proyectos educativos.
- Procesamiento por lotes en servidores modestos: al ser un modelo de 19,9 M de parametros, permite traducir grandes volumenes de pares en CPU (8,32 frases/s en greedy con 8 vCPU) sin GPU dedicada, adecuado para pipelines de datos o preprocesamiento.
- Integracion en aplicaciones moviles de ONG o administracion publica: empaquetado del checkpoint en una app Android o iOS mediante transformers o un runtime compatible, para traduccion de tramites y formularios en zonas con baja cobertura.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), chrF++ / BLEU con sacreBLEU y beam 4:

| Modelo | en→ny | ny→en | en→tum | tum→en |
|---|---|---|---|---|
| luso-mt-tiny | 46,3 / 19,1 | 45,5 / 22,0 | 34,9 / 8,1 | 29,1 / 7,9 |
| luso-mt-small | 47,6 / 20,1 | 46,9 / 23,6 | 35,8 / 8,2 | 30,0 / 8,8 |
| luso-mt-3b (2,9B) | 51,7 / 23,1 | 54,9 / 32,9 | 40,7 / 12,6 | 36,3 / 14,2 |
| Profesor luso-mt (MADLAD-400 3B afinado) | 49,9 / 21,9 | 53,8 / 31,4 | 37,5 / 9,7 | 34,7 / 12,7 |
| NLLB-200-distilled-600M (referencia, no comercial) | 50,0 / 20,1 | 55,2 / 34,2 | 38,2 / 13,0 | 32,7 / 12,0 |
| MADLAD-400 3B (zero-shot) | 37,8 / 11,5 | 51,3 / 30,7 | no soportado | 26,8 / 5,9 |
| OPUS-MT en-ny / ny-en / tum-en (75M cada uno) | no disponible | no disponible | no disponible | no disponible |

Conjuntos de evaluacion: NTREX-128 (500 frases, en ↔ ny) y SMOL (500 frases, en ↔ tum). Las salidas y puntuaciones de todos los sistemas estan en el dataset suru8-ai/luso-mt-benchmark.

Rendimiento en CPU declarado: 8,32 frases/s en greedy, 8,21 con beam 4 y 11,96 en int8 greedy (8 vCPU, batch 1, frases de noticias).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo en fp32 ocupa 79,5 MB y en int8 dinamica 40,5 MB, por lo que cabe holgadamente en cualquier memoria de dispositivo.
- GPU recomendadas: no necesarias. Cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo, pero el modelo esta optimizado para CPU.
- Cabe en cualquier GPU consumer y en telefonos moviles; el objetivo declarado es inferencia totalmente offline en cualquier telefono.
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM (referencia oficial), text-generation-inference (segun tags de Hugging Face) y endpoints compatibles; no se documentan integraciones con vLLM, llama.cpp u Ollama.
- Latencia y throughput: 8,32 frases/s greedy, 8,21 con beam 4 y 11,96 en int8 greedy sobre 8 vCPU con batch 1 y frases de noticias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Rendimiento (en→ny chrF++) |
|---|---|---|---|---|---|
| luso-mt-tiny | 19,9 M | no disponible | Apache-2.0 | en, ny, tum | 46,3 |
| luso-mt-small | no disponible | no disponible | no disponible | en, ny, tum | 47,6 |
| luso-mt-3b | 2,9 B | no disponible | no disponible | en, ny, tum | 51,7 |
| NLLB-200-distilled-600M | 600 M | no disponible | no comercial | multilingue | 50,0 |
| MADLAD-400 3B | 3 B | no disponible | no disponible | multilingue | 37,8 |
| OPUS-MT en-ny / ny-en / tum-en | 75 M cada uno | no disponible | no disponible | pares en-ny, ny-en, tum-en | no disponible |

luso-mt-tiny ofrece un rendimiento cercano a NLLB-200-distilled-600M en en→ny (46,3 frente a 50,0) con treinta veces menos parametros y licencia Apache-2.0, y supera claramente a MADLAD-400 3B en zero-shot en en→ny (46,3 frente a 37,8). Frente a OPUS-MT, no se dispone de puntuaciones comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse con cautela.
- El rendimiento en tumbuka es notablemente inferior al de chichewa (chrF++ en→tum 34,9 frente a en→ny 46,3), lo que refleja la menor disponibilidad de datos.
- Parte de los pares de entrenamiento usan ingles generado por traduccion automatica (Gemini 3.8 Flash, Gemma 3 27B), lo que puede introducir sesgos y errores del traductor automatico en el corpus.
- El dataset de entrenamiento no se publica, lo que limita la reproducibilidad y la auditoria del modelo.
- Riesgo de alucinacion y de traducciones inexactas en frases fuera del dominio de noticias y textos web con los que fue entrenado.
- La etiqueta de lengua destino es obligatoria al inicio de la entrada; un uso incorrecto produce salidas no deseadas.
- No soporta tool calling, agentes, vision ni audio; su unico uso previsto es la traduccion.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios especializados (medico, legal, tecnico).
- El modelo no esta disenado para traduccion entre chichewa y tumbuka directamente, solo a traves del ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/suru8-ai/luso-mt-tiny
- Anuncio: https://rexplore.ai/blog/introducing-luso-mt
- Informe tecnico: https://rexplore.ai/blog/luso-mt-technical-report
- Dataset de benchmark: https://huggingface.co/datasets/suru8-ai/luso-mt-benchmark
- Modelo luso-mt-3b: https://huggingface.co/suru8-ai/luso-mt-3b
- Dataset SMOL: https://huggingface.co/datasets/google/smol
