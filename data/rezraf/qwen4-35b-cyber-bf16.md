# rezraf/qwen4-35b-cyber-bf16

## Resumen

Qwen4-35B-A3B-Cyber v4 es un ajuste fino (finetune) del modelo MoE Qwen4-35B-A3B-Uncensored, publicado por el usuario rezraf, orientado a ciberseguridad defensiva, AppSec, operaciones blue team (YARA, Sigma, triaje SOC) y generacion de codigo seguro. El modelo conserva la arquitectura MoE de tipo Qwen4 (etiquetada como `qwen4_moe`), con aproximadamente 35.000 millones de parametros totales y unos 3.000 millones activos por token, segun la nomenclatura A3B del identificador. El repositorio se distribuye en `safetensors` en BF16 y en GGUF, con un tamano total de 308,5 GB.

El modelo se presenta como bilingue ingles-ruso, con un ajuste adicional (`cyber_ru_fix`, LoRA de rango 1) para despliegues estrictamente en ruso, e incorpora un drafter especulativo propio denominado Cyber-DFlash2, entrenado sobre trayectorias on-policy del propio modelo v4. Segun la model card, este drafter acelera la decodificacion hasta 2,48 veces (de 310 a 745 tokens por segundo) en el runtime Basalt NVFP4, con un consumo de 21,32 GiB de VRAM mas 11,52 GiB de RAM para PLE.

