# Tonic/halo-kernel-w-sft-fast

## Resumen

`Tonic/halo-kernel-w-sft-fast` es un adaptador LoRA (denominado "W", kernel-writer) entrenado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. Su propósito específico es generar kernels CUDA para primitivas de GPU, entrenado mediante SFT sobre trayectorias de kernel recogidas en el dataset `Tonic/halo-kernel-traj-v2`. El artefacto no es un modelo completo, sino un adaptador no fusionado que, cargado con PEFT sobre su modelo base, actúa como generador de código CUDA.

Forma parte de la colección EuskalQuant (track "Halo ft-hf weight-space") y se presenta como el componente "W" de un sistema de dos adaptadores (W para escribir kernels y F para escribir bits de pesos). Según la model card, el adaptador alcanza un pass@1 de 1.000 y una aceleración media de 3,21x en un conjunto de kernels held-out de 24 casos y 6 semillas, frente a 0,375 / 0,99x del modelo base. Su relevancia radica en su aplicación a la generación automática de kernels CUDA correctos y rápidos, un nicho poco cubierto por modelos generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-4B-Instruct-2507 como base); adaptador LoRA |
| Parametros totales | No disponible (adaptador LoRA de rango pequeño; base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA; repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con SFT sobre el modelo base Qwen/Qwen3-4B-Instruct-2507. El entrenamiento se realizó sobre trayectorias de kernel generadas en el dataset `Tonic/halo-kernel-traj-v2`, con pares (prompt, kernel de referencia + benchmark). La evaluación se hizo sobre un conjunto de kernels held-out.

El sistema completo del que forma parte entrena dos adaptadores: W (kernel-writer), que emite un kernel CUDA a partir de un prompt de primitiva GPU, y F (weight-bit-writer), que emite los bits crudos de un bloque de pesos a partir de coordenadas y estadísticas (modo stats-prompt, con ~100% de tasa de parseo). Los bloques se parsean y materializan en un checkpoint completo. El adaptador W es el artefacto que genera los kernels rápidos; el resultado reportado (pass@1 1.000, 3,21x) corresponde al sistema materializado, no al adaptador aislado.

## Capacidades

- Generación de kernels CUDA para primitivas de GPU (softmax_rows, attention_head, gelu_activation, layernorm, matmul_tiled, sum_reduce_2d).
- Generación de código con requisitos de corrección funcional y rendimiento (benchmark de velocidad).
- Escritura de bits de pesos en modo stats-prompt (adaptador F, complementario).
- Capacidades heredadas del modelo base Qwen3-4B-Instruct-2507 (razonamiento, código, instrucciones), aunque el adaptador está especializado en kernels.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés (en) según los metadatos.
- Capacidad especial: modo de generación de kernels con evaluación head-to-head contra el ancestro por familia.

## Casos de uso

- Generación automática de kernels CUDA en pipelines de compilación: el adaptador emite un kernel para una primitiva GPU dada y se compila y mide en GPU; adecuado porque fue entrenado específicamente sobre pares (prompt, kernel + benchmark) y alcanza pass@1 1.000 en el conjunto held-out.
- Optimización de kernels existentes por familia: para softmax_rows logra 5,73x de aceleración frente al base (que falla corrección con 0,00 pass@1); útil en equipos que mantienen bibliotecas de primitivas y quieren variantes más rápidas.
- Evaluación comparativa de generadores de código GPU: el adaptador sirve como referencia en harnesses head-to-head (mismo harness, mismas semillas) frente a modelos base o alternativas.
- Materialización de checkpoints en espacio de pesos: junto con el adaptador F y el Space EuskalQuant, permite generar variantes de pesos a partir de estadísticas de bloques, con ~100% de parseo en modo stats-prompt.
- Investigación en weight-space learning: el track ft-hf de Halo estudia la generación de pesos y kernels mediante adaptadores LoRA; este artefacto es un caso reproducible con código público en el repositorio halo-1.
- Benchmarking de primitivas en GPU: los kernels generados se compilan y cronometran en GPU, por lo que el adaptador encaja en flujos de medición de rendimiento por familia (softmax_rows, attention_head, gelu_activation, layernorm, matmul_tiled, sum_reduce_2d).

## Benchmarks y rendimiento

Resultados reportados en la model card (head-to-head contra el ancestro correcto, mismo harness, 24 casos, 6 semillas):

| Kernel family | W adapter pass@1 / speedup | Base model pass@1 / speedup |
|---|---|---|
| softmax_rows | 1,00 / 5,73x | 0,00 / 6,10x (falla corrección) |
| attention_head | 1,00 / 1,31x | 1,00 / 0,99x |
| gelu_activation | 1,00 / 1,00x | 0,00 / 0,43x (falla corrección) |
| layernorm | 1,00 / 1,00x | 1,00 / 1,00x |
| matmul_tiled | 1,00 / 1,00x | 1,00 / 1,00x |
| sum_reduce_2d | 1,00 / 0,99x | 1,00 / 1,00x |
| overall (24 casos, 6 semillas) | 1,000 / 3,21x media | 0,375 / 0,99x media |

Fuente: `ab-eval-w-fast.json` en `Tonic/halo-kernel-mt-data`. Condiciones: mismo harness, mismo conjunto de semillas, head-to-head contra el ancestro por familia; JSONs en `Tonic/halo-demo-v1`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el adaptador LoRA es pequeño (repo de 0,4 GB) y se carga sobre Qwen3-4B-Instruct-2507 (base de 8,045 GB en precisión completa según la model card).
- GPU recomendadas: no disponible en la información proporcionada; la evaluación de kernels se realizó compilando y cronometrando en GPU, pero no se especifica el modelo de GPU.
- Cabe en GPU consumer: no disponible de forma explícita; el modelo base de 4B es compatible con GPUs consumer en cuantización, pero no se confirma en la información.
- Opciones de despliegue: transformers + PEFT (carga de adaptador LoRA sobre el base); Space EuskalQuant para materializar variantes; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reportan speedups de kernels (3,21x media).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tonic/halo-kernel-w-sft-fast (adaptador W) | LoRA sobre 4B | No disponible | pass@1 1,000 / 3,21x (kernel holdout) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 0,375 / 0,99x (mismo harness) | No disponible en la información | Hugging Face |
| Adaptador F (weight-bit-writer) | LoRA sobre 4B | No disponible | ~100% parseo en stats-prompt | No disponible en la información | Colección EuskalQuant |

No se dispone de datos de otros modelos comparables de generación de kernels CUDA en la información proporcionada.

## Limitaciones y advertencias

- Es un adaptador LoRA no fusionado: requiere cargar el modelo base Qwen/Qwen3-4B-Instruct-2507 con PEFT; no es un modelo autónomo.
- Los resultados (pass@1 1.000, 3,21x) corresponden al sistema materializado y al harness de evaluación del autor; no hay validación independiente en la información disponible.
- Solo idioma inglés (en) según los metadatos; el prompt de generación de kernels está en inglés.
- Especialización estrecha: el adaptador está entrenado para primitivas GPU concretas; su rendimiento fuera de esas familias no está documentado.
- Riesgo de alucinación de código: los kernels generados deben compilarse y verificarse; la model card indica que el base falla corrección en softmax_rows y gelu_activation, lo que muestra la sensibilidad del dominio.
- Licencia apache-2.0 en el adaptador; las restricciones del modelo base Qwen3-4B-Instruct-2507 no se detallan en la información proporcionada y deben verificarse antes de uso comercial.
- Repo con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.
- Tamaño del repo 0,4 GB; la model card muestra "Weight file size 0.000 GB" y "Adapter size: LoRA rank adapter (small)", sin cifras concretas de rango.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-fast
- Colección EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Repositorio de código: https://github.com/Josephrp/halo-1/tree/submission
- Explicación completa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Dataset de trayectorias: `Tonic/halo-kernel-traj-v2` (referenciado en la model card)
- Dataset de evaluación: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Dataset de datos multi-tarea: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
