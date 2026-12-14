# Xylolabs/Qwen3-Embedding-0.6B-DX-M1

## Resumen

Qwen3-Embedding-0.6B-DX-M1 es una compilación cuantizada en INT8 del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1. No es un modelo nuevo: es un artefacto de despliegue que incluye 112 grafos DXNN v9 compilados (proyecciones `qkv`, `o`, `gate_up` y `down` de las 28 capas del transformer) más un paquete de runtime de host en C++20 que ejecuta en CPU las operaciones no compiladas (embeddings de tokens, RMSNorm, QK-Norm, RoPE, atención causal y pooling L2 del último token).

El interés práctico es la inferencia de embeddings de texto en hardware de borde con NPU dedicada: los grafos residentes ocupan 0.415 GiB de LPDDR5 del DX-M1 (10.6 % de los 3.92 GiB disponibles), con una latencia medida de 427.441 ms para 128 tokens (100.839 ms de firmware NPU) y una paridad media de coseno de 0.996603 frente al modelo FP32. El repo pesa 0.8 GB y se distribuye bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (28 capas) compilado a grafos DXNN v9; proyecciones lineales en NPU, resto de operaciones en host C++20 |
| Parametros totales | 0.6B (modelo base Qwen3-Embedding-0.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (evaluado con secuencias de 128 tokens) |
| Tipos de cuantizacion | INT8 en pesos de proyecciones lineales (SmoothQuant + GPTQ); embeddings de tokens en BF16; escalas y normas en FP32 |
| Idiomas soportados | No disponibles oficialmente; evaluado con consultas en ingles, coreano y codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos `.dxnn` v9 (112 ficheros, `S=16`), `embed.bf16`, `host.f32`, `scales.f32`; sin safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto replica la arquitectura del Qwen3-Embedding-0.6B original (transformer denso de 28 capas con RMSNorm, QK-Norm, RoPE y pooling L2 del último token), pero redistribuye la ejecución entre NPU y CPU. Las cuatro proyecciones lineales por capa (`qkv` fusionado, `o`, `gate_up` y `down`) se compilan en grafos estáticos con tamaño de lote `S=16` y E/S en FP32, marcados como `NPU 1 / CPU 0` (partición única en NPU). El resto del grafo computacional corre en el host mediante `dxm1_new_rt.cpp`, enlazado contra la librería MIT `dx-open-runtime`.

La cuantización aplica SmoothQuant para el escalado de entradas y calibración GPTQ para los pesos INT8. Los embeddings de tokens permanecen en BF16 y las normas, frecuencias inversas de RoPE y escalas de SmoothQuant en FP32. No se incluye cabeza de lenguaje, ya que el modelo es exclusivamente de embeddings. No se dispone de información sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y recuperación de información (query-document).
- Evaluado con consultas en inglés, coreano y código, con acierto top-1 de 8/8 en cada categoría.
- Pooling L2-normalizado del último token, apto para similitud coseno directa.
- Ejecución en NPU DEEPX DX-M1 con runtime C++20 (`dx-open-runtime`), sin dependencia de frameworks Python en inferencia.
- No soporta generación de texto, tool calling, agentes ni visión: es un modelo de embeddings puro.
- No se documentan modos de razonamiento ni etiquetas think.

## Casos de uso

- Búsqueda semántica en dispositivos de borde: el modelo cabe en 0.415 GiB de LPDDR5 del DX-M1 y permite indexar y consultar documentos localmente sin conexión a la nube, con latencias de ~427 ms por secuencia de 128 tokens.
- Recuperación aumentada (RAG) en entornos industriales o embebidos: al ejecutarse en NPU de bajo consumo, es adecuado para cajas industriales o equipos con restricciones térmicas y de energía donde no hay GPU.
- Clasificación y clustering de textos en el borde: los embeddings normalizados permiten agrupar tickets, incidencias o registros de sensores mediante similitud coseno en el propio dispositivo.
- Deduplicación de contenido en pipelines de ingesta: comparar embeddings de documentos entrantes para detectar duplicados antes de enviarlos a un servidor central.
- Filtrado de consultas en coreano, inglés y código: el modelo muestra paridad de recuperación top-1 del 100 % en las tres categorías evaluadas, útil para enrutadores multilingües en atención al cliente.
- Evaluación comparativa de precisión en silicio: el paquete incluye `silicon-eval.json` con paridad coseno y matriz de recuperación, útil para validar despliegues antes de pasar a producción.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Grafos compilados | 112 DXNN v9 (`M1A_4K`, `112/112` `NPU 1 / CPU 0`, `S=16`, `dx-com 2.5.1`) |
| Memoria residente en DX-M1 | 445,349,888 bytes (0.415 GiB, 10.6 % de 3.92 GiB LPDDR5) |
| Tiempo de carga del modelo | 256.8 ms |
| Latencia de 128 tokens (mediana de 10 ejecuciones) | 427.441 ms wall (100.839 ms firmware NPU, 299.5 tokens/s) |
| Paridad FP32 en 16 items | 0.996603 coseno medio (min 0.995427, max 0.997469) |
| Recuperacion top-1 EN / KO / codigo | 8/8 (100.0 %), 0.019484 error maximo en matriz de similitud frente a FP32 |

Medido en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, 3.92 GiB LPDDR5) con `dx-open-runtime` (`dx_rt_npu_linux_driver` v2.7.0). No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (M.2, PCIe Gen3 x4) con firmware 2.7.6 y driver `dx_rt_npu_linux_driver` v2.7.0.
- Memoria NPU: 0.415 GiB de LPDDR5 residente (10.6 % de 3.92 GiB).
- CPU host con soporte C++20 y OpenMP para el runtime `dxm1_new_rt.cpp`.
- No cabe en GPU consumer convencionales (RTX 4090, etc.) porque los pesos están en grafos `.dxnn` propietarios, no en safetensors ni GGUF.
- Despliegue: exclusivamente mediante `dx-open-runtime` y el binario `dxm1_new_rt`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 299.5 tokens/s en NPU; latencia de extremo a extremo de 427.441 ms para 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B-DX-M1 | 0.6B | No disponible | DXNN v9 + pack host | Apache 2.0 | NPU DEEPX DX-M1 |
| Qwen/Qwen3-Embedding-0.6B | 0.6B | No disponible | safetensors | Apache 2.0 | GPU/CPU generica |
| Otros modelos de embeddings 0.5B-0.7B (p. ej. familia BGE/E5) | No disponible | No disponible | safetensors/GGUF | Variable | GPU/CPU |

La comparativa directa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base Qwen/Qwen3-Embedding-0.6B, del que este artefacto es una cuantización INT8 para NPU con paridad coseno media de 0.996603.

## Limitaciones y advertencias

- Dependencia total del hardware DEEPX DX-M1 y de `dx-open-runtime`: no es portable a GPU ni CPU convencionales.
- La cuantización INT8 introduce una pérdida de paridad frente a FP32 (coseno medio 0.996603, mínimo 0.995427); en tareas sensibles a ranking fino conviene validar con el conjunto propio.
- La evaluación se limita a 16 items y secuencias de 128 tokens; el comportamiento con contextos más largos no está documentado.
- No se documentan sesgos conocidos ni riesgos de alucinación específicos, pero al ser un modelo de embeddings no genera texto; los riesgos se trasladan a los sistemas de recuperación que lo consumen.
- Licencia Apache 2.0 heredada del modelo base; se recomienda revisar `NOTICE` para atribuciones.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- Los grafos están fijados a `S=16`; no se documenta soporte para otros tamaños de lote sin recompilación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Embedding-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Runtime y herramientas de compilacion: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks: https://github.com/XylolabsInc/dx-open-runtime/blob/main/BENCHMARKS.md
- Datos cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
