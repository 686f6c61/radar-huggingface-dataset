# SonoJot/sonojot-desktop-addons-v2

## Resumen

SonoJot Desktop Addons v2 es un paquete modular de complementos para el sistema de reconocimiento automatico del habla (ASR) `sonojot-desktop-en-v1` (denominado internamente `G470-P9`), una variante optimizada para CPU. Lo desarrolla el usuario SonoJot y se distribuye bajo licencia Apache 2.0. No se trata de un modelo de lenguaje ni de un transformer generativo, sino de un conjunto de artefactos (cabezas CTC, modelos de lenguaje KenLM de n-gramas, punteros a cabezas de formato y un recortador acustico en C) que amplian las capacidades de un modelo base sin modificar un solo byte de este.

El problema que resuelve es concreto: el modelo base esta bloqueado en ingles, y este paquete restaura las 5.888 filas no inglesas de la cabeza CTC de Granite para habilitar espanol, aleman, frances, italiano y portugues en el nivel de escritorio, sin duplicar el codificador de 259 MB. Ademas incorpora cinco modelos KenLM de 5-gramas con licencias permisivas y un recortador acustico que combina la busqueda por haces del modelo base con puntuacion TDT de 4 bits de `sonojot-parakeet-v2`.

La relevancia es la eficiencia: consigue un WER macro de 6,769 % en FLEURS EU5 (frente al 6,934 % del modo greedy y el 6,475 % de un modelo BF16 completo de 940 MB) con un incremento de apenas 3,24 MB sobre el modelo base. El repositorio tiene un tamano de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Complementos ASR sobre modelo base CTC (Granite CTC head) con KenLM de 5-gramas y recortador TDT |
| Parametros totales | no disponible (el paquete pesa 0,0 GB; el codificador base referenciado es de 259 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4g128 (cabeza CTC no inglesa), int8 (FormatHead ONNX), 4-bit (TDT de parakeet-v2) |
| Idiomas soportados | en, es, de, fr, it, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cabeza CTC), ONNX (FormatHead), JSON (puntero y manifiesto), C (recortador) |

## Arquitectura y entrenamiento

El paquete no entrena un modelo desde cero, sino que compone artefactos sobre un modelo base congelado. El componente `desktop_eu/` restaura las 5.888 filas no inglesas de la cabeza CTC de Granite en formato q4g128 (3,24 MB) y anade cinco KenLM de 5-gramas con suavizado Kneser-Ney (4,37-5,33 MB cada uno, 27,73 MB en total). Los datos de esos KenLM proceden de Europarl (dominio publico), CommonVoice-17 (CC0) y MLS (CC-BY-4.0), sin Wikipedia y con filtrado estricto de fugas de 8-gramas de FLEURS.

El componente `desktop_pro_v2/` implementa una receta de testigo acustico puro en CPU: un recortador en C (`tdt_banded_rescorer.c`) que combina la busqueda por haces beam-16 top-6 de `G470-P9` con la puntuacion forward TDT de 4 bits de `sonojot-parakeet-v2`, con pesos `w_ac=1.0` y `w_tdt=0.75`. El componente `fh_v1_pointer.json` apunta mediante hashes SHA-256 verificados a una cabeza de formato ONNX int8 de 6,25 MB (`format_head_desktop_int8.onnx`) con perfil residual Modo B (`p_override_punct=0.95`, `p_override_case=0.98`).

## Capacidades

- Reconocimiento automatico del haba multilingue en seis idiomas: ingles, espanol, aleman, frances, italiano y portugues.
- Restauracion de la decodificacion no inglesa sobre un modelo base bloqueado en ingles, sin duplicar el codificador.
- Puntuacion y capitalizacion mediante la cabeza de formato FormatHead v1 (puntuacion con probabilidad 0,95 y mayusculas con 0,98).
- Rescoring acustico hibrido: combinacion de busqueda por haces CTC con puntuacion TDT de 4 bits.
- Ejecucion en CPU pura, sin requerir GPU.
- Integracion modular mediante punteros JSON y manifiestos con hashes verificables.

