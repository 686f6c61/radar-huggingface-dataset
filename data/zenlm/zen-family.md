# zenlm/zen-family

## Resumen

`zenlm/zen-family` es el repositorio catálogo de la familia Zen, un conjunto de modelos open-weight desarrollados conjuntamente por Zoo Labs Foundation (501(c)(3)) y Hanzo AI, Inc. (San Francisco). El repositorio no contiene un modelo único, sino un índice curado de las ocho generaciones publicadas bajo el espacio `zenlm/*`: desde modelos densos pequeños de 7-8B (Zen 1 a Zen 3) hasta mezclas de expertos (MoE) de gran escala como Zen 4 80B-A3B o Zen 7 35B-A3B, pasando por una línea de modelos de memoria mínima con cuantización ternaria real (`PTQ1_0` GGUF).

La propuesta diferencial de la familia es la política "True Ternary": frente a formatos de 2 bits con cuatro niveles (`mlx-2bit`, `PQ2_0`, `Q2_0`), Zen define el ternario auténtico como pesos `W_ij = d_g · t_ij` con `t_ij ∈ {-1, 0, +1}` a 1,75 bpw y tipo GGML 143, ejecutables de forma nativa en CUDA, Metal, ROCm, Vulkan y CPU mediante `hanzo-engine`. La familia cubre además especializaciones verticales (Coder, Cyber) y una política de lanzamiento sin versiones fraccionarias ni variantes "Flash".

El repositorio tiene un tamaño de 16,4 GB, licencia Apache 2.0, soporte multilingüe (en, zh), pipeline de text-generation y está integrado con la librería `transformers`. La última actualización data del 27 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Densa (Zen 1-3, Nano, Zen 6) y MoE híbrida con PLE (Zen 4, Zen 5 35B-A3B, Zen 7); Zen 8 Adaptive MoE privado |
| Parametros totales | 0.8B a 80B según SKU; Zen 7 35B-A3B: 56,82B totales |
| Parametros activos | Zen 4 80B-A3B: 3B; Zen 7 35B-A3B: 3B; Zen 4 con 512 expertos y 10 activos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4 (FP4 microscalado gs=16), MLX 4-bit (gs=64), GGUF Q4_K_M / Q8_0, True Ternary PTQ1_0 GGUF (1,75 bpw, GGML type 143), host-RAM PLE-Q4_0 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), GGUF (Q4_K_M, Q8_0, PTQ1_0), NVFP4, MLX 4-bit |

## Arquitectura y entrenamiento

La familia se construye sobre bases Qwen: Qwen2 (Zen 1), Qwen2.5 (Zen 2), Qwen3 (Zen 3), Qwen3-Next (Zen 4), Qwen3.5 (Zen 5 Nano y Zen 6), Qwen3.6 (Zen 5 35B-A3B), Qwen3.8 (Zen 6 27B) y Qwen4 (Zen 7). Las SKUs densas cubren de 0,8B a 27B; las SKUs MoE emplean arquitecturas híbridas con Parallel LoRA Experts (PLE). Zen 4 combina 512 expertos con 10 activos, y Zen 7 35B-A3B es una MoE híbrida con PLE de 56,82B parámetros totales y 3B activos.

Todos los entrenamientos de capacidad, alineación, neutralidad, identidad y privacidad se realizan sobre el maestro canónico en BF16, y los formatos de servicio se cuantizan de nuevo desde ese maestro. Para el ternario verdadero existe recuperación QAT con profesor BF16 y certificación `hanzo-gate` previa a la promoción GA. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en modelos densos y MoE.
- Especialización en ingeniería de software con SKUs Coder (Zen 7 Coder 35B-A3B, en NVFP4).
- Especialización en ciberseguridad con SKUs Cyber (Zen 7 Cyber 35B-A3B, en NVFP4).
- Capacidades multilingües con foco en inglés y chino.
- Inferencia cuantizada en numerosos backends: CUDA, Metal, ROCm, Vulkan, CPU y Apple Silicon.
- Ejecución de modelos ternarios `PTQ1_0` sin recompilación de kernels propietarios mediante `hanzo-engine`.
- Integración con la librería `transformers` y pipeline `text-generation`.
- Soporte de tool calling, agentes y visión: no disponible en la información.

## Casos de uso

