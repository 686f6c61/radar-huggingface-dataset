# Xylolabs/LemonDecider-4B-preview-MLX-8bit

## Resumen

LemonDecider-4B-preview-MLX-8bit es una cuantizacion en 8 bits para Apple MLX del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs. No es un modelo generativo de chat: es un modelo de decision que, dado un estado textual o JSON, responde preguntas tipadas devolviendo probabilidades calibradas sobre opciones (tipo choice, hasta 255 alternativas), una probabilidad si/no (`noul`) o una puntuacion ordinal (tipo score). La respuesta se obtiene en un unico pase forward, sin texto generado ni bucle conversacional.

El backbone declarado en la documentacion del paquete es el hibrido de Qwen3.5-4B (atencion lineal combinada con capas periodicas de atencion completa), sobre el que se anade una cabeza de lectura lineal sobre el ultimo estado oculto, con lectura en el ultimo token no de relleno. La cuantizacion usa cuantizacion afina de grupo 64 (group_size=64, affine) y produce un fichero `model.safetensors` de 4,47 GB, con 8,50 bits efectivos por peso, ejecutable con un runtime MLX autonomo (`lemondecider_mlx.py`) que no requiere PyTorch.

Su relevancia es practica: permite clasificacion y decision estructurada de forma determinista y reproducible en Apple Silicon (16 GB o mas de memoria unificada), con un protocolo de decision MIT y pesos bajo Apache 2.0, y con una ventana declarada de 262.144 tokens por pregunta sin truncado silencioso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido (atencion lineal + atencion completa periodica) sobre backbone Qwen3.5-4B, con cabeza de lectura lineal para clasificacion de decisiones |
| Parametros totales | 4B nominales segun el identificador y la model card del modelo base; recuento de parametros del repo no verificado |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 262.144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | 8 bits, group_size=64, affine (hermanos: 6-bit y 4-bit en el mismo repo de autor) |
| Idiomas soportados | No declarados en la ficha; el conjunto de evaluacion del autor cubre EN/ZH/KO |
| Licencia | Apache 2.0 para los pesos del backbone; MIT para el protocolo de decision (`LICENSE.code`) |
| Formato de pesos | safetensors (MLX), 4,47 GB, 8,50 bits efectivos por peso |

## Arquitectura y entrenamiento

El modelo es una adaptacion de clasificacion sobre un backbone hibrido: capas de atencion lineal intercaladas con capas de atencion completa no causal (SDPA) sobre las que se aplica la lectura final. La cabeza de decision es un readout lineal sobre el estado oculto del ultimo token no de relleno, con capacidad de hasta 255 opciones por pregunta, y hasta 256 preguntas nombradas por peticion. Todas las preguntas ven el estado completo (`state`, cadena, lista u objeto JSON) y se responden de forma independiente. La inferencia original se describe en BF16 con postprocesado de probabilidades en FP32; esta build aplica cuantizacion 8-bit affine con tamano de grupo 64.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Si se documenta el mecanismo de desviacion: cada entrada se renderiza con la plantilla de chat incluida y una temperatura aplicada por el runtime, y no se recomienda anadir plantilla propia ni reescalar probabilidades por temperatura. Los inputs nunca se truncan: si una peticion excede el limite de contexto, el runtime lanza un error. El empaquetado MLX se acompania de tablas de fidelidad frente a PyTorch BF16 sobre 75 peticiones retenidas EN/ZH/KO y `example.json`.

## Capacidades

- Clasificacion de decisiones: preguntas de tipo `choice` con objeto de 1 a 255 opciones, devolviendo distribucion de probabilidades, opcion seleccionada y nivel de confianza en [0, 1].
- Preguntas booleanas: modo `noul`, que devuelve la probabilidad de respuesta afirmativa, con criterios opcionales que describen el significado de falso y verdadero.
- Puntuacion ordinal: modo `score` con lista ordenada de 2 a 255 descripciones, devolviendo el nivel esperado (base cero, puede ser no entero) y su distribucion.
- Entrada dual: texto libre, listas o estado JSON estructurado; cada pregunta recibe el estado completo.
- Escalado de preguntas: hasta 256 preguntas nombradas por peticion, resueltas en un unico pase forward sin generacion de texto.
- Ejecucion local sin PyTorch: runtime MLX autonomo (`lemondecider_mlx.py`) con dependencias `mlx>=0.24`, `numpy`, `tokenizers` y `jinja2`.
- Exportacion cuantizada: misma familia con builds de 8, 6 y 4 bits.
- Sin capacidades multimodales: solo texto y JSON, sin imagenes ni video.

## Casos de uso

