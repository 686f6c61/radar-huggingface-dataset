# olaverse/YellowMIST-Punct-1.0-WA

## Resumen

YellowMIST-Punct-1.0-WA es un modelo de restauracion de puntuacion y mayusculas (truecasing) desarrollado por olaverse, disenado para texto sin puntuacion ni capitalizacion, como salida de reconocimiento automatico del habla o mensajes informales de chat. Se basa en el encoder de caracteres olaverse/YellowMIST-Encoder-15M-WA (15 millones de parametros) y anade dos cabezas de clasificacion por caracter: una para el signo de puntuacion posterior y otra para indicar si el caracter es mayuscula.

El modelo cubre especificamente el grupo de Africa Occidental en escritura latina, con 18 idiomas evaluados (bambara, bereber, dagbani, dyula, ingles, ewe, fon, fuf, hausa, ibo, kabyle, kabiye, kriol, mossi, nzima, pcm, shi, susu, tiv, twi, wolof, yalunka y yoruba). Su propuesta principal es ser un modelo diminuto que se ejecuta en dispositivo (on-device) con ONNX Runtime en CPU, sin depender de tokenizadores subword que fallen ante grafias inusuales o marcas tonales ausentes.

La relevancia actual radica en que la mayoria de modelos de restauracion de puntuacion se centran en idiomas de altos recursos y requieren infraestructura considerable. Este modelo ofrece una alternativa ligera (15M de parametros, repo de 0,4 GB) para idiomas africanos de bajos recursos, con licencia Apache 2.0 y soporte multi-idioma mediante seleccion de region por script.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de caracteres (base: YellowMIST-Encoder-15M-WA) con dos cabezas de clasificacion por token |
| Parametros totales | 15.019.415 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 255 caracteres por pieza (el texto largo se corta en espacios) |
| Tipos de cuantizacion | ONNX int8 (model.int8.onnx); pesos safetensors en el repo; se menciona PyTorch y ONNX |
| Idiomas soportados | 18 idiomas de Africa Occidental en escritura latina: bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (int8), PyTorch |

## Arquitectura y entrenamiento

El modelo parte del encoder de caracteres YellowMIST-Encoder-15M-WA, de 15 millones de parametros, y le anade dos cabezas pequenas: una que predice el signo de puntuacion que sigue a cada caracter (ninguno, punto, coma, interrogacion, exclamacion) y otra que indica si el caracter debe ir en mayuscula. Al operar a nivel de caracter, evita los problemas de tokenizacion subword ante ortografias poco frecuentes o marcas tonales ausentes.

El entrenamiento consistio en 40.000 pasos con lotes de 64 piezas de hasta 256 caracteres extraidas del corpus YellowMIST (aproximadamente 20 millones de caracteres por idioma), con la puntuacion eliminada y el texto en minusculas. Los idiomas se muestrearon en proporcion al tamano de su texto elevado a la potencia 0,3, lo que favorece la representacion de idiomas con menos datos. Como detalle tecnico, el modelo aprende `;` y `:` como comas (salvo el signo de interrogacion griego), y deja intactas las comillas, corchetes y guiones. No se menciona el uso de RLHF ni DPO.

## Capacidades

- Restauracion de puntuacion: inserta el signo adecuado tras cada caracter (punto, coma, interrogacion, exclamacion), con marcas propias de cada idioma (danda, signos etiopes, signos arabes, etc.).
- Truecasing: decide que caracteres deben ir en mayuscula cuando el script lo permite.
- Procesamiento a nivel de caracter: robusto ante grafias inusuales y marcas tonales ausentes.
- Multilingue: 18 idiomas de Africa Occidental en escritura latina, con seleccion de region por script.
- Ejecucion on-device: disenado para correr en CPU con ONNX Runtime.
- Integracion con libreria: disponible via `yellowmist` (Python, JavaScript, CLI) que descarga el modelo y selecciona la region adecuada.
- Entrada de hasta 255 caracteres por pieza, con segmentacion por espacios para textos largos.
- No dispone de tool calling, modo de razonamiento, vision ni audio.

## Casos de uso

- Post-procesado de transcripciones ASR: tras un sistema de reconocimiento del habla que produce texto sin puntuacion ni mayusculas, el modelo restaura ambos en CPU, mejorando la legibilidad de subtitulos y actas sin necesidad de GPU.
- Normalizacion de mensajes de chat: mensajes rapidos escritos sin puntuacion se pueden limpiar antes de almacenarlos o mostrarlos en un historial, manteniendo el texto en el idioma original.
- Indexacion y busqueda de texto: al restaurar puntuacion y mayusculas se mejora la segmentacion en frases para motores de busqueda o sistemas de recuperacion documental en idiomas africanos.
- Preparacion de corpus para entrenamiento: textos de baja calidad (redes sociales, transcripciones) se normalizan para alimentar pipelines de NLP en idiomas de bajos recursos.
- Accesibilidad: conversion de texto sin puntuacion a texto puntuado para lectores de pantalla o sistemas de texto a voz que dependen de la puntuacion para la prosodia.
- Despliegue en dispositivos con recursos limitados: al ser un modelo de 15M de parametros y ~0,4 GB, se puede integrar en aplicaciones moviles o de escritorio con ONNX Runtime en CPU.
- Limpieza de datos en pipelines de etiquetado: normalizacion previa de texto antes de tareas de clasificacion o extraccion de entidades en idiomas de Africa Occidental.

