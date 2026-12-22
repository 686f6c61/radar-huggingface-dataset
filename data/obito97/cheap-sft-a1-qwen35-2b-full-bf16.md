# obito97/cheap-sft-a1-qwen35-2b-full-bf16

## Resumen

`obito97/cheap-sft-a1-qwen35-2b-full-bf16` es un checkpoint de ajuste fino completo (full fine-tuning) en precisión BF16 del modelo base Qwen/Qwen3.5-2B, publicado por el usuario obito97 en el marco del proyecto `cheap-sft` de pmahdavi. El entrenamiento se realizó con TRL v1.20.0 y un objetivo de SFT agéntico (agentic-SFT), orientado a mejorar el seguimiento de instrucciones y el uso de herramientas en modelos pequeños.

El modelo tiene 2.390.384.448 parámetros en total (1.373.265.728 no pertenecientes a embeddings) y se distribuye en dos ficheros safetensors con un total de 321 tensores y 4,452 GiB en BF16. La arquitectura declarada es `Qwen3_5ForCausalLM`, que combina capas de atención lineal (`linear_attn`) con el resto de componentes habituales de la familia Qwen 3.5.

Su relevancia radica en que demuestra que un ajuste fino completo de un modelo de 2B con datos de entornos agénticos puede superar al modelo base en tareas de instrucción y llamada a funciones con un presupuesto de entrenamiento muy reducido (822 pasos, 65,5 millones de tokens, 4 GPUs en DDP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (transformer con capas de atención lineal) |
| Parametros totales | 2.390.384.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento se realizó a 16K |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (2 shards, BF16, 321 tensores, 4,452 GiB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y conserva su arquitectura `Qwen3_5ForCausalLM`. Los nombres de tensores del audit de conversión a BF16 muestran capas `linear_attn` con parámetros `A_log` y `dt_bias` que se mantuvieron en FP32 (36 tensores en total, frente a 285 convertidos a BF16), lo que indica un diseño híbrido con atención lineal en varias capas. El checkpoint final ocupa 4,452 GiB tras convertir 8,905 GiB de origen a BF16.

El entrenamiento fue un full fine-tuning (no LoRA) con TRL v1.20.0, 3 épocas, 822 pasos globales y 65.537.649 tokens acumulados. Se ejecutó con 4 réplicas en DDP (world_size 4) a 16K de contexto, con un throughput de 23.894,4 tokens/s totales (5.973,6 tokens/s por GPU), 3,17 s por paso, 21,03% de MFU y un pico de VRAM reservada de 17,713 GiB por GPU. El tiempo total de pared fue de 3.035,75 s. Los datos provienen de SmolDataEnvs según la model card, con un objetivo de SFT agéntico.

## Capacidades

- Generación de texto conversacional en formato de chat (pipeline `text-generation`, tag `conversational`).
- Seguimiento de instrucciones (IFEval reportado en 45,5% y 52,9% en dos variantes).
- Llamada a funciones y uso de herramientas (BFCL 41,0%).
- Razonamiento matemático básico (GSM8K 61,3%).
- Razonamiento agéntico y multi-paso en entornos (test_163 con k=5: 38,28%).
- Modo "nothink" en la capa 0 (según la model card, "Layer-0 in-mode nothink"), lo que sugiere soporte de etiquetas think heredadas del modelo base.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Visión y audio: no disponibles.

## Casos de uso

- Agentes de llamada a funciones en producción: con BFCL del 41,0%, el modelo es adecuado para prototipos de asistentes que invocan APIs mediante tool calling en entornos controlados, donde un modelo de 2B reduce coste de inferencia frente a alternativas de 7B o mayores.
- Automatización de tareas en entornos simulados: el entrenamiento sobre SmolDataEnvs y el resultado de 38,28% en test_163 lo orientan a agentes que ejecutan acciones multi-paso en sandboxes o entornos de juego.
- Evaluación de pipelines de SFT: al ser un checkpoint "cheap-sft" reproducible (run `a1_qwen35_2b_full_bf16`, 822 pasos, 3.035 s), sirve como referencia para comparar estrategias de ajuste fino completo frente a LoRA en modelos de 2B.
- Generación de código asistida en IDE: el modelo base Qwen3.5-2B tiene capacidades de código; este ajuste mantiene el formato conversacional y puede integrarse en extensiones ligeras que requieran baja latencia en GPU consumer.
- Clasificación y extracción de información con formato: el ajuste SFT sobre instrucciones permite usarlo para tareas de extracción estructurada (JSON) en pipelines de datos, siempre que se validen las salidas.
- Razonamiento matemático de nivel escolar: con GSM8K del 61,3%, es utilizable para tutores automáticos de problemas aritméticos de primaria y secundaria, con verificación posterior.
- Chatbot de soporte con contexto moderado: soporta conversaciones multi-turno en formato chat; el contexto de entrenamiento fue de 16K, aunque la longitud máxima soportada no está declarada.

## Benchmarks y rendimiento

| Benchmark | Este modelo | Base Qwen3.5-2B | "Official" (referencia de la model card) |
|---|---|---|---|
| test_163 (k=5) | 38,28% | 13,99% | 35,46% |
| IFEval (variante 1) | 45,5% | no disponible | no disponible |
| IFEval (variante 2) | 52,9% | no disponible | no disponible |
| BFCL | 41,0% | no disponible | no disponible |
| GSM8K | 61,3% | no disponible | no disponible |

Los datos provienen de la sección "Verified Benchmark Summary" de la model card. No se han publicado resultados adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: aproximadamente 4,8 GB de pesos más overhead de activaciones y KV cache; con 16K de contexto se recomienda al menos 8-10 GB.
- VRAM para inferencia cuantizada: no se publican versiones GGUF/AWQ/GPTQ; habría que generarlas localmente (por ejemplo, con llama.cpp) para reducir a ~1,5-2 GB en Q4.
- GPU recomendadas: cualquier GPU con 8 GB o más en BF16 (RTX 3060 12 GB, RTX 4070, RTX 4090); para mayor throughput, A10G, L4, A100 o H100.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 en BF16; en GPUs de 8 GB conviene cuantizar.
- Opciones de despliegue: transformers (nativo, `Qwen3_5ForCausalLM`), vLLM si soporta la arquitectura Qwen3.5, TGI con soporte de la arquitectura, y llama.cpp/Ollama tras conversión a GGUF.
- Latencia y throughput: no disponibles para inferencia; durante el entrenamiento se midieron 23.894,4 tokens/s totales en 4 GPUs (5.973,6 tokens/s por GPU) con 3,17 s por paso a 16K.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| obito97/cheap-sft-a1-qwen35-2b-full-bf16 | 2,39B | no disponible (entrenado a 16K) | no disponible | Hugging Face, safetensors BF16 |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32K (según documentación pública de Qwen2.5) | Apache 2.0 (según documentación pública) | Hugging Face |
| SmolLM2-1.7B-Instruct | ~1,7B | 8K (según documentación pública) | Apache 2.0 (según documentación pública) | Hugging Face |

La comparativa con Qwen2.5-1.5B-Instruct y SmolLM2-1.7B-Instruct se incluye como referencia de categoría (modelos de ~2B orientados a instrucciones); los datos de contexto y licencia de esas alternativas provienen de su documentación pública y no de la información proporcionada para este modelo. No hay datos de benchmarks comparativos directos entre este checkpoint y esas alternativas en la información disponible.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del checkpoint ni la del modelo base en la información disponible; no se puede asumir uso comercial sin verificar la licencia de Qwen/Qwen3.5-2B.
- Idiomas no declarados: no hay información sobre cobertura multilingüe; el ajuste SFT se realizó sobre SmolDataEnvs, probablemente en inglés, lo que puede degradar el rendimiento en castellano.
- Riesgo de alucinación: es un modelo de 2B con SFT; los benchmarks reportados (BFCL 41,0%, GSM8K 61,3%) indican un rendimiento moderado, no apto para tareas críticas sin verificación.
- Contexto efectivo limitado: aunque el entrenamiento usó 16K, la longitud máxima soportada no está declarada; el rendimiento más allá de 16K no está validado.
- Sesgos: no se han publicado evaluaciones de sesgo o seguridad; al ser un ajuste sobre datos de entornos (SmolDataEnvs), puede heredar sesgos del dataset y del modelo base.
- Checkpoint de investigación: el autor lo publica como artefacto de un run concreto (`a1_qwen35_2b_full_bf16`), sin garantías de mantenimiento ni de calidad de producción; descargas y likes en 0 en el momento de la consulta.
- Precisión mixta: 36 tensores (`A_log`, `dt_bias` de capas `linear_attn`) permanecen en FP32; algunas herramientas de cuantización o despliegue pueden requerir ajustes para manejarlos.
- Etiquetas think: la model card menciona "nothink" en la capa 0; si se usan etiquetas think en prompts, el comportamiento puede diferir del esperado.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-a1-qwen35-2b-full-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio del framework de entrenamiento: https://github.com/pmahdavi/cheap-sft
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
