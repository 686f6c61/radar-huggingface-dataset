# prithivMLmods/code-any-shape-4b-GGUF

## Resumen

code-any-shape-4b-GGUF es la distribucion en formato GGUF del modelo Code-Any-Shape-4B, un modelo multimodal vision-lenguaje de 4.326.350.848 parametros (4,54B segun la model card) desarrollado por investigadores de Johns Hopkins University, UIUC, Lambda y Stanford, y publicado en Hugging Face por el usuario prithivMLmods. El modelo parte de Qwen/Qwen3.5-4B y se ha ajustado de extremo a extremo para una tarea muy concreta: reconstruir programas 3D parametricos y editables (programas GeoFunc en Python) a partir de una unica imagen de un objeto.

El caso de uso central es la generacion de codigo 3D a partir de vision: recibe un renderizado en escala de grises de 518x518 de un objeto sin texturas sobre fondo negro y produce un programa Python con constantes dimensionales con nombre que reconstruye la malla en Blender 5.0.1. Se entreno con supervised fine-tuning sobre los 617K tripletes imagen-3D-programa verificados en ejecucion del dataset CAS-600K (19.8K categorias de objetos), seguido de aprendizaje por refuerzo GSPO con recompensas geometricas ejecutadas en Blender.

La relevancia actual reside en su eficiencia: en el benchmark CAS-Bench (2.000 formas) recupera el 80,7% de las formas con distancia Chamfer inferior a 0,02, superando a modelos frontera de un solo paso que escriben Python para Blender (47,5%) y equiparando a agentes multi-turno de render-and-compare con un coste de inferencia unas 200 veces menor. Esta version GGUF anade decodificacion especulativa integrada mediante Multi-Token Prediction (MTP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (base Qwen/Qwen3.5-4B), con cabeceras MTP para decodificacion especulativa |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 48,4 GB); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo vision-lenguaje construido sobre Qwen/Qwen3.5-4B, ajustado de extremo a extremo para mapear una imagen a un programa 3D parametrico. La entrada es un renderizado en grises de 518x518 de un objeto sin texturas sobre fondo negro; la salida es un programa GeoFunc en Python con constantes dimensionales con nombre que reconstruye la malla en Blender 5.0.1. El entrenamiento consta de dos fases: primero supervised fine-tuning sobre los 617K tripletes imagen-3D-programa verificados en ejecucion del dataset CAS-600K (19.8K categorias de objetos), y despues aprendizaje por refuerzo Group Sequence Policy Optimization (GSPO) con recompensas geometricas fundamentadas en la ejecucion real dentro de Blender.

La innovacion tecnica destacable en esta distribucion GGUF es la integracion de Multi-Token Prediction (MTP) directamente en los pesos: el archivo incluye cabeceras de salida adicionales que predicen varios tokens futuros en una sola pasada, lo que permite decodificacion especulativa sin necesidad de un modelo borrador separado. La model card indica que debe ejecutarse con el modo de razonamiento desactivado (enable_thinking=False).

## Capacidades

- Generacion de codigo 3D: produce programas GeoFunc en Python que reconstruyen mallas 3D editables y parametricas en Blender 5.0.1.
- Vision a codigo en un solo paso: convierte una imagen de objeto (renderizado en grises 518x518) en codigo ejecutable sin iteracion multi-turno.
- Constantes dimensionales con nombre: el codigo generado incluye parametros nombrados que permiten editar dimensiones del objeto.
- Decodificacion especulativa integrada mediante MTP, orientada a acelerar la inferencia local.
- Compatibilidad con Transformers, vLLM y text-generation-inference.
- Capacidades conversacionales basicas segun los tags del repositorio.
- No se documentan en la informacion disponible capacidades de tool calling, agentes multi-paso, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Reconstruccion 3D desde fotografia de producto: a partir de un renderizado del objeto, el modelo genera el programa parametrico que reconstruye la malla en Blender, util para catalogos de e-commerce que necesitan modelos 3D editables.
- Prototipado rapido en diseno industrial: el programa GeoFunc con constantes dimensionales nombradas permite ajustar medidas del objeto editando valores, sin remodelar desde cero.
- Generacion de assets para videojuegos y simulacion: conversion de bocetos o renders de objetos en mallas parametricas que se pueden integrar en pipelines de Blender.
- Automatizacion de pipelines CAD: sustituto de agentes multi-turno de render-and-compare con un coste de inferencia unas 200 veces menor, segun la model card.
- Docencia y formacion en modelado 3D: el codigo generado sirve como ejemplo editable de modelado parametrico en Blender.
- Investigacion en vision-lenguaje aplicada a 3D: base para experimentos de generacion de programas ejecutables a partir de imagenes, con pesos Apache 2.0 y runtime geofunc disponible.
- Despliegue en hardware de gama media: la version GGUF con MTP permite ejecucion local acelerada en una GPU de 16 GB.

