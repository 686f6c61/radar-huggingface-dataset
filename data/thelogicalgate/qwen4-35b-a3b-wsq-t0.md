# thelogicalgate/Qwen4-35B-A3B-WSQ-T0

## Resumen

Qwen4-35B-A3B-WSQ-T0 es una cuantización WSQ (tier T0) del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario thelogicalgate. Está pensada para ejecutarse en Macs con Apple Silicon mediante MLX-Serve, una librería de inferencia basada en MLX. El modelo base es un transformer MoE de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, y esta variante comprime los bancos de expertos enrutados a 2,15 bits mientras mantiene capas sensibles (atención densa, GDN, expertos compartidos, `lm_head` y cabecera MTP) en 8 bits con grupo de 64, y el codificador visual en BF16 exacto.

El resultado es un paquete de 27,4 GB en disco que, según el autor, ocupa 15,4 GiB de RAM activa con contexto de 64K (más 0,83 GiB si se activa la visión), lo que permite ejecutar un modelo multimodal de 35B en Macs de 16 a 24 GB de memoria unificada. Es relevante porque demuestra una vía de cuantización agresiva de MoE con calidad declarada prácticamente equivalente a MLX 8-bit (100,2 % de calidad retenida en 376 ítems) a una fracción del espacio.

La contrapartida es operativa: requiere un plugin nativo propietario y precompilado (`wsq.dylib v1.0.3`) para MLX-Serve v26.12.4 o v26.12.2 en macOS arm64, sin el cual el runtime no puede decodificar los bancos de expertos WSQ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4-35B-A3B) con codificador visual Qwen3-VL ViT y cabecera MTP nativa |
| Parametros totales | 35B (según el nombre del modelo base; dato no verificado en la información disponible) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según el nombre del modelo base) |
| Longitud de contexto | 64K (contexto de referencia usado en las mediciones de RAM activa) |
| Tipos de cuantizacion | WSQ-T0: 2,15 bits en bancos MoE enrutados (120 bancos), 8-bit g64 en capas densas/atención/GDN/expertos compartidos/`lm_head`/MTP, 4-bit g32 en tabla n-gram, BF16 en visión, embeddings, routers y norms; 3,13 bpw efectivos en el tronco |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX), más `ngram_table.bin` de 12,8 GB mapeado en CPU |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 120 bancos de expertos enrutados y un subconjunto de parámetros activos por token del orden de 3B. Incluye capas de atención densa, módulos GDN (gated delta network) y expertos compartidos, además de una cabecera MTP (multi-token prediction) nativa que permite decodificación especulativa exacta. La variante multimodal incorpora un codificador visual Qwen3-VL ViT en BF16.

Esta publicación no entrena el modelo: aplica una cuantización WSQ (weight-scaled quantization) sobre el checkpoint oficial. La estrategia de precisión mixta mantiene en 8-bit g64 las capas sensibles (atención densa, GDN, expertos compartidos, `lm_head` y cabecera MTP), en BF16 exacto el codificador visual, embeddings, routers y norms, y comprime los 120 bancos de expertos enrutados a 2,15 bits. Adicionalmente incluye una tabla n-gram de 4 bits g32 de 12,8 GB que se mapea en CPU bajo demanda (0 VRAM GPU salvo que se active `--ple-gpu`). No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Entrada de imágenes mediante el codificador visual Qwen3-VL ViT en BF16, desactivable con `--no-vision`.
- Decodificación especulativa exacta gracias a la cabecera MTP nativa incluida en 8-bit g64.
- Contexto largo de hasta 64K tokens en las mediciones del autor.
- Ejecución en Apple Silicon mediante MLX y MLX-Serve.
- Capacidades de tool calling, agentes, código o matemáticas: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles en la información proporcionada.

## Casos de uso

- Asistente multimodal local en Mac: el modelo procesa imágenes y texto en un solo pipeline, con 0,83 GiB adicionales de RAM para el codificador visual, adecuado para flujos de análisis de capturas, documentos escaneados o diagramas sin salir del equipo.
- Desarrollo y depuración en portátiles de 16 GB: con 15,4 GiB de RAM activa a 64K y la opción `--no-vision`, cabe en Macs de 16 GB, permitiendo trabajar con un modelo de 35B MoE en hardware de consumo.
- Generación de texto de larga duración con contexto extenso: la ventana de 64K y la decodificación especulativa MTP (163 tok/s en M5 Max 40-GPU) lo hacen apto para resúmenes de documentos largos o conversaciones multi-turno.
- Servicio de inferencia local con MLX-Serve: el modelo se expone como servidor compatible con el stack MLX-Serve v26.12.4/v26.12.2, útil para prototipos de API interna en macOS arm64.
- Evaluación de cuantizaciones: el paquete incluye métricas comparativas entre tiers (T0, T1, T2) y frente a MLX 8-bit y 2-bit, por lo que sirve como referencia para estudiar el impacto de la compresión MoE en calidad.
- Prefill rápido para cargas por lotes: 2.857 t/s de prefill a 16K en M5 Max 40-GPU permiten procesar prompts largos con latencia de arranque reducida en entornos de escritorio.
- Prototipado de pipelines de visión y texto en investigación: al mantener el ViT en BF16 exacto, se evita la pérdida de precisión en la torre visual, algo útil al validar experimentos multimodales.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente):

