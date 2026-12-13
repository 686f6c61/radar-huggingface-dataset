# thelogicalgate/Qwen4-35B-A3B-WSQ-T2

## Resumen

Qwen4-35B-A3B-WSQ-T2 es una cuantización del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario thelogicalgate. Se trata de un empaquetado de pesos en formato WSQ (Weight-Sparsity Quantization) diseñado específicamente para ejecutar el modelo Mixture-of-Experts (MoE) de Qwen en Macs con Apple Silicon mediante MLX-Serve. El modelo base es de tipo MoE con 35B parámetros totales y 3B activos por token, orientado a generación de texto.

La innovación principal no reside en el modelo en sí, sino en el esquema de cuantización: WSQ-T2 mantiene las capas sensibles (atención densa, GDN, expertos compartidos, `lm_head` y la cabeza MTP de decodificación especulativa) en 8-bit `g64`, las embeddings, routers y normas en BF16 exacto, y comprime los 120 bancos de expertos MoE enrutados a 3,15 bits. El resultado es un tronco efectivo de 4,05 bits por peso, con un tamaño en disco de 30,6 GB y un consumo de RAM activa de 19,1 GiB a contexto de 64K.

El interés actual de esta ficha es doble: por un lado documenta una técnica de cuantización agresiva para MoE en hardware de consumo; por otro, advierte de que la carga de los pesos requiere un plugin nativo cerrado (`wsq.dylib`) que no se distribuye como código fuente, lo que introduce un riesgo de cadena de suministro relevante para cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con atención densa, GDN, expertos compartidos y cabeza MTP de decodificación especulativa |
| Parametros totales | 35B (según nombre del modelo base); el checkpoint safetensors reporta 7.333.021.723 parámetros almacenados |
| Parametros activos | 3B (según nombre del modelo base, `A3B`) |
| Longitud de contexto | 64K tokens (referenciado en las métricas de RAM activa; no se especifica máximo oficial) |
| Tipos de cuantizacion | WSQ-T2: 3,15-bit en bancos MoE enrutados, 8-bit `g64` en densas/atención/MTP, BF16 en embeddings/routers/normas, 4-bit `g32` en tabla n-gram mapeada en CPU |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería MLX); requiere plugin `wsq.dylib` para decodificar los bancos MoE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parámetros totales y 3B activos por token, según la nomenclatura del nombre. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo original y no se reproducen aquí. La model card sí especifica que el base es `text-only` (`language_model_only: true`), es decir, sin torre de visión.

La contribución técnica de esta publicación es el esquema WSQ. Los 120 bancos de expertos enrutados se comprimen a 3,15 bits, mientras que el resto de componentes críticos se mantiene en 8-bit `g64` o BF16 para preservar precisión. Se incluye una tabla n-gram de 4 bits (`ngram_table.bin`, 12,8 GB) mapeada en CPU bajo demanda, que actúa como memoria auxiliar y no consume VRAM salvo que se active `--ple-gpu`. También se incluye una cabeza MTP (Multi-Token Prediction) nativa en 8-bit `g64` para decodificación especulativa exacta dentro de MLX-Serve. El autor reporta una retención de calidad del 101,5 % frente a MLX 8-bit sobre 376 ítems, con MMLU-Pro de 81,2 %.

## Capacidades

- Generación de texto en modo `text-generation` (pipeline declarado).
- Razonamiento y respuesta a preguntas de tipo MMLU-Pro, según la métrica reportada por el autor.
- Decodificación especulativa mediante cabeza MTP nativa incluida en el checkpoint.
- Soporte de contexto largo: métricas medidas a 64K tokens.
- Ejecución en Apple Silicon vía MLX-Serve con el plugin `wsq.dylib`.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en Macs de 24-32 GB: el modelo cabe con 19,1 GiB de RAM activa a 64K de contexto, lo que permite ejecutar un MoE de 35B en hardware de consumo Apple Silicon sin GPU dedicada.
- Asistentes de escritura y edición de texto en local: la ventana de 64K permite procesar documentos largos (informes, artículos, contratos) en una sola pasada sin fragmentar.
- Resumen y análisis de documentación técnica: el contexto de 64K y el throughput de prefill de 2.893 t/s a 16K hacen viable procesar manuales o repos de documentación completos.
- Prototipado de aplicaciones de chat sobre MLX-Serve: la integración con `mlx-serve run` permite levantar un endpoint local para pruebas de UX antes de migrar a infraestructura de servidor.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia práctica para medir el impacto de WSQ-T2 frente a MLX 8-bit en tareas de razonamiento (MMLU-Pro) y generación.
- Investigación sobre decodificación especulativa en MoE: la cabeza MTP incluida permite estudiar el rendimiento de speculative decoding en un modelo MoE cuantizado de forma agresiva.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local, los datos no salen del equipo, lo que encaja en flujos con datos sensibles.

