# Valen-Team/Valen-2B-ONNX

## Resumen

Valen-2B-ONNX es la version en formato ONNX del modelo multimodal Valen-2B, desarrollado por Valen-Team. Se trata de un modelo de 2.000 millones de parametros especializado en toma de decisiones estructuradas sobre texto, imagen y video: en lugar de generar texto libre, devuelve categorias, probabilidades si/no y puntuaciones de confianza para tareas como enrutado de tickets, cribado de imagenes o etiquetado de video.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para despliegue local: inferencia en CPU mediante ONNX Runtime (sin necesidad de PyTorch ni Transformers) o embebido en aplicaciones Node.js a traves del SDK JavaScript. Esto lo posiciona como una alternativa ligera para integrar capacidades multimodales de clasificacion en produccion sin depender de GPU ni de servicios en la nube.

La relevancia actual del modelo radica en su enfoque: no compite en generacion de texto generalista, sino en producir salidas estructuradas y deterministas con politicas de incertidumbre explicitas. El repositorio ocupa 21,3 GB e incluye los componentes de vision; la descarga FP32 completa es de 8,948 GB y el pico de RSS en CPU para texto es de 5,98 GiB, segun datos medidos por el autor en Linux.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto, imagen y video) con cabecera de decision estructurada; detalles internos no disponibles |
| Parametros totales | 2B (aproximadamente 2.000 millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q8-mlp (variante de cuantizacion del formato ONNX); F32; en GGUF del mismo proyecto existen F32 y Q8_0 (Q4/Q5 no superaron los controles de calidad) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 21,3 GB); existen pesos nativos y GGUF en el mismo ecosistema |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del transformer ni la composicion del dataset de entrenamiento. El modelo base es Valen-2B, del que esta version ONNX es una conversion cuantizada. La model card describe el modelo como multimodal (texto, imagen y video) orientado a "decision-making" y "structured-output", con soporte para dos formatos de peticion: Decisions y SystemOne.

El aspecto tecnico mas destacable es el pipeline de despliegue: la inferencia en Python usa ONNX Runtime sin PyTorch ni Transformers, lo que reduce dependencias y permite ejecucion offline desde cache. El autor documenta procesos de validacion por revision de modelo y versiones de SDK y runtime, y advierte que las pruebas historicas de video con compilacion desde fuente no cualifican el paquete precompilado GGUF 0.1.0, que no compila soporte directo de video. No se dispone de datos sobre numero de tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Decisiones estructuradas sobre texto: devuelve categorias, probabilidades si/no y puntuaciones para clasificacion y enrutado.
- Decisiones sobre imagen: cribado y clasificacion de imagenes con salida estructurada.
- Decisiones sobre video: etiquetado y clasificacion de video (con las salvedades de soporte segun formato y runtime).
- Salida estructurada con politicas de incertidumbre explicitas.
- Dos formatos de peticion: Decisions y SystemOne.
- Ejecucion offline en CPU tras la descarga, con procesamiento local de las entradas.
- Integracion via SDK de Python (ONNX Runtime) y SDK de JavaScript para Node.js.
- Soporte de despliegue en GPU mediante ONNX CUDA o pesos nativos con plugins.
- Capacidades multilingues limitadas a ingles y chino.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas ni tool calling en la informacion disponible.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket y devuelve la categoria y una probabilidad de confianza, lo que permite derivarlo automaticamente al equipo adecuado; el Cookbook oficial incluye un tutorial especifico de ticket routing.
- Cribado de imagenes de producto: clasifica imagenes entrantes (por ejemplo, para moderacion o catalogacion) y devuelve una decision estructurada con score, integrable en un pipeline de ingestion.
- Etiquetado de video: asigna etiquetas a fragmentos de video para indexacion o moderacion; conviene validar el soporte de video en el formato y runtime concretos antes de produccion.
- Servicio Python en CPU sin GPU: despliegue de un microservicio de clasificacion con ONNX Runtime, sin PyTorch ni Transformers, reduciendo el tamano de la imagen de contenedor y las dependencias.
- Inferencia embebida en aplicaciones Node.js: uso del SDK JavaScript para clasificar entradas dentro de una aplicacion web o backend Node sin servicio externo.
- Prototipado rapido con API gratuita: evaluacion del comportamiento del modelo mediante la API HTTP y la demo web antes de descargar pesos.
- Clasificacion con umbral de incertidumbre: uso de las probabilidades devueltas para derivar casos de baja confianza a revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a las evaluaciones del modelo nativo Valen-4B y a la pagina de validacion del Cookbook para el alcance de las pruebas y el rendimiento en el mismo worker, pero no se incluyen cifras de MMLU, HumanEval, GSM8K ni similares en la informacion proporcionada.

