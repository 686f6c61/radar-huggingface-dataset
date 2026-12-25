# t2ance/mat-models

## Resumen

MAT (ml-agent-training) es un repositorio de archivo de checkpoints y adaptadores LoRA de PEFT entrenados sobre modelos Qwen (Qwen3.6-27B y Qwen3.5-9B), publicado por el usuario `t2ance` bajo licencia Apache 2.0. No se trata de un modelo base nuevo, sino de una consolidación post-hoc de pesos resultantes de experimentos de ajuste fino con GRPO (Group Relative Policy Optimization) y SFT (Supervised Fine-Tuning), orientados a tareas de razonamiento multitarea con preferencias humanas, distillation y evaluación con jueces ciegos.

El repositorio ocupa 5.3 GB e incluye siete artefactos: cinco adaptadores LoRA en FP32 de 934 MB sobre Qwen3.6-27B, un adaptador de 346.3 MB sobre Qwen3.5-9B y un checkpoint SFT de 232.8 MB sobre Qwen3.5-9B. Todos los adaptadores LoRA tienen rango 32, alpha 32 y cubren 496 (27B) o 248 (9B) módulos lineales, excluyendo los módulos visuales. Su verificación se realizó mediante re-corte bit-exacto frente a 4 particiones FSDP2, con `max_abs_diff=0.0`.

La relevancia de este repositorio es de investigación: permite reproducir pipelines de RLHF/GRPO y distillation sobre Qwen sin necesidad de reentrenar, al ofrecer adaptadores verificados y trazables (con hashes SHA256) junto con los registros complementarios en `t2ance/mat-datasets`. El repositorio no tiene descargas ni «likes», y la model card no documenta benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre modelos base Qwen (Qwen3.6-27B y Qwen3.5-9B) |
| Parametros totales | No disponible (adaptadores: LoRA r=32, alpha=32; tamaño de fichero 934 MB / 346.3 MB / 232.8 MB) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en FP32; el base se carga con `torch_dtype="auto"`) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | PEFT LoRA (safetensors); incluido `FILES.txt` con tamaños y SHA256 |

Detalle de los checkpoints incluidos:

| Ruta | Modelo base | Formato | Tamaño (MB) | SHA256 |
|---|---|---|---|---|
| `rl-training/09-multitask-humanrank/tree_grpo_27b_mix4_hr/global_step_5/lora_adapter/` | Qwen3.6-27B | LoRA FP32 r=32, 496 módulos | 934.0 | aef4a8cc67ae |
| `rl-training/09-multitask-humanrank/tree_grpo_27b_mix4_hr/global_step_10/lora_adapter/` | Qwen3.6-27B | LoRA FP32 r=32, 496 módulos | 934.0 | d30ee8091c7f |
| `rl-training/09-multitask-humanrank/tree_grpo_27b_mix4_hr24k_u6/global_step_10/lora_adapter/` | Qwen3.6-27B | LoRA FP32 r=32, 496 módulos | 934.0 | 2d388579f2d0 |
| `rl-training/09-multitask-humanrank/tree_grpo_27b_mix4_hr24k_u6b/global_step_15/lora_adapter/` | Qwen3.6-27B | LoRA FP32 r=32, 496 módulos | 934.0 | 927633b70d79 |
| `rl-training/08-bond-blind-judge/tree_grpo_9b_spooky_bond_judgew1/global_step_15/lora_adapter/` | Qwen3.5-9B | LoRA FP32 r=32, 248 módulos | 346.3 | c654cf7b770f |
| `rl-training/08-bond-blind-judge/tree_grpo_27b_spooky_bond_judgew1/global_step_20/lora_adapter/` | Qwen3.6-27B | LoRA FP32 r=32, 496 módulos | 934.0 | dd2efffcb17b |
| `distillation/02-luna-sft-before-rl/sft_9b_checkpoint-184/` | Qwen3.5-9B | LoRA PEFT (optimizer eliminado) | 232.8 | 3fc6c3d76712 |

## Arquitectura y entrenamiento

Los artefactos son adaptadores LoRA insertados sobre modelos base de la familia Qwen, no modelos entrenados desde cero. La configuración LoRA es uniforme: rango 32, alpha 32 y cobertura de 496 módulos lineales en Qwen3.6-27B y 248 en Qwen3.5-9B, excluyendo explícitamente los módulos visuales (`excl. visual`), lo que sugiere que el entrenamiento se centró en componentes de lenguaje.

