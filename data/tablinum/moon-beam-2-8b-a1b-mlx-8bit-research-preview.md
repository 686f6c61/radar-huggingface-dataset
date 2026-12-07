# tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview

## Resumen

Moon-beam 2 · 8B-A1B · MLX 8-bit es una compilación cuantizada del modelo de investigación Moon-beam 2 Research Preview, desarrollado por el usuario tablinum. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 7.893.355.648 parámetros totales (denominado 8B-A1B, lo que sugiere aproximadamente 1B de parámetros activos por token, aunque este dato no se confirma explicitamente en la información disponible). El modelo deriva de inclusionAI/Ling-3.0-tiny según la nota de licencia de la model card.

Esta versión concreta es una cuantización afín de 8 bits con grupos de 64 (g64) para MLX, el framework de Apple para ejecución en Apple Silicon sobre Metal. El repositorio conserva los archivos de la "Round 2" del ciclo de investigación, un retrofit con un adaptador LoRA entrenado sobre 14 millones de tokens y una ventana de contexto de 131K tokens. La model card indica que la release final de la Stage 3 ya está disponible en otro repositorio.

La relevancia de esta ficha es doble: por un lado, documenta una etapa intermedia del desarrollo de un modelo MoE con arquitectura de bucle (looped), una innovación poco común que aplica dos pasadas sobre el mismo tronco; por otro, ejemplifica el ecosistema de cuantizaciones específicas para hardware Apple, un nicho en crecimiento para despliegue local en Mac.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (tag `bailing_hybrid`), con bucle de dos pasadas en el modelo base; esta build corre en modo single-pass |
| Parametros totales | 7.893.355.648 (≈7,9B) |
| Parametros activos | no disponible (la nomenclatura "A1B" sugiere ≈1B, sin confirmación) |
| Longitud de contexto | 131.072 tokens (131K) en este Research Preview |
| Tipos de cuantizacion | MLX affine 8-bit con grupos de 64 (g64) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), librería `mlx` |
| Modelo base | tablinum/Moon-Beam-2-8B-A1B-Research |
| Modelo de origen declarado | inclusionAI/Ling-3.0-tiny (según nota de licencia) |
| Tamaño del repositorio | 8,9 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE etiquetada como `bailing_hybrid`, con enrutadores de banda (band routers) y un mecanismo de bucle de dos pasadas sobre el tronco. Esta build concreta incorpora el adaptador LoRA de la Round 2 ya fusionado y los enrutadores adaptados, pero se ejecuta como un modelo single-pass estándar en `llama.cpp` y `mlx-lm`; el modo de dos pasadas requiere el runner `loopmb.py` del repositorio base. El entrenamiento del adaptador de esta ronda se realizó sobre 14 millones de tokens.

La model card menciona que la siguiente fase (Preview) contempla entrenamiento con bucle sobre la totalidad de los 8B parámetros y una ventana de contexto de 3 millones de tokens, además de un runtime nativo con bucle para `llama.cpp`. No se detalla la composición del dataset de entrenamiento, ni si hubo RLHF o DPO, ni el número total de tokens de preentrenamiento del modelo original.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo "thinking" activado (la model card recomienda mantenerlo encendido).
- Capacidad de razonamiento evaluada en ARC-C, MMLU y GSM8K según las mediciones de referencia de la Round 2.
- Soporte de contexto largo: hasta 131K tokens en esta build.
- Ejecución nativa en Apple Silicon mediante MLX y Metal.
- Compatibilidad con `mlx-lm` y `llama.cpp` en modo single-pass.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Razonamiento local en Mac: un desarrollador puede ejecutar el modelo en un Mac con Apple Silicon usando `mlx_lm.generate` para tareas de razonamiento y análisis de documentos largos, aprovechando la cuantización 8-bit y el soporte Metal sin necesidad de GPU dedicada.
- Análisis de documentos extensos: con 131K tokens de contexto, el modelo puede procesar contratos, informes técnicos o bases de código completas en una sola pasada, manteniendo coherencia sobre el hilo argumental.
- Experimentación en investigación de arquitecturas MoE con bucle: el repositorio base y el runner `loopmb.py` permiten a investigadores reproducir y modificar el mecanismo de dos pasadas, comparando el comportamiento single-pass frente al looped.
- Prototipado de asistentes conversacionales en inglés: la licencia MIT y el formato MLX facilitan la integración en aplicaciones de escritorio para macOS sin coste de licencia.
- Evaluación comparativa de cuantizaciones: al existir versiones GGUF, NVFP4, NPU Q4_0 y MLX 4-bit mix del mismo modelo, este repositorio sirve para medir el impacto de la cuantización 8-bit frente a alternativas en tareas de razonamiento.
- Educación y demos sobre MoE: el tamaño de 8B totales y la disponibilidad de múltiples formatos lo hacen apto para talleres y demostraciones sobre enrutamiento de expertos y decodificación en hardware de consumo.
- Benchmarking de pipelines MLX: útil como caso de prueba para validar el rendimiento de `mlx-lm` en distintas generaciones de chips Apple (M1, M2, M3, M4).