- Triaje de atencion al cliente: pasar el texto del ticket como `state` y formular preguntas `choice` (intencion, prioridad) y `noul` (indica dano?), obteniendo probabilidades calibradas que alimentan reglas de enrutado en lugar de un LLM generativo.
- Moderacion y politica de contenido: definicion de criterios discretos y evaluacion de un estado textual en un unico pase, con umbral sobre la probabilidad de cada opcion.
- Extraccion de senales para pipelines RAG: clasificar el estado JSON recuperado con varias preguntas independientes (relevancia, ambiguedad, area tematica) y persistir la distribucion completa.
- Puntuacion ordinal de riesgo o urgencia: uso del modo `score` para obtener un valor esperado continuo y su distribucion sobre niveles ordenados, util en priorizacion de colas.
- Evaluacion estructura de formularios y registros: conversion de campos JSON a etiquetas normalizadas y puntuaciones, con validacion automatica de la opcion elegida y la confianza.
- Clasificacion sensible a contexto largo: con 262.144 tokens por pregunta, evaluar documentos completos sin troceado y con fallo explicito ante desbordamiento, en lugar de truncado silencioso.
- Prototipado y validacion en Mac: ejecutar en Apple Silicon con 16 GB o mas de memoria unificada como entorno de evaluacion antes de llevar el modelo base a produccion en otra plataforma.
- Verificacion de paridad numerica: comparar decisiones a 8, 6 y 4 bits con el modelo BF16 de referencia para decidir el compromiso tamano/fidelidad en despliegue.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son comparativas de fidelidad de la cuantizacion frente a PyTorch BF16, sobre 75 peticiones de decision retenidas en EN/ZH/KO mas `example.json`:

| Variante | Tamano | KL de decision | Acuerdo top-1 | PCC de logits validos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,47 GB | 0,000076 | 100,00% (75/75) | 0,999978 | 3/3 |
| Xylolabs MLX 6-bit | 3,42 GB | 0,000278 | 100,00% (75/75) | 0,999905 | 3/3 |
| Xylolabs MLX 4-bit | 2,53 GB | 0,005883 | 100,00% (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `BENCHMARKS.md` y `accuracy-by-size.csv` para metricas por idioma y lineas base.

## Requisitos de hardware

- Memoria unificada: la model card recomienda Apple Silicon con 16 GB o mas de memoria unificada para el fichero de 8 bits (4,47 GB en disco, 8,50 bits efectivos por peso).
- Variantes mas ligeras del mismo autor: 6-bit con 3,42 GB y 4-bit con 2,53 GB, utiles en equipos con memoria unificada mas ajustada.
- GPU: disenado para Apple Silicon via MLX; no se documentan rutas de despliegue con CUDA, vLLM, TGI ni llama.cpp en la informacion disponible.
- Runtime: `mlx>=0.24`, `numpy`, `tokenizers<1`, `jinja2`, `huggingface_hub`; script de arranque mediante descarga local y ejecucion de `lemondecider_mlx.py --checkpoint ... --input example.json`.
- Modelo base y carga original: `modeling_lemondecider.LemonDeciderForDecisionClassification` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la informacion proporcionada; no se han publicado cifras de tokens por segundo ni latencias por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LemonDecider-4B-preview-MLX-8bit | 4B nominales | 262.144 tokens | MLX safetensors, 4,47 GB | Apache 2.0 (pesos) + MIT (protocolo) | Hugging Face, runtime MLX autonomo |
| Xylolabs/LemonDecider-4B-preview-MLX-6bit | 4B nominales | 262.144 tokens | MLX safetensors, 3,42 GB | Apache 2.0 + MIT | Hugging Face |
| Xylolabs/LemonDecider-4B-preview-MLX-4bit | 4B nominales | 262.144 tokens | MLX safetensors, 2,53 GB | Apache 2.0 + MIT | Hugging Face |
| inclusionAI/LemonDecider-4B-preview | 4B nominales | 262.144 tokens | BF16, `trust_remote_code=True` | Apache 2.0 + MIT | Hugging Face |

No se identifican en la informacion disponible modelos de clasificacion de decisiones con protocolo tipado y lectura en un solo pase directamente comparables fuera de esta familia. El backbone Qwen3.5-4B aparece como referencia en la model card, pero sin datos comparativos de rendimiento.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto ni mantiene bucle de chat; solo devuelve distribuciones, etiquetas y puntuaciones sobre preguntas tipadas.
- No se truncan entradas: una peticion que exceda 262.144 tokens produce un error, por lo que hay que gestionar el particionado en la aplicacion.
- Modo de entrada restringido a texto y JSON; no admite imagenes, audio ni video.
- La ficha del repo no declara los idiomas soportados formalmente; la evaluacion publicada cubre EN/ZH/KO, por lo que la cobertura de espanol no esta verificada.
- La ficha advierte de no anadir plantilla de chat ni dividir probabilidades por temperatura: el renderizado y la temperatura los aplica el runtime incluido.
- Al ser una cuantizacion, existe desviacion frente a BF16 (KL 0,000076 para 8 bits, 0,005883 para 4 bits); en aplicaciones con umbrales estrictos conviene recalibrar los umbrales sobre la variante elegida.
- Licencia: pesos bajo Apache 2.0 y protocolo de decision bajo MIT; debe revisarse `NOTICE` procedente de inclusionAI/LemonDecider-4B-preview para obligaciones de atribucion del modelo base.
- Sin resultados de benchmarks generales publicados; no hay evidencia en la informacion disponible sobre calidad en tareas distintas de la clasificacion de decisiones.
- Alcance de ejecucion limitado a Apple Silicon con MLX; no se documentan backends alternativos ni cifras de rendimiento en GPU dedicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-8bit/
- Entorno de ejecucion MLX: https://github.com/ml-explore/mlx
- Ficheros de metricas (repo del modelo): `BENCHMARKS.md`, `accuracy-by-size.csv`
