# syvai/Qwen4-35B-A3B-HyperQwen

## Resumen

Qwen4-35B-A3B-HyperQwen es una cuantizacion empaquetada del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario syvai dentro del proyecto HyperQwen. No se trata de un modelo nuevo: el repositorio redistribuye los pesos de la release NVFP4 de RadixArk (RadixArk/Qwen4-35B-A3B-NVFP4) reempaquetados para que un unico RTX 3090 de 24 GB pueda servirlos mediante una pila especifica de vLLM con parches propios. La motivacion es clara: hacer ejecutable en hardware de consumo una arquitectura MoE de 56.376.690.595 parametros totales con un diseno de expertos enrutados y una tabla PLE de n-gramas de gran tamano.

La receta combina varios formatos de cuantizacion en un mismo directorio: expertos enrutados en NVFP4, capas densas y LM head en int8 weight-only (ModelOpt INT8_PB_WO, grupos de 128), embedding de tokens en NVFP4 y proyecciones de entrada y salida del bloque GDN en int4 mediante GPTQ como sidecar. Ademas incluye una capa MTP (multi-token prediction) cuantizada del mismo modo, que habilita decodificacion especulativa en el modo de un solo usuario.

Su relevancia es practica y limitada al ecosistema HyperQwen: el modelo solo carga en esa pila (vLLM nightly con la serie de parches del directorio qwen4 del repositorio), y no es legible por vLLM estandar, SGLang ni transformers. Para quien ya opere ese stack, ofrece cifras de rendimiento notables en una sola GPU de 24 GB; para el resto, es un artefacto de cuantizacion con dependencias muy rigidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con capa MTP y proyecciones GDN |
| Parametros totales | 56.376.690.595 |
| Parametros activos | no disponible (el nombre indica 35B-A3B, pero el dato no se detalla en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y embedding), int8 weight-only ModelOpt INT8_PB_WO con grupos de 128 (capas densas y LM head), int4 GPTQ (proyecciones GDN) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (11 shards principales, mas sidecars `ple-ngram.safetensors` y `w4_gptq.safetensors`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 56.376.690.595 parametros totales y un diseno que incluye una capa MTP para prediccion multi-token, empleada como drafter especulativo. El repositorio anade una tabla PLE de n-gramas de 20,5 GB que se mantiene en memoria de host, y proyecciones GDN (probablemente asociadas a mecanismos de atencion lineal o hibrida, aunque la informacion no lo detalla) cuantizadas aparte en int4.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO para el modelo base; esos datos corresponden a la model card de Qwen, no incluida aqui. Lo que si documenta el autor es el proceso de cuantizacion: conversion desde RadixArk/Qwen4-35B-A3B-NVFP4 en la revision b5e5f103 con el script `qwen4/scripts/convert_q4.py`, y generacion del sidecar int4 con `w4_calibrate.py` y `gptq_w4.py` sobre 311.366 tokens de calibracion compuestos por fragmentos de 14 libros de Project Gutenberg, articulos de Wikipedia en ocho idiomas, codigo Python y documentos Markdown. La innovacion tecnica destacable es el empaquetado multi-formato en un solo directorio y la integracion de un drafter MTP cuantizado para decodificacion especulativa.

## Capacidades

- Generacion de texto: el pipeline declarado es text-generation y el modelo se sirve mediante la API compatible con OpenAI de vLLM.
- Razonamiento matematico y generacion de codigo: el autor reporta velocidades especificas para prosa, matematicas, codigo y problemas de HumanEval, lo que indica uso previsto en esas tareas.
- Decodificacion especulativa: el modo `mtp` emplea la capa MTP como drafter para acelerar la respuesta de un solo usuario.
- Servicio concurrente: el modo `conc` esta disenado para muchas peticiones simultaneas.
- Capacidades multilingues: no disponible; la calibracion incluyo Wikipedia en ocho idiomas, pero no se documenta el soporte linguistico del modelo.
- Tool calling, function calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en una sola GPU de consumo: el caso central del repositorio; un RTX 3090 de 24 GB sirve el modelo en modo concurrente con unos 2.820 tok/s sobre 96 peticiones simultaneas, adecuado para prototipos y entornos de desarrollo con presupuesto de hardware limitado.
- Generacion de codigo interactiva: con 400 tok/s en tareas de codigo para un unico usuario, resulta viable en asistentes de autocompletado y revision en el editor, siempre que el backend sea la pila HyperQwen.
- Resolucion de problemas matematicos y razonamiento paso a paso: la misma cifra de 400 tok/s en matematicas permite cadenas de razonamiento largas sin esperas excesivas en uso individual.
- Evaluacion de modelos y benchmarks: el rendimiento de 589 tok/s en problemas de HumanEval (657 con el drafter DFlash2) lo hace util para ejecutar suites de evaluacion sobre grandes conjuntos de problemas en hardware modesto.
- Despliegue de un endpoint compatible con OpenAI en local: `vllm serve` expone la API en 127.0.0.1:8000 con el nombre de modelo `qwen4`, lo que permite conectar clientes y frameworks existentes sin cambios de codigo.
- Experimentacion con cuantizacion mixta: el repositorio sirve como referencia practica de recetas NVFP4 + int8 + int4 GPTQ sobre una arquitectura MoE, util para investigadores que estudien el impacto de cada formato en calidad y velocidad.
- Procesamiento por lotes de texto en un solo equipo: el modo concurrente con 2.820 tok/s agregados permite trabajos de generacion masiva en una estacion de trabajo con una unica tarjeta.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de velocidad del autor en un RTX 3090 a 270 W. No se han publicado resultados de benchmarks de calidad (MMLU, GSM8K, etc.) en la informacion disponible.

| Metrica | Modo | Valor |
|---|---|---|
| Throughput agregado (96 peticiones concurrentes) | conc | ~2.820 tok/s |
| Prosa, un usuario | individual | 230 tok/s |
| Matematicas y codigo, un usuario | individual | 400 tok/s |
| HumanEval, un usuario | individual | 589 tok/s (657 tok/s con drafter DFlash2) |

## Requisitos de hardware

- VRAM: una sola tarjeta NVIDIA de 24 GB; el autor cita explicitamente el RTX 3090.
- Memoria de host: 40 GB libres, necesarios en parte para la tabla PLE de n-gramas de 20,5 GB que permanece en RAM.
- Disco: 45 GB libres para los pesos (el repositorio ocupa 43,2 GB).
- Software: driver para CUDA 13, vLLM nightly con la serie de parches del directorio `qwen4/` (hasta su fusion, el pull request 499, rama `qwen4-35b-a3b-sm86`), y `nvcc` en PATH si se instala en venv con uv.
- Despliegue: Docker con NVIDIA Container Toolkit (`docker compose -f qwen4/docker-compose.yml up -d`) o venv con `qwen4/install.sh` y `qwen4/serve.sh`; modos `conc` y `mtp`.
- No compatible con vLLM estandar, SGLang ni transformers.
- Latencia y throughput: ver tabla de benchmarks; no hay datos para otras GPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables de la misma categoria, y las cifras de rendimiento del autor no son directamente comparables con las de otras pilas de inferencia.

## Limitaciones y advertencias

- Dependencia critica de software: solo carga en la pila HyperQwen con vLLM nightly parcheado; cualquier actualizacion de vLLM, SGLang o transformers puede romper la compatibilidad.
- Estado del codigo: la rama necesaria vive en un pull request (499) aun no fusionado en el momento de la publicacion, lo que implica riesgo de cambios o desaparicion del soporte.
- Calidad tras cuantizacion mixta: no se han publicado evaluaciones de calidad (perplejidad, benchmarks) que cuantifiquen la perdida frente al modelo original; la calibracion int4 se hizo sobre 311.366 tokens, un volumen limitado.
- Requisito de memoria de host poco habitual: 40 GB de RAM libres ademas de la VRAM, lo que descarta muchos equipos de consumo.
- Idiomas: no se documenta el soporte linguistico real del modelo.
- Sesgos y alucinacion: no hay informacion especifica en la model card; se aplican los riesgos habituales de un modelo de lenguaje sin evaluacion publicada en este repositorio.
- Uso comercial: la licencia Apache-2.0 del empaquetado y del modelo base lo permite, pero conviene verificar las condiciones de la release NVFP4 de RadixArk y del modelo Qwen original.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de las cifras de rendimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/syvai/Qwen4-35B-A3B-HyperQwen
- Modelo base (NVFP4): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto HyperQwen: https://github.com/syv-ai/HyperQwen
- Documentacion de la pista Qwen4: https://github.com/syv-ai/HyperQwen/blob/main/qwen4/README.md
- Pull request 499: https://github.com/syv-ai/HyperQwen/pull/499