## Benchmarks y rendimiento

La model card incluye una imagen de resultados de referencia de la Round 2 para ARC-C, MMLU y GSM8K, medida sobre una A2000 con cuantización NF4, pero no se proporcionan los valores numéricos en el texto disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio pesa 8,9 GB, por lo que se recomienda al menos 10-12 GB de memoria unificada libre para inferencia con contexto moderado; contextos cercanos a 131K tokens requieren bastante más por la caché KV.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con Metal.
- No está pensado para GPU NVIDIA/AMD en este formato; para esas plataformas existen las builds GGUF, NVFP4 y NPU del mismo modelo.
- Cabe en Mac con 16 GB de memoria unificada para contextos cortos; para contextos largos se recomienda 32 GB o más.
- Despliegue: `mlx-lm` (recomendado), y `llama.cpp` en modo single-pass. No se menciona soporte de vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato/plataforma |
|---|---|---|---|---|
| Moon-beam 2 8B-A1B MLX 8-bit (esta ficha) | ≈7,9B totales | 131K | MIT | MLX / Apple Silicon |
| Moon-beam 2 8B-A1B GGUF Research Preview | ≈7,9B totales | 131K | MIT | GGUF / multiplataforma |
| Moon-beam 2 8B-A1B NVFP4 Research Preview | ≈7,9B totales | 131K | MIT | NVFP4 / NVIDIA |
| Moon-Beam 1 8B-A1B (BF16/GGUF/FP8/MLX/NPU) | ≈7,9B totales | no disponible | MIT | Múltiples |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada. Como alternativas de la misma categoría (MoE pequeño con contexto largo) podrían considerarse modelos como Qwen o Mixtral de tamaño similar, pero no se aportan datos concretos que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Es una Research Preview: la model card indica que la release final de la Stage 3 ya está disponible en otro repositorio, por lo que este build queda obsoleto para uso en producción.
- El modo de bucle de dos pasadas no funciona en `llama.cpp` ni `mlx-lm` estándar; requiere `loopmb.py`. La build aquí descrita corre en single-pass, con lo que pierde parte de la innovación arquitectónica del modelo.
- La decodificación greedy (temperatura 0) y temperaturas bajas provocan bucles de repetición en razonamiento largo según el autor; se recomienda temperatura 1.0, top-p 0.95 y top-k 20.
- Solo soporta inglés; no se declaran capacidades multilingües.
- Riesgo de alucinación no cuantificado; no hay datos de evaluación de sesgos.
- El contexto de 131K puede degradar la calidad en los extremos de la ventana; no se aportan mediciones de "needle in a haystack".
- Aunque la licencia es MIT, el modelo deriva de inclusionAI/Ling-3.0-tiny; conviene verificar las condiciones de ese modelo base para uso comercial.
- El repositorio tiene muy poca tracción (127 descargas, 0 likes) y no hay validación independiente de sus resultados.
- La información sobre parámetros activos, dataset de entrenamiento y metodología de evaluación es incompleta.

## Enlaces

- [Hugging Face: tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview)
- [Modelo base: tablinum/Moon-Beam-2-8B-A1B-Research](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research)
- [Release final Stage 3: tablinum/Moon-Beam-2-8B-A1B-MLX-8bit](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit)
- [GGUF Research Preview](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research)
- [MLX 4-bit mix Research Preview](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview)
- [NVFP4 Research Preview](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview)
- [NPU Q4_0 Research Preview](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview)
- [Checkpoint 1 GGUF de la Preview (stage 1)](https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1)
- [Moon-Beam 1 BF16](https://huggingface.co/tablinum/Moon-Beam-8B-A1B)
- [Moon-Beam 1 GGUF](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF)
- [Moon-Beam 1 FP8](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-FP8)
- [Moon-Beam 1 MLX](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-MLX)
- [Moon-Beam 1 NPU](https://huggingface.co/tablinum/Moon-Beam-8B-A1B-NPU)
- [Dataset Tablinum-3](https://huggingface.co/datasets/tablinum/tablinum-3)
- [Repositorio terrabeam (GitHub)](https://github.com/chadstthomas-svg/terrabeam)
- [Modelo de origen: inclusionAI/Ling-3.0-tiny](https://huggingface.co/inclusionAI/Ling-3.0-tiny)
