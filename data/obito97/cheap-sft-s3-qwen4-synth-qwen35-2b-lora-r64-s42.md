# obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-lora-r64-s42

## Resumen

`obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-lora-r64-s42` es un adaptador LoRA de PEFT entrenado sobre el modelo base `Qwen/Qwen3.5-2B` mediante el framework `cheap-sft` (construido sobre TRL v1.20.0). El adaptador se ha obtenido en una etapa de destilacion sintetica (Stage 3) usando como profesor un modelo mayor denominado internamente `Qwen4-35B-A3B-NVFP4`, con semilla 42 y configuracion LoRA de rango 64 y alpha 128 sobre doce modulos de proyeccion.

El objetivo declarado es el ajuste supervisado de tipo agentico (agentic SFT) de bajo coste sobre un modelo de 2B parametros, con una ventana de entrenamiento de 16K tokens y 198 pasos distribuidos en 4 GPUs (DDP 4x1). El autor reporta un resultado en test ciego `test_163` (k=5, BF16 fusionado) del 32,39 %, frente a una media de 31,66 % para LoRA de 2 semillas y 36,20 % para fine-tuning completo (FFT) de 2 semillas.

Es relevante como ejemplo reproducible de pipeline de destilacion sintetica y SFT agentico de bajo coste (908 segundos de pared, 25,2 millones de tokens acumulados), aunque el artefacto no es un modelo autónomo: requiere fusionarse con el base `Qwen3.5-2B` antes de servirse. El autor advierte explicitamente de un fallo silencioso al cargar este tipo de LoRA sin fusionar en vLLM 0.32.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre Qwen/Qwen3.5-2B (transformer del modelo base; arquitectura interna del base no detallada en la informacion) |
| Parametros totales | 1.373.265.728 parametros no-embedding reportados en el resumen de entrenamiento (corresponden al base sobre el que se aplica el LoRA; el adaptador en si ocupa 0,2 GB en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 16K tokens durante el entrenamiento (contexto maximo del modelo base no disponible) |
| Tipos de cuantizacion | no disponible (el adaptador se reporta en safetensors; el benchmark se hizo con fusion en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT LoRA; 1 archivo, 372 tensores, 186 tensores LoRA-B) |

Configuracion LoRA: `r=64`, `alpha=128`, modulos objetivo `gate_proj`, `in_proj_a`, `k_proj`, `in_proj_b`, `q_proj`, `in_proj_qkv`, `up_proj`, `out_proj`, `v_proj`, `in_proj_z`, `down_proj`, `o_proj`.

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 64 (alpha 128) aplicado sobre `Qwen/Qwen3.5-2B`. La lista de modulos objetivo incluye proyecciones estandar de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) junto con proyecciones especificas de un bloque de tipo SSM o hibrido (`in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`), lo que sugiere que el base Qwen3.5 combina atencion con componentes de estado recurrente, aunque la model card no detalla la arquitectura del base.

El entrenamiento se realizo con TRL v1.20.0 dentro del repositorio `pmahdavi/cheap-sft`, en modo LoRA, con DDP de 4 procesos (world_size 4), 198 pasos globales, 3 epocas y 25.231.788 tokens acumulados. La etapa se describe como "Stage 3 local Qwen4-35B-A3B-NVFP4 synthetic distillation (seed=42)", es decir, destilacion sintetica desde un modelo profesor de 35B con activacion de 3B en precision NVFP4. El resumen de metricas reporta 3,538 s por paso, 9.002,2 tokens/s por GPU, 36.008,7 tokens/s totales, 23,77 % de MFU y 8,579 GiB de VRAM asignada. El tiempo de pared total fue de 908,12 s. La auditoria de integridad del adaptador indica norma L2 total de 63,924435 y norma L2 de LoRA-B de 6,174151.

## Capacidades

