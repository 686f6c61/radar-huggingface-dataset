# zenlm/zen7

## Resumen

Zen 7 (`zenlm/zen7`) es la cabecera canónica de la familia Zen 7.0 (`v2g`) de Zen LM, un modelo de lenguaje sparse Mixture-of-Experts de 35.000 millones de parámetros totales y 3.000 millones activos por token. Lo desarrollan Hanzo AI, Inc. (San Francisco) y la fundación Zoo Labs Foundation, con Antje Worring como CEO y Zach Kelling como CTO fundador.

El problema que resuelve es el despliegue de un MoE grande en memoria unificada: el repositorio publica pesos ejecutables en formato MLX 4-bit cuantizados directamente desde el máster canónico BF16 de 16 bits con la capa PLE de nivel 2 intacta. Además, el repositorio actúa como índice central de todas las variantes de precisión (BF16, NVFP4, GGUF, MLX 2/4/6/8-bit), especialistas (Coder, Cyber) y ediciones compactas (Mini ternario).

Es relevante ahora porque el modelo presume de cualificación formal mediante el estándar HIP-0311 (`SEI v1.0`) y ofrece una matriz completa de pesos ejecutables para Apple Silicon y GPUs, con una licencia Apache 2.0 permisiva para uso comercial. La familia se apoya en un backbone MoE compartido entre Base, Coder y Cyber, lo que permite cambiar de SKU en caliente en menos de 150 ms sin duplicar la RAM de expertos enrutados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse hybrid Mixture-of-Experts (`qwen4_moe` como tag de arquitectura) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (repositorio por defecto), BF16 16-bit, NVFP4, GGUF (incl. ternario `PTQ1_0` y `PQ2_0`, AFQ-2 2-bit), MLX 2/4/6/8-bit |
| Idiomas soportados | en, zh, multilingual (declarado en metadata) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) y GGUF |
| Libreria | MLX (`mlx-lm`) |
| Capacidad de cuantizacion | 4-bit en el repo por defecto; familia completa de 2 a 16 bits |

## Arquitectura y entrenamiento

Zen 7.0 (`v2g`) es un Mixture-of-Experts disperso híbrido con 35.000 millones de parámetros totales y 3.000 millones activos. Incluye una capa denominada PLE de nivel 2 que se conserva intacta en la cuantización MLX 4-bit publicada en este repositorio. Los tags del repositorio indican arquitectura `qwen4_moe`, es decir, un backbone MoE con enrutado disperso tipo Qwen. El modelo soporta un modo de pensamiento en cadena (etiquetas think), aunque la model card no detalla su mecanismo interno.

El entrenamiento se basa en másteres canónicos de 16 bits BF16 sobre un backbone MoE compartido entre Base, Coder y Cyber, con `0 GiB` de RAM duplicada para expertos enrutados y cambios de SKU en caliente en menos de 150 ms. La model card menciona "Trust-Region Specialist Surgery" como técnica de especialización documentada en el informe técnico HIP-0311, y una cualificación formal con 12 puertas. No se detallan número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO. Existe una cuantización ternaria (`{-1,0,+1}*d`, 1,75 bpw) y una versión de 2-bit con AFQ-2 que reporta `rel_rmse=0.3324` en expertos enrutados.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento matemático y de ciencias: la versión Base reporta 90,0% en AIME 2025 y 84,3% en GPQA Diamond.
- Generación de código: edición Coder reporta 92,5% en HumanEval.
- Capacidades multilingües en inglés, chino y otros idiomas.
- Modo de pensamiento en cadena (etiquetas think) por defecto en el modelo.
- Soporte de tool calling / function calling vía los 19 herramientas MCP canónicas de Hanzo (HIP-0300) en la edición Coder/Cyber.
- Modo agente y razonamiento multi-paso.
- Especialización en ciberseguridad (edición Cyber): 30/30 en casos benignos dual-use y 22/22 en rechazo de daño grave.
- Cuantización ternaria y de 2 bits que conserva la capa PLE en host-RAM (0 GiB de VRAM para la PLE).

