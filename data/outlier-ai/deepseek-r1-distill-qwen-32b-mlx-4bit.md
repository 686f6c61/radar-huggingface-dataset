# Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit

## Resumen

DeepSeek-R1-Distill-Qwen-32B-MLX-4bit es una conversion a formato MLX de 4 bits del modelo DeepSeek-R1-Distill-Qwen-32B, publicada por Outlier-Ai. El modelo base, desarrollado por DeepSeek, es un destilado de razonamiento de la familia R1 sobre la arquitectura Qwen2, orientado a tareas de pensamiento en cadena, matematicas y codigo. Esta version repackea los pesos originales para su ejecucion local en Apple Silicon mediante MLX.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento de 32B en hardware de Apple (M1 a M4, MacBook, Mac mini, Mac Studio) sin conexion a la nube, con cuantizacion de 4 bits y compatibilidad con `mlx-lm`. El repositorio ocupa 18,4 GB y conserva la licencia MIT del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only) |
| Parametros totales | 32B (segun el nombre del modelo base; no verificado en esta ficha) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX, grupo de tamano 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, ru, ja, ko, ar |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX 4-bit), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-32B, un destilado de la familia DeepSeek-R1 sobre la arquitectura Qwen2 (transformer decoder-only). El proceso de destilacion transfiere las capacidades de razonamiento del modelo R1 original a una arquitectura Qwen2 de 32B parametros. La model card de esta conversion no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de esta publicacion concreta es el formato: conversion a MLX 4-bit con safetensors, grupo de cuantizacion de 64 y simetria, compatible con `mlx-lm` 0.31.x. El objetivo es ejecutar el modelo en Apple Silicon con Metal, sin dependencia de la nube. La model card indica que solo se ha cambiado el formato en disco y que los pesos y la licencia son los originales.

## Capacidades

- Generacion de texto y razonamiento con pensamiento en cadena (etiquetas think), segun los tags de la model card.
- Razonamiento matematico y resolucion de problemas logicos (los ejemplos de widget incluyen problemas de logica y de palabras).
- Generacion de codigo, implicita en el modelo base y en los tags de la familia R1.
- Soporte de function calling y tool calling, segun los tags del repositorio.
- Capacidades conversacionales multi-turno (tags chat y conversational).
- Multilingue: 10 idiomas declarados (ingles, chino, frances, espanol, portugues, aleman, ruso, japones, coreano y arabe).
- Ejecucion local y offline en Apple Silicon (tags no-cloud, offline, on-device, private).
- Compatibilidad con `mlx-lm` para carga y generacion.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo puede resolver problemas de palabras y logica paso a paso con pensamiento en cadena, ejecutandose en un Mac sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Asistente de programacion en estaciones de trabajo Apple Silicon: mediante `mlx-lm` se integra en scripts y herramientas CLI para generar y revisar codigo, aprovechando el soporte de tool calling declarado en los tags.
- Analisis de documentos sensibles en Mac: al ejecutarse offline, permite procesar texto confidencial (legal, medico, financiero) sin salida a internet, con la ventana de contexto del modelo base (no disponible en esta ficha).
- Prototipado de agentes multi-paso: el soporte de function calling y el razonamiento en cadena permiten construir flujos de agente con llamadas a herramientas en un entorno local de desarrollo.
- Educacion y tutoria interactiva: conversaciones multi-turno con explicaciones razonadas en 10 idiomas, utiles para plataformas educativas que quieran desplegar sin coste de API.
- Evaluacion de modelos de razonamiento en investigacion: investigadores pueden reproducir experimentos con un modelo de 32B cuantizado a 4 bits en hardware de consumo Apple, sin depender de infraestructura GPU.
- Atencion al cliente en entornos con restricciones de privacidad: conversaciones multi-turno gestionadas localmente en Mac mini o Mac Studio, evitando el envio de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los numeros mencionados en la documentacion de Outlier provienen de experimentos internos y no de pruebas de release, y no incluye tablas de MMLU, HumanEval, GSM8K ni similares para esta conversion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio ocupa 18,4 GB en disco; el consumo en memoria unificada de Apple Silicon sera del orden del tamano de los pesos mas overhead, pero no se ha confirmado en la informacion proporcionada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4), segun los tags del repositorio. No se mencionan GPU NVIDIA ni AMD.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente para alojar los pesos de 4 bits (18,4 GB en disco); no se especifica el minimo exacto de RAM.
- Opciones de despliegue: `mlx-lm` 0.31.x (unica libreria declarada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-32B-MLX-4bit (este) | 32B (segun nombre) | No disponible | MLX 4-bit safetensors | MIT | Hugging Face, 764 descargas |
| DeepSeek-R1-Distill-Qwen-14B-MLX-4bit | 14B (segun nombre) | No disponible | MLX 4-bit safetensors | No disponible en esta ficha | Hugging Face, 1.087 descargas |
| DeepSeek-R1-Distill-Qwen-7B-MLX-4bit | 7B (segun nombre) | No disponible | MLX 4-bit safetensors | No disponible en esta ficha | Hugging Face, 1.932 descargas |
| DeepSeek-R1-Distill-Llama-8B-MLX-4bit | 8B (segun nombre) | No disponible | MLX 4-bit safetensors | No disponible en esta ficha | Hugging Face, 1.148 descargas |

Los modelos comparables son otras conversiones MLX 4-bit de la misma familia R1-Distill publicadas por el mismo autor. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte de que esta conversion no se distribuye en la aplicacion Outlier y que los numeros de la documentacion provienen de experimentos internos, no de pruebas de release.
- No se dispone de datos de benchmarks que permitan validar el rendimiento tras la cuantizacion a 4 bits; la perdida de precision respecto al modelo base no esta cuantificada.
- Riesgo de alucinacion inherente a los modelos de razonamiento y a la cuantizacion agresiva; no hay evaluaciones publicadas en esta ficha.
- La longitud de contexto no esta especificada en la informacion disponible, lo que limita la planificacion de cargas con documentos largos.
- La cuantizacion a 4 bits con grupo 64 puede degradar tareas sensibles a precision numerica (matematicas, codigo) respecto al modelo original en bf16.
- El modelo esta orientado exclusivamente a Apple Silicon (MLX); no es ejecutable directamente en GPU NVIDIA con las herramientas habituales.
- La licencia MIT del frontmatter remite a la model card del modelo base para el texto canonico y posibles restricciones adicionales; conviene revisarla antes de uso comercial.
- El recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-32B-MLX-4bit
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Outlier (aplicacion): https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/data/
- DeepSeek-R1-Distill-Qwen-7B-MLX-4bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- DeepSeek-R1-Distill-Llama-8B-MLX-4bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Llama-8B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-14B-MLX-4bit: https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-14B-MLX-4bit
- Outlier-Core-27B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier-Nano-4B-MLX-4bit: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