## Benchmarks y rendimiento

Datos reportados por el autor de la cuantización (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Calidad retenida vs MLX 8-bit (376 ítems) | 101,5 % (+1,4 pp) |
| MMLU-Pro | 81,2 % |
| Decode 1 slot (M5 Max 40-GPU, CPU-PLE) | 167 tok/s |
| Prefill 16K | 2.893 t/s |
| RAM activa @ 64K | 19,1 GiB |
| Tamaño en disco | 30,6 GB (17,8 GB tronco GPU + 12,8 GB tabla n-gram) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible más allá del MMLU-Pro citado.

## Requisitos de hardware

- VRAM/RAM unificada estimada: 19,1 GiB activos a 64K de contexto (single slot) en el tier T2.
- Hardware objetivo: Macs con Apple Silicon; el autor recomienda 24-32 GB o más para T2.
- No cabe en GPUs consumer tipo RTX 4090 (24 GB VRAM) por dependencia de MLX y del plugin nativo macOS arm64.
- Despliegue: exclusivamente mediante MLX-Serve v26.12.2 con el plugin `wsq.dylib` instalado; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 167 tok/s en decode y 2.893 t/s en prefill 16K sobre M5 Max 40-GPU, según el autor.
- La tabla n-gram de 12,8 GB se mapea en CPU por defecto (0 VRAM) salvo que se active `--ple-gpu`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-WSQ-T2 | 35B totales / 3B activos | 64K | WSQ-T2 (4,05 bpw efectivo) | Apache-2.0 | HF, requiere plugin cerrado |
| Qwen4-35B-A3B-WSQ-T1 | 35B totales / 3B activos | 64K | WSQ-T1 (3,59 bpw efectivo) | Apache-2.0 | HF, requiere plugin cerrado |
| Qwen4-35B-A3B-WSQ-T0 | 35B totales / 3B activos | 64K | WSQ-T0 (3,13 bpw efectivo) | Apache-2.0 | HF, requiere plugin cerrado |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | BF16 original | Apache-2.0 | HF |

Las tres variantes WSQ comparten licencia y base; difieren en precisión MoE, tamaño en disco y RAM activa. T2 es la de mayor precisión y mayor consumo; T0 la más ligera.

## Limitaciones y advertencias

- El plugin `wsq.dylib` es un binario nativo cerrado, no compilado desde fuente, que se ejecuta en proceso con `mlx-serve` bajo los permisos del usuario. El autor recomienda verificar SHA-256, `otool -L` y `nm -u` antes de instalarlo; el riesgo de cadena de suministro es real.
- Dependencia exclusiva de macOS arm64 y MLX-Serve v26.12.2; no hay soporte documentado para Linux, CUDA ni otros runtimes.
- La model card no documenta sesgos conocidos, tasas de alucinación ni evaluación multilingüe; no disponible.
- El checkpoint reporta 7.333.021.723 parámetros almacenados, muy por debajo de los 35B del nombre; conviene verificar la integridad del checkpoint antes de confiar en las métricas.
- Las cifras de calidad (101,5 % vs MLX 8-bit, MMLU-Pro 81,2 %) proceden del autor y no han sido replicadas de forma independiente.
- La licencia Apache-2.0 del modelo base no cubre necesariamente el plugin cerrado, que se distribuye bajo sus propios términos.
- El contexto máximo oficial no se especifica; las métricas se dan a 64K pero no se confirma si es el límite nativo.
- Uso comercial: la licencia Apache-2.0 del modelo lo permite, pero la dependencia del plugin cerrado puede introducir restricciones adicionales no detalladas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del plugin: https://github.com/thelogicalgate/wsq-mlx-serve
- Release del plugin: https://github.com/thelogicalgate/wsq-mlx-serve/releases/tag/v1.0.0-mlx-serve-26.12.2
- Guía de instalación para agentes: https://github.com/thelogicalgate/wsq-mlx-serve/blob/main/AGENT_INSTALL.md
- MLX-Serve: https://github.com/ddalcu/mlx-serve
- Verificación VirusTotal del binario: https://www.virustotal.com/gui/file/78f805b8476de41a19bdf8fe527afc3cdcfb3cc464ce355aa42ffb4362ab1c15
- Variante T1: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T1
- Variante T0: https://huggingface.co/thelogicalgate/Qwen4-35B-A3B-WSQ-T0
