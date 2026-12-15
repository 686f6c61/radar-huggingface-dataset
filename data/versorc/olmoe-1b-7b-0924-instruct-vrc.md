# VersorC/OLMoE-1B-7B-0924-Instruct-VRC

## Resumen

OLMoE-1B-7B-0924-Instruct-VRC es una cuantizacion en contenedor propietario `.vrc v6` del modelo `allenai/OLMoE-1B-7B-0924-Instruct`, publicada por el usuario VersorC. El modelo subyacente es un Mixture-of-Experts (MoE) de 6.9B parametros totales con 1.3B activos por token, desarrollado originalmente por el Allen Institute for AI (AI2) bajo licencia Apache-2.0. Esta variante no modifica la arquitectura ni poda capas, expertos o cabezas de atencion: se limita a recodificar los pesos en un formato optimizado para el motor de inferencia `versorc-moe`.

La relevancia de esta ficha reside en el contenedor y en el motor: `versorc-moe` es un motor de inferencia MoE escrito en Rust y basado en Vulkan 1.3, independiente de proveedor, que promete ejecutar el modelo completo en una GPU de portatil de 6 GB de VRAM con contextos de hasta 16K tokens. El codec Clifford4-Sym-DP4A usa 4.25 bits por peso (bpw) y produce un archivo de 3.6 GB con tokenizador BPE, plantilla de chat y comprobaciones de integridad CRC32 embebidas.

