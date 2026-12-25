# nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2

## Resumen
NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2 es un modelo borrador (drafter) de decodificación especulativa desarrollado por nxtlvltech para el modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview. Implementa la arquitectura DFlash2DraftModel con 5 capas densas de decodificador, hidden_size de 3072, 24 cabezas de atención (8 cabezas KV) y 709.260.544 parámetros (0,709B), diseñado para acelerar la generación del modelo base mediante especulación en árbol.

Su relevancia radica en ser un drafter entrenado íntegramente sobre 12 GPU Intel Arc Pro B70 (384 GiB de VRAM total, sin GPU NVIDIA ni offload a CPU), lo que demuestra viabilidad de entrenamiento de modelos de especulación en hardware Intel. Se distribuye tanto en safetensors nativo para B-Line en Intel Arc como en GGUF para llama.cpp en CUDA, Metal, ROCm, Vulkan, SYCL y CPU.

## Especificaciones técnicas
| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2DraftModel (transformer decodificador denso, 5 capas, atención agrupada con sliding window) |
| Parametros totales | 709.260.544 (0,709B) |
| Parametros activos | no disponible (no es MoE; es un drafter denso) |
| Longitud de contexto | Sliding window de 2048 tokens; block_size de 16 |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (4,67 BPW) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 1,32 GiB) y GGUF (BF16 1,34 GiB, Q8_0 737,42 MiB, Q4_K_M 413,22 MiB) |

## Arquitectura y entrenamiento
El modelo es un drafter especulativo DFlash-2 con 5 capas densas de decodificador, hidden_size 3072, 24 cabezas de atención y 8 cabezas KV (head_dim 128), intermediate_size 8192, block_size 16, sliding_window 2048, convolución grouped_causal (k=2, g=16), selector con rank 256 y top-k 16, y mask_token_id 999. Condiciona sobre 5 capas del modelo objetivo (target_layer_ids [4, 12, 20, 28, 36] en config de HF; [5, 13, 21, 29, 37] en GGUF de llama.cpp), con un total de 40 capas objetivo y vocabulario de 262.144 tokens (Tekken v15). Exporta 81 tensores.

El entrenamiento parte de 48.000 trayectorias on-policy con temp=1.0 y top_p=0.95 (30,55M tokens totales, 23,76M en respuestas, 100% con trazas de razonamiento think) repartidas en 5 dominios (Matemáticas, Código, Tool Calling, Chat, Prosa), con auditoría de contaminación en verde frente a 174.177 prompts de evaluación (5.876.030 8-gramas). Se hizo warm-start desde V1 step1500 y se entrenó a pesos completos durante 2 épocas y 4.000 pasos (effective batch size 24, lr 1e-4 coseno, dpal alpha=0,35) en 12× Intel Arc Pro B70 con pico de 10,01 GiB y 9 h 03 m 41 s de duración.

## Capacidades
- Generación de borradores especulativos en árbol (block_size 16, top_k 16) para el modelo objetivo NemoChonk-Nano-95B-A7B.
- Soporte de razonamiento con trazas think (100% del dataset de entrenamiento) que el modelo objetivo consume.
- Especialización en 5 dominios: Matemáticas, código, tool calling, chat y prosa.
- Decodificación especulativa multi-token con evaluación de cadena greedy (`sel_len`) y árbol top-16 (`oracle`, `r16`).
- Uso como drafter integrado en llama.cpp (vía GGUF, arch=dflash) y en B-Line (safetensors nativo en Intel Arc Pro B70/B60).
- Compatibilidad con tool calling indirecta (mismo dominio de entrenamiento que el modelo objetivo).
- Multilingüe en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh) heredado del modelo objetivo.
- Ejecución multiplataforma: CUDA, Metal, ROCm, Vulkan, SYCL, CPU.

## Casos de uso
- Aceleración de inferencia del modelo base: integrado como drafter en llama.cpp junto a NemoChonk-Nano-95B-A7B-A7B, especula hasta 16 tokens por paso y valida en paralelo, con cadena greedy media (`sel_len`) de 3,258 y ceiling top-16 (`oracle`) de 5,521, para reducir la latencia en flujos de chat y razonamiento.
- Despliegue en nodos con GPU Intel Arc Pro B70/B60: usa el formato safetensors nativo DFlash2DraftModel con bline-server, sin necesidad de GPU NVIDIA, apropiado para infraestructura Intel local.
- Inferencia en Consumer GPU o Apple Silicon: el GGUF Q4_K_M (413,22 MiB) o Q8_0 (737,42 MiB) cabe en VRAM modesta y se sirve con llama.cpp sobre Metal, CUDA, ROCm o Vulkan.
- Generación de código asistida de baja latencia: el dominio Code entrenado refuerza la aceptación de especulaciones cuando el modelo objetivo genera código con tool calling.
- Puntos de servicio edge o air-gapped: el GGUF de 4,67 BPW permite ejecutar el drafter en CPU (llama.cpp) como complemento del modelo base en servidores sin acelerador.
- Investigación en decodificación especulativa: las métricas de posición (`pos1` 66,08%, `pos2` 48,86%, `pos3` 38,20%) y la tasa de coincidencia de argmax (0,9883) permiten calibrar estrategias de árbol (Wide-Tree, pack-aware defaults) en pipelines propios.
- Procesamiento multilingüe (es, fr, de, pt, it, ja, ko, ru, zh, en): hereda cobertura lingüística del modelo objetivo bajo la condición de las 5 capas target.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor reporta métricas propias de drafter en la model card:

