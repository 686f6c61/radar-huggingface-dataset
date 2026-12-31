# Xylolabs/multilingual-e5-large-CoreML

## Resumen

multilingual-e5-large-CoreML es la conversion a Core ML del modelo de embeddings multilingues intfloat/multilingual-e5-large, publicada por Xylolabs el 27 de diciembre de 2026. Se trata de un encoder de frases basado en la arquitectura XLM-RoBERTa que transforma textos de hasta 512 tokens en vectores densos de 1.024 dimensiones, disenado para tareas de busqueda semantica y similitud entre frases en multiples idiomas.

La relevancia de esta variante concreta esta en el formato: un paquete Core ML cuantizado a int8 de 563 MB pensado para ejecutarse en la Neural Engine de los chips Apple Silicon (M4 y posteriores), lo que permite hacer recuperacion semantica local en macOS con latencias de entre 4,8 ms y 52,6 ms por texto a 512 tokens, sin depender de servidores externos ni de GPU dedicadas.

El modelo base procede de Microsoft Research y esta ampliamente contrastado en tareas de recuperacion multilingue (MIRACL, Ko-StrategyQA, SciFact). La conversion mantiene la licencia MIT y presenta perdidas de calidad despreciables frente al original en FP32 (diferencias por debajo de 0,25 puntos de nDCG@10 en todos los conjuntos evaluados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, tipo sentence-embedding) |
| Parametros totales | No disponible en la ficha (el repo pesa 563 MB en int8; el original multilingual-e5-large ronda los 560M parametros, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (package Core ML) |
| Idiomas soportados | multilingue (los conjuntos de evaluacion incluyen coreano, ingles, japones y chino) |
| Licencia | MIT |
| Formato de pesos | Core ML (.mlpackage / .mlmodelc) |
| Dimension de embeddings | 1.024 |
| Tamano del paquete | 563 MB |
| Libreria | coreml |
| Pipeline | feature-extraction |
| Modelo base | intfloat/multilingual-e5-large |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura XLM-RoBERTa del original multilingual-e5-large de Microsoft Research: un transformer encoder preentrenado de forma multilingue y afinado con el metodo E5 (EmbEddings from bidirEctional Encoder rEpresentations) para producir representaciones de frase utiles en recuperacion densa. La practica E5 exige prefijos explicitos en la entrada: `query: ` para las consultas y `passage: ` para los pasajes, tal y como hace el script `embed.py` incluido en el repositorio.

La aportacion de Xylolabs es exclusivamente de despliegue: conversion del modelo base (commit `3d7cfbdacd47`) a Core ML con cuantizacion int8, orientada a la Apple Neural Engine. No hay datos de entrenamiento adicionales, no se ha aplicado RLHF ni DPO (es un modelo de embeddings, no generativo) y no se documentan innovaciones arquitectonicas propias. El repositorio incluye un script de inferencia (`embed.py`), utilidades para concatenar pasajes (`passages.txt`) y el volcado de embeddings (`--save vectors.npy`).

## Capacidades

- Generacion de embeddings densos de 1.024 dimensiones para textos de hasta 512 tokens.
- Similitud entre frases y recuperacion semantica (bien sea con almacen de vectores en memoria o en disco).
- Multilingue: los benchmarks publicados cubren coreano, ingles, japones y chino, coherente con el modelo XLM-RoBERTa original.
- No genera texto, no razona, no responde preguntas y no tiene modo thinking.
- No soporta tool calling, function calling ni comportamiento de agente.
- No soporta vision, audio ni modalidades adicionales.
- Requiere prefijos `query: ` y `passage: ` para un uso correcto; sin ellos la calidad de similitud se degrada.

## Casos de uso

- Busqueda semantica local en macOS: construir un indice de embeddings de una base de documentos (por ejemplo, documentacion interna) y ejecutar consultas vectoriales en el dispositivo. La Neural Engine permite reindexar y consultar sin enviar datos a la nube y con latencias de 4,8 a 52,6 ms por texto.
- Recuperacion aumentada (RAG) offline en Apple Silicon: procesar manuales tecnicos, wikis o notas personales para alimentar a un LLM local (Llama.cpp, Ollama) con pasajes relevantes, manteniendo todo el pipeline en el portatil.
- Clasificacion y agrupacion de tickets o correos: vectorizar mensajes entrantes y agruparlos por similitud, o comparar contra un catalogo de respuestas, todo en local sin exponer contenido confidencial.
- Deduplicacion y deteccion de parafrasis en corpus multilingues: comparar embeddings de documentos o anuncios para detectar duplicados traducidos o reescritos entre distintos idiomas.
- Sistemas de recomendacion basados en texto: calcular embeddings de descripciones de productos, articulos o noticias y usarlos para calcular vecinos mas cercanos en una aplicacion nativa.
- Soporte a asistentes y herramientas de escritorio: integrar en aplicaciones Swift/macOS de busqueda en archivos o notas mediante `MLModel` con `computeUnits = .cpuAndNeuralEngine`, aprovechando la API de Apple para bajar la latencia frente a CPU o GPU.

## Benchmarks y rendimiento

Los resultados publicados en la model card son de nDCG@10 (x100, mayor es mejor) con intervalos de confianza al 95%, medidos ejecutando el paquete en la Neural Engine de un Apple M4 y comparados con el original en FP32:

| Conjunto de prueba | Consultas / pasajes | Original FP32 | Paquete int8 | Diferencia |
|---|---:|---:|---:|---:|
| MIRACL Korean | 213 / 43.293 | 66,55 | 66,44 | -0,11 [-0,69, +0,44] |
| MIRACL English | 799 / 178.768 | 53,16 | 53,37 | +0,21 [-0,06, +0,49] |
| MIRACL Japanese | 860 / 185.319 | 70,69 | 70,70 | +0,00 [-0,22, +0,22] |
| MIRACL Chinese | 393 / 81.309 | 56,52 | 56,54 | +0,02 [-0,36, +0,42] |
| Ko-StrategyQA | 592 / 9.251 | 80,35 | 80,48 | +0,13 [-0,03, +0,33] |
| SciFact (ingles) | 300 / 5.183 | 70,42 | 70,27 | -0,15 [-0,72, +0,39] |

Nota del autor: MIRACL se ha ejecutado con el conjunto de negativos dificiles y una coleccion de pasajes reducida, por lo que los valores no son comparables con los publicados sobre MIRACL completo.

Rendimiento por texto en Apple M4:

| Tokens | hasta 32 | 33-64 | 65-128 | 129-256 | 257-512 |
|---|---:|---:|---:|---:|---:|
| Neural Engine | 4,8 ms | 4,8 ms | 6,7 ms | 19,7 ms | 52,6 ms |
| CPU | 12,3 ms | 18,3 ms | 31,7 ms | 59,5 ms | 120,6 ms |
| GPU | 14,4 ms | 21,4 ms | 37,5 ms | 70,8 ms | 140,1 ms |

La primera ejecucion tarda unos 90 segundos porque Core ML compila el paquete; las siguientes arrancan en aproximadamente 2 segundos.

## Requisitos de hardware

- Exclusivo Apple Silicon con macOS 15 o superior (recomendado por el autor); no esta pensado para x86 ni para Linux.
- Paquete Core ML int8 de 563 MB; no requiere VRAM dedicada de GPU, basta con el subsistema de memoria unificado.
- GPU recomendada: Neural Engine del chip Apple M4 o posterior; tambien funciona sobre CPU o GPU integrada con latencias entre 2 y 3 veces mayores.
- Despliegue: `coremltools`, `tokenizers`, `numpy` y `huggingface_hub` en Python, o `MLModel` en Swift con `computeUnits = .cpuAndNeuralEngine`.
- Latencia: de 4,8 ms (hasta 32 tokens) a 52,6 ms (hasta 512 tokens) por texto en Neural Engine del M4.
- Throughput: no publicado de forma agregada; a partir de la latencia por texto se puede estimar (por ejemplo, ~19 textos por segundo con textos cortos en Neural Engine).
- No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato Core ML exige el runtime de Apple.
- En Python, es necesario mantener las ultimas matrices de entrada mientras el modelo este cargado; si no, una pausa entre llamadas puede provocar un cierre inesperado del proceso (advertencia del autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad (referencia) |
|---|---|---|---|---|---|
| Xylolabs/multilingual-e5-large-CoreML | No disponible (paquete 563 MB int8) | 512 tokens | Core ML | MIT | nDCG@10 muy cercano a FP32 en los benchmarks del autor |
| intfloat/multilingual-e5-large | ~560M (no confirmado en la ficha) | 512 tokens | safetensors, PyTorch | MIT | FP32 de referencia usado en las comparativas del autor |
| multilingual-e5-base | no disponible | 512 tokens | safetensors, PyTorch | MIT | no disponible en la informacion |
| BGE-m3 (BAAI) | no disponible | no disponible | safetensors, PyTorch | MIT | no disponible en la informacion |

La unica comparativa cuantitativa publicada es frente al original en FP32 (ver tabla de benchmarks). Frente a modelos como BGE-m3 o multilingual-e5-base no hay datos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion no aplicable en sentido estricto (no genera texto), pero si hay riesgo de recuperacion incorrecta: los embeddings pueden puntuar alto para textos semanticamente parecidos pero no relevantes.
- Con textos no relacionados las puntuaciones rondan 0,7, como en el original; solo el orden relativo de las similitudes es interpretable.
- La ventana de contexto se limita a 512 tokens; los pasajes mas largos deben trocearse.
- Los resultados de benchmarks publicados son internos del autor, en condiciones controladas y con colecciones reducidas; no son directamente comparables con cifras publicadas de MIRACL completo.
- Restriccion de plataforma critica: solo funciona en macOS 15+ con Apple Silicon. En Linux o Windows no hay forma de ejecutar el paquete sin volver al modelo base.
- Advertencia tecnica de estabilidad en Python: hay que retener las matrices de entrada del ultimo ventana mientras el modelo este cargado; de lo contrario el proceso puede terminar abruptamente.
- Dependencia del tokenizador original de XLM-RoBERTa y del prefijo obligatorio (`query: ` / `passage: `); usarlo mal degrada la calidad sin avisar.
- Licencia MIT heredada, sin restricciones de uso comercial explicitas, pero debe respetarse la NOTICE del repositorio (no inspeccionada en esta ficha).
- Sin soporte de tool calling, agentes ni razonamiento; no sirve para tareas generativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/multilingual-e5-large-CoreML
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/multilingual-e5-large-coreml/
- Repositorio Xylolabs (imagenes/logotipo referenciadas en el README): https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper E5 (referencia general): no disponible en la informacion proporcionada
- Script de inferencia: `embed.py` incluido en el repositorio
- Benchmarks detallados: `BENCHMARKS.md` incluido en el repositorio
- Licencia y avisos: `LICENSE` y `NOTICE` incluidos en el repositorio
