# tmiland/Qwen4-35B-A3B-REAP-GGUF

## Resumen

Qwen4-35B-A3B-REAP-GGUF es una versión podada y cuantizada del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) desarrollado por Alibaba Qwen. La poda la ha realizado el usuario tmiland aplicando la técnica REAP (Router-weighted Expert Activation Pruning) de Cerebras Research, que reduce el número de expertos de 256 a 128 en cada una de las 40 capas MoE, manteniendo el enrutamiento top-8 original. El resultado es un modelo con la mitad de expertos que el original, empaquetado en formato GGUF para su uso con llama.cpp.

El modelo conserva la cabeza MTP (Multi-Token Prediction) del original, lo que permite decodificación especulativa nativa mediante `--spec-type draft-mtp` en llama.cpp. Además, mantiene intacta una tabla de n-gramas por capa (denominada "engram") que se incluye como segundo shard en cada cuantización. El repositorio ofrece variantes desde BF16 hasta IQ1_S, con mezclas dinámicas por tensor denominadas UD-*.

Es relevante para desarrolladores que necesitan desplegar un MoE de gran tamaño en hardware de consumo o en configuraciones multi-GPU modestas, gracias a la reducción de parámetros y a las cuantizaciones agresivas disponibles. La licencia Apache-2.0 facilita el uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con cabeza MTP y tabla de n-gramas por capa (engram) |
| Parametros totales | no disponible (el modelo base se denomina 35B-A3B; tras podar al 50% de expertos el total no se especifica) |
| Parametros activos | no disponible (modelo base con 3B activos según nomenclatura A3B; tras poda no se indica) |
| Longitud de contexto | 128k tokens (mencionado en las mediciones de rendimiento) |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_M, UD-Q4_K_XL, UD-Q3_K_XL, UD-IQ3_XXS, UD-Q2_K_XL, UD-IQ2_M, UD-IQ1_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos shards por variante: pesos + tabla engram; cabeza MTP separada opcional en Q8_0) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas MoE, cada una con 256 expertos y enrutamiento top-8. La versión REAP aplica poda layerwise con un 50% de sparsity: se retienen 128 de los 256 expertos en cada capa, usando `evol-codealpaca-v1` como conjunto de calibración (256 muestras, 512 tokens), semilla 42 y renormalización del router activada. El enrutamiento top-8 se mantiene sin cambios.

La cabeza MTP original de 31 tensores se conserva; su propio MoE de 256 expertos se reduce a 128 mediante el subconjunto top-128 por norma de fila del router, de modo que la decodificación especulativa funciona directamente. La tabla engram (n-gramas por capa) no se ve afectada por la poda y se incluye en el segundo shard de cada cuantización, con versiones alternativas en `engram/`. Las variantes UD-* son mezclas dinámicas por tensor construidas con la imatrix incluida y una receta de precisión elevada para atención, router, expertos compartidos, bloque MTP, embeddings y salida; siguen el esquema de nombres de Unsloth pero no son idénticas byte a byte a sus mezclas.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen4-35B-A3B.
- Decodificación especulativa nativa mediante la cabeza MTP integrada (`--spec-type draft-mtp`), con aceptación de draft de 0,90 en prompts cortos y 0,40 en texto novedoso.
- Soporte de tabla de n-gramas por capa (engram) para mejorar la predicción, con posibilidad de intercambiar precisión.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en hardware de consumo: con variantes como UD-IQ2_M o UD-IQ1_S, el modelo puede ejecutarse en GPUs de 16 GiB o menos, permitiendo probar un MoE de gran tamaño en estaciones de trabajo modestas.
- Servidor de inferencia local con decodificación especulativa: usando la cabeza MTP integrada y `--spec-type draft-mtp`, se obtienen velocidades de decodificación de hasta 190 t/s en prompts cortos en una configuración de 2× RX 9070 XT, adecuado para asistentes interactivos.
- Procesamiento de documentos largos: con 128k tokens de contexto, el modelo puede resumir o extraer información de documentos extensos en una sola pasada.
- Generación de código en pipelines locales: aunque no se confirman capacidades específicas de código, el modelo base Qwen4 está orientado a tareas de generación y el calibrado REAP usó un dataset de código, lo que sugiere utilidad en autocompletado y generación de código en entornos con privacidad de datos.
- Investigación sobre poda de MoE: el repositorio sirve como referencia reproducible para estudiar el impacto de REAP al 50% en calidad y rendimiento, con variantes desde BF16 hasta IQ1_S para comparar.
- Prototipado rápido con llama.cpp/Studio: la integración con `llama-server -hf` y el formato de dos shards facilitan el despliegue sin conversión manual de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las únicas mediciones proporcionadas son de velocidad de inferencia:

