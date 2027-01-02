# Xylolabs/gemma-4-12B-it-EXL3-3.0bpw

## Resumen

`Xylolabs/gemma-4-12B-it-EXL3-3.0bpw` es una cuantización de 3 bits por peso (3.0 bpw) del modelo instructivo `google/gemma-4-12B-it`, generada por Xylolabs Inc. y empaquetada en el formato EXL3 para el motor de inferencia ExLlamaV3. Su objetivo es reducir el peso en disco de aproximadamente 12.000 millones de parámetros a algo menos de 7 GB (6,919 GB según el propio autor) manteniendo la fidelidad respecto al modelo en BF16, de modo que el modelo pueda ejecutarse en GPUs de consumo con 8-12 GB de VRAM.

La model card reporta métricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2, un conjunto de chat y ventanas retenidas, evaluadas con ExLlamaV3 1.7.5 sobre una NVIDIA H200. Las capas de visión elegibles se mantienen a 6 bpw, aunque la evaluación publicada cubre únicamente texto.

Es relevante ahora porque permite desplegar un modelo de la familia Gemma 4 de 12B con ventana de contexto amplia y capacidades conversacionales en hardware modesto, a costa de una pérdida medible de precisión (KL medio de 0,952 y acuerdo top-1 medio del 64,58 %). La licencia declarada en el Hub es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Gemma 4; arquitectura concreta no detallada en la informacion disponible) |
| Parametros totales | 3.459.587.888 segun metadatos del Hub (el nombre del modelo indica 12B; discrepancia no aclarada en la model card) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3, 3.0 bits por peso (3-bit); capas de vision elegibles a 6 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

Se trata de una cuantizacion post-entrenamiento (PTQ) del checkpoint `google/gemma-4-12B-it` (revision `43c9d014b2`), no de un modelo entrenado desde cero. El formato EXL3 es un esquema de cuantizacion de grupo soportado por ExLlamaV3 y pensado para inferencia de alta velocidad en GPUs NVIDIA; el autor aplica 3.0 bpw a las capas de texto y mantiene 6 bpw en las capas de vision elegibles. No se documentan en la informacion disponible detalles sobre el metodo exacto de calibracion, el dataset de calibracion ni el proceso de optimizacion de escalas.

Respecto al modelo base, la model card no reproduce la descripcion de arquitectura, datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF/DPO. Tampoco se mencionan innovaciones tecnicas del modelo base (atencion lineal, decodificacion especulativa, modo de razonamiento) en la informacion proporcionada. El unico dato tecnico de entrenamiento/cuantizacion es la evaluacion con ExLlamaV3 1.7.5 sobre una H200, con 80 ventanas de WikiText-2, 40 ventanas de chat y 40 ventanas retenidas.

## Capacidades

- Generacion de texto conversacional en modo instructivo, heredada del modelo base `gemma-4-12B-it`.
- Capacidad de vision parcial: las capas de vision elegibles se cuantizan a 6 bpw, por lo que el modelo conserva la ruta multimodal del base, aunque el autor solo evalua texto.
- Soporte de conversaciones multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Capacidades de razonamiento, codigo y matematicas: presumibles por herencia del modelo base, pero no documentadas ni verificadas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Comportamiento de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: no disponible; el Hub no declara idiomas.
- Modo think o razonamiento extendido: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: el checkpoint ocupa 6,919 GB en disco y se carga con ExLlamaV3 en GPUs de consumo, lo que permite un asistente privado sin llamadas a API externas.
- Despliegue en servidor con TabbyAPI: el flujo documentado (`hf download` + `./start.sh --model-name`) integra el modelo en una API compatible con OpenAI para aplicaciones de chat internas.
- Prototipado rapido de agentes conversacionales: al caber en una RTX 4090 o similar, permite iterar sobre prompts y flujos multi-turno sin coste de GPU en la nube.
- Evaluacion comparativa de cuantizaciones: las metricas KL y top-1 publicadas sirven como referencia para comparar EXL3 3.0 bpw con otras cuantizaciones del mismo base antes de elegir una para produccion.
- Generacion de texto en entornos con VRAM limitada: adecuado para maquinas con 12 GB o menos donde un Gemma 4 12B en BF16 (aproximadamente 24 GB) no cabe.
- Experimentacion academica con modelos cuantizados: util para estudiar el impacto de 3 bpw en la calidad de salida usando la tabla de KL publicada como linea base.
- Procesamiento de imagenes: la presencia de capas de vision a 6 bpw sugiere viabilidad para tareas multimodales, pero requiere validacion propia porque la evaluacion publicada solo cubre texto.