| Metrica | Qwen4-35B-A3B-WSQ-T0 | WSQ-T1 | WSQ-T2 | Referencia MLX 8-bit |
|---|---|---|---|---|
| Calidad retenida (376 items) | 100,2 % (+0,2 pp) | 102,2 % (+2,1 pp) | 101,5 % (+1,4 pp) | 100 % (base) |
| Decodificacion 1 slot | 163 tok/s | 146 tok/s (182 con GPU PLE) | 167 tok/s | no disponible |
| Prefill 16K | 2.857 t/s | 2.719 t/s | 2.893 t/s | no disponible |
| RAM activa @ 64K | 15,4 GiB | 17,4 GiB | 19,1 GiB | no disponible |
| Tamano en disco | 27,4 GB | 29,5 GB | 31,5 GB | no disponible |

El autor indica además que T0 supera a MLX 2-bit en tamaño, RAM, velocidad y calidad (+5,1 pp). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- RAM activa estimada: 15,4 GiB con contexto de 64K sin visión; 16,2 GiB con el codificador visual BF16 activo.
- Almacenamiento: 27,4 GB en disco (13,7 GB de tronco LM, 0,89 GB de visión BF16, 12,8 GB de tabla n-gram 4-bit).
- GPU recomendadas: Apple Silicon; el autor reporta mediciones en un M5 Max de 40 núcleos GPU. No se especifican modelos concretos de Mac compatibles.
- Cabe en Macs de 16 GB (con `--no-vision`) y de 24 GB; el tier T0 está recomendado para 16-24 GB.
- No es compatible con GPU NVIDIA ni con CUDA; el formato es MLX y requiere macOS arm64.
- Opciones de despliegue: MLX-Serve v26.12.4 o v26.12.2 con el plugin nativo `wsq.dylib v1.0.3` instalado. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput declarado: 163 tok/s de decodificación (CPU-PLE) y 2.857 t/s de prefill a 16K en M5 Max 40-GPU.
- La tabla n-gram de 12,8 GB se mapea en CPU bajo demanda y no consume VRAM GPU salvo que se active `--ple-gpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad relativa | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-T0 | 35B totales / ~3B activos | 64K | 100,2 % vs MLX 8-bit | Apache-2.0 | Hugging Face, requiere plugin `wsq.dylib` |
| Qwen4-35B-A3B-WSQ-T1 | 35B totales / ~3B activos | 64K | 102,2 % vs MLX 8-bit | Apache-2.0 | Hugging Face, requiere plugin `wsq.dylib` |
| Qwen4-35B-A3B-WSQ-T2 | 35B totales / ~3B activos | 64K | 101,5 % vs MLX 8-bit | Apache-2.0 | Hugging Face, requiere plugin `wsq.dylib` |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B totales / ~3B activos | no disponible | referencia | Apache-2.0 | Hugging Face |
| MLX 8-bit de Qwen4-35B-A3B | 35B totales / ~3B activos | no disponible | 100 % (referencia del autor) | Apache-2.0 | no disponible en la información |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia crítica de un plugin propietario: `wsq.dylib` es un binario nativo precompilado y de código cerrado, no construido desde fuente; el autor recomienda verificar su SHA-256, librerías enlazadas e símbolos importados antes de habilitarlo, y advierte de que se instala y ejecuta bajo el propio riesgo del usuario.
- Solo funciona en macOS arm64 con MLX-Serve v26.12.4 o v26.12.2; no hay soporte para Linux, Windows ni GPU NVIDIA.
- La cuantización a 2,15 bits en los expertos enrutados puede degradar tareas sensibles a precisión numérica; la métrica de calidad retenida (100,2 %) procede de 376 ítems declarados por el autor y no de benchmarks estándar verificados.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se aportan datos específicos sobre tasas de alucinación.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingüe.
- La tabla n-gram de 12,8 GB y el codificador visual de 0,89 GB añaden requisitos de disco y RAM que pueden impedir la ejecución en equipos de 16 GB si no se desactiva la visión.
- Licencia Apache-2.0 en el modelo base y en esta publicación, pero el plugin binario no está cubierto por dicha licencia y su redistribución o auditoría no está garantizada.
- El recuento de parámetros no está verificado por la plataforma; no se deben inferir tamaños de pesos o VRAM a partir de él.
- No se han publicado datos de entrenamiento, sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T0
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante calibrada WSQ-Cal-T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-Cal-T0
- Variante WSQ-T1: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T1
- Variante WSQ-T2: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T2
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release v1.0.3 para MLX-Serve v26.12.4: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.4
- Release v1.0.3 para MLX-Serve v26.12.2: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.3-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Informe VirusTotal del binario v1.0.0: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
