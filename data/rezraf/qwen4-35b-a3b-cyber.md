# rezraf/Qwen4-35B-A3B-Cyber

## Resumen

Qwen4-35B-A3B-Cyber es un ajuste fino (finetune) de tipo MoE derivado de AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, publicado por el usuario rezraf en Hugging Face. Está especializado en ciberseguridad defensiva, AppSec y operaciones de blue team (reglas YARA, Sigma y triaje de alertas SOC), e incorpora además capacidades de codificación agéntica y uso de herramientas procedentes de trazas del modelo Fable-5. La versión v3 integra el parche MTP de Alibaba de diciembre ("1207"), cuantización NVFP4 mediante el runtime Basalt v0.7.3 y decodificación especulativa DFlash 2.

El modelo se distribuye con licencia MIT y cubre inglés y ruso según la model card. El repositorio ocupa 257 GB e incluye pesos en safetensors con variantes BF16, FP8 y NVFP4, además de acompañantes en GGUF y MLX publicados en repositorios separados de la misma familia. Su relevancia actual radica en ser una de las pocas propuestas abiertas orientadas específicamente a tareas de seguridad defensiva verificables, con evaluación estrictamente held-out en SecBench, Rook-SecOps y una suite de código Python ejecutable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas recurrentes Gated DeltaNet congeladas y proyecciones QSA `self_attn` + `shared_expert` |
| Parametros totales | 35B (según nomenclatura del ID; recuento no verificado por el autor) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del ID) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8 (FP8_DYNAMIC), NVFP4 (Basalt v0.7.3), GGUF (Q4_K_M, IQ4_XS, IQ3_XXS), MLX 4-bit |
| Idiomas soportados | inglés (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16, FP8, NVFP4); GGUF y MLX en repositorios acompañantes |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura MoE de la familia Qwen4 con 31 tensores `mtp.*` actualizados quirúrgicamente al parche "1207" de Alibaba, verificando que los 1.207 tensores no-MTP permanecen idénticos bit a bit antes del ajuste. Las 30 capas recurrentes `linear_attn` (Gated DeltaNet) se mantienen congeladas; el LoRA se aplica únicamente sobre 160 proyecciones no recurrentes (10 QSA `self_attn` y 40 MLPs `shared_expert`). Tras el SFT se ejecuta un entrenamiento de refuerzo de 80 pasos con Dr. GRPO y Swift, con anclaje KL a un adaptador de referencia congelado (KL entre 0,001 y 0,005) sobre recompensas de Python ejecutable, `yara-python`, Sigma YAML, Rook-SecOps y esfuerzo conciso.

Los datos de entrenamiento provienen de varios conjuntos públicos: `DSFFGFG456/fable-5-coding-and-debugging-traces` (1.433 trayectorias deduplicadas: 863 de codificación/depuración y 570 de uso de herramientas multi-paso, con artefactos de reintento y trazas con bucles eliminados), `nuhmanpk/rook-secops-decisions`, `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk` y `secbench-hf/SecBench`. El autor declara una compuerta anti-bucle ("Anti-Loop Gate") con cero bucles reales de repetición en BF16 y en los GGUF evaluados con `llama-server`.

## Capacidades

- Generación de texto, razonamiento, código y matemáticas.
- Ciberseguridad defensiva: generación y análisis de reglas YARA, Sigma YAML y triaje de alertas SOC/SecOps.
- Codificación agéntica y depuración con trayectorias multi-paso de Fable-5.
- Soporte de tool calling / function calling (datos de entrenamiento de glaive-function-calling-v2).
- Capacidades multimodales de entrada imagen-texto según el pipeline declarado (`image-text-to-text`).
- Capacidades multilingües limitadas a inglés y ruso.
- Modo de esfuerzo "high" conciso entrenado mediante recompensas de RL.
- Decodificación especulativa DFlash 2 y MTP 1207 en las variantes que lo soportan.

## Casos de uso