El proceso de entrenamiento combina varias técnicas: GRPO (optimización de política con recompensa de grupo) aplicada en dos entornos denominados `multitask-humanrank` (ranking de preferencias humanas multitarea) y `bond-blind-judge` (evaluación con juez ciego), además de una fase de distillation con SFT previa al RL (`sft_9b_checkpoint-184`). El repositorio documenta checks de consistencia bit-exacta tras el re-corte de particiones FSDP2 (`max_abs_diff=0.0`), lo que indica que el entrenamiento distribuido empleó FSDP2 con cuatro shards. Los registros detallados de entrenamiento, rollouts, exportaciones de W&B e informes residen en el dataset complementario `t2ance/mat-datasets`.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen (Qwen3.6-27B o Qwen3.5-9B), no documentadas de forma específica en el repositorio.
- Ajuste orientado a preferencias humanas: los adaptadores `multitask-humanrank` incorporan optimización con recompensas de ranking humano.
- Evaluación tipo juez: los adaptadores `bond-blind-judge` están entrenados para actuar como juez ciego en comparaciones.
- Aprendizaje por refuerzo (GRPO) sobre tareas multitarea y de distillation SFT.
- Integración con el ecosistema PEFT: carga mediante `PeftModel.from_pretrained` sobre el base de Hugging Face Transformers.
- Capacidad de tool calling, agentes multi-paso, vision, audio y multilingüismo: no disponibles en la documentación proporcionada.

## Casos de uso

- Reproducción de experimentos de RLHF/GRPO: cargar los adaptadores sobre Qwen3.6-27B y Qwen3.5-9B con PEFT permite reproducir exactamente los experimentos del repositorio, incluidos los checkpoints con hashes de verificación.
- Investigación de preferencias humanas en modelos de 27B y 9B: los adaptadores `multitask-humanrank` en distintos pasos (5, 10, 15) permiten estudiar la evolución del modelo a lo largo del entrenamiento por refuerzo y comparar checkpoints intermedios.
- Estudio de jueces ciegos para evaluación automatizada: los adaptadores `bond-blind-judge` se pueden emplear como modelo evaluador en pipelines de comparación de respuestas generadas por otros LMs.
- Destilación de modelos: el checkpoint SFT de 9B (`sft_9b_checkpoint-184`) sirve como punto de partida reproducible para pipelines de destilación sobre Qwen3.5-9B.
- Auditoría de entrenamiento distribuido: el repositorio documenta la técnica de re-corte FSDP2 con verificación bit-exacta, útil como referencia metodológica para ingeniería de sistemas de entrenamiento.
- Base para ajuste fino adicional: dado que los adaptadores son LoRA y no los pesos completos, se pueden combinar o iterar sin modificar el modelo base, manteniendo el coste de almacenamiento bajo (934 MB por adaptador de 27B).
- Integración en pipelines de PEFT con Transformers: el fragmento de carga documentado permite incorporar los adaptadores en flujos existentes y aislarlos por snapshots (`allow_patterns`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base cargado. No se especifica en el repositorio.
- Los adaptadores LoRA son ligeros en almacenamiento (934 MB para 27B, 346.3 MB para 9B), pero el modelo base Qwen3.6-27B / Qwen3.5-9B debe cargarse completo en memoria para la inferencia.
- GPU recomendadas: no disponibles en el repositorio. El entrenamiento se documenta con FSDP2 en 4 shards, lo que implica configuración multi-GPU para la fase de entrenamiento.
- No se confirma compatibilidad con GPU de consumo; el tamaño del base (27B y 9B) excede la memoria de tarjetas consumer convencionales en FP16 sin cuantización.
- Opciones de despliegue: carga mediante `transformers.AutoModelForCausalLM` y `peft.PeftModel`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| t2ance/mat-models (LoRA sobre Qwen3.6-27B) | Base 27B, adaptador r=32 | No disponible | apache-2.0 | HF Hub, 0 descargas | Archivo de checkpoints RL/SFT |
| t2ance/mat-models (LoRA sobre Qwen3.5-9B) | Base 9B, adaptador r=32 | No disponible | apache-2.0 | HF Hub, 0 descargas | Archivo de checkpoints RL/SFT |
| Adaptadores LoRA genéricos de PEFT sobre Qwen | Depende del base | No disponible | Según base | HF Hub | Carga estándar con PeftModel |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto o idioma específicas del repositorio.
- El repositorio no contiene un modelo autónomo; requiere descargar el modelo base (`Qwen/Qwen3.6-27B` o `Qwen/Qwen3.5-9B`) desde Hugging Face Transformers para poder cargar los adaptadores.
- La licencia apache-2.0 se declara para el repositorio de adaptadores; no consta verificación de la licencia del modelo base en el repositorio.
- No hay descargas ni «likes» registrados, lo que indica que el repositorio no ha sido validado por la comunidad.
- Los benchmarks y resultados de evaluación no están publicados en la información disponible; no se puede garantizar el rendimiento de los adaptadores frente a alternativas.
- El repositorio combina artefactos de distintas fases (SFT, GRPO) y distintos entornos de entrenamiento; usar un adaptador sin el paso correspondiente puede producir resultados no representativos.
- El modelo base es grande (27B y 9B) y no se especifican requisitos de VRAM ni opciones de cuantización para su despliegue en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t2ance/mat-models
- Dataset complementario: https://huggingface.co/datasets/t2ance/mat-datasets
- Modelo base Qwen3.6-27B (referenciado): Qwen/Qwen3.6-27B
- Modelo base Qwen3.5-9B (referenciado): Qwen/Qwen3.5-9B