| Configuracion | Variante | Decode | Prefill | Contexto |
|---|---|---|---|---|
| 2× RX 9070 XT (32 GiB), Ryzen 9 9950X3D, MTP n=3 | Q8_0 | ≈114 t/s (texto nuevo), ≈190 t/s (prompts cortos en caliente) | ≈3.000 t/s a 16k tokens | 128k |
| 1× RX 6900 XT (16 GiB) | UD-Q5_K_M | ≈84 t/s (decode nuevo) | ≈1.900 t/s | no disponible |

Tasa de aceptación del draft MTP: 0,90 en prompts cortos, 0,40 en texto novedoso.

## Requisitos de hardware

- VRAM estimada: no disponible de forma exacta; las variantes van desde BF16 (referencia sin pérdidas) hasta UD-IQ1_S. En el ejemplo de 16 GiB se usa UD-Q5_K_M con la tabla engram en RAM del sistema (`-ot per_layer_token_embd=CPU`).
- GPU recomendadas: 2× RX 9070 XT (32 GiB) para Q8_0 con contexto largo; RX 6900 XT (16 GiB) para UD-Q5_K_M. No se mencionan GPUs NVIDIA, pero al ser GGUF es compatible con CUDA, ROCm y Metal.
- Cabe en GPU de consumo: sí, según las mediciones con RX 6900 XT de 16 GiB. Para tarjetas de 16 GiB se recomienda mover la tabla engram a CPU.
- Opciones de despliegue: llama.cpp / llama-server, llama.cpp Studio. No se mencionan vLLM, TGI u Ollama, aunque el formato GGUF es compatible con Ollama.
- Latencia y throughput: ver tabla de benchmarks; prefill de hasta 3.000 t/s y decode de hasta 190 t/s en la configuración de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| tmiland/Qwen4-35B-A3B-REAP-GGUF | 128 expertos/capa (50% poda) | 128k | Apache-2.0 | GGUF | Poda REAP, MTP integrado, engram |
| Qwen/Qwen4-35B-A3B (base) | 256 expertos/capa | no disponible | Apache-2.0 | safetensors (original) | Sin podar, referencia de calidad |
| unsloth/Qwen4-35B-A3B-GGUF | 256 expertos/capa | no disponible | Apache-2.0 | GGUF | Cuantizaciones UD de Unsloth, sin poda |

No se dispone de datos de benchmarks para comparar calidad entre estas variantes. La comparativa se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- La poda al 50% de expertos puede degradar la calidad respecto al modelo base; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- Las variantes UD-* son recetas propias del autor y no son idénticas a las de Unsloth, por lo que los resultados pueden diferir de las cuantizaciones UD oficiales.
- Las cuantizaciones muy agresivas (UD-IQ2_M, UD-IQ1_S) probablemente introducen pérdida notable de calidad; no hay datos que lo confirmen.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el modelo base Qwen suele ser multilingüe, pero no se confirma para esta versión podada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento tras la poda.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria del modelo.
- El tamaño del repo figura como 0.0 GB, lo que sugiere que los archivos pueden no estar completamente subidos o que la información está incompleta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tmiland/Qwen4-35B-A3B-REAP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio REAP (Cerebras Research): https://github.com/CerebrasResearch/reap
- Repositorio de referencia de formato (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentación de engram: https://huggingface.co/tmiland/Qwen4-35B-A3B-REAP-GGUF/blob/main/engram/README.md