## Casos de uso

- Asistencia en ingeniería y diseño: la métrica de Engineering Design (17,27/20 en MLX 4-bit, 18,71/20 en versión evo) y el modo de razonamiento lo hacen adecuado para consultas técnicas con justificación paso a paso.
- Resolución de problemas matemáticos y científicos: con 90% en AIME 2025 y 84,3% en GPQA Diamond en la edición Base, sirve para pipelines de verificación numérica y física en investigación.
- Generación de código en producción: la edición Coder alcanza 92,5% en HumanEval y 95% en GSM8K, con soporte de MCP para integrarse en sistemas con herramientas externas.
- Agentes con tool calling: los 19 herramientas MCP canónicas (HIP-0300) y el razonamiento multi-paso permiten encadenar llamadas a APIs y funciones de forma autónoma.
- Análisis de seguridad y evaluación dual-use: la edición Cyber, con 30/30 en casos benignos y 22/22 de rechazo de daño grave, se usa para revisión de código, clasificación de riesgos y red-teaming supervisado.
- Despliegue local en Apple Silicon: el repositorio por defecto es MLX 4-bit, ejecutable en portátiles Mac con memoria unificada, lo que permite asistentes conversacionales privados sin conexión.
- Atención al cliente multilingüe: combina el soporte de inglés, chino y otros idiomas con la ventana de contexto larga para gestionar conversaciones multi-turno con histórico extenso.
- Inferencia de bajo coste con cuantizaciones extremas: la variante Mini ternaria (`PTQ1_0` de 9,64 GiB, `PQ2_0` de 11,55 GiB) permite servir el modelo en GPUs modestas o incluso con la PLE en host-RAM.

## Benchmarks y rendimiento

La edición Base (BF16) reporta, según la model card:

| Benchmark | Zen 7 Base | Zen 7 Coder | Zen 7 Cyber | Zen 7 Mini (PQ2_0) | Zen 7 2-Bit MLX |
|---|---:|---:|---:|---:|---:|
| AIME 2025 | 90,0% | no disponible | no disponible | no disponible | no disponible |
| GPQA Diamond | 84,3% | no disponible | no disponible | no disponible | no disponible |
| HumanEval | no disponible | 92,5% | 92,5% | 85% | 82,5% |
| GSM8K | no disponible | 95,0% | 95,0% | 80% | 77,5% |
| MMLU | no disponible | 85,0% | no disponible | no disponible | no disponible |
| MCP | no disponible | 100% | no disponible | no disponible | no disponible |

Evaluación `SEI v1.0` (`weight_only`, 179 ítems ciegos, 5 dominios, 25 familias):

| Dominio | Zen 7 MLX 4-bit | Zen 7 evo |
|---|---:|---:|
| Engineering Design | 17,27 / 20 | 18,71 / 20 |
| Mathematics | 11,11 / 20 | 8,67 / 20 |
| Numerical Science | 15,76 / 20 | 16,61 / 20 |
| Physical Science | 9,00 / 20 | 12,33 / 20 |
| Software Systems | 15,00 / 20 | 15,00 / 20 |
| Total | 68,14 / 100 | 71,32 / 100 |

Nota: `SEI v1.0` evoluciona de Zen 1 a Zen 8 (Zen 1 9,00/100; Zen 4 41,55/100; Zen 7 68,14/100). No se han publicado resultados de benchmarks en la información disponible para comparaciones con modelos ajenos a la familia Zen.

## Requisitos de hardware