| Métrica (media últimos 100 pasos) | V1 (step1500, 12K) | V2 (3901-4000) | V2 step4000 | Variación |
|---|---:|---:|---:|---:|
| sel_len (cadena greedy) | 2,447 | 3,258 | 4,145 | +33,1% |
| oracle (techo árbol top-16) | 4,119 | 5,521 | 6,650 | +34,0% |
| r16 (media 15 posiciones) | 44,71% | 54,00% | 59,70% | +9,29 pts |
| walk | 2,108 | 2,503 | 2,929 | +18,7% |
| pos1 top-1 / top-16 | 58,5% / 86,4% | 66,08% / 91,55% | — | +7,6 / +5,2 pts |
| pos2 top-1 / top-16 | 39,1% / 71,7% | 48,86% / 79,71% | — | +9,8 / +8,0 pts |
| pos3 top-1 / top-16 | — | 38,20% / 71,00% | — | — |
| pos4 top-1 / top-16 | — | 30,80% / 64,24% | — | — |
| pos5 top-1 / top-16 | 17,5% / 47,5% | 25,36% / 58,72% | — | +7,9 / +11,2 pts |
| pos6..12 sel_pref_acc | — | 75,5% – 79,0% | — | — |

## Requisitos de hardware
- VRAM estimada para inferencia: 1,44 GB en BF16 safetensors/GGUF BF16 (1,34 GiB), 0,720 GiB en Q8_0, 0,404 GiB en Q4_K_M (más overhead de contexto y KV cache del modelo objetivo).
- GPU recomendadas: Intel Arc Pro B70 / B60 (B-Line nativo), NVIDIA A100/H100/RTX 4090 (llama.cpp CUDA), Apple Silicon (Metal), AMD (ROCm).
- Consumer GPU: sí, cabe con holgura en cualquier GPU con más de 1,5 GB de VRAM libre; el Q4_K_M de 413 MiB es apto incluso para GPUs de gama baja y para CPU.
- Opciones de despliegue: B-Line (bline-server, Intel Arc), llama.cpp (arch=dflash, GGUF), y según etiquetas del repo también vLLM y SGLang.
- Latencia y throughput estimados: la model card presenta benchmarks de motor B-Line v1.4.4 con la configuración temp=1.0, top_p=0.95, Thinking ON y Copy Lookup OFF sobre 10 prompts, pero los valores concretos de tok/s quedan truncados en la información disponible; no disponible.

## Comparativa con modelos similares
No se han encontrado modelos drafter comparables en la información proporcionada para comparar parámetros, contexto, rendimiento y licencia. Las únicas referencias del repo son su versión anterior V1 (12K trayectorias) y el modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview, sobre el que condiciona.

| Modelo | Tipo | Parámetros | Licencia | Notas |
|---|---|---:|---|---|
| NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2 | Drafter DFlash-2 | 0,709B | Apache 2.0 | 48K trayectorias, 10 idiomas |
| NemoChonk-Nano-95B-A7B-A7B-Preview (objetivo) | Modelo base | 95B (A7B MoE, dato del nombre) | no disponible | Solo como target; no es comparable directamente |
| V1 drifter (NemoChonk-Nano-95B-A7B-B-Line-DBlaze) | Drafter previo | 0,709B | no disponible en la información | 12K trayectorias; V2 mejora +33,1% en sel_len |

## Limitaciones y advertencias
- Es un modelo borrador: no genera respuestas finales por sí solo. Su uso requiere siempre el modelo objetivo mistralai/NemoChonk-Nano-95B-A7B-Preview y un motor que soporte DFlash-2 (B-Line o llama.cpp con arch=dflash).
- Sesgos: no se documenta análisis de sesgos; hereda la distribución de los 5 dominios de entrenamiento (Math, Code, Tool Calling, Chat, Prose) y del modelo objetivo.
- Alucinación: aunque es un drafter, los tokens especulados que no coinciden con el modelo objetivo se descartan; el riesgo real está en el comportamiento del target, no en el drafter.
- Cobertura de contexto: sliding_window de 2048 tokens; no se ha verificado el comportamiento fuera de dicho rango.
- Idiomas: la model card declara 10 idiomas, pero las métricas publicadas no desglosan rendimiento por idioma.
- Licencia Apache 2.0: permite uso comercial y derivados, con atribución y avisos habituales; consultar obligaciones de las dependencias (llama.cpp, B-Line) antes de redistribuir binarios.
- Requiere verificación de integridad (SHA256SUMS disponibles) y respetar la versión de motor: las métricas se reportan con B-Line v1.4.4.
- Los datos de tok/s del benchmark de motor están truncados en la información disponible; validar en el entorno objetivo antes de extrapolar.

## Enlaces
- Hugging Face: https://huggingface.co/nxtlvltech/NemoChonk-Nano-95B-A7B-B-Line-DBlaze-V2
- Modelo objetivo (base): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release B-Line v1.4.4: https://github.com/nxtvllyt/b-line/releases/tag/v1.4.4
- Repositorio B-Line: https://github.com/nxtvllyt/b-line
