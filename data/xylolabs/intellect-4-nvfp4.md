# Xylolabs/INTELLECT-4-NVFP4

## Resumen

INTELLECT-4-NVFP4 es la versión cuantizada en formato NVFP4 de INTELLECT-4, un modelo de mezcla de expertos (MoE) con 284.000 millones de parámetros totales y 13.000 millones activos, desarrollado originalmente por Prime Intellect y empaquetado en cuantización NVFP4 por Xylolabs. El modelo base se post-entrenó a partir de DeepSeek-V4-Flash-Base para trabajo agéntico de largo horizonte, y está entrenado de forma nativa como modelo de lenguaje recursivo (RLM): escribe Python en un kernel persistente, invoca herramientas desde código, compacta su propio contexto para superar la ventana y delega subtareas en subagentes.

La relevancia de esta versión concreta es de infraestructura: reduce el peso de los 296,30 GB en MXFP8 del checkpoint original a 166,44 GB repartidos en 44 shards, manteniendo sin tocar atención, expertos compartidos, routers, embeddings y cabeza de salida. Las 43 capas de expertos MoE enrutados (256 expertos por capa) usan NVFP4 con bloques de 16 y escalas unificadas para `w1` y `w3`, lo que permite desplegar el modelo en 2 GPU Hopper o Blackwell con 141 GB de VRAM cada una (176 GB totales como mínimo).

El modelo se publica con licencia MIT, lo que facilita su uso comercial, y se acompaña de formatos alternativos GGUF y MLX 4-bit. La integración en vLLM requiere opciones específicas de tokenizador, plantilla de chat y kernels, documentadas por el autor del empaquetado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, con arquitectura `deepseek_v4`; etiquetado también como modelo de lenguaje recursivo (RLM) |
| Parámetros totales | 284.000 millones (284B) |
| Parámetros activos | 13.000 millones (13B) |
| Longitud de contexto | No disponible en la información proporcionada; el autor documenta una caché KV de 3,2 GB para un contexto de 32K, y una configuración de arranque con `--max-model-len 4096` |
| Tipos de cuantización | NVFP4 (W4A16 y W4A4) en expertos MoE enrutados, con bloques de 16 y escalas unificadas `w1`/`w3`; formatos alternativos GGUF y MLX 4-bit publicados por separado |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (44 shards, 166,44 GB), con librería `transformers` y soporte en vLLM |

## Arquitectura y entrenamiento

INTELLECT-4 es un MoE de 284B parámetros totales y 13B activos, post-entrenado a partir de DeepSeek-V4-Flash-Base por Prime Intellect. Su rasgo diferencial es el entrenamiento nativo como modelo de lenguaje recursivo (RLM): el modelo opera escribiendo código Python en un kernel persistente, llama a herramientas desde ese código, compacta su propio contexto cuando se acerca al límite y delega subtareas a subagentes. El entrenamiento se realizó con los proyectos `prime-rl` y `verifiers` de Prime Intellect, y la documentación del modelo base menciona formatos BF16 y MXFP8. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La cuantización NVFP4 de Xylolabs se aplica de forma selectiva: las 43 capas de expertos MoE enrutados (256 expertos por capa) emplean NVFP4 con bloques de 16 y escalas unificadas para `w1` y `w3`, mientras que atención, expertos compartidos, routers, embeddings y cabeza de salida permanecen sin cuantizar. El resultado pasa de 296,30 GB en MXFP8 a 166,44 GB en NVFP4, es decir, una reducción de aproximadamente el 44% del peso. El arranque en vLLM exige `--quantization modelopt_fp4` y `--tokenizer-mode hf` para cargar la plantilla de chat propia del modelo (`chat_template.jinja`), que en 117 de 120 conversaciones de prueba produce los mismos tokens que el renderer oficial de Prime Intellect.

## Capacidades

- Generación de texto conversacional con plantilla de chat propia (`chat_template.jinja`, `--tokenizer-mode hf`).
- Trabajo agéntico de largo horizonte mediante ejecución de código Python en un kernel persistente.
- Llamada a herramientas desde código (tool calling / function calling), con soporte vía `--tool-call-parser intellect4` en builds nightly de vLLM.
- Compactación autónoma de contexto para operar más allá de la ventana de contexto.
- Delegación de subtareas a subagentes.
- Razonamiento visible con separación entre razonamiento y respuesta (puede observarse enviando `"skip_special_tokens": false`; la model card menciona etiquetas think).
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Agentes de programación autónomos: el modelo está entrenado para escribir Python en un kernel persistente e invocar herramientas desde el código, por lo que encaja en pipelines que requieren editar repositorios, ejecutar tests y corregir errores en múltiples pasos.
- Tareas de investigación de largo horizonte: la compactación autónoma de contexto y la delegación a subagentes permiten encadenar ciclos búsqueda-análisis-síntesis que superan la ventana de contexto del propio modelo.
- Orquestación multiagente: el modelo puede actuar como agente principal que reparte subtareas entre subagentes, útil en sistemas con varios especialistas.
- Despliegue en clúster con memoria limitada: al reducirse de 296,30 GB a 166,44 GB, permite servir el modelo en 2 GPU H200 o B200 de 141 GB con tensor parallelism 2, donde la versión MXFP8 no cabía.
- Exploración e integración en vLLM: el checkpoint se puede servir con `--quantization modelopt_fp4` y las opciones documentadas, lo que lo hace adecuado para equipos que ya tienen infraestructura vLLM.
- Investigación sobre cuantización FP4: el autor publica métricas de divergencia KL y acuerdo top-1 frente al modelo original en tres conjuntos (WikiText-2, chat y texto reservado), lo que facilita evaluar el impacto de NVFP4 frente a MXFP8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de fidelidad de la cuantización frente al checkpoint original `PrimeIntellect/INTELLECT-4` (`443d0b7be99c`) sobre 8.176 tokens predichos por conjunto:

| Cuantización | Tamaño | Wiki KL | Chat KL | Held-out KL | Mean KL | Mean Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 166,44 GB | 0,060188 | 0,014937 | 0,020830 | 0,031985 | 93,97% |
| Xylolabs NVFP4 (W4A4) | 166,44 GB | 0,165349 | 0,028501 | 0,037891 | 0,077247 | 90,86% |

## Requisitos de hardware

- VRAM mínima total: 176 GB según el autor, distribuidos en 2 GPU Hopper o Blackwell de 141 GB (H200 o B200).
- Peso de los pesos: 166,4 GB; caché KV de 3,2 GB para 32K de contexto.
- GPU recomendadas: 2× NVIDIA H200 (141 GB) o 2× B200 (141 GB) con `--tensor-parallel-size 2`. No cabe en GPU consumer (RTX 4090 de 24 GB, ni en configuraciones multi-GPU consumer por el tamaño por shard y el requisito de NVFP4).
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`, `--tensor-parallel-size 2`, `--tokenizer-mode hf`, `--trust-remote-code` y `--kernel-config '{"enable_jit_warmup": false}'`. Para tool calling se requiere build nightly con `--tokenizer-mode intellect4 --reasoning-parser intellect4 --tool-call-parser intellect4 --enable-auto-tool-choice`. Existen formatos GGUF y MLX 4-bit publicados por separado, no cubiertos en la información disponible.
- Latencia y throughput: no disponible. El autor reporta que sin `--tokenizer-mode hf` el modelo arranca en vLLM 0.35.0 en 2× H200 con `--max-model-len 4096`, `--max-num-seqs 8` y 4 GiB de caché KV.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Cuantización | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/INTELLECT-4-NVFP4 (este) | 284B / 13B | NVFP4 (W4A16 y W4A4) | 166,44 GB | MIT | Hugging Face, vLLM |
| PrimeIntellect/INTELLECT-4 (MXFP8) | 284B / 13B | MXFP8 | 296,30 GB | MIT | Hugging Face |
| PrimeIntellect/INTELLECT-4-BF16 | 284B / 13B | BF16 | No disponible | MIT | Hugging Face |
| Xylolabs/INTELLECT-4-GGUF | 284B / 13B | GGUF | No disponible | MIT | Hugging Face |
| Xylolabs/INTELLECT-4-MLX-4bit | 284B / 13B | MLX 4-bit | No disponible | MIT | Hugging Face |

Comparativa cualitativa: frente a la versión MXFP8 del mismo modelo base, esta variante reduce el peso en aproximadamente 130 GB (un 44%) con un acuerdo top-1 medio del 93,97% en el modo W4A16. Frente a la versión BF16, no hay datos de tamaño en la información disponible. No se dispone de datos de benchmarks de terceros para comparar el rendimiento de tareas con modelos de tamaño similar como DeepSeek-V4-Flash-Base.

## Limitaciones y advertencias

- La cuantización introduce degradación: con W4A4 la divergencia KL media asciende a 0,077247 (frente a 0,031985 en W4A16) y el acuerdo top-1 baja al 90,86%. Para producción conviene preferir W4A16 salvo que se necesite el cálculo en FP4.
- Riesgo de alucinación: no se han publicado evaluaciones de sesgo, veracidad ni toxicidad en la información disponible.
- Integración frágil en vLLM: sin `--tokenizer-mode hf` el tokenizador aplica la plantilla de DeepSeek-V4, incorrecta para este modelo, y se generan prompts erróneos. Requiere `chat_template.jinja` junto al checkpoint.
- Tool calling y parsing de razonamiento solo en builds nightly de vLLM; ninguna versión estable hasta 0.36.0 incluye el modo `intellect4`.
- El calentamiento JIT de kernels de vLLM se colgó con este modelo; el autor lo desactiva con `--kernel-config '{"enable_jit_warmup": false}'`.
- Requisito de 176 GB de VRAM total: no es desplegable en GPU consumer ni en GPU únicas de 80 GB.
- Idiomas soportados no documentados; no asumir cobertura multilingüe.
- Licencia MIT para el empaquetado cuantizado (Copyright 2026 Jiyong Youn y Xylolabs Inc.); conviene revisar `LICENSE` y `NOTICE` del repositorio para attibuciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/INTELLECT-4-NVFP4
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Versión BF16: https://huggingface.co/PrimeIntellect/INTELLECT-4-BF16
- DeepSeek-V4-Flash-Base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Formato GGUF: https://huggingface.co/Xylolabs/INTELLECT-4-GGUF
- Formato MLX 4-bit: https://huggingface.co/Xylolabs/INTELLECT-4-MLX-4bit
- Guía de despliegue del autor: https://modelzoo.xylolabs.com/m/intellect-4-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Renderer oficial de Prime Intellect: https://github.com/PrimeIntellect-ai/renderers
- Repositorio prime-rl: https://github.com/PrimeIntellect-ai/prime-rl
- Repositorio verifiers: https://github.com/PrimeIntellect-ai/verifiers
- Informe técnico de INTELLECT-4: https://www.primeintellect.ai/papers/intellect-4.pdf
- Blog de INTELLECT-4: https://www.primeintellect.ai/blog/intellect-4
- Prime Agent: https://github.com/P (enlace incompleto en la model card)
- `BENCHMARKS.md` y `accuracy-by-size.csv`: referenciados en el repositorio de Hugging Face del modelo.