## Benchmarks y rendimiento

| Benchmark | Metrica | Code-Any-Shape-4B | Modelos frontera de un solo paso (Python Blender) | Agentes multi-turno render-and-compare |
|---|---|---|---|---|
| CAS-Bench (2.000 formas) | % de formas con Chamfer < 0,02 | 80,7% | 47,5% | Equiparable (segun model card) |
| Coste de inferencia | Relativo a agentes multi-turno | ~200x menor | no disponible | Referencia |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este modelo.

## Requisitos de hardware

- VRAM estimada: la model card indica ejecucion en una GPU NVIDIA de 16 GB; el repo GGUF ocupa 48,4 GB, por lo que las cuantizaciones de menor precision reduciran el requisito.
- GPU recomendadas: NVIDIA con 16 GB o mas (la model card menciona 16 GB como minimo); no se detallan modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB de VRAM segun la model card.
- Opciones de despliegue: Transformers, vLLM y text-generation-inference; el formato GGUF permite ademas runtimes compatibles con GGUF (llama.cpp, Ollama) aunque no se mencionan explicitamente en la model card.
- Latencia y throughput: no disponibles; la model card solo indica aceleracion mediante decodificacion especulativa MTP y un coste de inferencia ~200x menor que agentes multi-turno.
- Configuracion requerida: ejecutar con enable_thinking=False.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento CAS-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| code-any-shape-4b-GGUF | 4,33B | no disponible | 80,7% (Chamfer < 0,02) | Apache 2.0 | GGUF en Hugging Face |
| Modelos frontera de un solo paso (generacion de Python Blender) | no disponible | no disponible | 47,5% | no disponible | no disponible |
| Agentes multi-turno render-and-compare | no disponible | no disponible | equiparable a 80,7% | no disponible | no disponible |

No se dispone en la informacion proporcionada de otros modelos comparables con especificaciones detalladas (parametros, contexto o licencia).

## Limitaciones y advertencias

- Entrada restringida: disenado para renderizados en grises de 518x518 de objetos sin texturas sobre fondo negro; otros formatos o imagenes con fondo pueden degradar el rendimiento.
- Dominio limitado: especializado en reconstruccion 3D y generacion de programas GeoFunc; no es un modelo de proposito general.
- Solo ingles: el unico idioma declarado es en.
- Riesgo de alucinacion: como modelo generativo de codigo, puede producir programas GeoFunc que no compilen o reconstruyan geometrias incorrectas; la verificacion en ejecucion (Blender) es recomendable.
- Licencia: los pesos son Apache 2.0, pero la model card advierte de licencias heredadas de la fuente en partes del dataset CAS-600K, lo que puede afectar a usos derivados.
- Modo de razonamiento: debe desactivarse (enable_thinking=False); su activacion no esta documentada para esta tarea.
- Longitud de contexto y variantes de cuantizacion no documentadas, lo que complica planificar despliegues con entradas largas.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/code-any-shape-4b-GGUF
- Modelo base: https://huggingface.co/Dyfcalid/code-any-shape-4b
- Modelo origen de la arquitectura: https://huggingface.co/Qwen/Qwen3.5-4B (referenciado en la model card)
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
