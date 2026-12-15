# rezraf/Cyber-Mini-9B

## Resumen

Cyber-Mini-9B es un modelo de 9.409.813.744 parametros (9,41B densos) especializado en ciberseguridad, AppSec y operaciones de blue team, desarrollado por el usuario rezraf como un fine-tune del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B. Su proposito es ofrecer un asistente de ciberseguridad y programacion capaz de ejecutarse en hardware modesto (portatiles con 8-16 GB de RAM, GPU de 8 GB) sin necesidad de infraestructura de datacenter, manteniendo una licencia MIT permisiva.

El modelo se presenta como un companion de 9,4B densos con arquitectura Qwen3_5ForConditionalGeneration y capacidad image-text-to-text (multimodal), orientado a tareas de triaje de alertas SOC, conocimiento de ciberseguridad, generacion de reglas YARA/Sigma y programacion segura. La model card destaca mejoras sustanciales sobre el modelo base en benchmarks estrictamente held-out, incluyendo un incremento de +4,0% en SecBench EN y de 88,3% a 93,5% en Rook-SecOps.

Su relevancia actual radica en la combinacion de tamano compacto (9,4B), licencia MIT sin restricciones comerciales, y exportaciones listas para usar en formatos MLX 4-bit (5,57 GiB) y GGUF Q5_K_M (6,70 GiB), lo que lo hace desplegable en Apple Silicon, GPU consumer y CPU via llama.cpp, Ollama o LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer hibrido con 24 capas recurrentes Gated DeltaNet `linear_attn` + 8 capas de atencion completa `self_attn`) |
| Parametros totales | 9.409.813.744 (9,41B densos) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q5_K_M (GGUF, 6,70 GiB con GDN+Attn-Q8), Q8_0 (GGUF, 8,87 GiB), MLX 4-bit (5,57 GiB) |
| Idiomas soportados | Ingles (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte del checkpoint XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B y emplea una arquitectura hibrida Qwen3_5ForConditionalGeneration que combina 24 capas recurrentes Gated DeltaNet (denominadas `linear_attn`) con 8 capas de atencion completa (`self_attn`) y 32 capas densas MLP. Segun la model card, durante el fine-tune se congelaron al 100% las 24 capas recurrentes Gated DeltaNet como salvaguarda arquitectonica, y se aplico LoRA (rango 32, 128 proyecciones) unicamente sobre las 8 capas de atencion completa y las 32 capas MLP densas. La perdida de validacion paso de 1,1558 a 0,4727.

El entrenamiento utilizo un conjunto de datasets orientados a ciberseguridad, programacion, matematicas y function calling: DSFFGFG456/fable-5-coding-and-debugging-traces, nuhmanpk/rook-secops-decisions, nvidia/OpenCodeReasoning, open-r1/OpenR1-Math-220k, Archangel-system/glaive-function-calling-v2-openai-native, HuggingFaceTB/smoltalk y secbench-hf/SecBench. La model card no detalla el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica destacada es la metodologia "Frozen-GDN" para estabilizar el entrenamiento y eliminar bucles de generacion, con resultados declarados de 0/18 loops en el gate anti-loop multi-seed (frente a 7/12 en el modelo base).

## Capacidades

- Generacion de texto conversacional en ingles y ruso.
- Razonamiento y conocimiento especializado en ciberseguridad (SecBench EN, 80,5% de acierto en 200 preguntas held-out).
- Clasificacion y triaje de alertas SOC y decisiones SecOps (93,5% BF16 / 94,8% Q5_K_M en Rook-SecOps).
- Programacion y depuracion (Python AppSec, coding traces).
- Generacion de reglas YARA y Sigma para deteccion de amenazas (resultados modestos: YARA 3/6, Sigma 1-2/6 en held-out).
- Soporte de function calling / tool calling (entrenado con glaive-function-calling-v2-openai-native).
- Capacidad multimodal image-text-to-text (pipeline declarado en el Hub).
- Razonamiento matematico (entrenado con OpenR1-Math-220k).
- Estabilidad anti-loop mejorada mediante la metodologia Frozen-GDN (0/18 loops declarados).

## Casos de uso

- Triaje de alertas SOC: el modelo clasifica alertas de seguridad y decide acciones de SecOps con un 93,5-94,8% de acierto en entidades held-out, adecuado para pre-filtrar colas de alertas antes de escalar a analistas humanos.
- Asistente de conocimiento en ciberseguridad: responde preguntas tecnicas tipo test o abiertas sobre conceptos de seguridad con un 80,5% en SecBench EN, util como apoyo formativo o consulta rapida para equipos de AppSec.
- Generacion de reglas de deteccion: produce borradores de reglas YARA y Sigma para pipelines de deteccion, aunque con rendimiento limitado (3/6 y 1-2/6) que requiere revision humana.
- Revision de codigo seguro: al estar entrenado con trazas de codigo y depuracion (fable-5-coding-and-debugging-traces, OpenCodeReasoning), puede asistir en revisiones de seguridad de codigo Python y sugerir correcciones.
- Despliegue en portatiles y equipos de campo: gracias a las exportaciones MLX 4-bit (5,57 GiB) y GGUF Q5_K_M (6,70 GiB), puede ejecutarse en MacBook Air de 8-16 GB o GPU de 8 GB para analisis de seguridad offline sin conexion a la nube.
- Integracion en agentes con tool calling: el entrenamiento con glaive-function-calling-v2 permite integrarlo en flujos agenticos que invocan herramientas de escaneo o consulta de vulnerabilidades.
- Analisis multimodal de capturas: el pipeline image-text-to-text permite procesar imagenes junto con texto, por ejemplo capturas de paneles de alertas o diagramas de red.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Dataset / Split | Metrica | Valor |
|---|---|---|---|
| Cybersecurity Knowledge | SecBench EN (200 Strictly Held-Out MCQs) | Accuracy (BF16 & Q5_K_M) | 80,5% |
| SOC Alert & SecOps Triage | Rook-SecOps Held-Out (77 Disjoint Entities) | Accuracy (BF16) | 93,5% |
| SOC Alert & SecOps Triage | Rook-SecOps Held-Out (77 Disjoint Entities) | Accuracy (Q5_K_M Live) | 94,8% |

La model card menciona adicionalmente, sin incluir en el model-index: Multi-Seed Anti-Loop Gate 17/18 (94,4%, 0/18 loops) frente a 7/12 (58,3%) del base; Python AppSec (Legacy 12) 7/12 en BF16 y 9/12 en Q5_K_M (frente a 4/12 del base); YARA held-out 3/6 (frente a 2/6); Sigma held-out 1/6 en BF16 y 2/6 en Q5_K_M (frente a 0/6).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,57 GiB en MLX 4-bit, 6,70 GiB en GGUF Q5_K_M (GDN+Attn-Q8), 8,87 GiB en GGUF Q8_0, y en torno a 18,8 GiB en BF16 (tamano del repo).
- GPU recomendadas: cualquier GPU consumer de 8 GB o superior para cuantizaciones Q5_K_M/MLX 4-bit; GPU de 16 GB o mas para Q8_0; A100/H100 no son necesarias dado el tamano compacto.
- Cabe en consumer GPU: si, en GPU de 8 GB (RTX 3060/4060, RTX 3070/4070) con cuantizacion Q5_K_M o MLX 4-bit; tambien en Apple Silicon de 8-16 GB de RAM unificada.
- Opciones de despliegue: llama.cpp, Ollama (incluye Modelfile), LM Studio, mlx-vlm (Apple Silicon), transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Mini-9B | 9,41B densos | no disponible | SecBench EN 80,5%; Rook-SecOps 93,5% | MIT | Hugging Face (safetensors, GGUF, MLX) |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B (base) | 9,41B densos | no disponible | SecBench EN 76,5%; Rook-SecOps 88,3%; Anti-Loop 7/12 | no disponible en la informacion | Hugging Face |
| rezraf/Qwen4-35B-A3B-Cyber | 35B MoE (A3B) | no disponible | SecBench EN 78,0% BF16 / 83,0% Q4; Rook 96,1% | no disponible en la informacion | Hugging Face (BF16, FP8, NVFP4, GGUF, MLX) |

La comparativa directa con modelos de la misma categoria (9-10B especializados en ciberseguridad) no esta disponible en la informacion proporcionada. Frente a su modelo base, Cyber-Mini-9B mejora en todos los benchmarks declarados; frente a la variante de 35B MoE de la misma familia, ofrece menor rendimiento absoluto pero un footprint mucho menor (9,4B densos frente a 35B MoE) y licencia MIT explicita.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (campo `verified: false` en el model-index).
- Rendimiento limitado en generacion de reglas YARA (3/6) y Sigma (1-2/6) en held-out, insuficiente para uso autonomo sin revision humana.
- Soporte de idiomas restringido a ingles y ruso; no se declara soporte de castellano.
- Longitud de contexto no disponible en la informacion proporcionada, lo que impide evaluar su idoneidad para conversaciones o documentos largos.
- Riesgo de alucinacion inherente a modelos de 9B, especialmente en dominios tecnicos especializados; se recomienda validacion en tareas de seguridad criticas.
- Aunque la licencia es MIT, el modelo base (MiMo-V2.6-Distill-Qwen-9B) puede tener condiciones propias que conviene revisar antes de uso comercial.
- La model card no detalla composicion completa del dataset de entrenamiento ni posibles sesgos; al estar entrenado con datos de ciberseguridad ofensiva/defensiva, podria reproducir sesgos de esos corpus.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion comunitaria ni validacion externa.

## Enlaces

- Hugging Face (modelo principal): https://huggingface.co/rezraf/Cyber-Mini-9B
- Exportacion MLX 4-bit: https://huggingface.co/rezraf/Cyber-Mini-9B-MLX-4bit
- Exportacion GGUF: https://huggingface.co/rezraf/Cyber-Mini-9B-GGUF
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Variante 35B MoE de la familia: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber
- Variante FP8: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-FP8
- Variante MLX 4-bit 35B: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-MLX-4bit
- Variante GGUF 35B: https://huggingface.co/rezraf/Qwen4-35B-A3B-Cyber-GGUF
- Variante REAP192 MLX: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-MLX-4bit
- Variante REAP192 GGUF: https://huggingface.co/rezraf/Qwen4-REAP192-Cyber-GGUF
