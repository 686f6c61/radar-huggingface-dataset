# pranil00/ONIX-SmolLM-360M-Instruct-GGUF

## Resumen

ONIX-SmolLM-360M-Instruct-GGUF es una cuantización en formato GGUF (tipo Q8_0) del modelo SmolLM-360M-Instruct desarrollado originalmente por HuggingFaceTB. La publicación corre a cargo del usuario pranil00 bajo la etiqueta "ONIX Community", y su aportación consiste en convertir los pesos originales a un formato GGUF funcional, verificado mediante llama.cpp, con un tamano de 0,36 GB. El modelo base es un transformer decoder-only de 361.821.120 parámetros (aproximadamente 360M) afinado para instrucciones y conversación.

El interés de esta ficha es acotado pero practico: se trata de un modelo muy pequeno, pensado para ejecutarse en hardware modesto (CPU, Apple Silicon, GPUs de gama baja) y con un consumo de memoria minimo. No incorpora innovaciones arquitectonicas propias; su valor esta en empaquetar un modelo instruct ya existente en un formato listo para Ollama y llama.cpp con cuantización de 8 bits.

La licencia Apache 2.0 del modelo base se mantiene, lo que permite uso comercial sin restricciones adicionales. No obstante, la model card es muy escueta: no documenta idiomas soportados, datos de entrenamiento, benchmarks ni limites de contexto, por lo que gran parte de las especificaciones tecnicas deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base SmolLM-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unica publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base SmolLM-360M-Instruct de HuggingFaceTB: un transformer decoder-only de aproximadamente 360 millones de parámetros. Esta publicacion no aporta informacion sobre la composicion del dataset de preentrenamiento, el numero de tokens utilizados ni las etapas de alineacion (SFT, RLHF o DPO) aplicadas por el autor original. La model card se limita a declarar el proceso de conversión a GGUF.

La unica innovacion tecnica documentada es el propio proceso de cuantización: conversion de tensores a formato GGUF Q8_0 mediante llama.cpp, realizada segun el autor en Apple Silicon con Metal y verificada como "conversion autentica de tensores". No se mencionan tecnicas como decodificacion especulativa, attention lineal ni arquitecturas hibridas.

## Capacidades

- Generacion de texto conversacional y respuesta a instrucciones, heredadas del afinado instruct del modelo base.
- Formato GGUF compatible con llama.cpp, Ollama y otros runners que acepten el estandar GGUF.
- Inferencia en CPU y en hardware de baja potencia gracias al reducido tamano (0,36 GB en Q8_0).
- Capacidades multilingues: no disponibles (la model card no documenta idiomas).
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado local rapido: permite validar pipelines de generacion de texto en un portatil o en una Raspberry Pi sin depender de GPU, ya que el modelo ocupa 0,36 GB en Q8_0 y se ejecuta con llama.cpp u Ollama.
- Pruebas de integracion de Ollama: sirve como modelo de juguete para verificar que la infraestructura de Ollama funciona (`ollama run pranil00/ONIX-SmolLM-360M-Instruct-GGUF`) antes de desplegar modelos mayores.
- Educacion y demostraciones: util para explicar el funcionamiento de un LLM y del proceso de cuantización GGUF en entornos docentes con recursos limitados.
- Generacion de texto auxiliar de baja criticidad: borradores cortos, respuestas plantilla o completado simple donde la latencia y el coste importan mas que la calidad.
- Clasificacion y etiquetado ligero: tareas de extraccion o categorizacion de texto breve ejecutadas en lote sobre CPU.
- Entornos air-gapped o embebidos: despliegue en dispositivos sin acceso a red ni GPU, dado el minimo footprint del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,4-0,6 GB para inferencia en Q8_0 (los pesos ocupan 0,36 GB; hay que sumar el contexto KV cache).
- GPU recomendadas: cualquier GPU con mas de 1 GB de VRAM; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (GTX 1050, RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- Opciones de despliegue: Ollama (`ollama run pranil00/ONIX-SmolLM-360M-Instruct-GGUF`), llama.cpp (`llama-cli -m SmolLM-360M-Instruct-Q8_0.gguf`), y cualquier runner compatible con GGUF.
- Latencia y throughput: no disponibles (no documentados por el autor).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-SmolLM-360M-Instruct-GGUF (este) | 361.821.120 | no disponible | apache-2.0 | GGUF Q8_0 | Cuantización de SmolLM-360M-Instruct |
| HuggingFaceTB/SmolLM-360M-Instruct | ~360M | no disponible | apache-2.0 | safetensors | Modelo base original, sin cuantizar |
| SmolLM2-360M-Instruct (HuggingFaceTB) | ~360M | no disponible | apache-2.0 | safetensors / GGUF | Generacion posterior de la familia SmolLM |
| Qwen2.5-0.5B-Instruct | ~500M | no disponible | apache-2.0 | safetensors / GGUF | Alternativa ligeramente mayor de Alibaba |

## Limitaciones y advertencias

- Modelo de 360M parametros: la calidad de generacion, el razonamiento y el seguimiento de instrucciones complejas son muy limitados en comparacion con modelos de mayor tamano; no es adecuado para tareas de alta exigencia.
- Riesgo elevado de alucinacion y de respuestas incoherentes en contextos largos o preguntas factuales.
- La model card no documenta idiomas soportados, tamano de contexto, sesgos conocidos ni composicion del dataset de entrenamiento.
- No hay informacion publicada sobre tool calling, agentes ni capacidades multilingues; no debe asumirse su soporte.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor es un particular (pranil00), no el equipo original de HuggingFaceTB; conviene verificar la integridad del GGUF antes de usarlo en produccion.
- La licencia Apache 2.0 permite uso comercial, pero al derivar del modelo base se recomienda revisar tambien las condiciones del modelo original.
- No se han publicado benchmarks; el rendimiento real debe medirse en el caso de uso concreto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/pranil00/ONIX-SmolLM-360M-Instruct-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM-360M-Instruct
- llama.cpp (repositorio): https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
