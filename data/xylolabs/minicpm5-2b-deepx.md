# Xylolabs/MiniCPM5-2B-DEEPX

## Resumen

MiniCPM5-2B-DEEPX es una distribucion en formato DXNN (grafos compilados para la NPU DEEPX DX-M1) del modelo openbmb/MiniCPM5-2B, publicada por Xylolabs con la libreria de ejecucion dxrt. No es un modelo entrenado desde cero, sino una conversion cuantizada (pesos en w6 y w8) del checkpoint original de 2.000 millones de parametros, empaquetada junto a grafos de prompt de 64 filas y grafos de decodificacion.

El objetivo es ejecutar un modelo de lenguaje de 2B en una NPU de borde (DX-M1 en formato M.2 sobre PCIe Gen3 x4) en lugar de en una GPU. El repositorio pesa 5,2 GB e incluye 1,6 GB de ficheros de host; el propio modelo ocupa 3,10 GiB de memoria de NPU durante la inferencia. La ventana de atencion declarada por RoPE cubre 8.192 posiciones.

Es relevante ahora porque muestra un flujo completo de despliegue en acelerador de borde: conversion a grafos DXNN, runtime abierto dx-open-runtime v0.7.4, descarga via huggingface-cli/uv y ejecucion con un binario `dx_open_llm`. Las cifras publicadas el 28 de diciembre de 2026 son de 537,0 ms hasta el primer token y 17,88 tok/s de decodificacion (55,94 ms/token) con 128 tokens de prompt y 128 de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de openbmb/MiniCPM5-2B); empaquetada como grafos DXNN para NPU DEEPX DX-M1 |
| Parametros totales | 2B (segun el nombre del modelo base, MiniCPM5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8.192 posiciones cubiertas por RoPE |
| Tipos de cuantizacion | w6 y w8 (etiquetas de la model card); sin detalle de esquema por capa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de openbmb/MiniCPM5-2B) |
| Formato de pesos | Grafos DXNN (`graphs/`) mas pack de host (`pack/`, incluye `tokenizer.json`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base; se limita a indicar que los grafos DXNN corresponden a openbmb/MiniCPM5-2B. Se trata, por tanto, de un transformer de 2.000 millones de parametros cuantizado a w6/w8 y compilado para la NPU DX-M1. El paquete principal coloca grafos de prompt de 64 filas junto a los grafos de decodificacion en `graphs/`, lo que implica dos caminos de ejecucion separados: prefill por bloques de 64 filas y decode autoregresivo token a token.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni sobre si el modelo base uso RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias del cuantizado mas alla de las etiquetas w6/w8. La unica optimizacion medida y publicada es de runtime: entre el 28 de diciembre de 2026 y la version v0.7.4 de dx-open-runtime, el tiempo hasta el primer token bajo de 633,6 ms a 537,0 ms. El prompt de ejemplo de la model card incluye etiquetas think vacias, lo que sugiere que el modelo base admite un modo de razonamiento, aunque esta conversion no documenta su comportamiento.

## Capacidades

- Generacion de texto autoregresiva con plantilla de chat estilo ChatML (`<|im_start|>user ... <|im_end|>` y `<|im_start|>assistant`).
- Razonamiento en modo think segun la plantilla de prompt de ejemplo (etiquetas think presentes en el ejemplo de la model card).
- Ejecucion en NPU de borde DEEPX DX-M1 mediante grafos DXNN y el runtime dx-open-runtime.
- Prefill por bloques de 64 filas y decodificacion token a token con contexto configurable en la CLI (`--ctx`, ejemplo con 1024).
- Control de generacion por parametros de CLI: `--max-new`, `--threads`, `--fast`, `--fast-math`, `--spin-us`.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Tool calling, function calling y uso como agente: no documentado en la informacion disponible.
- Vision y audio: no disponible; la conversion es solo de texto.

## Casos de uso

- Inferencia de borde en dispositivos con NPU DEEPX DX-M1: el modelo se ejecuta integramente en la NPU (3,10 GiB de memoria de NPU) con un host x86-64 que solo aporta AVX2/FMA, lo que permite desplegar un LLM de 2B sin GPU dedicada.
- Asistentes locales con requisitos de privacidad: al correr sobre hardware local con runtime abierto, las peticiones no salen del equipo; adecuado para resumenes y clasificacion de documentos internos.
- Procesamiento por lotes de prompt cortos: el grafo de prompt de 64 filas y un primer token de 537 ms encajan en tareas de clasificacion o extraccion donde la latencia de arranque no es critica.
- Generacion de texto de longitud moderada: con 17,88 tok/s de decodificacion, es viable para respuestas de 100-200 tokens en un contexto de hasta 8.192 posiciones.
- Prototipado y evaluacion de cuantizacion w6/w8: el pack permite medir el impacto de la cuantizacion frente al modelo base openbmb/MiniCPM5-2B en un mismo prompt de referencia ("What is the capital of France?").
- Integracion en pipelines automatizados: la descarga se hace con `hf download` y la ejecucion con `dx_open_llm` sobre ficheros de ids (`prompt.ids`), lo que facilita envolverlo en scripts y pruebas de regresion.
- Despliegue en entornos con restricciones de espacio: el pack completo son 5,2 GB en disco y 3,10 GiB en NPU, compatible con equipos compactos tipo mini-PC con ranura M.2.

## Benchmarks y rendimiento

Medido en DX-M1 M.2 sobre PCIe Gen3 x4 (firmware 2.8.1, 1.000 MHz), host Ryzen 5 9600X, `dxm1-open` 3.2.3, 128 tokens de prompt y 128 de salida, dx-open-runtime v0.7.4, 28 de diciembre de 2026.

| Filas de prompt | Primer token (ms) | Decodificacion (tok/s) | Decodificacion (ms/token) | Memoria de NPU |
| --- | ---: | ---: | ---: | ---: |
| 64 | 537,0 | 17,88 | 55,94 | 3,10 GiB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. La unica variacion historica documentada es la mejora de primer token de 633,6 ms a 537,0 ms con el runtime v0.7.4.

## Requisitos de hardware

- NPU: DEEPX DX-M1 en formato M.2 sobre PCIe Gen3 x4 (firmware 2.8.1, 1.000 MHz en las mediciones); consumo de memoria de NPU de 3,10 GiB.
- Host: Ubuntu 26.04 x86-64 con AVX2/FMA y `curl`; el ejemplo usa `--threads 6` (host de referencia: Ryzen 5 9600X).
- GPU: no se requiere GPU; el modelo no esta pensado para CUDA. No hay datos de VRAM porque la ejecucion es en NPU.
- Consumer GPU: no aplica; no se distribuyen pesos en safetensors ni GGUF para GPU.
- Almacenamiento: 5,2 GB de descarga, de los cuales 1,6 GB son ficheros de host.
- Opciones de despliegue: runtime `dx-open-runtime` v0.7.4 (instalacion con `--prebuilt`), binario `dx_open_llm`, y utilidades `uv`/`huggingface-hub` para descarga y tokenizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 537,0 ms hasta el primer token y 17,88 tok/s de decodificacion (55,94 ms/token) con 128+128 tokens en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/MiniCPM5-2B-DEEPX | 2B | 8.192 (RoPE) | Grafos DXNN (w6/w8) para NPU DX-M1 | Apache 2.0 | Hugging Face, libreria dxrt; 0 descargas y 0 likes en el momento de la consulta |
| openbmb/MiniCPM5-2B (base) | 2B | no disponible en esta busqueda | Pesos del modelo original | Apache 2.0 | Hugging Face |
| Otras conversiones a NPU de borde de LLM de ~2B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la misma NPU, por lo que la comparativa de rendimiento es "no disponible".

## Limitaciones y advertencias

- Es una redistribucion cuantizada, no un modelo nuevo: la calidad de salida depende del modelo base y del impacto de la cuantizacion w6/w8, que no se documenta con metricas de evaluacion.
- Solo funciona en hardware DEEPX DX-M1 con el runtime dxrt/dx-open-runtime; no es portable a GPU ni a CPU convencional en el formato distribuido.
- La plataforma de referencia es Ubuntu 26.04 x86-64 con AVX2/FMA; no se indican otros sistemas operativos ni ARM.
- El contexto real queda acotado por la configuracion de ejecucion (`--ctx 1024` en el ejemplo) aunque RoPE cubra 8.192 posiciones; no se documenta calidad mas alla de esa ventana.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- El modelo base puede alucinar, como cualquier LLM de 2B; no se publican evaluaciones de fidelidad ni de tasas de alucinacion.
- El repositorio no tiene descargas ni likes en el momento de la consulta: es un artefacto reciente y poco validado por terceros.
- Licencia Apache 2.0 heredada del modelo base; se debe respetar el aviso NOTICE. El proyecto es comunitario e independiente, sin afiliacion ni respaldo de DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas.
- Los ficheros de host suponen 1,6 GB adicionales sobre los grafos; hay que prever ese espacio en el sistema de destino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-DEEPX
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision concreta del modelo base citada en la licencia: https://huggingface.co/openbmb/MiniCPM5-2B/tree/42433e90dad95123ab87729fd7011e7110629556
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/minicpm5-2b-deepx/
- Script de instalacion de dx-open-runtime v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Instalador de uv 0.14.0: https://astral.sh/uv/0.14.0/install.sh
- Repositorio de referencia para los assets del proyecto: https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros citados en el repositorio: BENCHMARKS.md, LICENSE y NOTICE (en la raiz del repositorio de Hugging Face)
