# rezraf/qwen4-35b-cyber-bf16

## Resumen

Qwen4-35B-A3B-Cyber (v3) es un ajuste fino (finetune) de tipo MoE orientado a ciberseguridad defensiva, AppSec y operaciones de blue team (YARA, Sigma, triaje SOC), desarrollado por el usuario rezraf sobre el modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF, a su vez derivado de la familia Qwen4. El modelo se publica en formato BF16 con safetensors y se distribuye con licencia MIT, lo que permite uso comercial sin restricciones adicionales conocidas.

El modelo resuelve la necesidad de un asistente especializado en tareas de seguridad que combine conocimiento de dominio (SecBench EN), clasificación de alertas SOC (Rook-SecOps) y generación de código Python ejecutable en contexto AppSec, además de capacidades agenticas y de tool-use heredadas del entrenamiento con trazas de Fable-5. Su relevancia actual radica en que ofrece un rendimiento declarado en tareas de seguridad (hasta 96,1 % en triaje SOC y 83 % en SecBench EN en cuantización Q4_K_M) sobre una arquitectura MoE con aproximadamente 35B parámetros totales y 3B activos, lo que facilita el despliegue en hardware relativamente modesto.

El modelo se publica como parte de una familia de builds (NVFP4 para Blackwell, FP8 para datacenter, MLX para Apple Silicon, GGUF para llama.cpp, REAP-192 y Cyber-Mini-9B), todas compartiendo la misma metodología de entrenamiento con Gated DeltaNet congelada y evaluación estrictamente held-out. Los datos de contexto y de cuantizaciones disponibles son limitados en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas recurrentes Gated DeltaNet (linear_attn) y proyecciones QSA self_attn; incluye tensor MTP 1207 |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); familia: NVFP4 (Basalt v0.7.3), FP8_DYNAMIC, MLX 4-bit, GGUF (Q4_K_M, IQ4_XS, IQ3_XXS), REAP-192 |
| Idiomas soportados | en, ru |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16); también GGUF, MLX, FP8 en repos hermanos |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de la familia Qwen4 con 30 capas recurrentes `linear_attn` (Gated DeltaNet) que permanecen congeladas bit a bit durante el ajuste. El entrenamiento aplica LoRA únicamente sobre 160 proyecciones no recurrentes (10 QSA `self_attn` y 40 `shared_expert` MLPs), seguido de 80 pasos de Dr. GRPO + Swift con anclaje KL (0,001–0,005) a un adaptador SFT de referencia congelado. Se integró un parche MTP "1207" sobre 31 tensores `mtp.*`, verificando que los 1.207 tensores no-MTP permaneciesen idénticos bit a bit antes de SFT/RLVR.

Los datos de entrenamiento incluyen 1.433 trayectorias deduplicadas de Fable-5 (863 de coding/debugging y 570 de tool-use multi-paso) procedentes de DSFFGFG456/fable-5-coding-and-debugging-traces, con 682 artefactos de reintento y 5.863 trazas con bucles o infladas eliminadas mediante `Qwen4ChatEncoder` (máximo 3.066 ≤ 3.072 tokens, sin truncamiento). El conjunto de datasets declarados abarca también nuhmanpk/rook-secops-decisions, nvidia/OpenCodeReasoning, open-r1/OpenR1-Math-220k, Archangel-system/glaive-function-calling-v2-openai-native, HuggingFaceTB/smoltalk y secbench-hf/SecBench. La recompensa RLVR se centra en Python ejecutable, `yara-python`, Sigma YAML, Rook-SecOps y concisión en modo `high`-effort.

## Capacidades

- Generación de texto y razonamiento técnico especializado en ciberseguridad defensiva.
- Conocimiento de dominio en seguridad (SecBench EN) y triaje de alertas SOC/SecOps.
- Generación de código Python ejecutable para tareas AppSec.
- Producción de reglas YARA y Sigma YAML.
- Tool calling / function calling (entrenado con glaive-function-calling-v2-openai-native).
- Razonamiento multi-paso y uso de agentes (trayectorias Fable-5 de tool-use).
- Capacidades image-text-to-text (pipeline declarado), aunque no se detallan en la información disponible.
- Soporte multilingüe limitado a inglés y ruso.
- Modo de esfuerzo `high` con recompensas de concisión.
- Mecanismo anti-bucle declarado (0 bucles reales en BF16 y GGUF en vivo).

## Casos de uso

