# svnsvnsvn/wait-ideas

## Resumen

wait-ideas es un ajuste fino de Qwen2.5-0.5B-Instruct, el modelo instructivo de 0,5 mil millones de parametros de la familia Qwen2.5 de Alibaba. Lo desarrolla el usuario svnsvnsvn y su proposito es muy concreto: sugerir comidas sencillas y de bajo esfuerzo a partir de una lista de alimentos disponibles en casa. El modelo se ha especializado mediante LoRA sobre ejemplos sinteticos y se ha exportado a ONNX en cuantizacion int8 para ejecutarse en el navegador con transformers.js.

La relevancia de esta ficha no esta en el rendimiento bruto, sino en el patron de despliegue: un modelo pequeno, cuantizado y empaquetado para inferencia local en cliente (WebAssembly/WebGPU via transformers.js), sin necesidad de servidor. Es un ejemplo representativo de la tendencia a llevar tareas de generacion de texto muy acotadas al navegador con coste cero de infraestructura.

El repositorio ocupa aproximadamente 0,5 GB y no registra descargas ni likes en el momento de la consulta. No se han publicado datos de evaluacion ni detalles sobre el volumen o la composicion del dataset sintetico de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino con LoRA sobre Qwen2.5-0.5B-Instruct |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32 768 tokens, dato no confirmado para este ajuste) |
| Tipos de cuantizacion | ONNX int8 (exportacion principal); no se documentan otras variantes |
| Idiomas soportados | no disponible (no declarados en la model card; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (exportado para transformers.js); no se indica si se publican safetensors del adaptador LoRA |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar, normalizacion RMSNorm, activacion SwiGLU y embeddings RoPE. Sobre esa base se aplico un ajuste fino con LoRA (Low-Rank Adaptation) utilizando ejemplos sinteticos orientados a la tarea de sugerencia de comidas a partir de ingredientes disponibles. No se especifican el rango de LoRA, la tasa de aprendizaje, el numero de pasos ni el volumen del dataset sintetico.

Tras el ajuste, el modelo se exporto a formato ONNX con cuantizacion int8 para su ejecucion en el navegador mediante transformers.js. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion tecnica relevante es el pipeline de despliegue: conversion a ONNX int8 y empaquetado para inferencia en cliente, lo que reduce el peso del artefacto y permite ejecucion sin GPU dedicada en el servidor.

## Capacidades

- Generacion de texto conversacional orientada a sugerencias de recetas sencillas a partir de una lista de alimentos.
- Razonamiento basico de seleccion y combinacion de ingredientes dentro de un dominio muy restringido.
- Ejecucion en navegador mediante transformers.js (ONNX int8), sin backend de inferencia.
- Herencia parcial de las capacidades del modelo base Qwen2.5-0.5B-Instruct (generacion de texto general, conversacion), aunque el ajuste fino puede haber estrechado su distribucion hacia la tarea objetivo.
- Soporte de tool calling: no documentado para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no declaradas; dependen del modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente culinario domestico en navegador: el usuario introduce los ingredientes que tiene en casa y el modelo devuelve ideas de comidas de bajo esfuerzo; al ejecutarse en cliente con transformers.js, no requiere servidor ni envio de datos a terceros.
- Demo educativa de fine-tuning y despliegue web: sirve como ejemplo completo de LoRA sobre un modelo pequeno, exportacion a ONNX int8 y ejecucion con transformers.js, util para talleres y cursos.
- Prototipado rapido de asistentes de dominio acotado: el patron (modelo base pequeno + LoRA + ONNX) se puede replicar para otras tareas de sugerencia (rutinas de ejercicio, planes de estudio) con coste minimo.
- Aplicacion offline o con privacidad estricta: al correr en el navegador, los ingredientes y preferencias del usuario no salen del dispositivo, lo que encaja en escenarios con requisitos de privacidad.
- Widget embebido en webs de recetas o supermercados: integracion como componente de sugerencia de recetas a partir de la cesta de la compra, con latencia aceptable para modelos de 0,5B en int8.
- Pruebas de concepto de inferencia en WebGPU/WebAssembly: banco de pruebas para medir viabilidad de modelos cuantizados en dispositivos de gama media sin infraestructura cloud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto ONNX int8 ocupa una fraccion del repositorio de 0,5 GB; la inferencia en navegador se realiza en CPU (WebAssembly) o GPU integrada via WebGPU, sin VRAM dedicada en servidor.
- GPU recomendadas: no aplica para el despliegue previsto (cliente); para servir el modelo en servidor con el formato original, una GPU consumer de gama media (RTX 3060 o superior) seria suficiente dado el tamano de 0,5B.
- Cabe en GPU consumer: si, ampliamente; incluso en CPU moderna la inferencia de un modelo de 0,5B en int8 es viable.
- Opciones de despliegue: transformers.js (previsto por el autor), ONNX Runtime; para el modelo base sin cuantizar, llama.cpp, Ollama o vLLM serian opciones, aunque no estan documentadas para este ajuste.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| wait-ideas (este modelo) | 0,5B | no disponible | Apache 2.0 | ONNX int8, transformers.js | Ajuste LoRA para sugerencias de comidas |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32 768 tokens | Apache 2.0 | safetensors, GGUF, ONNX | Modelo base generalista; capacidades mas amplias pero sin especializacion culinaria |
| SmolLM2-360M-Instruct (HuggingFace) | 0,36B | 8 192 tokens (aprox.) | Apache 2.0 | safetensors, GGUF, ONNX | Alternativa pequena para despliegue en cliente; no especializada en recetas |
| TinyLlama-1.1B-Chat | 1,1B | 2 048 tokens | Apache 2.0 | safetensors, GGUF | Mayor tamano y contexto menor; no orientado a navegador |

La comparativa se basa en caracteristicas publicas de los modelos citados; no hay datos de rendimiento de wait-ideas para contrastar.

## Limitaciones y advertencias

- Dominio extremadamente restringido: el ajuste LoRA sobre ejemplos sinteticos puede degradar el rendimiento general del modelo base fuera de la tarea de sugerencia de comidas.
- Riesgo de alucinacion: al generar recetas, puede proponer combinaciones de ingredientes poco realistas o pasos de coccion incorrectos; requiere validacion humana en produccion.
- Dataset sintetico no documentado: se desconoce el volumen, la diversidad y la calidad de los ejemplos de entrenamiento, lo que impide evaluar sesgos y cobertura.
- Idiomas no declarados: no se especifica si el ajuste conserva el multilingueismo del modelo base; probablemente este sesgado hacia el idioma de los ejemplos sinteticos.
- Contexto no confirmado: aunque el modelo base soporta ventanas largas, el ajuste y la exportacion ONNX pueden no preservarlas; no hay documentacion al respecto.
- Licencia Apache 2.0: permite uso comercial, pero al derivar de Qwen2.5 conviene revisar las condiciones del modelo base y citar adecuadamente.
- Sin adopcion ni validacion externa: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en produccion ni evaluaciones independientes.
- Formato ONNX int8: la cuantizacion puede introducir perdida de calidad adicional frente al modelo en punto flotante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/svnsvnsvn/wait-ideas
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Documentacion de transformers.js: https://huggingface.co/docs/transformers.js
- Repositorio de Qwen2.5: https://github.com/QwenLM/Qwen2.5
