# ZoomieProject/Qwen3.6-35B-A3B-Zoomie-NVFP4

## Resumen

Qwen3.6-35B-A3B-Zoomie-NVFP4 es un empaquetado de pesos (weight pack) del modelo Qwen3.6-35B-A3B de Alibaba Qwen, cuantizado a la receta NVFP4 por el proyecto ZoomieProject para su uso exclusivo con el motor de inferencia Zoomie. No se trata de un modelo nuevo ni de un fine-tuning: es una conversión de precisión del checkpoint original en BF16 a formatos FP4 y FP8 mixtos, pensada para reducir el espacio en memoria y acelerar la decodificación en GPUs Blackwell y Hopper.

El modelo base Qwen3.6-35B-A3B es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token, e incluye una torre de visión, lo que lo convierte en un modelo multimodal con capacidades de texto e imagen. La cuantización conserva la torre de visión en BF16 y aplica NVFP4 a las capas MLP y a los expertos, reservando FP8 para atención, capas GDN, embeddings y KV cache.

La relevancia de esta ficha radica en que el pack solo funciona con binarios Zoomie compilados específicamente para una familia de GPU (`sm120f` o `sm90a`), y no es cargable directamente por vLLM, llama.cpp ni transformers en su forma empaquetada. Es un artefacto de despliegue cerrado, con verificación de integridad SHA-256 y validación de calidad documentada frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con torre de visión; capas GDN (atención lineal) |
| Parametros totales | 35B (modelo base Qwen3.6-35B-A3B) |
| Parametros activos | ~3B (MoE, según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 pesos y activaciones, escala FP8 por cada 16 valores más escala global) en MLP y expertos salvo últimas 8 capas; FP8 por canal de salida en atención q/k/v/o, GDN, lm_head, últimas 8 capas y embeddings; KV cache FP8 con escalas estáticas calibradas; torre de visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors empaquetados en `model.zoomie` (22.61 GiB), compatible con compressed-tensors |
| Tamano del repo | 24.3 GB |
| SHA-256 del pack | a97c37ea021f0bd5fc81ec9bb1f05ed04a0ad99d254baf1c867b372a815bb2ab |
| GPUs soportadas | sm120f (RTX PRO 6000 Blackwell), sm90a (H100, H200) |
| Memoria GPU estimada | ~26.6 GiB (22.61 GiB del pack + ~4 GiB de contexto CUDA, buffers y KV cache mínimo) |
| Herramientas de cuantizacion | llmcompressor 0.15.0, compressed-tensors 0.20.1, transformers 5.20.2, accelerate 1.16.0 |
| Commit del modelo base | 345d467b117d1fd5eda9b879a5988de9ae5f47a7 (BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), en la que cada token activa aproximadamente 3B de los 35B parámetros totales. Incorpora además capas GDN (atención lineal con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`) y una torre de visión que permite el procesamiento de imágenes. El checkpoint original está en BF16 y fue publicado por Qwen con licencia Apache-2.0.

Esta versión concreta no ha sido reentrenada: es una cuantización post-entrenamiento del checkpoint BF16 en el commit `345d467b`. La receta NVFP4 aplica FP4 a pesos y activaciones de las capas MLP, expertos MoE y experto compartido, excepto en las últimas 8 capas decodificadoras, que se mantienen en FP8. La atención, las capas GDN, el `lm_head` y los embeddings usan FP8 con una escala por canal de salida (o por fila en el caso de los embeddings). El KV cache se cuantiza a FP8 con escalas estáticas calibradas. Las capas MTP (multi-token prediction) del modelo base no se incluyen en el pack. En GPUs `sm90a` (H100/H200), que carecen de aritmética FP4 nativa, las capas NVFP4 se ejecutan con activaciones BF16 y pesos de 4 bits, del mismo modo que vLLM ejecuta NVFP4 en ese hardware.

## Capacidades

- Generación de texto y razonamiento multi-turno, heredadas del modelo base Qwen3.6-35B-A3B.
- Procesamiento de imágenes mediante la torre de visión, conservada en BF16 en el pack.
- Generación de código y matemáticas, según las capacidades del modelo base.
- Soporte de tool calling y function calling, validado con 4 de 4 pruebas estructuradas superadas en ambas familias de GPU.
- Salidas estructuradas: esquemas JSON, llamadas a herramientas obligatorias y gramáticas de guiado, con 4 de 4 pruebas superadas en `sm120f` y `sm90a`.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no confirmado en la información disponible para este pack.

## Casos de uso

- Despliegue de inferencia multimodal en GPUs Blackwell: el pack está optimizado para RTX PRO 6000 Blackwell con aritmética FP4 nativa, lo que permite servir un modelo de 35B con visión en aproximadamente 26.6 GiB de VRAM, dejando espacio para lotes y contexto en tarjetas de 96 GB.
- Servicio de atención al cliente con contexto largo: el modelo base soporta conversaciones multi-turno y el pack mantiene la calidad de texto con un top-1 del 98.13% frente al BF16 en H100, adecuado para agentes conversacionales.
- Generación de código en pipelines de CI/CD: el soporte de tool calling y salidas estructuradas validadas permite integrar el modelo en flujos automatizados de revisión y generación de parches.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite procesar capturas, diagramas y formularios junto con texto, con una fidelidad de imagen del 97.34% top-1 frente al BF16 en H100.
- Extracción de datos estructurados: las pruebas de salidas estructuradas (esquemas JSON y gramáticas) confirman su uso en tareas de parsing y extracción con formato fijo.
- Razonamiento asistido en investigación: el modelo base Qwen3.6-35B-A3B está orientado a tareas de razonamiento y matemáticas, y el pack conserva la fidelidad de texto con una KL media de 0.0083 nats en H100.
- Despliegue en clústeres H100/H200 existentes: la familia `sm90a` permite ejecutar el pack en infraestructura Hopper sin FP4 nativo, con pesos de 4 bits y activaciones BF16, manteniendo un top-1 del 98.13%.

## Benchmarks y rendimiento

Los datos disponibles son pruebas de fidelidad de la cuantización, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se midieron el 2026-12-01 con el commit de desarrollo `bd1f4e7d`, comparando Zoomie sirviendo este pack contra vLLM 0.32.1rc1.dev438 sirviendo la misma cuantización y el BF16 original. Cada prompt se evalúa con teacher forcing sobre la continuación greedy del BF16.

| Familia | GPU | Prompts | Top-1 misma cuantización | KL media misma cuantización | Top-1 BF16 | KL media BF16 | Resultado |
|---|---|---|---|---|---|---|---|
| sm120f | RTX PRO 6000 Blackwell, 188 SMs | texto | 97.83% | 0.0117 | 97.57% | 0.0139 | pass |
| sm120f | RTX PRO 6000 Blackwell, 188 SMs | imagen | 97.58% | 0.0142 | 96.33% | 0.0174 | pass |
| sm90a | H100 80GB HBM3, 132 SMs | texto | 98.13% | 0.0083 | 98.00% | 0.0093 | pass |
| sm90a | H100 80GB HBM3, 132 SMs | imagen | 97.34% | 0.0129 | 95.70% | 0.0142 | pass |

Brecha de cuantización (vLLM con este checkpoint frente a vLLM con el BF16 original):

| Prompts | Top-1 | KL media |
|---|---|---|
| texto | 98.09% | 0.0122 |
| imagen | 96.72% | 0.0161 |

Salidas estructuradas: 4 de 4 pruebas superadas en `sm120f` y 4 de 4 en `sm90a`.

## Requisitos de hardware

- VRAM estimada: ~26.6 GiB (22.61 GiB del pack más ~4 GiB para contexto CUDA, buffers y KV cache mínimo). El tamaño real crece con la longitud de contexto y el número de secuencias.
- GPUs soportadas: NVIDIA RTX PRO 6000 Blackwell (familia `sm120f`) y NVIDIA H100/H200 (familia `sm90a`). Cada binario se compila para una única familia y no acepta otras.
- No cabe en GPUs de consumo convencionales (RTX 4090, 3090) porque el binario Zoomie solo se compila para `sm120f` y `sm90a`.
- Despliegue: exclusivamente mediante el motor Zoomie (repositorio github.com/dillon-blake/Zoomie). No es compatible con vLLM, llama.cpp, Ollama ni TGI en su forma empaquetada.
- Compilación: `zoomie build` descarga `model.zoomie` y los metadatos del checkpoint (config, tokenizer, cabeceras safetensors, `facts.json`; nunca pesos), verifica el SHA-256 y genera el binario. Requiere host Linux x86_64 con CUDA toolkit y no necesita GPU para compilar.
- Scheduler: el ejemplo de build fija `max_seqs = 256`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad de despliegue |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Zoomie-NVFP4 | 35B totales, ~3B activos | no disponible | NVFP4 + FP8 + BF16 mixto | Apache-2.0 | Solo Zoomie (sm120f, sm90a) |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales, ~3B activos | no disponible | BF16 | Apache-2.0 | vLLM, TGI, transformers |
| Qwen3.6-35B-A3B en NVFP4 para vLLM (referencia del check) | 35B totales, ~3B activos | no disponible | NVFP4 con KV cache FP8 | Apache-2.0 | vLLM 0.32.1rc1 |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks de tareas que permitan contrastarlo con otros modelos de tamaño o categoría similares.

## Limitaciones y advertencias

- Acoplamiento total al motor Zoomie: el pack `model.zoomie` solo lo carga un binario Zoomie compilado para una familia de GPU concreta. No es utilizable con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Cobertura de hardware muy restringida: solo RTX PRO 6000 Blackwell (`sm120f`) y H100/H200 (`sm90a`). No hay soporte para GPUs de consumo ni para arquitecturas AMD.
- En `sm90a` no hay aritmética FP4 nativa: las capas NVFP4 se ejecutan con activaciones BF16 y pesos de 4 bits, por lo que la ganancia de velocidad es menor que en Blackwell.
- Las capas MTP del modelo base no están incluidas en el pack, lo que puede afectar a técnicas de decodificación especulativa que dependan de ellas.
- La torre de visión se mantiene en BF16, lo que limita la reducción de memoria en cargas multimodales.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son los heredados del modelo base Qwen3.6-35B-A3B.
- Idiomas soportados: no disponibles en la información proporcionada.
- Longitud de contexto: no disponible; el consumo de VRAM del KV cache FP8 crece con el contexto y puede superar la estimación de 26.6 GiB.
- Licencia Apache-2.0 permite uso comercial, pero el despliegue requiere compilar el motor Zoomie desde su repositorio, lo que añade una dependencia de toolchain Rust y CUDA.
- El pack tiene 57 descargas y 0 likes en el momento de la consulta, con verificación de calidad limitada a 9 prompts de texto y 5 de imagen; no sustituye a una evaluación en tareas reales.

## Enlaces

- Hugging Face del pack: https://huggingface.co/ZoomieProject/Qwen3.6-35B-A3B-Zoomie-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Model card del base (commit): https://huggingface.co/Qwen/Qwen3.6-35B-A3B/blob/345d467b117d1fd5eda9b879a5988de9ae5f47a7/README.md
- Repositorio Zoomie: https://github.com/dillon-blake/Zoomie
- Documentación de build: https://github.com/dillon-blake/Zoomie/blob/main/docs/build.md
- Dataset de verificación: https://huggingface.co/datasets/ZoomieProject/zoomie-check
- Informe sm120f texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.6-35B-A3B/nvfp4/sm120f/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
- Informe sm90a texto: https://huggingface.co/datasets/ZoomieProject/zoomie-check/blob/main/check/reports/Qwen3.6-35B-A3B/nvfp4/sm90a/bd1f4e7d98e0a92ed0ead8781bc77c2cc487fba1/report.md