Datos de recursos medidos por el autor (Linux, CPU, texto, excluyendo vision):

| Metrica | Valor |
|---|---|
| Descarga FP32 completa | 8,948 GB |
| Pico de RSS en CPU (texto) | 5,98 GiB |
| Tamano del repo ONNX | 21,3 GB |

## Requisitos de hardware

- VRAM estimada para inferencia en GPU: no disponible en la informacion proporcionada.
- Memoria en CPU: pico de RSS de 5,98 GiB para texto; imagenes, video y entradas largas requieren mas memoria.
- GPU: el autor menciona despliegue en GPU mediante Python ONNX CUDA o pesos nativos con plugins, pero no especifica modelos de GPU recomendados (A100, H100, RTX 4090, etc.).
- Consumer GPU: no se documenta compatibilidad ni requisitos concretos.
- Despliegue: SDK de Python con ONNX Runtime (CPU), SDK de JavaScript para Node.js, ONNX CUDA para GPU, runtime custom de Valen con GGUF para servicios C++ en Linux CPU, y SGLang/vLLM para pesos nativos. No se reclama soporte en llama.cpp u Ollama oficiales sin modificar.
- Latencia y throughput: no disponibles; el autor declara explicitamente que no promete rendimiento no medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Valen-2B-ONNX | 2B | no disponible | ONNX | Apache 2.0 | Enfoque en decisiones estructuradas multimodales |
| Valen-0.8B-ONNX | 0,8B | no disponible | ONNX | Apache 2.0 | Mismo proyecto; descarga FP32 de 3,505 GB y pico RSS de 2,76 GiB; incluye variante WebGPU para navegador |
| Valen-4B-ONNX | 4B | no disponible | ONNX | Apache 2.0 | Mismo proyecto; descarga FP32 de 18,253 GB y pico RSS de 14,74 GiB; orientado a estaciones de trabajo o servidores |
| Valen-Decision-1.5-2B-ONNX | 2B | no disponible | ONNX | no disponible en la informacion | Version sucesora anunciada por el autor en la propia model card |

No se dispone de informacion sobre modelos de otros desarrolladores directamente comparables en la categoria de decision estructurada multimodal.

## Limitaciones y advertencias

- Idiomas: solo ingles y chino; el castellano no esta soportado de forma declarada.
- Contexto: la longitud de contexto no esta documentada, lo que dificulta planificar entradas largas.
- Video: el paquete precompilado GGUF 0.1.0 no compila soporte directo de video; las pruebas historicas de video con compilacion desde fuente no cualifican ese paquete.
- Cuantizacion: en el ecosistema GGUF, Q4 y Q5 no superaron los controles de calidad; solo se recomiendan F32 y Q8_0.
- Soporte de runtimes: no se reclama compatibilidad con llama.cpp u Ollama oficiales sin modificar.
- Memoria: las cifras de RAM publicadas son para texto y excluyen vision; imagenes, video y entradas largas consumen mas.
- Alucinacion y sesgos: no se documentan analisis especificos; al tratarse de un modelo de clasificacion, el riesgo principal es una asignacion de categoria incorrecta con alta confianza, por lo que se recomienda usar las probabilidades y politicas de incertidumbre para derivar a revision humana.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las notas de licencia de medios y procedencia que el autor menciona en el Cookbook.
- Versionado: el autor ha publicado una version sucesora (Valen-Decision-1.5-2B-ONNX); evaluar si conviene partir de esta ultima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-2B-ONNX
- Modelo base: https://huggingface.co/Valen-Team/Valen-2B
- Version 0.8B ONNX: https://huggingface.co/Valen-Team/Valen-0.8B-ONNX
- Version 4B ONNX: https://huggingface.co/Valen-Team/Valen-4B-ONNX
- Version sucesora: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Evaluaciones del modelo nativo: https://huggingface.co/Valen-Team/Valen-4B#evaluation
- Demo web y API gratuita: https://valen-team.github.io/
- Cookbook: https://valen-team.github.io/cookbook/
- Guia de seleccion de version: https://valen-team.github.io/docs/valen/choosing/
- Validacion y rendimiento: https://valen-team.github.io/cookbook/validation/
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Repositorio del proyecto: https://github.com/Valen-Team/Valen