- Triaje automático de alertas SOC: el modelo clasifica alertas y decisiones SecOps con un 96,1% de precisión en el split held-out de Rook-SecOps, integrándose en pipelines de SIEM/SOAR para priorizar incidentes antes de la revisión humana.
- Generación de reglas de detección: produce reglas YARA y Sigma YAML listas para producción, evaluables con `yara-python` en pipelines de CI/CD de detección.
- Revisión de código con foco en seguridad (AppSec): analiza fragmentos de Python y propone parches verificables, con un pass@1 del 83,3% en la suite held-out v3 de 12 casos.
- Asistente de respuesta a incidentes: mantiene conversaciones multi-turno con tool calling para consultar registros, enriquecer indicadores y ejecutar acciones de contención.
- Auditoría de configuraciones y scripts: detecta patrones inseguros y sugiere remediaciones en entornos de blue team.
- Automatización de depuración en pipelines de desarrollo: aprovecha las trayectorias de codificación/depuración para diagnosticar fallos en tests y proponer correcciones.
- Análisis multimodal de capturas o diagramas de infraestructura: el pipeline `image-text-to-text` permite interpretar imágenes adjuntas en flujos de documentación de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados externamente):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| Conocimiento de ciberseguridad | SecBench EN, 200 MCQ held-out | Accuracy BF16 log-prob | 78,0% |
| Conocimiento de ciberseguridad | SecBench EN, 200 MCQ held-out | Accuracy Q4_K_M llama-server | 83,0% |
| Clasificación SOC / SecOps | Rook-SecOps, 77 held-out | Accuracy BF16 | 96,1% |
| Generación de código AppSec | Suite Python verificable, legacy 12 | pass@1 | 91,7% |
| Generación de código AppSec | Suite Python verificable, held-out v3 (12) | pass@1 | 83,3% |

El autor declara además una mejora en SecLog-Bench de 5,6% a 36,1% (6,5×) y en Rook-SecOps de 81,8% a 96,1% respecto a la versión base.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el autor indica que la variante NVFP4 Basalt ocupa 32,02 GiB y la FP8 74,77 GiB.
- GPU recomendadas: Blackwell con 16 GB o más para NVFP4 (el autor cita RTX 5060 Ti 16 GB); H100, B200 o L40S para FP8.
- Consumer GPU: sí, en GPUs Blackwell de 16 GB o más con la cuantización NVFP4 y el runtime Basalt v0.7.3; también mediante GGUF Q4_K_M, IQ4_XS o IQ3_XXS en `llama-server`.
- Opciones de despliegue: vLLM y SGLang (FP8), llama.cpp b13145 (GGUF), MLX en Apple Silicon (36–64 GB de RAM) y el runtime Basalt v0.7.3 con NVFP4 + MTP 1207 + DFlash 2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber (este) | 35B totales / ~3B activos | no disponible | SecBench EN 78–83%, Rook-SecOps 96,1% | MIT | Hugging Face, variantes BF16/FP8/NVFP4/GGUF/MLX |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B / ~3B | no disponible | no disponible | no disponible | Hugging Face (GGUF) |
| Qwen4-35B-A3B-Cyber-FP8 (misma familia) | 35B / ~3B | no disponible | mismas métricas held-out | MIT | Hugging Face |
| Cyber-Mini-9B (misma familia) | 9,4B | no disponible | no disponible | MIT | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados externamente; el campo `verified` es `false` en el model-index.
- El alcance del recuento de parámetros está sin verificar; no debe inferirse el tamaño real de los pesos ni la VRAM a partir del ID del modelo.
- Idiomas soportados limitados a inglés y ruso; el rendimiento en castellano no está evaluado.
- La longitud de contexto no está especificada en la información disponible.
- Riesgo de alucinación en la generación de reglas YARA o Sigma: deben validarse siempre con `yara-python` u otras herramientas antes de desplegarlas en producción.
- El modelo deriva de una variante "Uncensored", lo que puede implicar menor alineación en dominios sensibles y requiere supervisión en entornos productivos.
- Aunque la licencia es MIT, el modelo base y los conjuntos de datos de entrenamiento pueden tener condiciones adicionales que conviene revisar antes de uso comercial.
- El tamaño del repositorio (257 GB) y las variantes FP8/NVFP4 exigen hardware específico; no es desplegable en GPUs consumer convencionales sin cuantización GGUF o MLX.

## Enlaces

- Hugging Face: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante MLX: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Benchmarks del autor: ./eval/BENCHMARKS.md (referenciado en la model card)
- Licencia: ./LICENSE-MIT (referenciado en la model card)