## Casos de uso

- Transcripcion multilingue en escritorio: el paquete habilita la transcripcion en espanol, aleman, frances, italiano y portugues sobre un modelo base que solo cubria ingles, con un incremento de 3,24 MB, lo que lo hace adecuado para aplicaciones de escritorio con recursos limitados.
- Subtitulado en tiempo real en CPU: al ejecutarse en CPU pura con un recortador optimizado en C, puede integrarse en pipelines de subtitulado sin GPU dedicada.
- Puntuacion y capitalizacion automatica de transcripciones: la cabeza FormatHead v1 aplica puntuacion (p=0,95) y mayusculas (p=0,98), util para generar transcripciones listas para publicacion.
- Procesamiento de audio de reuniones: el recortador TDT con metricas verificadas en AMI-SDM (21,504 %) y Meet (3,701 %) lo orienta a transcripcion de reuniones y actas.
- Dictado por voz en aplicaciones de productividad: la metrica de dictado (1,407 % de WER) respalda su uso en entrada de texto por voz.
- Despliegue en entornos con restricciones de licencia: los KenLM usan exclusivamente fuentes permisivas (dominio publico, CC0, CC-BY-4.0), lo que facilita su adopcion comercial bajo Apache 2.0.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| FLEURS EU5 Macro WER | 6,769 % |
| FLEURS EU5 greedy WER | 6,934 % |
| FLEURS EU5 stock BF16 (940 MB) | 6,475 % |
| Fast-5 | 5,170 % |
| AMI-SDM | 21,504 % |
| EDACC-500 | 14,388 % |
| FLEURS-en | 5,894 % |
| VCB +SSD1 | 65,32 % |
| Dict | 1,407 % |
| Meet | 3,701 % |

## Requisitos de hardware

- Inferencia en CPU pura: el paquete esta disenado explicitamente para el nivel de escritorio en CPU, sin necesidad de GPU.
- Memoria: el codificador base referenciado ocupa 259 MB; los complementos anaden 3,24 MB (cabeza CTC) y 27,73 MB (KenLM), mas 6,25 MB de la cabeza de formato ONNX.
- GPU recomendadas: no aplica; no se documenta soporte GPU en la informacion disponible.
- Cabe en hardware de consumo: si, al ser una receta CPU.
- Opciones de despliegue: integracion mediante los artefactos safetensors, ONNX y el recortador en C; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un sistema ASR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS EU5 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SonoJot Desktop Addons v2 | Complementos sobre base de 259 MB | no disponible | 6,769 % | Apache 2.0 | Hugging Face |
| sonojot-desktop-en-v1 (G470-P9) | Base de 259 MB | no disponible | 6,934 % (greedy) | no disponible | Referenciado como bloqueado |
| Modelo stock BF16 | 940 MB | no disponible | 6,475 % | no disponible | Referenciado en la model card |

No se dispone de informacion sobre otros modelos ASR comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- El paquete depende del modelo base `sonojot-desktop-en-v1` (`G470-P9`), que no se distribuye en este repositorio; sin el, los complementos no son funcionales por si solos.
- El repositorio registra 0 descargas y 0 likes, y un tamano de 0,0 GB, lo que sugiere que los artefactos podrian no estar alojados o ser de muy reciente publicacion; conviene verificar la integridad antes de usarlo en produccion.
- La cobertura linguistica se limita a seis idiomas; no se documenta soporte para otros.
- El rendimiento en VCB +SSD1 (65,32 %) es notablemente inferior al resto de metricas, lo que indica un dominio concreto donde el sistema puede degradarse.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un sistema ASR, el riesgo principal es la transcripcion erronea en audio ruidoso o con acentos no cubiertos.
- La licencia Apache 2.0 aplica al paquete, pero los KenLM incorporan datos de MLS bajo CC-BY-4.0, lo que exige atribucion.
- No se documentan requisitos de contexto ni limitaciones de longitud de audio.

## Enlaces

- Hugging Face: https://huggingface.co/SonoJot/sonojot-desktop-addons-v2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
