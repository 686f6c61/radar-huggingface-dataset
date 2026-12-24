# showf/hebnikud-v8

## Resumen

HebNikud v8 es un modelo de grafema a fonema (G2P) y vocalizacion (nikud) para hebreo, desarrollado por el usuario showf como ajuste fino de notmax123/RenikudPlus. Su funcion es convertir texto hebreo sin vocales en fonemas IPA con acentuacion, un paso previo imprescindible para cualquier pipeline de sintesis de voz (TTS) en hebreo. Se distribuye en formato ONNX en dos variantes, FP16 para GPU y INT8 para CPU.

El modelo mantiene exactamente la misma firma de entrada de cuatro tensores que RenikudPlus, incluidos los parametros `speaker` y `target_speaker`, lo que lo convierte en un reemplazo directo sin cambios en el codigo de integracion. Segun la model card, ofrece mejoras medibles frente a sus predecesores en cuatro benchmarks retenidos, con especial mejora en el benchmark de trampas auditivas (8,85% WER frente al 12,92% de RenikudPlus).

Es relevante porque el hebreo escrito omite habitualmente las vocales, lo que provoca ambiguedad sistematica en la pronunciacion. Un G2P preciso es el cuello de botella de cualquier TTS hebreo de calidad. El autor indica que este repositorio ha sido sustituido por kolai-he/KolAI-Nikud (HebNikud v10c) y ya no se actualiza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo basado en el modelo base notmax123/RenikudPlus, a su vez construido sobre dicta-il/dictabert-large-char (BERT de caracteres para hebreo, transformador encoder) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP16 y INT8 con cuantizacion dinamica |
| Idiomas soportados | Hebreo (he) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (hebnikud-v8-fp16.onnx, ~612 MB; hebnikud-v8-int8.onnx, ~310 MB), mas wrapper renikud_onnx.py |

Datos adicionales: el repositorio ocupa 0,9 GB, la tarea declarada es text-to-speech, la firma de entrada es de cuatro tensores ONNX (incluidos `speaker` y `target_speaker`) y la salida son fonemas IPA con acentuacion.

## Arquitectura y entrenamiento

El modelo parte de RenikudPlus, que a su vez se construye sobre bev/dictabert-large-char, un modelo BERT de nivel de caracter preentrenado para hebreo por Dicta. Sobre esa base, RenikudPlus realiza la tarea de renikud (restauracion de vocales y acentos) y la conversion a fonemas IPA. HebNikud v8 es un ajuste fino adicional de ese modelo, empaquetado en ONNX con pesos en FP16 y en INT8 cuantizado dinamicamente.

La model card no detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se empleo RLHF o DPO. El autor afirma que el modelo no utiliza datos privados de usuarios ni presenta fuga de benchmarks. La innovacion practica principal es el empaquetado ONNX autocontenido con firma compatible: un unico archivo Python (`renikud_onnx.py`) sobre `onnxruntime` y `numpy` permite ejecutar inferencia sin dependencias de PyTorch.

## Capacidades

- Conversion de texto hebreo sin vocalizar a fonemas IPA con acentuacion (G2P).
- Restauracion de vocalizacion (nikud) sobre texto hebreo.
- Manejo de texto con mezcla de hebreo, argot y registros coloquiales (evaluado en MILIM slang).
- Manejo de hebreo rabinico, halajico y textos de la Tora.
- Inferencia en GPU (FP16) y en CPU (INT8).
- Compatibilidad directa con el formato de entrada de RenikudPlus, incluidos los parametros (no documentados) `speaker` y `target_speaker`.
- Integracion como componente de pipelines TTS: el autor incluye un servidor completo (BlueV3 + HebNikud v8 + 12 voces MIT).

No se documentan capacidades de generacion de texto libre, razonamiento general, codigo, matematicas, vision, tool calling, uso de agentes ni audio de entrada.

## Casos de uso

- Sintesis de voz (TTS) en hebreo: el modelo produce los fonemas IPA que alimenta el sintetizador acustico; es su caso de uso principal y para el que existe un servidor de referencia (showf68/hebvoice).
- Lectura automatica de noticias y articulos en hebreo: el texto escrito carece de vocales y el modelo desambigua la pronunciacion antes de la sintesis, con 2,13% PER y 10,05% WER en el benchmark gt.tsv.
- Accesibilidad para personas con discapacidad visual: conversion de documentos y paginas web sin vocalizar en audio hablado comprensible.
- Asistentes de voz para atencion al cliente en hebreo: el integrador puede encadenar la salida IPA con un TTS y un ASR; el modelo aporta la capa de pronunciacion correcta.
- Lectura de textos religiosos (Tora y halaja): el modelo se evalua especificamente en este dominio, con 15,48% WER, el mejor resultado de los tres modelos comparados.
- Integracion en sistemas IVR: la model card incluye IVR en el conjunto de evaluacion de dominio, adecuado para mensajes pregrabados o generados en centralitas telefonicas.
- Investigacion en fonetica y NLP hebreo: generacion de transcripciones IPA anotadas para corpus, pruebas de pronunciacion o estudios de lexico coloquial (MILIM slang, 74,8%).
- Despliegue ligero en CPU: la variante INT8 (~310 MB) permite ejecutar el G2P en servidores sin GPU o en entornos embebidos.

## Benchmarks y rendimiento

Datos publicados en la model card (cuatro benchmarks retenidos):

