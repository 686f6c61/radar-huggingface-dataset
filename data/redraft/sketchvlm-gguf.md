# ReDraft/sketchvlm-gguf

## Resumen

SketchVLM GGUF es un repositorio de conversiones a formato GGUF de seis modelos abiertos de vision-lenguaje, publicadas por el usuario ReDraft para evaluarlos con llama.cpp sobre las tareas del benchmark SketchVLM. No es un modelo entrenado ni afinado: cada carpeta contiene los pesos oficiales del editor correspondiente, convertidos con una receta identica (conversion a BF16, extraccion del codificador visual en F16 y cuantizacion a Q8_0 y Q4_K_M), de modo que las diferencias de rendimiento entre modelos reflejen el modelo y no decisiones de cuantizacion distintas.

Los seis modelos cubiertos son Gemma 4 E4B IT, Qwen2.5-VL-7B Instruct, Ministral 3 8B Instruct, Qwen3.5-9B, Gemma 4 12B IT y NVIDIA Nemotron Nano 12B v2 VL. El campo de parametros totales del repositorio (11.907.350.576) corresponde al mayor de los modelos incluidos, no a un unico modelo; cada carpeta tiene su propio tamano. El repositorio ocupa 102,5 GB e incluye manifiestos con hashes y comandos exactos para reproducir cada fichero.

