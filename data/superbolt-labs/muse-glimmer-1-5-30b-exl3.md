# superbolt-labs/Muse-Glimmer-1.5-30B-EXL3

## Resumen

Muse-Glimmer-1.5-30B-EXL3 es una cuantizacion EXL3-SC del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por SuperBolt Labs. El modelo original es un modelo de 30.000 millones de parametros con capacidad de entrada de imagen y texto (`image-text-to-text`), y esta version lo redistribuye en formato EXL3 (ExLlamaV3) para reducir el consumo de VRAM manteniendo la fidelidad respecto al modelo en BF16.

La cuantizacion emplea una asignacion convexa-optima de bits por tensor basada en sensibilidad KL (LDLQ-shaped), con embeddings, `lm_head` y torre de vision en 6 bits. El repositorio ofrece cinco ramas de precision (2,50 a 5,00 bits por peso) con metricas KLD y Top-1% Match verificadas frente a la referencia BF16, lo que permite elegir el compromiso entre calidad y memoria en GPUs de consumo.

Es relevante porque una de las ramas (`main`, 4,00 bpw) ocupa 12,67 GiB de pesos y puede ejecutarse en GPUs de 16 GiB, mientras que la rama de 2,50 bpw baja a 8,28 GiB y funciona en GPUs de 12 GiB, con velocidades de decodificacion de 73 a 97 tok/s en una RTX 5090 segun la rama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; cuantizacion EXL3 de ExLlamaV3) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el benchmark de velocidad cubre 4K y 32K) |
| Tipos de cuantizacion | EXL3-SC con ramas de 5,00 / 4,00 (`main`) / 3,50 / 3,00 / 2,50 bits por peso; embeddings, `lm_head` y torre de vision en 6 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (libreria `exllamav3`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `Muse-Glimmer-1.5-30B` (tipo de transformer, atencion, datos de entrenamiento o tecnicas de alineacion) en la informacion proporcionada. El pipeline declarado es `image-text-to-text`, lo que confirma soporte multimodal de imagen y texto.

La cuantizacion se realiza con ExLlamaV3 mediante una asignacion convexa-optima de bits por tensor guiada por sensibilidad KL: el proceso `sc_trace` -> `sc_measure --shaped` -> `sc_optimize --alpha 2.0` reparte los bits de forma no uniforme segun la sensibilidad de cada tensor. Los embeddings, el `lm_head` y la torre de vision se mantienen en 6 bits. La verificacion de calidad se hace con KLD y Top-1% Match frente a la referencia BF16 (PPL 1,4879, suelo de ruido KLD 0,00021 y Top-1 99,57%).

## Capacidades

- Generacion de texto y procesamiento de entrada de imagen y texto (pipeline `image-text-to-text`).
- Razonamiento y generacion multimodal integrada en un unico modelo de 30B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo de razonamiento, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 30B en GPU de consumo: la rama `main` (4,00 bpw, 12,67 GiB) cabe en una GPU de 16 GiB y la rama de 2,50 bpw (8,28 GiB) en una de 12 GiB, lo que permite inferencia local de un modelo de 30B con vision.
- Servicio de atencion al cliente multimodal: el modelo puede recibir imagenes adjuntas (capturas, fotos de producto) junto con texto y generar respuestas, con la rama de 5,00 bpw (KLD 0,00359, Top-1 97,75%) para maximizar fidelidad.
- Analisis de documentos con imagenes: extraccion de informacion de capturas, formularios o graficos mediante la entrada image-text-to-text, sirviendo con ExLlamaV3/TabbyAPI o vLLM con el plugin `yeasah/vllm-exl3-plugin`.
- Inferencia de alta velocidad en RTX 5090: la rama de 2,50 bpw alcanza 97,1 tok/s a 4K y 93,0 tok/s a 32K, adecuada para aplicaciones interactivas donde prima la latencia sobre la fidelidad.
- Evaluacion de calidad y seleccion de rama: las metricas KLD y Top-1 por rama permiten elegir la precision minima aceptable para un presupuesto de VRAM dado, integrando el modelo en pipelines de CI/CD de evaluacion.
- Despliegue en servidores con vLLM o SGLang: las recetas oficiales (`vllm serve ... --kv-cache-dtype fp8` y `sglang.launch_server --quantization exl3`) permiten servir el modelo en entornos NVIDIA sm_80+ con cache KV en FP8.

## Benchmarks y rendimiento

Datos publicados en la model card (referencia BF16: 49,38 GiB VRAM, PPL 1,4879, suelo de ruido KLD 0,00021, Top-1 99,57%):

| Rama | VRAM de pesos | PPL | KLD medio (nats) | Top-1% Match | Decode RTX 5090 (4K / 32K) | GPU minima |
|---|---:|---:|---:|---:|---:|---|
| `5.00bpw` | 15,60 GiB | 1,4931 | 0,00359 | 97,75% | 73,7 / 72,6 tok/s | 24-32 GiB |
| `main` (4,00bpw_sc) | 12,67 GiB | 1,4990 | 0,01058 | 96,42% | 83,8 / 81,0 tok/s | 16 GiB |
| `3.50bpw` | 11,20 GiB | 1,5120 | 0,01925 | 95,22% | 85,2 / 83,0 tok/s | 16 GiB |
| `3.00bpw` | 9,74 GiB | 1,5395 | 0,03630 | 93,61% | 93,3 / 91,4 tok/s | 12 GiB |
| `2.50bpw` | 8,28 GiB | 1,6046 | 0,07559 | 90,59% | 97,1 / 93,0 tok/s | 12 GiB |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM de pesos: de 8,28 GiB (2,50 bpw) a 15,60 GiB (5,00 bpw); la referencia BF16 requiere 49,38 GiB.
- GPU recomendadas: RTX 5090 para las cifras de velocidad publicadas; GPU de 12 GiB (ramas 3,00 y 2,50 bpw), 16 GiB (ramas 4,00 y 3,50 bpw) y 24-32 GiB (rama 5,00 bpw).
- Cabe en GPU de consumo: si, desde 12 GiB de VRAM con las ramas de 3,00 y 2,50 bpw.
- Opciones de despliegue: ExLlamaV3 / TabbyAPI, vLLM mediante `yeasah/vllm-exl3-plugin` (NVIDIA sm_80+) y SGLang mediante `sybil-solutions/trellis-serve` (`sglang-exl3`).
- Latencia y throughput: 73,7-97,1 tok/s en decodificacion a 4K y 72,6-93,0 tok/s a 32K en RTX 5090, segun la rama.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoria en la informacion proporcionada. La comparativa interna entre ramas de cuantizacion se recoge en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-EXL3 (este) | 30B | no disponible | Apache 2.0 | Hugging Face, EXL3 |
| Modelo base Muse-Glimmer-1.5-30B | 30B | no disponible | Apache 2.0 | Hugging Face, BF16 |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La rama de 2,50 bpw degrada notablemente la fidelidad (PPL 1,6046 frente a 1,4879 en BF16; Top-1 90,59%), por lo que no es recomendable para tareas sensibles a la precision.
- La cuantizacion EXL3 requiere ExLlamaV3 o plugins especificos (vLLM con `vllm-exl3-plugin`, SGLang con `sglang-exl3`); no es compatible con llama.cpp, Ollama ni TGI en el formato EXL3.
- El repositorio tiene un tamano de 0,0 GB en el momento de la consulta y 0 descargas y 0 likes, lo que indica que los pesos pueden no estar disponibles o ser recien publicados; conviene verificar la descarga antes de usarlo en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero la atribucion a Meta y el cumplimiento de la licencia del modelo base deben respetarse.
- Las cifras de velocidad se han medido solo en RTX 5090; el rendimiento en otras GPU no esta publicado.

## Enlaces

- Hugging Face: https://huggingface.co/superbolt-labs/Muse-Glimmer-1.5-30B-EXL3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Coleccion SuperBolt Labs Muse Glimmer 1.5 30B: https://huggingface.co/collections/superbolt-labs/muse-glimmer-15-30b-6b26c85c95e8b631cc36c6eb
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes/tree/main/models/meta/muse-glimmer-1.5-30b
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