- VRAM estimada: el repositorio MLX 4-bit ejecuta sobre Apple Silicon con memoria unificada; la variante Mini ternaria requiere 9,64 GiB (`PTQ1_0`) o 11,55 GiB (`PQ2_0`), y la 2-bit MLX ocupa 21,74 GiB.
- GPUs recomendadas: no disponibles en la información; la familia ofrece formatos NVFP4 y GGUF orientados a GPU, pero la model card no cita modelos concretos (H100, A100, RTX 4090).
- Cabida en GPU de consumo: la edición Mini ternaria (aproximadamente 10-12 GiB) podría caber en GPUs de 12-16 GiB; la edición 2-bit (21,74 GiB) en GPUs de 24 GiB. La versión BF16 de 35B no cabe en GPU de consumo.
- Opciones de despliegue: MLX (`mlx-lm`), GGUF (llama.cpp/Ollama), vLLM no está confirmado; se ofrecen formatos NVFP4 y GGUF para servidores.
- Latencia y throughput: no disponibles; la model card solo cita un cambio de SKU en caliente inferior a 150 ms y un backbone MoE compartido con 0 GiB de duplicación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 (35B-A3B) | 35B / 3B activos | no disponible | SEI 68,14/100; 90% AIME 2025 (Base) | Apache 2.0 | Hugging Face |
| Zen 7 Coder | 35B / 3B activos | no disponible | 92,5% HumanEval; 95% GSM8K | Apache 2.0 | Hugging Face |
| Zen 7 Cyber | 35B / 3B activos | no disponible | 92,5% HumanEval; 30/30 dual-use | Apache 2.0 | Hugging Face |
| Zen 7 Mini | 35B / 3B activos (ternario) | no disponible | 85% HumanEval; 80% GSM8K | Apache 2.0 | Hugging Face |
| Zen 4 (80B-A3B) | 80B / 3B activos | no disponible | SEI 41,55/100 | no disponible | Hugging Face |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada; la comparativa se limita a generaciones previas de Zen.

## Limitaciones y advertencias

- Riesgo de alucinación: no se cuantifica en la model card; la evaluación `SEI v1.0` es de primer intento sin herramientas (`tools=OFF`).
- Sesgos e idiomas: el soporte declarado es inglés, chino y multilingüe; no hay detalle de otras lenguas ni evaluación de sesgo.
- Contexto: la longitud de ventana no está documentada; no se puede garantizar comportamiento en contextos extensos.
- Licencia: Apache 2.0 permite uso comercial, pero existen `LICENSE` y `NOTICE` que conviene revisar; la model card menciona un 0/803 de "propaganda bleed" en evaluación interna, lo que sugiere controles de contenido no detallados.
- Producción: las métricas reportadas son autoría del propio desarrollador (HIP-0311, `eval_receipts/` con firmas ML-DSA-65) y no se han verificado de forma independiente; los resultados de cuantizaciones extremas (2-bit, ternaria) degradan frente a BF16 en HumanEval/GSM8K.
- Cuantización 4-bit en MLX: exclusiva de Apple Silicon; no hay versión CUDA confirmada de este mismo repositorio.
- Uso dual: la edición Cyber manejó 22/22 de rechazo de daño grave, pero no se documentan tasas de falso positivo ni comportamiento adversario en producción.

## Enlaces

- Repositorio principal: https://huggingface.co/zenlm/zen7
- Mastér BF16: https://huggingface.co/zenlm/zen7-35b-a3b
- NVFP4: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4
- GGUF: https://huggingface.co/zenlm/zen7-35b-a3b-GGUF
- MLX 4-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- MLX 8-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-8bit
- Coder NVFP4: https://huggingface.co/zenlm/zen7-coder-35b-a3b-nvfp4
- Coder MLX 4-bit: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Cyber NVFP4: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-nvfp4
- Cyber MLX 4-bit: https://huggingface.co/zenlm/zen7-cyber-35b-a3b-mlx-4bit
- Mini ternario GGUF: https://huggingface.co/zenlm/zen7-mini-35b-a3b-GGUF
- Mini ternario MLX 2-bit: https://huggingface.co/zenlm/zen7-mini-35b-a3b-mlx-2bit
- 2-bit MLX: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-2bit
- Informe técnico: https://papers.hanzo.ai/zen/zen7_whitepaper.pdf
- Estándares HIP-0311: https://hips.hanzo.ai
- Organización Hanzo AI: https://hanzo.ai
- Fundación Zoo Labs: https://zoo.ngo
- Sitio Zen LM: https://zenlm.io