- Despliegue on-device con cuantización ternaria: usar Zen 6 Mini 2B/4B/9B (PTQ1_0 GGUF, 1,75 bpw) en dispositivos con poca memoria, aprovechando que el formato ternario reduce el footprint del peso sin sacrificar compatibilidad nativa en CPU, Metal y Vulkan.
- Servicio de inferencia en Blackwell con máxima precisión: servir Zen 7 35B-A3B en NVFP4 para cargas de producción con aceleración FP4 microscalada y baja huella de VRAM.
- Asistente de programación: el SKU Zen 7 Coder 35B-A3B puede integrarse en herramientas de IDE o pipelines CI para tareas de revisión y completado de código, usando la base Qwen4 y la arquitectura MoE de 3B activos para mantener latencia baja.
- Aplicaciones de ciberseguridad: el SKU Zen 7 Cyber 35B-A3B proporciona un modelo especializado para análisis de amenazas, triaje de alertas o generación de reglas.
- Plataforma multilingüe inglés-chino: usar Zen 6 27B denso para aplicaciones que requieran alternancia de idioma entre inglés y chino.
- Despliegue en Apple Silicon: utilizar los SKUs Zen 6 Nano en MLX 4-bit (gs=64) para ejecutar modelos de 0,8B a 9B en memoria unificada de Macs.
- Laboratorio e investigación: enlazar el catálogo de Zen para comparar generaciones (Zen 1 a Zen 8) sobre una misma base Qwen y evaluar migraciones de familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Solo se dispone del tamaño del repositorio de catálogo (16,4 GB), que agrupa enlaces y referencias a todos los SKUs, no de un modelo único. El tamaño por SKU no se detalla de forma explícita en esta información.
- No se han facilitado cifras de VRAM por cuantización, por lo que no es posible dar valores exactos.
- Formatos y backends recomendados según la model card: NVIDIA Blackwell con NVFP4; Apple Silicon con MLX 4-bit; cualquier GPU o CPU con GGUF Q4_K_M / Q8_0; ternario `PTQ1_0` GGUF con `hanzo-engine` en CUDA, Metal, ROCm, Vulkan y CPU.
- Motores de despliegue mencionados: `transformers` (pipeline text-generation) y `hanzo-engine`. Otros motores (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Zen Family | Qwen (bases) | Modelos densos abiertos de 7-8B (familia) |
|---|---|---|---|
| Origen | Zoo Labs Foundation / Hanzo AI, basado en Qwen | Alibaba Cloud | Múltiples |
| Parametros | 0,8B a 80B (según SKU) | Varias escalas | 7-8B típicos |
| Contexto | no disponible | no disponible | no disponible |
| Cuantización diferencial | Ternario real PTQ1_0 (1,75 bpw), NVFP4, MLX 4-bit | Formatos estándar | GGUF, AWQ, GPTQ |
| Licencia | Apache 2.0 | Apache 2.0 / propia según versión | Varía |
| Disponibilidad | huggingface.co/zenlm | huggingface.co/Qwen | HF y otros hubs |

No se dispone de datos de benchmarks comparados en la información proporcionada; la comparativa se limita a licencia, orígenes y formatos.

## Limitaciones y advertencias

- La model card indica que las SKUs se basan en bases Qwen de terceros: conviene verificar la licencia efectiva de cada base antes de uso comercial.
- Los SKUs Mini con PTQ1_0 están marcados como "Public¹" con recuperación QAT con profesor BF16 y certificación `hanzo-gate` pendiente antes de GA; el estado de certificación puede variar por SKU.
- Los SKUs Zen 7 con PLE están indicados como "Public²" con trabajo de cualificación `hanzo-gate` activo, lo que implica calidad aún en progreso.
- Zen 8 está marcado como privado (Adaptive MoE), por lo que no hay disponibilidad pública.
- No se han publicado benchmarks en la información disponible; no es posible asegurar rendimiento ni calidad comparada con modelos similares.
- El catálogo no especifica sesgos conocidos, longitudes de contexto, ni riesgos de alucinación por SKU.
- El tamaño del repositorio (16,4 GB) y el número de descargas (191) sugieren un catálogo en fase temprana de adopción; no hay evidencia de uso extendido en producción.
- Algunos SKUs solo están presentes como "Model card" (p.ej. Zen 5 35B-A3B), sin pesos en el repositorio; verificar antes de usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zenlm/zen-family
- Colecciones: https://huggingface.co/zenlm/collections
- Web: https://zenlm.io
- Catálogo de modelos: https://zenlm.io/models
- Benchmarks: https://hanzo.ai/benchmarks
- Papers: https://papers.hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Hanzo AI: https://hanzo.ai
- SKUs citados: https://huggingface.co/zenlm/zen1, https://huggingface.co/zenlm/zen2, https://huggingface.co/zenlm/zen3, https://huggingface.co/zenlm/zen4, https://huggingface.co/zenlm/zen5, https://huggingface.co/zenlm/zen5-gguf, https://huggingface.co/zenlm/zen6, https://huggingface.co/zenlm/zen6-gguf, https://huggingface.co/zenlm/zen6-nano-mlx, https://huggingface.co/zenlm/zen6-nano-2b, https://huggingface.co/zenlm/zen6-nano-4b, https://huggingface.co/zenlm/zen6-nano-9b, https://huggingface.co/zenlm/zen6-nano-2b-mlx, https://huggingface.co/zenlm/zen6-nano-4b-mlx, https://huggingface.co/zenlm/zen6-nano-9b-mlx, https://huggingface.co/zenlm/zen7-35b-a3b, https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF, https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4, https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