## Benchmarks y rendimiento

Evaluacion de fidelidad frente a BF16 con ExLlamaV3 1.7.5 sobre NVIDIA H200 (80 ventanas de WikiText-2, 40 de chat, 40 retenidas):

| Cuantizacion | Fichero | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 medio |
|---|---|---:|---:|---:|---:|---:|---:|
| Xylolabs EXL3 3.0 bpw | `model.safetensors` | 6,919386 GB | 0,997911807 | 0,887665302 | 0,971810661 | 0,952462590 | 64,5768 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; las unicas cifras son las de divergencia KL y acuerdo top-1 frente al modelo en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso en disco es de 6,919 GB; con caché KV y overhead de ExLlamaV3 se puede estimar un consumo de aproximadamente 8-10 GB, aunque el autor no publica cifras de VRAM ni de longitud de contexto que permitan un calculo exacto.
- GPU recomendadas: NVIDIA H200 es la GPU usada por el autor para la evaluacion; cualquier GPU Ampere o posterior con soporte de ExLlamaV3 (RTX 3090, RTX 4090, A100, H100) deberia poder ejecutarlo.
- GPU de consumo: cabe previsiblemente en RTX 4090 (24 GB) y en GPUs de 12 GB; en GPUs de 8 GB el margen es ajustado y depende de la longitud de contexto.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI son las rutas documentadas. No se indica soporte para llama.cpp, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican medidas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-12B-it-EXL3-3.0bpw | 3.459.587.888 (metadatos Hub); nombre indica 12B | No disponible | KL medio 0,952 frente a BF16; top-1 medio 64,58 % | Apache-2.0 | Hugging Face, formato EXL3 |
| google/gemma-4-12B-it (BF16) | No disponible | No disponible | Referencia de fidelidad (linea base) | No disponible en la informacion proporcionada | Hugging Face |
| Otras cuantizaciones de gemma-4-12B-it | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base y a la propia cuantizacion.

## Limitaciones y advertencias

- Perdida de fidelidad medible: KL medio de 0,952 y acuerdo top-1 del 64,58 % frente a BF16; en tareas sensibles a la precision (codigo, matematicas, extraccion estructurada) la degradacion puede ser mayor que en texto generico.
- Discrepancia de parametros: el nombre del modelo indica 12B pero los metadatos del Hub declaran 3.459.587.888 parametros; conviene verificar el tamano real antes de planificar recursos.
- Evaluacion limitada: solo se evalua texto; las capas de vision a 6 bpw no tienen metricas publicadas.
- Sin datos de idiomas: el Hub no declara idiomas soportados; no se puede asumir un rendimiento multilingue concreto.
- Sin datos de contexto: no se indica la longitud de contexto soportada, ni si la cuantizacion la altera.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se publican evaluaciones de factualidad.
- Sesgos: no se documentan sesgos conocidos ni medidas de mitigacion en la informacion disponible.
- Licencia: Apache-2.0 declarada en el Hub y en la model card; el uso comercial esta permitido por esa licencia, pero deben revisarse `LICENSE` y `NOTICE` del repositorio, que atribuyen copyright a Jiyong Youn (hletrd) y Xylolabs Inc.
- Dependencia de ExLlamaV3: el formato EXL3 no es portable a otros motores sin conversion; limita las opciones de despliegue.
- Popularidad nula en el momento de la consulta: 0 descargas y 0 likes, sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-12B-it-EXL3-3.0bpw
- Modelo base: https://huggingface.co/google/gemma-4-12B-it/tree/43c9d014b231474fa7212dbb48a762566c2b255d
- TabbyAPI (motor de despliegue): https://github.com/theroyallab/tabbyAPI
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmark (referenciado en la model card): BENCHMARKS.md
- CSV de precision por tamano (referenciado en la model card): accuracy-by-size.csv