Es un proyecto de nicho, con 0 descargas y 0 likes en el momento de la consulta, orientado a usuarios que quieran probar el ecosistema `versorc-moe` sin pasar por GGUF ni por herramientas convencionales de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), L=16, d_model=2048, n_heads=16 (KV=16), head_dim=128 |
| Parametros totales | 6.9B |
| Parametros activos | 1.3B (64 expertos enrutados, top-8) |
| Longitud de contexto | Hasta 16K segun la model card (benchmark medido a 4K y 16K con `--kv-cache q8`) |
| Tipos de cuantizacion | Clifford4-Sym-DP4A a 4.25 bpw (formato propietario `.vrc v6`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.vrc v6` (contenedor propietario de `versorc-moe`, paginado a 4096 B, sin GGUF) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE con 16 capas, dimension de modelo 2048, 16 cabezas de atencion (16 cabezas KV, head_dim 128) y 64 expertos enrutados con top-8 activos por token. Esta es la configuracion de `allenai/OLMoE-1B-7B-0924-Instruct`, un modelo publicado por AI2 en septiembre de 2024 y entrenado sobre datos abiertos. La model card de esta variante no aporta informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base.

La innovacion de esta variante no esta en el modelo, sino en el contenedor y el motor: el codec Clifford4-Sym-DP4A combina una transformada de Walsh-Hadamard ("Dyadic Walsh-Hadamard Versor") con instrucciones DP4A de Vulkan para acelerar la cuantizacion a 4.25 bpw. El archivo `.vrc` incluye tokenizador BPE, plantilla de chat y CRC32 de integridad, y se ejecuta exclusivamente en `versorc-moe`, un motor Rust con Vulkan 1.3 que no tiene dependencias de CUDA ni de llama.cpp.

## Capacidades

- Generacion de texto en modo chat (la variante es "Instruct", derivada de la version instruida de OLMoE).
- Razonamiento y generacion de codigo heredados del modelo base.
- Tool calling / function calling: la model card reporta una llamada a herramienta en JSON valido en 358.5 ms en el hardware de prueba.
- Capacidades multilingues: no disponibles en la informacion proporcionada (los metadatos de idiomas aparecen como "no disponibles").
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Inferencia local en portatiles con GPU de 6 GB: el contenedor de 3.6 GB cabe integro en VRAM de una RTX 4050 Laptop, permitiendo ejecutar un MoE de 6.9B sin offloading a CPU.
- Asistente de chat en escritorio sin dependencias CUDA: `versorc-moe` expone un servidor HTTP compatible con OpenAI, Anthropic y Ollama (`--serve --port 11434`), lo que permite conectar clientes existentes.
- Automatizacion de tool calling en pipelines ligeros: la latencia medida de 358.5 ms para una llamada JSON valida lo hace viable para agentes sencillos en local.
- Procesamiento de documentos de hasta 16K tokens: con `--kv-cache q8` el modelo mantiene 153.3 tok/s en decodificacion a 16K de contexto, adecuado para resumen y extraccion sobre textos medianos.
- Evaluacion comparativa de motores de inferencia: util para investigadores que quieran medir `versorc-moe` frente a llama.cpp o vLLM con el mismo modelo base.
- Prototipado en entornos sin GPU NVIDIA: el motor usa Vulkan 1.3, por lo que puede ejecutarse en iGPU AMD (la model card cita una Radeon 680M como parte del entorno de prueba).

## Benchmarks y rendimiento

La model card reporta mediciones de rendimiento del motor (no del modelo) en una NVIDIA GeForce RTX 4050 Laptop de 6 GB con Ubuntu Linux, Vulkan 1.3 y `--kv-cache q8`:

| Metrica | Valor medido |
|---|---|
| Prefill throughput | 675.5 tok/s |
| Decode throughput (4K ctx) | 165.5–171.3 tok/s |
| Decode throughput (16K ctx) | 153.3 tok/s |
| Residencia fisica | 100% VRAM single-submit (1.024/1.024 expertos en 3.6 GB) |
| Roofline GDDR6 | 61.7–65.0% |
| GPU bubble | 7.0% |
| Llamada a herramienta JSON | 358.5 ms |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3.6 GB para los pesos en `.vrc v6` (4.25 bpw). Con KV cache q8 y contexto de 4K a 16K, el total cabe en 6 GB de VRAM segun la model card.
- GPU recomendadas: la model card cita una RTX 4050 Laptop de 6 GB como entorno de referencia. Al usar Vulkan 1.3, deberia funcionar en cualquier GPU con soporte Vulkan moderno (NVIDIA, AMD, Intel), aunque no se han publicado pruebas en otras.
- Cabe en GPU consumer: si, segun el autor, en una GPU de 6 GB.
- Opciones de despliegue: exclusivamente `versorc-moe` (Rust + Vulkan 1.3). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI; el servidor HTTP propio imita la API de Ollama en el puerto 11434.
- Latencia y throughput: ver tabla de benchmarks (675.5 tok/s prefill, 153–171 tok/s decode en el hardware citado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| OLMoE-1B-7B-0924-Instruct-VRC (este) | 6.9B totales / 1.3B activos | Hasta 16K | Apache-2.0 | `.vrc v6` / `versorc-moe` | Cuantizado a 4.25 bpw, 3.6 GB |
| allenai/OLMoE-1B-7B-0924-Instruct | 6.9B / 1.3B | 4K nativo (ampliable) | Apache-2.0 | safetensors / transformers, vLLM, llama.cpp | Modelo base original, sin cuantizar |
| Mixtral 8x7B Instruct | 46.7B / 12.9B | 32K | Apache-2.0 | safetensors, GGUF | MoE mucho mayor, requiere mas VRAM |
| Qwen2-7B-Instruct | 7.6B denso | 128K | Apache-2.0 | safetensors, GGUF | Alternativa densa de tamano similar |

No se dispone de datos de calidad comparativos en la informacion proporcionada; la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Dependencia total de `versorc-moe`: el formato `.vrc v6` no es compatible con transformers, llama.cpp, vLLM ni Ollama. Sin el motor Rust/Vulkan, el archivo es inutilizable.
- Ecosistema muy inmaduro: 0 descargas y 0 likes en el momento de la consulta; el motor y el codec son proyectos de un unico autor, sin auditoria externa publicada.
- Sin datos de calidad: no hay benchmarks de MMLU, HumanEval ni similares para esta variante; el rendimiento del modelo base no se ha verificado aqui.
- Idiomas no documentados: los metadatos indican "no disponibles", por lo que no se puede garantizar soporte multilingue mas alla del ingles del modelo base.
- Riesgo de alucinacion: inherente a un modelo de 1.3B parametros activos; no se han publicado evaluaciones de fidelidad.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar la atribucion al modelo base de AI2 y revisar la licencia del propio motor `versorc-moe`, que no se detalla en la informacion disponible.
- Los benchmarks de rendimiento proceden del autor y se han medido en un unico hardware (RTX 4050 Laptop); no hay replicacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/VersorC/OLMoE-1B-7B-0924-Instruct-VRC
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924-Instruct
- Motor de inferencia: https://github.com/versorc/versorc-moe
- Nucleo matematico: https://github.com/versorc/versorc-math
