# Xylolabs/Ling-3.2-flash-NVFP4

## Resumen

Ling-3.2-flash-NVFP4 es una versión cuantizada en NVFP4 del modelo multimodal inclusionAI/Ling-3.2-flash, publicada por Xylolabs el 12 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura `bailing_moe_v3_vl` que procesa texto e imágenes (pipeline `image-text-to-text`) y que ha sido cuantizado con la técnica OBS/GPTQ sobre el checkpoint original en FP8.

La relevancia de esta ficha radica en que demuestra cómo reducir un modelo de 346,4 GB a formato FP4 E2M1 de 4 bits agrupado en grupos de 16, manteniendo las capas sensibles (encoder de visión, proyecciones densas, atención, routers, embeddings y `lm_head`) en BF16. El resultado es un checkpoint desplegable con vLLM 0.35.0 que conserva una fidelidad medida de top-1 del 94 % frente al modelo original, a costa de requerir un entorno de hardware muy específico.

La licencia es MIT, pero el tamaño y los requisitos de cómputo lo sitúan fuera del alcance de GPU de consumo: el autor recomienda explícitamente cuatro H200 de 141 GB cada una para la inferencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal `bailing_moe_v3_vl` (transformer con mezcla de expertos y módulo de visión) |
| Parámetros totales | No disponible (el recuento de parámetros del repositorio no está verificado; no se debe inferir del tamaño de pesos) |
| Parámetros activos | No disponible |
| Longitud de contexto | 32 000 tokens (la caché para 32K ocupa 0,4 GB) |
| Tipos de cuantización | NVFP4 (4 bits E2M1, grupos de 16, W4A16 y W4A4), más BF16 para capas sensibles |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, `compressed-tensors` (`nvfp4-pack-quantized`), requiere `custom_code` |

## Arquitectura y entrenamiento

El modelo base es inclusionAI/Ling-3.2-flash, una arquitectura MoE multimodal `bailing_moe_v3_vl` con capas expertas enrutadas y un codificador de visión seguido de un proyector hacia el espacio de tokens del modelo de lenguaje. El checkpoint cuantizado mantiene las 333 tensores del codificador de visión y del proyector en BF16, así como las capas densas 0–3, los módulos de atención, los expertos compartidos, los routers, las normalizaciones, los embeddings y el `lm_head`. Las proyecciones de los expertos enrutados de las capas 4–7 y de la capa MTP 72 se cuantizan a NVFP4 con `compressed-tensors`.