| Modelo | MILIM-Bench (1.653) ↑ | MILIM slang ↑ | gt.tsv PER ↓ | gt.tsv WER ↓ | gt.tsv Exact ↑ | Tora/Halaja/IVR WER ↓ | Ear Traps (48) WER ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| thewh1teagle/renikud | 58,0% | 55,0% | 2,93% | 13,67% | 24,4% | 22,49% | 17,70% |
| notmax123/RenikudPlus | 70,9% | 73,5% | 2,14% | 10,20% | 30,0% | 18,16% | 12,92% |
| showf/hebnikud-v8 | 71,8% | 74,8% | 2,13% | 10,05% | 31,2% | 15,48% | 8,85% |

Rendimiento de inferencia declarado: aproximadamente 8-11 ms por frase con los pesos FP16 en GPU CUDA. No se indican cifras de latencia para la variante INT8 en CPU.

## Requisitos de hardware

- Variante FP16: aproximadamente 612 MB de pesos; se ejecuta en cualquier GPU CUDA con al menos 1-2 GB de VRAM libre. Latencia declarada de 8-11 ms por frase.
- Variante INT8: aproximadamente 310 MB de pesos; disenada para CPU mediante cuantizacion dinamica.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en entornos sin GPU con la variante INT8.
- Despliegue: ONNX Runtime con el wrapper `renikud_onnx.py` (solo `onnxruntime` y `numpy`). No se documenta soporte nativo de frameworks como vLLM o TGI, dado que no es un modelo generativo autoregresivo.
- Throughput: no disponible salvo la latencia por frase en GPU indicada. Los autores reportan 8-11 ms/frase en FP16 CUDA.
- En produccion se integra en el servidor showf68/hebvoice, que anade un sintetizador y 12 voces MIT.

## Comparativa con modelos similares

| Modelo | Licencia | Formato | MILIM-Bench | gt.tsv WER | Tora/Halaja/IVR WER | Ear Traps WER | Estado |
|---|---|---:|---:|---:|---:|---:|---|
| thewh1teagle/renikud | No disponible | No disponible | 58,0% | 13,67% | 22,49% | 17,70% | activo (no verificado) |
| notmax123/RenikudPlus | Apache-2.0 | ONNX (4 entradas) | 70,9% | 10,20% | 18,16% | 12,92% | base de HebNikud v8 |
| showf/hebnikud-v8 | Apache-2.0 | ONNX FP16 + INT8 | 71,8% | 10,05% | 15,48% | 8,85% | sustituido por KolAI-Nikud v10c |
| kolai-he/KolAI-Nikud (v10c) | Apache-2.0 | ONNX FP16 + INT8 | No disponible | No disponible | No disponible | No disponible | sucesor recomendado |

Las cifras de la tabla son las publicadas por el autor en la model card. Para KolAI-Nikud no se recogieron resultados en la informacion disponible; solo se indica que es el sucesor con la misma firma ONNX de cuatro entradas.

## Limitaciones y advertencias

- Repositorio sustituido: la model card indica que HebNikud v8 ha sido reemplazado por kolai-he/KolAI-Nikud (HebNikud v10c) y que este repositorio no se actualiza, solo se conserva como referencia.
- Solo hebreo: no hay soporte multilingue; el tratamiento de texto en otros idiomas o mezclas no se documenta.
- Sesgos: el rendimiento en hebreo coloquial (MILIM slang 74,8%) es notablemente inferior al de benchmarks generales, lo que sugiere un rendimiento peor en registros no formales; la model card no documenta analisis de sesgos.
- Alucinacion: el modelo puede producir una vocalizacion o transcripcion plausible pero incorrecta, especialmente en palabras poco frecuentes, nombres propios o neologismos, como muestran las tasas de error (10,05% WER en gt.tsv).
- Ambiguedad intrinseca: el hebreo sin vocalizar puede ser foneticamente ambiguo; conviene validar el resultado en entornos criticos.
- Parametros `speaker` / `target_speaker`: la model card menciona su existencia en la firma de entrada pero no describe su efecto; revisar el codigo de `renikud_onnx.py` antes de integrarlo.
- Licencia Apache-2.0: permite uso comercial; requiere conservar avisos de licencia y atribuir a notmax123/RenikudPlus y dicta-il/dictabert-large-char.
- Dependencia de terceros: el rendimiento puede variar segun la version de onnxruntime y el backend (CUDA vs CPU).
- No es un generador de texto ni un modelo de lenguaje: no puede usarse como chatbot ni para tareas de NLP general.
- No se documentan requisitos de idioma de entrada ni preprocesado (normalizacion, niqqud manual, nikud) necesario antes de enviar el texto.
- Sin garantias de actualizacion ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/showf/hebnikud-v8
- Modelo base: https://huggingface.co/notmax123/RenikudPlus
- Otro modelo comparado: https://huggingface.co/thewh1teagle/renikud
- Sucesor recomendado: https://huggingface.co/kolai-he/KolAI-Nikud
- Modelo de caracteres: https://huggingface.co/dicta-il/dictabert-large-char
- Repositorio del autor (servidor TTS + nikud): https://github.com/showf68/hebvoice
- Demo gratuita en Google Colab: https://colab.research.google.com/github/showf68/hebvoice/blob/main/colab/HebVoice_demo.ipynb
- Portal de modelos de IA en hebreo: https://showf68.github.io/hebstt/
- Repositorio BlueTTS: https://github.com/maxmelichov/BlueTTS
- Perfil del autor de RenikudPlus: https://github.com/maxmelichov