- Generacion de texto y ajuste de instrucciones heredado del base `Qwen/Qwen3.5-2B`.
- Ajuste supervisado de tipo agentico (tag `agentic-sft`), orientado a tareas multi-paso; el alcance concreto no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada.
- Razonamiento multi-paso y uso de agentes: el tag `agentic-sft` sugiere este enfoque, pero no se documentan capacidades verificadas.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Investigacion reproducible de pipelines de destilacion sintetica: el artefacto sirve como referencia para validar la receta `cheap-sft` (LoRA r=64, 198 pasos, 4x1 DDP, 16K de contexto) sobre un base de 2B y comparar frente a FFT.
- Ajuste fino de bajo coste para tareas agenticas: al ser un LoRA de 0,2 GB, se puede fusionar con `Qwen3.5-2B` en BF16 y desplegar como checkpoint autonomo para prototipos de agentes en entornos con presupuesto de GPU limitado.
- Evaluacion comparativa de estrategias de adaptacion (LoRA frente a FFT): el autor reporta medias de 31,66 % (LoRA, 2 semillas) frente a 36,20 % (FFT, 2 semillas) en `test_163`, lo que permite usar este adaptador como linea base de LoRA en estudios de ablacion.
- Servido en produccion con vLLM: solo tras fusionar el adaptador en un checkpoint BF16 mediante `scripts/training/merge_lora.py`; el autor advierte que vLLM 0.32.0 ignora silenciosamente los pesos `base_model.model.model.layers.*` en LoRAs de Qwen3.5 entrenados con `AutoModelForCausalLM`.
- Fine-tuning continuado sobre el adaptador: al estar en formato PEFT, se puede cargar sobre el base y continuar el entrenamiento con TRL para nuevas tareas sin partir de cero.
- Auditoria de integridad de adaptadores: las metricas de norma L2 (total y LoRA-B) permiten verificar que el adaptador cargado coincide con el publicado en entornos de integracion continua.

## Benchmarks y rendimiento

| Benchmark | Resultado | Contexto |
|---|---|---|
| `test_163` (k=5, BF16 fusionado) | 32,39 % | Este adaptador (LoRA r=64, seed 42) |
| `test_163` (k=5, BF16 fusionado) | 31,66 % | Media de LoRA, 2 semillas |
| `test_163` (k=5, BF16 fusionado) | 36,20 % | Media de FFT, 2 semillas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es el test ciego interno `test_163` descrito en la model card.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explicita. Como referencia, el entrenamiento LoRA del base 2B reporta 8,579 GiB de VRAM asignada por GPU en BF16 con 16K de contexto y DDP de 4 procesos; la inferencia fusionada en BF16 de un modelo de 2B suele requerir del orden de 4-6 GB, pero este dato no esta confirmado en la informacion.
- GPU recomendadas: no disponible. El entrenamiento se ejecuto en un contenedor NGC PyTorch 25.11 con CUDA 13.0 y 4 GPUs en DDP; el modelo concreto de GPU no se indica.
- Cabe en GPU de consumo: no disponible de forma confirmada; por tamano del base (2B) es plausible en GPUs de 8-12 GB en BF16 o cuantizado, pero la informacion no lo verifica.
- Opciones de despliegue: vLLM 0.32.0 solo tras fusionar el LoRA en BF16; llama.cpp, Ollama y TGI no se mencionan en la informacion. El autor proporciona `scripts/training/merge_lora.py` para la fusion.
- Latencia y throughput: no disponible para inferencia. En entrenamiento se reportan 3,538 s por paso, 9.002,2 tokens/s por GPU y 36.008,7 tokens/s totales con 4 GPUs.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (`test_163`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA r=64 sobre Qwen3.5-2B) | Base 2B + LoRA 0,2 GB | 16K en entrenamiento | 32,39 % | no disponible | Hugging Face (0 descargas, 0 likes) |
| LoRA media 2 semillas sobre Qwen3.5-2B | Base 2B + LoRA | 16K en entrenamiento | 31,66 % | no disponible | Resultado agregado del autor |
| FFT media 2 semillas sobre Qwen3.5-2B | Base 2B | 16K en entrenamiento | 36,20 % | no disponible | Resultado agregado del autor |

No se dispone de comparativas con otros modelos publicos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El artefacto es un adaptador LoRA, no un modelo autonomo: requiere cargar `Qwen/Qwen3.5-2B` y, para servido en vLLM 0.32.0, fusionarlo en BF16 con `scripts/training/merge_lora.py`.
- Riesgo de fallo silencioso en vLLM 0.32.0: los pesos `base_model.model.model.layers.*` se ignoran sin aviso en `Qwen3_5ForConditionalGeneration`; el autor lo documenta explicitamente.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador ni las condiciones heredadas del base `Qwen/Qwen3.5-2B`.
- Idiomas soportados no disponibles: no se documenta cobertura multilingue.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no evaluado en la informacion; el unico benchmark reportado es `test_163` con 32,39 %, inferior a la media de FFT (36,20 %).
- Contexto: el entrenamiento se realizo a 16K tokens; no se especifica el contexto maximo efectivo tras el ajuste.
- Repositorio con 0 descargas y 0 likes y creado en diciembre de 2026: sin validacion externa de la comunidad.
- El benchmark `test_163` no esta descrito en detalle (composicion, metrica exacta, dominio), por lo que su comparabilidad con benchmarks publicos es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/obito97/cheap-sft-s3-qwen4-synth-qwen35-2b-lora-r64-s42
- Repositorio `cheap-sft`: https://github.com/pmahdavi/cheap-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