Su relevancia es practica: ofrece un conjunto homogeneo de GGUF listos para llama.cpp con codificador visual incluido, algo util para comparar modelos de vision en local y para desplegar prototipos sin depender de pesos en formato original. La licencia es "other" a nivel de repositorio porque cada carpeta hereda la licencia de su modelo de origen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (una por modelo; no se detalla en la model card) |
| Parametros totales | 11.907.350.576 (campo del repositorio; corresponde al modelo mayor, no a un unico modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (8 bits), Q4_K_M (aprox. 4,5 bits) para el modelo de lenguaje; F16 para el codificador visual (mmproj) |
| Idiomas soportados | no disponible |
| Licencia | per-model: Apache 2.0 (Gemma 4, Qwen2.5-VL, Qwen3.5, Ministral 3) y NVIDIA Open Model License (Nemotron Nano 12B v2 VL) |
| Formato de pesos | GGUF (llama.cpp) |
| Codificador visual | mmproj-<modelo>-F16.gguf, compatible con ambas cuantizaciones del modelo de lenguaje |
| Repositorio | 102,5 GB |
| Descargas | 2.184 |
| Fecha de creacion | 2026-12-02 |
| Ultima actualizacion | 2026-12-03 |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo. Cada carpeta es una conversion sin modificaciones de los pesos oficiales del editor, sin fine-tuning, sin fusion de modelos y sin importance matrix en la cuantizacion. El proceso, comun a los seis modelos, usa llama.cpp en el commit `171527522610996f5f0acf12334e185156ca8f44` (v1.1.0) y consta de tres pasos: conversion del modelo de lenguaje a BF16 con `convert_hf_to_gguf.py --outtype bf16`, conversion del codificador visual a F16 con `--mmproj --outtype f16`, y cuantizacion con `llama-quantize` a Q8_0 y Q4_K_M.

Un detalle tecnico relevante es que la conversion se ejecuto con transformers 5.23.0 en lugar de la version 4.57.6 que fija llama.cpp, porque esta ultima no puede leer la configuracion de tokenizador de Gemma 4. Ministral se toma del repositorio `-BF16` de Mistral porque el principal contiene pesos en FP8. Cada carpeta incluye un `manifest.json` con el commit de origen, el commit de llama.cpp, hashes de herramientas, comandos exactos, versiones de paquetes y sha256 de cada fichero; el manifiesto se sube en ultimo lugar, por lo que una carpeta sin el debe considerarse incompleta.

## Capacidades

- Generacion de texto e inferencia multimodal imagen-texto (pipeline `image-text-to-text`).
- Procesamiento de imagenes mediante el codificador visual incluido en el fichero mmproj.
- Conversacion multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`) para despliegue como servicio.
- Ejecucion en llama.cpp, tanto con `llama-server` como con el resto de herramientas del ecosistema.
- Capacidades especificas por modelo (razonamiento, codigo, tool calling, agentes) dependen de cada modelo de origen y no se detallan en la model card del repositorio.

## Casos de uso

- Evaluacion comparativa de modelos de vision en local: descargar las seis carpetas y ejecutar las mismas tareas del benchmark SketchVLM con llama.cpp para obtener una comparacion con cuantizacion homogenea.
- Prototipado de asistentes sobre imagenes sin GPU de datacenter: usar el fichero Q4_K_M junto con el mmproj F16 en una estacion de trabajo para describir, clasificar o extraer informacion de imagenes.
- Despliegue de un servidor multimodal ligero: arrancar `llama-server` con el modelo y el mmproj para exponer un endpoint compatible con clientes HTTP y consumirlo desde una aplicacion web.
- Reproducibilidad de resultados: fijar un commit del repositorio y verificar los sha256 del manifiesto para garantizar que se usan exactamente los mismos pesos en una publicacion o auditoria.
- Integracion en pipelines de investigacion sobre documentos escaneados o diagramas, aprovechando la componente visual de cada modelo para tareas de comprension de imagen y texto.
- Seleccion de modelo por licencia: elegir entre las carpetas Apache 2.0 o la de NVIDIA segun las restricciones del proyecto antes de integrar el modelo en un producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio se creo precisamente para ejecutar el benchmark SketchVLM, pero la model card no incluye las puntuaciones obtenidas.

## Requisitos de hardware

- El repositorio completo ocupa 102,5 GB; conviene descargar solo la carpeta del modelo que se vaya a usar.
- VRAM estimada: depende del modelo elegido. Un modelo de aproximadamente 8-12 mil millones de parametros en Q4_K_M requiere del orden de 5-8 GB para los pesos, mas el codificador visual en F16; en Q8_0 la cifra se duplica aproximadamente. Estas estimaciones son orientativas y no proceden de la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la model card; depende del modelo concreto y de la cuantizacion.
- Opciones de despliegue: llama.cpp (`llama-server` con `-m` y `--mmproj`), con ficheros GGUF Q8_0 o Q4_K_M y mmproj F16.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato en este repo |
|---|---|---|---|---|
| Qwen2.5-VL-7B Instruct | no disponible en la ficha | no disponible | Apache 2.0 | GGUF Q8_0 / Q4_K_M + mmproj F16 |
| Gemma 4 12B IT | no disponible en la ficha | no disponible | Apache 2.0 | GGUF Q8_0 / Q4_K_M + mmproj F16 |
| NVIDIA Nemotron Nano 12B v2 VL | no disponible en la ficha | no disponible | NVIDIA Open Model License | GGUF Q8_0 / Q4_K_M + mmproj F16 |
| Ministral 3 8B Instruct | no disponible en la ficha | no disponible | Apache 2.0 | GGUF Q8_0 / Q4_K_M + mmproj F16 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo unico: el repositorio agrupa seis modelos distintos con licencias y comportamientos diferentes; hay que revisar la carpeta concreta antes de usarla.
- La licencia del repositorio figura como "other" (per-model); el uso comercial depende de la licencia del modelo de origen, en particular de la NVIDIA Open Model License para Nemotron.
- Los pesos no han sido modificados mas alla de la conversion y cuantizacion, por lo que las limitaciones, sesgos y riesgos de alucinacion de cada modelo son los de su model card original, que sigue siendo la referencia.
- La cuantizacion Q4_K_M puede degradar ligeramente la calidad frente a Q8_0 o a los pesos originales; no se han publicado mediciones de esa perdida.
- Una carpeta sin `manifest.json` esta incompleta y no deberia usarse.
- La model card no documenta idiomas soportados, longitud de contexto ni requisitos de hardware.
- La conversion uso transformers 5.23.0 en lugar de la version fijada por llama.cpp, lo que puede afectar a la reproducibilidad con versiones antiguas de la herramienta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ReDraft/sketchvlm-gguf
- Modelo base Gemma 4 E4B IT: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base Qwen2.5-VL-7B Instruct: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Modelo base Ministral 3 8B Instruct: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Gemma 4 12B IT: https://huggingface.co/google/gemma-4-12B-it
- Modelo base NVIDIA Nemotron Nano 12B v2 VL: https://huggingface.co/nvidia/NVIDIA-Nemotron-Nano-12B-v2-VL-BF16
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Licencia Qwen3.5: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