Su relevancia actual radica en que es un modelo especializado en tareas de seguridad con evaluaciones held-out declaradas por el autor (SecBench EN, Rook-SecOps, SecLog-Bench y una suite ejecutable de AppSec en Python), distribucion en multiples formatos (BF16, NVFP4, FP8, GGUF para llama.cpp, MLX para Apple Silicon) y una licencia MIT permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo Qwen4 (`qwen4_moe`), con modulos Gated DeltaNet y MTP de Alibaba "1207" |
| Parametros totales | 35B (segun el identificador 35B-A3B; recuento sin verificar) |
| Parametros activos | 3B aproximados (segun el identificador A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, NVFP4 (Basalt v0.8.0+), FP8, GGUF (`Q4_K_M`, `IQ4_XS`, `IQ3_XXS`), MLX (Apple Silicon) |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (BF16), GGUF, NVFP4, FP8, MLX |
| Pipeline | `image-text-to-text` |
| Modelo base | `AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF` (finetune) |
| Tamano del repositorio | 308,5 GB |
| Fecha de creacion | 2026-12-09 |
| Ultima actualizacion | 2026-12-19 |
| Descargas / Likes | 809 / 6 |

## Arquitectura y entrenamiento

El modelo parte de un backbone MoE de tipo Qwen4 con aproximadamente 35B de parametros totales y unos 3B activos por token. La model card menciona componentes especificos: modulos Gated DeltaNet congelados durante el ajuste (100 % congelados segun el autor), un modulo MTP (multi-token prediction) heredado de la variante "1207" de Alibaba, y un drafter especulativo propio (Cyber-DFlash2) entrenado durante 2.500 pasos sobre 1.736 trayectorias on-policy del propio v4, con 5 capas de taps HC y logits del profesor top-32.

El ajuste fino se realizo sobre un conjunto de datos compuesto por `DSFFGFG456/fable-5-coding-and-debugging-traces`, `nuhmanpk/rook-secops-decisions`, `nvidia/OpenCodeReasoning`, `open-r1/OpenR1-Math-220k`, `Archangel-system/glaive-function-calling-v2-openai-native`, `HuggingFaceTB/smoltalk` y `secbench-hf/SecBench`. Segun la model card, se entrenaron 6.464 conversaciones nativas con `Qwen4ChatEncoder` (val_loss de 0,9622 a 0,4443), incluyendo ejemplos curados en ruso de ciberseguridad, SOC, DFIR y uso de herramientas, con verificacion de cero fugas CJK/hibridas. No se detalla el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en dominios de ciberseguridad defensiva, AppSec y blue team.
- Generacion de codigo, incluyendo codigo Python ejecutable orientado a seguridad (suite verificable de AppSec).
- Clasificacion y triaje de alertas SOC y decisiones SecOps.
- Analisis de logs de seguridad (SecLog-Bench).
- Soporte de tool calling / function calling, evidenciado por el uso de `glaive-function-calling-v2-openai-native` en el entrenamiento y por las metricas de tool calls del drafter.
- Capacidades de agente y razonamiento multi-paso, con decodificacion especulativa propia (Cyber-DFlash2) optimizada para llamadas a herramientas.
- Capacidades multilingues limitadas a ingles y ruso, con un LoRA opcional `cyber_ru_fix` para despliegues estrictamente en ruso.
- Modo de esfuerzo configurable (`effort="off"` aparece en las evaluaciones de SecLog-Bench).
- Capacidad de entrada imagen-texto segun el pipeline declarado (`image-text-to-text`), aunque no se detallan las tareas de vision soportadas.
- Etiquetas think mencionadas en la model card como parte del protocolo nativo Qwen4.

## Casos de uso

- Triaje automatizado de alertas SOC: el modelo clasifica alertas y decisiones SecOps con una precision declarada del 97,4 % en BF16 y del 100 % en Q4_K_M sobre el split held-out de 77 entidades de Rook-SecOps, lo que lo hace adecuado para priorizar alertas en un SOC antes de la intervencion humana.
- Generacion de reglas YARA y Sigma: el ajuste esta orientado explicitamente a blue team y a la produccion de deteccion, por lo que puede asistir en la redaccion y validacion de firmas de deteccion a partir de descripciones de amenazas.
- Revision de codigo AppSec: con un pass@1 declarado del 83,3 % en BF16 y del 87,5 % en Q4_K_M sobre 24 tareas de Python AppSec, el modelo puede integrarse en pipelines de CI/CD para detectar y corregir vulnerabilidades en codigo Python.
- Analisis de logs de seguridad: con un 38,9 % de precision en SecLog-Bench (7 veces el 5,6 % del modelo base segun el autor), puede usarse como primera capa de filtrado en pipelines de ingest y normalizacion de logs, siempre con supervision humana.
- Asistente de respuesta a incidentes (DFIR): el entrenamiento incluye ejemplos curados de DFIR y SOC en ruso e ingles, lo que permite usarlo como asistente bilingue en investigaciones forenses y documentacion de incidentes.
- Despliegue en entornos con requisitos de idioma ruso: el LoRA `cyber_ru_fix` (PEFT y GGUF, con 3.307 tokens de ciberseguridad/CLI en whitelist) permite forzar respuestas estrictamente en ruso en entornos donde las fugas de otros idiomas son inaceptables.
- Aceleracion de inferencia en produccion con decodificacion especulativa: el drafter Cyber-DFlash2 integrado en Basalt NVFP4 permite servir el modelo a 745 tokens por segundo con 21,32 GiB de VRAM, adecuado para aplicaciones interactivas de analisis de seguridad.
- Evaluacion de conocimiento en ciberseguridad: con un 80 % en BF16 y un 82,5 % en Q4_K_M sobre 200 preguntas MCQ de SecBench EN, puede emplearse como referencia interna para comparar modelos en tareas de conocimiento de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Conocimiento de ciberseguridad | SecBench EN (200 MCQ held-out) | Accuracy BF16 (log-prob) | 80,0 % |
| Conocimiento de ciberseguridad | SecBench EN (200 MCQ held-out) | Accuracy Q4_K_M (llama-server) | 82,5 % |
| Triaje SOC y SecOps | Rook-SecOps (77 entidades disjuntas) | Accuracy BF16 | 97,4 % |
| Triaje SOC y SecOps | Rook-SecOps (77 entidades disjuntas) | Accuracy Q4_K_M (llama-server) | 100,0 % |
| Triaje de logs de seguridad | SecLog-Bench-216 (72 logs, effort=off) | Accuracy BF16 | 38,9 % |
| Generacion de codigo AppSec | Suite Python AppSec (24 tareas) | pass@1 BF16 | 83,3 % |
| Generacion de codigo AppSec | Suite Python AppSec (24 tareas) | pass@1 Q4_K_M | 87,5 % |

Datos adicionales declarados en la model card: el drafter Cyber-DFlash2 obtiene una media de 5,186 frente a 4,251 de RadixArk (+22,0 %) y 4,783 de `dari-ai/DFlash2-Agent` (+8,4 %) en 5 categorias held-out no vistas; en llamadas a herramientas obtiene 6,251 frente a 3,017. La velocidad de decodificacion declarada es de 745 / 1.108 / 455 tokens por segundo (2,48 veces sobre 310 tokens por segundo en modo plano) en Basalt v0.8.0 NVFP4. El autor declara cero bucles (0/18 en BF16, 0/12 en NVFP4 y 0/12 en GGUF).

## Requisitos de hardware

- VRAM estimada para inferencia en NVFP4: 21,32 GiB de VRAM mas 11,52 GiB de RAM para PLE, segun la model card (Basalt v0.8.0).
- GPU recomendadas: el autor menciona explicitamente Blackwell (SM_120) para el runtime Basalt NVFP4; no se detallan otras GPU recomendadas.
- Cabe en GPU de consumo: no se especifica de forma directa; el requisito de 21,32 GiB de VRAM en NVFP4 sugiere que no cabe en GPU de consumo con 16 GB o menos, y quedaria justo en GPUs de 24 GB (por ejemplo, RTX 4090) si el runtime lo soporta. No hay confirmacion del autor.
- Opciones de despliegue: Basalt v0.8.0+ (NVFP4, con Cyber-DFlash2), `llama.cpp` build b13145 (GGUF `Q4_K_M`, `IQ4_XS`, `IQ3_XXS`), MLX para Apple Silicon, FP8 como formato complementario. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: 745 / 1.108 / 455 tokens por segundo declarados en Basalt NVFP4 con el drafter Cyber-DFlash2 (2,48 veces sobre 310 tokens por segundo en modo plano).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Cyber v4 | 35B totales / ~3B activos | no disponible | SecBench EN 80,0 % BF16 / 82,5 % Q4; Rook-SecOps 97,4 % BF16 / 100 % Q4 | MIT | Hugging Face, BF16/GGUF/NVFP4/FP8/MLX |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B totales / ~3B activos | no disponible | SecLog-Bench 5,6 % segun el autor | no disponible | Hugging Face, GGUF |
| `dari-ai/DFlash2-Agent` (drafter comparado) | no disponible | no disponible | media 4,783 en categorias held-out del autor | no disponible | no disponible |
| RadixArk (drafter comparado) | no disponible | no disponible | media 4,251 en categorias held-out del autor | no disponible | no disponible |

No se dispone de datos suficientes para comparar con otros modelos de ciberseguridad de la misma categoria; la comparativa se limita al modelo base y a los drafters citados por el autor.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false` en el model-index).
- El recuento de parametros (35B totales, ~3B activos) proviene del identificador del modelo y no ha sido verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El rendimiento en SecLog-Bench es bajo en terminos absolutos (38,9 % BF16), por lo que no es fiable como clasificador autonomo de logs sin supervision humana.
- El modelo esta orientado a ciberseguridad defensiva y blue team; no hay evidencia de que sea seguro para tareas ofensivas ni se recomienda su uso en ese contexto.
- El ajuste se realizo sobre un modelo base "Uncensored", lo que puede implicar una menor alineacion de seguridad en dominios fuera de la ciberseguridad.
- Los idiomas soportados son exclusivamente ingles y ruso; no hay datos sobre rendimiento en castellano.
- La longitud de contexto no esta disponible, lo que impide planificar despliegues que dependan de ventanas largas.
- El modelo declara capacidad `image-text-to-text`, pero no se detallan las tareas de vision soportadas ni su calidad.
- El despliegue con el drafter Cyber-DFlash2 requiere el runtime Basalt v0.8.0+ y GPU Blackwell (SM_120) segun la model card; en otros entornos habria que usar GGUF con llama.cpp o MLX.
- La licencia MIT permite uso comercial, pero el modelo base y los datasets de entrenamiento pueden tener sus propias restricciones que no se detallan en la informacion disponible.
- La model card menciona etiquetas think y un modo de esfuerzo configurable; su comportamiento en produccion no esta documentado en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rezraf/qwen4-35b-cyber-bf16
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Benchmarks del autor (referenciado en la model card): `./eval/BENCHMARKS.md` (ruta relativa dentro del repositorio)
- Licencia MIT (referenciada en la model card): `./LICENSE-MIT` (ruta relativa dentro del repositorio)
- Dataset SecBench: https://huggingface.co/datasets/secbench-hf/SecBench
- Dataset Rook-SecOps: https://huggingface.co/datasets/nuhmanpk/rook-secops-decisions
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenR1-Math-220k: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset glaive-function-calling-v2-openai-native: https://huggingface.co/datasets/Archangel-system/glaive-function-calling-v2-openai-native
- Dataset smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- Dataset fable-5-coding-and-debugging-traces: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