## Benchmarks y rendimiento

Resultados sobre documentos web retenidos del corpus YellowMIST (no usados en entrenamiento), con entrada en minusculas y sin puntuacion:

- F1 medio de puntuacion: 55,9 %
- F1 medio de mayusculas: 70,1 %

Comparativa con `1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase` (XLM-RoBERTa, ~18 veces mayor) sobre el mismo subconjunto (primeros 200 fragmentos por idioma):

| Idioma | Este modelo (puntuacion) | XLM-R (puntuacion) | Este modelo (mayusculas) | XLM-R (mayusculas) | Marcas comparadas |
|---|---|---|---|---|---|
| eng_Latn | 79,3 % | 48,2 % | 92,9 % | 74,8 % | 798 |

Resultados por idioma en el conjunto de test completo:

| Idioma | F1 puntuacion | F1 mayusculas | Marcas en test |
|---|---|---|---|
| kea_Latn | 49,3 % | 61,8 % | 1895 |
| fuv_Latn | 32,2 % | 45,5 % | 1725 |
| eng_Latn | 73,9 % | 92,6 % | 1663 |
| bam_Latn | 59,0 % | 77,7 % | 1598 |
| ibo_Latn | 62,1 % | 80,2 % | 1470 |
| hau_Latn | 60,3 % | 86,7 % | 1376 |
| fuf_Latn | 37,7 % | 66,2 % | 1317 |
| yor_Latn | 66,0 % | 71,5 % | 1214 |
| pcm_Latn | 65,0 % | 87,8 % | 977 |
| twi_Latn | 37,5 % | 63,0 % | 865 |
| kab_Latn | 80,1 % | 94,9 % | 644 |
| wol_Latn | 40,4 % | 55,0 % | 610 |
| ber_Latn | 87,8 % | 94,3 % | 549 |
| shi_Latn | 37,9 % | 46,0 % | 413 |
| dyu_Latn | 46,6 % | 58,4 % | 372 |
| mos_Latn | 34,7 % | 53,9 % | 300 |
| ewe_Latn | 48,5 % | 55,5 % | 191 |
| tiv_Latn | 86,7 % | – | 15 |

## Requisitos de hardware

- VRAM estimada para inferencia: minima; el modelo se ejecuta en CPU con ONNX Runtime (model.int8.onnx). El repo completo ocupa 0,4 GB.
- GPU recomendadas: no se requieren; el diseno es on-device en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) puede ejecutarlo, pero no es necesario.
- Cabe en consumer GPU: si, y tambien en dispositivos sin GPU.
- Opciones de despliegue: ONNX Runtime (CPU), libreria `yellowmist` (Python, JavaScript, CLI). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion (eng) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YellowMIST-Punct-1.0-WA | 15M | 255 caracteres por pieza | 79,3 % F1 (subconjunto) | Apache 2.0 | Hugging Face, on-device |
| xlm-roberta_punctuation_fullstop_truecase | ~18x mayor (~270M) | No disponible | 48,2 % F1 (mismo subconjunto) | No disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- F1 de puntuacion medio de 55,9 %, con idiomas por debajo del 40 % (fuv, twi, shi, mos), lo que indica rendimiento desigual entre idiomas.
- El modelo aprende `;` y `:` como comas, por lo que no distingue esos signos.
- Deja intactas comillas, corchetes y guiones; no restaura esos elementos.
- Longitud maxima de 255 caracteres por pieza; textos largos requieren segmentacion por espacios.
- Solo cubre escritura latina de Africa Occidental; no cubre otros scripts ni regiones.
- No se han documentado sesgos especificos, pero el entrenamiento con datos web puede reflejar sesgos del corpus.
- Riesgo de alucinacion de puntuacion en idiomas con pocos datos de test (por ejemplo, tiv con 15 marcas).
- Licencia Apache 2.0 permite uso comercial, pero se recomienda verificar el cumplimiento de atribucion.
- El repositorio ha sido movido a `olaverse/YellowMIST-Punct-1.0` (carpeta `WA/`); este repo se mantiene para versiones antiguas de la libreria `yellowmist`.

## Enlaces

- Hugging Face: https://huggingface.co/olaverse/YellowMIST-Punct-1.0-WA
- Repositorio nuevo: https://huggingface.co/olaverse/YellowMIST-Punct-1.0
- Carpeta WA: https://huggingface.co/olaverse/YellowMIST-Punct-1.0/tree/main/WA
- Modelo base: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-WA
- Modelo comparado: https://huggingface.co/1-800-BAD-CODE/xlm-roberta_punctuation_fullstop_truecase
