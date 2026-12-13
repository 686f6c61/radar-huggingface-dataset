# Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4

## Resumen

Qwen3-Coder-30B-A3B-Instruct-NVFP4 es una cuantizacion de solo pesos (weight-only) en formato NVFP4 del modelo Qwen/Qwen3-Coder-30B-A3B-Instruct, publicada por Xylolabs. El modelo base es un transformer de tipo MoE (mezcla de expertos) de Qwen orientado a generacion de codigo, con 30B parametros totales y 3B activos por token (de ahi la nomenclatura A3B). Esta version reduce el peso de 61,067 GB en BF16 a 18,094 GB repartidos en 4 shards, manteniendo embeddings, normas, los 48 routers MoE y el lm_head en BF16 bit-exacto.

La cuantizacion convierte las 18.624 proyecciones de atencion y de expertos MoE de las 48 capas a FP4 E2M1 con escalas de grupo de 16 en E4M3, empleando el formato safetensors de NVIDIA ModelOpt. Segun la model card, la perdida de fidelidad medida en KL es inferior a la de una cuantizacion GGUF Q4_K_M estandar, con un Top-1 del 94,10% frente al 93,48% de esta ultima.

El interes practico radica en desplegar un modelo de codigo de 30B en hardware mucho mas modesto que su version BF16, con soporte de vLLM mediante el flag de cuantizacion modelopt y compatibilidad con GPUs NVIDIA Blackwell y Hopper. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (segun nomenclatura del modelo base) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 NVFP4 (FP4 E2M1 con escalas E4M3 de grupo 16); pesos en BF16 para embeddings, normas, routers y lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen3-Coder-30B-A3B-Instruct, un transformer MoE con 48 capas. La arquitectura qwen3_moe combina capas de atencion con capas de mezcla de expertos; en esta version se han cuantizado a FP4 las 18.624 proyecciones de atencion y de expertos MoE, mientras que los 48 routers MoE, las embeddings, las normas y el lm_head permanecen en BF16 para preservar la precision del enrutamiento y de la salida.

No se dispone de informacion sobre el proceso de entrenamiento del modelo base en la documentacion proporcionada (numero de tokens, composicion del dataset, RLHF/DPO). La model card solo documenta el proceso de cuantizacion: weight-only W4A16 NVFP4 con escalas de grupo de 16 en E4M3, realizada con NVIDIA ModelOpt, y la comparacion de fidelidad frente a una cuantizacion GGUF Q4_K_M de llama.cpp sobre WikiText-2, chat y texto retenido.

## Capacidades

- Generacion de texto y codigo, heredadas del modelo base Qwen3-Coder-30B-A3B-Instruct.
- Razonamiento multi-paso y resolucion de tareas de programacion (la model card etiqueta el modelo como "code").
- Conversacion multi-turno (tag "conversational").
- Compatibilidad con endpoints (tag "endpoints_compatible").
- Capacidades de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Asistencia de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD o en editores para autocompletado y generacion de parches, gracias a su naturaleza orientada a codigo y a su reducido peso en NVFP4.
- Despliegue en GPUs Hopper o Blackwell con vLLM: mediante `vllm serve ... --quantization modelopt` se sirve el modelo con un footprint de 18,094 GB, adecuado para entornos con VRAM limitada frente a la version BF16.
- Generacion de codigo en lote (batch): al ser un MoE con 3B parametros activos, el coste computacional por token es bajo, lo que favorece tareas de generacion masiva de tests, documentacion o refactorizaciones.
- Chat tecnico y soporte a desarrolladores: el tag "conversational" y el contexto conversacional permiten construir asistentes de ayuda a la programacion en entornos de desarrollo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir la degradacion de calidad de NVFP4 frente a BF16 o GGUF Q4_K_M en tareas de codigo, usando las metricas KL y Top-1 publicadas.
- Prototipado de agentes de codigo: la compatibilidad con vLLM y endpoints permite desplegar el modelo como backend de sistemas de agentes que requieran generacion de codigo, siempre que se valide el soporte de tool calling del modelo base.
- Fine-tuning posterior o destilacion: aunque el modelo esta cuantizado, puede servir como base para experimentos de evaluacion o como referencia de comportamiento del modelo original.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion medidas en NVIDIA H200 (referencia PyTorch BF16), comparando con una cuantizacion GGUF Q4_K_M:

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33-item |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 18,094 | 0,024198 | 0,031244 | 0,028085 | 0,027843 | 94,10% | 32/33 |
| Stock llama.cpp Q4_K_M | GGUF | 18,557 | 0,028340 | 0,036210 | 0,029940 | 0,031497 | 93,48% | 32/33 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 18,094 GB en pesos NVFP4; a ello hay que anadir la cache KV y overhead del runtime, por lo que se recomienda al menos 24 GB de VRAM para un contexto moderado.
- GPUs recomendadas: NVIDIA H200 y GPUs Hopper (H100) o Blackwell, segun la model card, que indica servir con vLLM en estas arquitecturas.
- Cabe en GPU de consumo: no confirmado; el soporte NVFP4 de vLLM esta orientado a Hopper y Blackwell, por lo que GPUs consumer con arquitectura anterior podrian no ser compatibles.
- Opciones de despliegue: vLLM con `--quantization modelopt`; el formato es safetensors de ModelOpt, no GGUF, por lo que llama.cpp u Ollama no son compatibles directamente con estos pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-Coder-30B-A3B-Instruct-NVFP4 | 30B totales / 3B activos | no disponible | safetensors NVFP4, 18,094 GB | Apache 2.0 | Cuantizacion W4A16 de Qwen3-Coder |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16) | 30B totales / 3B activos | no disponible | safetensors BF16, 61,067 GB | Apache 2.0 | Modelo base sin cuantizar |
| GGUF Q4_K_M del mismo modelo | 30B totales / 3B activos | no disponible | GGUF, 18,557 GB | Apache 2.0 | Alternativa de cuantizacion comparable en tamano |

No se dispone de datos de rendimiento de tareas para comparar con otras alternativas.

## Limitaciones y advertencias

- La cuantizacion introduce una degradacion de calidad respecto al modelo BF16; la model card reporta un Mean KL de 0,027843 y un Top-1 del 94,10%, no una equivalencia exacta.
- El soporte de NVFP4 esta limitado a GPUs NVIDIA Hopper y Blackwell y a vLLM con el flag modelopt; no es un formato portable a llama.cpp u Ollama.
- No se documentan sesgos conocidos del modelo base en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones especificas para esta version cuantizada.
- Idiomas soportados no disponibles; la ficha del modelo base no se incluye en la documentacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los archivos LICENSE, NOTICE y MANIFEST del repositorio para condiciones adicionales.
- Los datos de parametros totales y activos provienen de la nomenclatura del modelo base y no estan verificados en el recuento de parametros del repositorio.
- El modelo fue creado el 13 de diciembre de 2026 y no registra descargas ni likes, por lo que su validacion por la comunidad es inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- accuracy-by-size.csv (referenciado en la model card, dentro del repositorio)
- LICENSE, NOTICE y MANIFEST (dentro del repositorio)
