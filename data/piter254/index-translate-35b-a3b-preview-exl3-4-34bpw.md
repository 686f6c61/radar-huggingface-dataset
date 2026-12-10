# Piter254/Index-Translate-35B-A3B-preview-exl3-4.34bpw

## Resumen

Index-Translate-35B-A3B-preview-exl3-4.34bpw es una cuantizacion de 4,34 bits por peso (bpw) en formato EXL3 del modelo IndexTeam/Index-Translate-35B-A3B-preview, un modelo de traduccion automatica con arquitectura MoE (mezcla de expertos). Lo publica el usuario Piter254 en Hugging Face y su proposito es reducir el peso del modelo original para facilitar su despliegue en hardware con VRAM limitada, manteniendo la tarea de traduccion del modelo base.

El modelo base emplea la arquitectura qwen3_5_moe, segun la etiqueta del repositorio, y el nombre indica 35B de parametros totales con 3B activos por token. Sin embargo, los pesos safetensors de esta cuantizacion suman 10.267.510.912 parametros (unos 10,27B), lo que sugiere que el checkpoint cuantizado no incluye todos los expertos o que el conteo difiere del nominal del modelo base. Esta discrepancia debe tenerse en cuenta al planificar el despliegue.

La relevancia de esta ficha es practica: se trata de una cuantizacion de terceros, con licencia Apache 2.0, pensada para servir traduccion con un footprint de 20,6 GB en disco. No hay informacion publicada sobre idiomas soportados, datos de entrenamiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5_moe (MoE, segun etiqueta del repo) |
| Parametros totales | 10.267.510.912 en el checkpoint cuantizado (nominal del base: 35B) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 4,34 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE de la familia qwen3_5_moe, con 35B de parametros totales y 3B activos por token, segun la nomenclatura del nombre. Esta cuantizacion concreta aplica el formato EXL3 de ExLlamaV3 a 4,34 bits por peso, un esquema de cuantizacion de precision mixta orientado a GPU que reduce el peso en disco a 20,6 GB.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas del modelo base en la informacion proporcionada. Tampoco se detalla el proceso de calibracion empleado para generar esta cuantizacion EXL3.

## Capacidades

- Traduccion automatica: es la tarea declarada en el pipeline del repositorio (translation).
- Generacion de texto multilingue: presumible por la tarea de traduccion, aunque los idiomas concretos no estan disponibles.
- Razonamiento y codigo: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Traduccion de documentacion tecnica: servir el modelo con ExLlamaV3 en una GPU de 24 GB para traducir lotes de documentacion manteniendo el formato Markdown, aprovechando el footprint reducido de la cuantizacion.
- Localizacion de interfaces de producto: traducir cadenas de UI y mensajes de error en pipelines batch, con el modelo cargado de forma persistente en una RTX 4090 o similar.
- Traduccion de correos y comunicaciones internas: desplegar el modelo en una infraestructura on-premise para entornos con requisitos de privacidad, ya que la licencia Apache 2.0 permite uso comercial.
- Subtitulado y transcripcion traducida: integrar el modelo en un pipeline que reciba segmentos de texto de ASR y devuelva la traduccion, con latencia aceptable gracias a los 3B parametros activos por token.
- Prototipado de motores de traduccion propios: usar esta cuantizacion como base para evaluar la calidad del modelo Index-Translate antes de invertir en el despliegue del modelo completo en BF16.
- Traduccion de articulos y contenidos editoriales: procesar textos largos por lotes en un servidor con una sola GPU consumer, reduciendo costes frente al modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 20,6 GB en disco; con EXL3 a 4,34 bpw se espera un consumo de VRAM en el entorno de 20-22 GB al cargar los pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para carga ajustada; A100 40 GB, L40S o H100 para margen de contexto y concurrencia.
- Cabe en GPU consumer: si, en tarjetas de 24 GB, con contexto limitado; no cabe en GPUs de 16 GB o menos.
- Opciones de despliegue: ExLlamaV3 (formato nativo EXL3); no es compatible directamente con llama.cpp, Ollama, vLLM o TGI sin conversion a otro formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Index-Translate-35B-A3B-preview-exl3-4.34bpw | 10,27B en checkpoint (35B nominal, 3B activos) | no disponible | Apache 2.0 | EXL3 safetensors | Cuantizacion de terceros para ExLlamaV3 |
| IndexTeam/Index-Translate-35B-A3B-preview | 35B (3B activos) | no disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar, mayor VRAM |
| Otros modelos de traduccion de la familia Qwen | no disponible | no disponible | no disponible | no disponible | No hay datos suficientes en la informacion proporcionada |

## Limitaciones y advertencias

- Cuantizacion de terceros: el autor del repo no es el desarrollador del modelo base; la calidad puede degradarse respecto al modelo original en BF16, especialmente en idiomas de bajos recursos.
- Discrepancia de parametros: el checkpoint cuantizado declara 10,27B parametros frente a los 35B nominales del modelo base; conviene verificar que el checkpoint esta completo antes de usarlo en produccion.
- Idiomas no documentados: no hay lista de idiomas soportados, por lo que la cobertura multilingue debe validarse empiricamente.
- Riesgo de alucinacion: inherente a los modelos generativos; en traduccion puede manifestarse como omisiones, adiciones o cambios de sentido en segmentos ambiguos.
- Sesgos: no hay informacion sobre sesgos conocidos del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y del formato EXL3.
- Compatibilidad: al ser EXL3, no se puede cargar en vLLM, llama.cpp u Ollama sin conversion; limita las opciones de infraestructura.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en esta cuantizacion concreta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Piter254/Index-Translate-35B-A3B-preview-exl3-4.34bpw
- Modelo base: https://huggingface.co/IndexTeam/Index-Translate-35B-A3B-preview