La cuantización se realizó con GPTQ basado en OBS (Optimal Brain Surgeon) a partir del checkpoint original en FP8 de la revisión `e3042e5f`. El autor compara la fidelidad frente a una cuantización RTN (round-to-nearest) del mismo tamaño: el NVFP4 GPTQ reduce la KL media de 0,0425 a 0,0350 en W4A16 y de 0,0712 a 0,0649 en W4A4, es decir, mejora la fidelidad respecto a RTN. No se proporcionan detalles del entrenamiento pre-cuartización (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, incluyendo `image-text-to-text` (comprensión de imágenes junto a texto).
- Razonamiento y generación de código y matemáticas, inferidos de la arquitectura de la familia Ling y del pipeline, aunque sin benchmarks que lo confirmen.
- Soporte de tool calling y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Capacidad multimodal: codificador de visión y proyector mantenidos en BF16, lo que preserva la fidelidad visual.
- Modo thinking o razonamiento interno: no disponible.
- Soporte de agentes: el autor describe un flujo de "Quickstart with agents" para lanzar la descarga y vLLM, lo que apunta a un uso orientado a agentes de código.
- Idiomas: no disponible.

## Casos de uso

- Inferencia multimodal de alta precisión: el modelo gestiona entradas de imagen y texto manteniendo el codificador visual en BF16, lo que permite tareas de descripción, VQA y análisis de documento con pérdida mínima frente al modelo original.
- Conversación con contexto largo: con 32K tokens de ventana y una caché de solo 0,4 GB, es viable para chats multi-turno y resumen de documentos extensos.
- Despliegue en clúster con vLLM: pensado para servir en entornos con H100/H200 usando el backend `--moe-backend marlin` y cargador `compressed-tensors` de vLLM 0.35.0.
- Evaluación de estrategias de cuantización: sirve como referencia para comparar GPTQ frente a RTN en NVFP4 (KL media 0,0350 frente a 0,0425).
- Proof-of-concept de agentes de código: el flujo de "Slowstart for humans" está diseñado para que un agente descargue y despliegue el modelo automáticamente.
- Investigación de cuantización de MoE multimodal: al dejar los routers y expertos compartidos en BF16, permite estudiar el impacto de cuantizar solo los expertos enrutados.
- Uso como base para destilación o evaluación con pesos reducidos: la licencia MIT facilita su reutilización experimental.

## Benchmarks y rendimiento

El autor solo publica métricas de fidelidad de la cuantización frente al checkpoint FP8 descompuesto a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Build | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | KL media |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 346,44 GB | 0,050570 | 94,22 % | 0,022749 | 94,79 % | 0,031596 | 93,62 % | 0,034972 |
| Xylolabs NVFP4 (W4A4) | 346,44 GB | 0,098348 | 91,97 % | 0,038394 | 93,67 % | 0,058078 | 91,32 % | 0,064940 |
| RTN NVFP4 (W4A16) | 346,44 GB | 0,058840 | 93,81 % | 0,030728 | 93,99 % | 0,037964 | 93,26 % | 0,042511 |
| RTN NVFP4 (W4A4) | 346,44 GB | 0,107260 | 91,63 % | 0,045659 | 92,23 % | 0,060534 | 91,14 % | 0,071151 |

Las mediciones se realizaron en NVIDIA H200 (PyTorch con `transformers`, streaming de shards de expertos desde RAM en host y W4A4 emulado por software en SM90). No hay benchmarks de tareas publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: 346,4 GB de pesos más 0,4 GB de caché para 32K de contexto, más los buffers de vLLM.
- Hardware recomendado: cuatro NVIDIA H200 (141 GB cada una), según el autor.
- Se indica también ejecución en NVIDIA H100 y H200 con `--moe-backend marlin`.
- GPU de consumo: no cabe en ninguna GPU de consumo (RTX 4090 con 24 GB queda muy lejos de los 346,4 GB).
- Opciones de despliegue: vLLM 0.35.0 (principal y recomendada), con `compressed-tensors`; Hugging Face `transformers`. Existe una variante GGUF en `Xylolabs/Ling-3.2-flash-GGUF` para otras rutas de inferencia.
- Latencia y throughput: no disponibles.
- Nota técnica: en las últimas capas del modelo, el kernel por defecto de vLLM limita las activaciones de los expertos a 7, mientras que el límite propio del modelo es 10, por lo que el autor recomienda marlin.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Distribución | Rendimiento |
|---|---|---:|---|---|---|---|
| Xylolabs/Ling-3.2-flash-NVFP4 | No disponible (346,44 GB) | 32K | NVFP4 + BF16 (safetensors) | MIT | HF, requiere vLLM 0.35.0 | KL media 0,0350 (W4A16) / 0,0649 (W4A4) |
| Xylolabs/Ling-3.2-flash-GGUF | No disponible | No disponible | GGUF | MIT | HF | No disponible |
| inclusionAI/Ling-3.2-flash (original) | No disponible | No disponible | FP8 / BF16 | No disponible en esta ficha | HF | Referencia de fidelidad |
| RTN NVFP4 (mismo tamaño) | No disponible | 32K | NVFP4 | No disponible | Referencia del autor | KL media 0,0425 (W4A16) / 0,0712 (W4A4) |

La comparativa con modelos de terceros de la misma categoría (MoE multimodal de este tamaño) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint ocupa 346,4 GB y no es desplegable en GPU de consumo; requiere clúster multi-GPU para uso práctico.
- Requiere vLLM 0.35.0 o superior con `compressed-tensors` y `custom_code`; la compatibilidad con otras herramientas (llama.cpp, TGI, Ollama) no está documentada para esta variante NVFP4.
- En el backend marlin hay que configurar explícitamente el clamp de activaciones a 10 en las últimas capas; el kernel por defecto de vLLM las limita a 7 y degrada la salida.
- La cuantización introduce pérdida de fidelidad: la KL media frente al BF16 de referencia pasa de 0,0350 (W4A16) a 0,0649 (W4A4), y el top-1 baja de 94,22 % a 91,97 % en WikiText-2.
- Riesgo de alucinación: al no haber benchmarks de tareas, no se cuantifica la degradación en razonamiento o matemáticas; conviene evaluar en el dominio de producción antes de usar.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingüe concreta.
- Licencia MIT según el repositorio, pero el modelo base y las condiciones upstream de inclusionAI/Ling-3.2-flash deben revisarse por separado (el autor remite a LICENSE y NOTICE).
- El recuento de parámetros del repositorio no está verificado; no se deben inferir tamaños ni VRAM a partir de él.
- Solo 352 descargas y 0 me gusta en el momento de redactar la ficha: es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-flash
- Revisión upstream cuantizada: https://huggingface.co/inclusionAI/Ling-3.2-flash/tree/e3042e5f03c61d012b1574a0956bb03b16f464fc
- Variante GGUF: https://huggingface.co/Xylolabs/Ling-3.2-flash-GGUF
- Guía de ejecución Model Zoo: https://modelzoo.xylolabs.com/m/ling-3.2-flash-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
