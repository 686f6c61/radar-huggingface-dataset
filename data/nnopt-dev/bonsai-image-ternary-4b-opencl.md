# nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL

## Resumen

Bonsai-Image-Ternary-4B-OpenCL es un port nativo para Android del modelo de difusion texto-a-imagen prism-ml/bonsai-image-ternary-4B-unpacked, desarrollado originalmente por Prism ML. El trabajo de portabilidad y optimizacion lo firma nnopt-dev (nnopt.dev), que reempaqueta los pesos del checkpoint original en un formato propietario optimizado para ejecutarse sobre la GPU Adreno 840 del SoC Snapdragon 8 Elite Gen 5 (SM8850), verificado en un Samsung Galaxy S26+ con Android 16.

El modelo combina un text encoder basado en Qwen3, un transformer de difusion (DiT) con capas lineales cuantizadas en ternario (2 bits mas escala bf16 cada 128 pesos, mantenidas empaquetadas) y un VAE en bf16. La inferencia se ejecuta mediante un runtime propio en C++ sobre OpenCL, sin depender de otros motores como PyTorch, ONNX Runtime o MNN. Las activaciones y la acumulacion se realizan en fp32.

Su relevancia radica en demostrar que un modelo de generacion de imagenes de aproximadamente 4B parametros puede ejecutarse de forma completamente local en un telefono de gama alta, con un consumo de memoria pico de 5.728 MB y un tiempo de 35,2 segundos por imagen de 512x512. Es un caso practico de despliegue on-device con cuantizacion extrema (ternaria) y un runtime a medida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) con text encoder Qwen3 y VAE; linears del DiT en ternario 2-bit + escala bf16 por cada 128 pesos |
| Parametros totales | no disponible (repo de 7,7 GB; pesos te.bin 6,23 GB, dit.bin 1,37 GB, vae.bin 99 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens de texto (text encoder Qwen3) |
| Tipos de cuantizacion | Ternario 2-bit con escala bf16 por grupo de 128 en linears del DiT; bf16 en text encoder, VAE y resto de pesos; activaciones y acumulacion en fp32 |
| Idiomas soportados | no disponible (prompts verificados en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato binario propio (.bin + .idx) generado por tools/convert.py; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es un pipeline texto-a-imagen compuesto por tres modulos: un text encoder Qwen3 que procesa hasta 512 tokens de prompt, un transformer de difusion (DiT) que realiza los pasos de denoising y un VAE que decodifica el latente a imagen RGB. La innovacion principal del port es la cuantizacion ternaria de las capas lineales del DiT: cada peso se reduce a 2 bits mas una escala bf16 compartida por cada bloque de 128, lo que permite mantener los pesos empaquetados en memoria y descomprimirlos al vuelo durante la multiplicacion matricial. El text encoder y el VAE se mantienen en bf16.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, ni si hubo fases de RLHF o DPO en la model card proporcionada. El trabajo de nnopt se limita al port y la optimizacion: conversion determinista de pesos (mismos sha256 al reejecutar tools/convert.py y tools/tokjson.py), runtime C++ propio sobre OpenCL y verificacion contra el codigo de referencia del modelo original con entradas ocultas.

## Capacidades

- Generacion de imagenes a partir de descripciones textuales (text-to-image) a resolucion 512x512 en la configuracion verificada.
- Control de semilla para reproducibilidad (flag --seed).
- Exportacion directa a PNG y volcado de metricas en JSON.
- Ejecucion completamente local en el dispositivo, sin conexion a red ni servicios externos.
- Soporte de prompts en ingles (los ejemplos de la model card estan en ese idioma; no se documentan otros).
- No se documenta soporte de tool calling, function calling, agentes, vision de entrada, audio ni modo thinking.
- No se documenta capacidad de edicion de imagen, inpainting ni image-to-image.

## Casos de uso

- Generacion de imagenes offline en aplicaciones Android: el runtime se despliega via adb en /data/local/tmp y permite crear ilustraciones a partir de texto sin conexion, util para apps de creatividad o demos en ferias sin dependencia de la nube.
- Prototipado de interfaces generativas en movil: con 35,2 s por imagen de 512x512 y 5,7 GB de pico de memoria, sirve para validar experiencias de generacion de imagenes en un Galaxy S26+ antes de invertir en infraestructura de servidor.
- Investigacion en cuantizacion extrema: el paquete incluye los pesos ternarios verificados y el codigo de conversion determinista, lo que permite reproducir experimentos de precision ternaria 2-bit con escala bf16 por grupo de 128 en hardware movil.
- Benchmarking de runtimes OpenCL: al no depender de otros motores, el port sirve como referencia para medir latencia de un DiT ternario en Adreno 840 (10,0 s de transformer, 4,0 s de decodificacion VAE, 35,2 s totales).
- Demostraciones de IA on-device en dispositivos de gama alta: util para presentar capacidades de generacion de imagenes sin enviar prompts a terceros, relevante en contextos de privacidad.
- Integracion en pipelines de CI para validacion de ports: los scripts fetch.sh, deploy.sh y run.sh, junto con el kit de verificacion de nnopt, permiten automatizar la comprobacion de que un port coincide con el codigo de referencia (2 de 2 casos, error absoluto maximo 0,062).

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las mediciones de verificacion del port en el Galaxy S26+:

| Metrica | Valor |
|---|---|
| Casos de verificacion superados | 2 de 2 |
| Error absoluto maximo | 0,062 (umbral rtol 0,01, atol 0,01xrms) |
| Tiempo por llamada | 35.181 ms (35,2 s) |
| Desglose: text encoder Qwen3 (512 tokens) + 1 paso DiT 512x512 + VAE | transformer 10,0 s; decodificador VAE 4,0 s |
| Tiempo de carga | 1,13 s |
| Memoria pico | 5.728 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, FID, CLIP score) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: aproximadamente 6 GB de RAM libre en el dispositivo; memoria pico medida de 5.728 MB.
- Almacenamiento: aproximadamente 7 GB libres (repo de 7,7 GB; pesos te.bin 6,23 GB, dit.bin 1,37 GB, vae.bin 99 MB).
- GPU verificada: Adreno 840 en Snapdragon 8 Elite Gen 5 (SM8850), dispositivo Samsung Galaxy S26+ con Android 16.
- No cabe en GPUs de consumo de escritorio en este formato: el runtime es especifico para OpenCL en Adreno y los pesos estan empaquetados para ese backend.
- Despliegue: runtime C++ OpenCL propio; instalacion via adb (deploy.sh) y ejecucion con run.sh. No se soportan vLLM, llama.cpp, Ollama ni TGI.
- Recompilacion: requiere Linux x86-64 o macOS arm64 con git, curl, python3 (venv), unzip, la CLI hf y NDK r27d.
- Latencia: 35,2 s por imagen de 512x512 (10,0 s transformer, 4,0 s VAE, resto text encoder y overhead). Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Resolucion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Bonsai-Image-Ternary-4B-OpenCL (este) | ~4B (repo 7,7 GB) | 512 tokens | 512x512 | Apache 2.0 | Android / Adreno 840 via OpenCL |
| prism-ml/bonsai-image-ternary-4B-unpacked | ~4B | 512 tokens | no disponible | Apache 2.0 | Checkpoint de referencia; sin port movil publicado |
| Alternativas on-device comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento (FID, CLIP score, latencia) de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- El port esta verificado exclusivamente en un Samsung Galaxy S26+ con Adreno 840; no hay garantia de funcionamiento en otras GPU Adreno ni en otros SoCs.
- El runtime es propietario de nnopt y especifico para este dispositivo; no es portable a otros backends sin recompilacion y revalidacion.
- Resolucion limitada a 512x512 en la configuracion verificada.
- Prompt maximo de 512 tokens; prompts mas largos no estan soportados segun la configuracion documentada.
- Solo se documentan prompts en ingles; el soporte multilingue no esta confirmado.
- Riesgo de alucinacion visual y de sesgos presente en el modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- La licencia Apache 2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE y atribuir tanto a Prism ML como a nnopt segun corresponda.
- El tiempo de 35,2 s por imagen limita su uso a escenarios no interactivos o de prototipado.
- No se documentan capacidades de edicion, inpainting, control de estructura (ControlNet) ni image-to-image.
- El consumo de 5,7 GB de RAM pico puede provocar cierres en dispositivos con menos memoria libre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL
- Carpeta del port: https://huggingface.co/nnopt-dev/Bonsai-Image-Ternary-4B-OpenCL/tree/main/sm8850-gpu-ternary
- Modelo base: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked
- Revision fijada del modelo base: https://huggingface.co/prism-ml/bonsai-image-ternary-4B-unpacked/tree/30bbc032dd26939bff95c3d523477ad5065c3e1a
- Plataforma nnopt: https://nnopt.dev