- Triaje de alertas SOC: el modelo clasifica alertas de seguridad con un 96,1 % de precisión declarada en el split held-out de Rook-SecOps, adecuado para enrutar incidentes en pipelines de SecOps.
- Generación de reglas de detección: produce reglas YARA y Sigma YAML para detección de amenazas, aprovechando el entrenamiento específico en estos formatos.
- Revisión de código AppSec: genera y corrige código Python con un pass@1 del 83,3 % en el conjunto held-out v3, útil en pipelines de CI/CD para análisis de seguridad automatizado.
- Asistente de operaciones blue team: conversaciones multi-turno con tool calling para consultar sistemas, ejecutar comprobaciones y documentar hallazgos.
- Respuesta a incidentes con razonamiento multi-paso: las trayectorias de tool-use de Fable-5 permiten encadenar acciones de investigación y contención.
- Análisis de logs de seguridad: mejora declarada de 5,6 % a 36,1 % en SecLog-Bench (6,5× respecto al base), aplicable a clasificación y resumen de logs.
- Despliegue en hardware modesto: las variantes GGUF (Q4_K_M, IQ4_XS, IQ3_XXS) y MLX 4-bit permiten ejecución en GPUs de consumo y Apple Silicon para entornos de desarrollo o SOC de pequeña escala.
- Evaluación de conocimiento en seguridad: uso como componente de respuesta a preguntas técnicas con 78 % (BF16) / 83 % (Q4_K_M) en SecBench EN.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Tarea | Dataset / split | Metrica | Valor |
|---|---|---|---|
| Conocimiento en ciberseguridad | SecBench EN, held_out_200 | Accuracy (BF16 Log-Prob) | 78,0 % |
| Conocimiento en ciberseguridad | SecBench EN, held_out_200 | Accuracy (Q4_K_M, llama-server en vivo) | 83,0 % |
| Triaje SOC / SecOps | Rook-SecOps, held_out_77 | Accuracy (BF16) | 96,1 % |
| Python AppSec ejecutable | Suite legacy 12 | pass@1 | 91,7 % |
| Python AppSec ejecutable | Suite v3 held-out 12 | pass@1 | 83,3 % |

Mejoras declaradas respecto al modelo base: Rook-SecOps de 81,8 % a 96,1 % (+14,3 puntos) y SecLog-Bench de 5,6 % a 36,1 % (6,5×). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repo BF16 ocupa 257,0 GB, y la variante NVFP4 se declara en 32,02 GiB.
- GPU recomendadas: Blackwell con 16 GB o más para la build NVFP4; H100, B200 o L40S para la variante FP8 (74,77 GiB); Apple Silicon con 36–64 GB de RAM para MLX 4-bit.
- GPU de consumo: la build NVFP4 apunta a RTX 5060 Ti de 16 GB; las variantes GGUF (Q4_K_M, IQ4_XS, IQ3_XXS) y REAP-192 (-25 % MoE) están orientadas a hardware más limitado.
- Opciones de despliegue: vLLM y SGLang (variante FP8), llama.cpp b13145 (GGUF), MLX (Apple Silicon), Basalt v0.7.3 con NVFP4 + MTP 1207 + DFlash 2.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber v3 (BF16) | 35B totales / 3B activos | no disponible | SecBench EN 78 % BF16 / 83 % Q4; Rook-SecOps 96,1 %; AppSec pass@1 83,3 % | MIT | Hugging Face (rezraf) |
| Qwen4-35B-A3B-Cyber-FP8 | 35B / 3B | no disponible | no disponible | MIT (familia) | Hugging Face (rezraf) |
| Qwen4-35B-A3B-Cyber-MLX-4bit | 35B / 3B | no disponible | no disponible | MIT (familia) | Hugging Face (rezraf) |
| Cyber-Mini-9B | 9,4B | no disponible | no disponible | MIT | Hugging Face (rezraf) |
| AtomicChat/Qwen4-35B-A3B-Uncensored (base) | 35B / 3B | no disponible | Rook-SecOps 81,8 % (referencia base) | no disponible | Hugging Face |

No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y marcados como no verificados; deben tratarse como indicativos.
- La especialización en seguridad defensiva puede reducir el rendimiento en tareas generales fuera de dominio; no se reportan métricas generales.
- Riesgo de alucinación inherente a modelos de lenguaje, especialmente en generación de reglas YARA/Sigma y código; conviene validar salidas antes de producción.
- El contexto máximo no está documentado; las trazas de entrenamiento se limitaron a 3.072 tokens, pero la ventana de inferencia real no se especifica.
- Soporte multilingüe limitado a inglés y ruso; el español no está declarado.
- La licencia MIT permite uso comercial, pero el modelo base (AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF) tiene licencia no especificada en la información disponible; conviene verificar la cadena de licencias antes de uso comercial.
- El repo BF16 ocupa 257 GB, lo que exige hardware de gran capacidad; las variantes cuantizadas reducen requisitos pero pueden alterar el rendimiento.
- El número de parámetros (35B/3B) procede del nombre del modelo y no de un recuento verificado.
- El pipeline declarado es image-text-to-text, pero no se documentan capacidades de visión en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rezraf/qwen4-35B-A3B-Cyber-bf16
- Repo principal de la familia: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante MLX 4-bit: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Datasets declarados: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces, https://huggingface.co/datasets/nuhmanpk/rook-secops-decisions, https://huggingface.co/datasets/nvidia/OpenCodeReasoning, https://huggingface.co/datasets/open-r1/OpenR1-Math-220k, https://huggingface.co/datasets/Archangel-system/glaive-function-calling-v2-openai-native, https://huggingface.co/datasets/HuggingFaceTB/smoltalk, https://huggingface.co/datasets/secbench-hf/SecBench
- Benchmarks del autor: ./eval/BENCHMARKS.md (relativo al repo)
