# Sor0ush/table4-grpo-qwen3-0.6b

## Resumen

`table4-grpo-qwen3-0.6b` es un ajuste fino del modelo base `Qwen/Qwen3-0.6B` (596.049.920 parametros) realizado por el usuario Sor0ush mediante GRPO (Group Relative Policy Optimization) con la libreria TRL sobre un entorno OpenEnv alojado en Maritime. El entorno entrega al agente un contenedor Linux sin red con el repositorio `TLCQM` fijado en el commit `428dfc0`, donde cada llamada a herramienta es un comando bash y el comando `submit` ejecuta un verificador oculto de 13 comprobaciones que puntua la reproduccion de la Tabla 4 del articulo *Transfer Learning Through Conditional Quantile Matching* (arXiv:2602.02358).

El propio autor lo describe explicitamente como una "wiring run, not a trained policy": el objetivo del experimento era validar la cadena completa entrenador de GPU en Hugging Face ↔ entorno Maritime ↔ facturacion de HF Jobs, no obtener una politica competente. La recompensa del verificador se mantuvo en 0.0 durante los 6 pasos de entrenamiento, y la unica senal de recompensa registrada (0.0125–0.0575) proviene de un termino de shaping puramente exploratorio (`0.02 × min(commands, 5)`).

Es relevante ahora como artefacto reproducible de infraestructura de RL con tool calling sobre entornos aislados, y como caso documentado de por que un modelo de 0.6B no puede resolver una tarea de reproduccion numerica multi-paso sin un entrenamiento sustancial. No debe emplearse como modelo de proposito general ni como sustituto del base `Qwen/Qwen3-0.6B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 596.049.920 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en safetensors en precision completa) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3-0.6B` y se ajusta con GRPO usando TRL 1.20.0 mediante un script (`train_grpo_maritime.py`) que emplea `environment_factory` y un rollout con tool calling. El entrenamiento se ejecuto en 1× A10G (`a10g-small`), con 8m08s de tiempo total de pared y 341.5 s de entrenamiento efectivo, completando 6 de 6 pasos. La configuracion de rollout fue de 8 generaciones por paso, hasta 512 tokens de completion y hasta 4 rondas de herramienta bash por rollout. Se registraron entre 2.25 y 2.875 llamadas a herramienta por rollout, sin fallos de herramienta.

La recompensa del entorno se define como `reward = passed / 13` sobre un verificador oculto que comprueba la recuperacion del offset historico del simulador, la agregacion de medias por (tamano objetivo × semilla) y la comparacion de alineamiento y MSE. Durante el run, la recompensa del verificador fue 0.0 en todos los pasos; la recompensa de entrenamiento oscilo entre 0.0125 y 0.0575, correspondiente integramente al termino de shaping `0.02 × min(commands, 5)` anadido para que los rollouts dentro de un episodio tuvieran gradiente no nulo. `train_loss` vario entre −0.20 y −0.54 sin tendencia, consistente con ruido de GRPO sobre una recompensa plana. No se aplico RLHF ni DPO; el unico mecanismo de optimizacion fue GRPO sobre la recompensa del entorno.

## Capacidades

- Generacion de texto en el dominio general heredado de Qwen3-0.6B (capacidad no evaluada en este ajuste).
- Tool calling mediante comandos bash ejecutados en un contenedor Linux aislado sin red: el modelo emite llamadas que hacen round-trip al contenedor del entorno Maritime.
- Razonamiento multi-paso limitado a un maximo de 4 rondas de herramienta por rollout y 512 tokens de completion.
- Interaccion con un verificador externo que devuelve una puntuacion escalar (0 a 1 en pasos de 1/13).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio, modo thinking ni function calling generico fuera del entorno de entrenamiento.

## Casos de uso

- Validacion de infraestructura de RL con tool calling: el modelo sirve como sujeto de prueba para verificar que la cadena entrenador de HF ↔ entorno OpenEnv en Maritime ↔ facturacion de HF Jobs funciona de extremo a extremo, tal como demuestra este run con 6 pasos completados y cero fallos de herramienta.
- Reproduccion de experimentos de investigacion en entornos aislados: permite probar entornos con verificadores ocultos y contenedores sin red antes de escalar a modelos mayores, usando el modelo como politica de referencia barata.
- Pruebas de resistencia a reward hacking: el entorno incluye comprobaciones anti-trampa (el verificador recalcula `w1_ratio30` desde `repro/repro_raw.csv`, de modo que copiar cifras del articulo puntua cerca de 0.0), y este modelo permite ejercitar esas defensas con bajo coste computacional.
- Desarrollo de scripts de entrenamiento GRPO con TRL: el script `train_grpo_maritime.py` y la configuracion de rollout (8 generaciones, 512 tokens, 4 rondas bash) sirven como plantilla reproducible para otros entornos OpenEnv.
- Benchmarking de modelos pequenos en tareas de reproduccion numerica: el resultado de 0.0 en el verificador de 13 comprobaciones establece una linea base honesta frente a la cual medir modelos de mayor tamano o entrenamientos mas largos.
- Analisis de senales de recompensa en RL: el run documenta como un termino de shaping exploratorio (`0.02 × min(commands, 5)`) produce gradiente no nulo con recompensa del verificador plana, util para disenar funciones de recompensa en entornos similares.

## Benchmarks y rendimiento

Evaluacion en el verificador oculto de 13 comprobaciones de la Tabla 4 (`reward = passed / 13`):

| Modelo | Recompensa del verificador en held-out | Notas |
|---|---:|---|
| Base `Qwen/Qwen3-0.6B` | 0.0 | No completa la reproduccion numerica multi-paso sin entrenamiento |
| `table4-grpo-qwen3-0.6b` (6 pasos GRPO) | 0.0 | Run de cableado: recompensa de shaping exploratorio 0.0125–0.0575 (`0.02 × min(commands, 5)`), recompensa del verificador 0.0 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 2.4 GB, lo que da una cota superior para pesos en precision completa.
- GPU empleada en entrenamiento: 1× A10G (`a10g-small`), con 341.5 s de entrenamiento efectivo y 8m08s de tiempo total de pared para 6 pasos.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado en la informacion proporcionada; por el tamano de pesos (596M parametros, repo de 2.4 GB) es plausible en GPUs de consumo con suficiente VRAM, pero no hay dato explicito.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (tags del Hub). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Tabla 4 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `Sor0ush/table4-grpo-qwen3-0.6b` | 596.049.920 | No disponible | 0.0 (verificador de 13 checks) | Apache 2.0 | Hugging Face Hub |
| `Qwen/Qwen3-0.6B` (base) | 596.049.920 | No disponible | 0.0 (verificador de 13 checks) | Apache 2.0 | Hugging Face Hub |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada por el autor es frente al modelo base, con resultado identico de 0.0 en el verificador. No se proporcionan datos de modelos alternativos de 0.6B ni de otros ajustes GRPO sobre el mismo entorno.

## Limitaciones y advertencias

- El autor declara explicitamente que es un "wiring run, not a trained policy": no debe usarse como modelo de proposito general ni como sustituto del base `Qwen/Qwen3-0.6B`.
- Recompensa del verificador 0.0 en todos los pasos: el modelo no reproduce la Tabla 4 ni completa la tarea de reproduccion numerica multi-paso.
- La unica senal de recompensa registrada (0.0125–0.0575) proviene de un termino de shaping exploratorio, no de exito real en la tarea; `train_loss` sin tendencia entre −0.20 y −0.54 indica ruido de GRPO sobre recompensa plana.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; por el tamano (0.6B) y la ausencia de entrenamiento efectivo, es esperable un riesgo alto en tareas numericas y de razonamiento.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es funcional para tareas reales segun la propia documentacion.
- Caveat para produccion: el entorno de entrenamiento es un contenedor Linux sin red con verificador oculto; el modelo no ha sido evaluado fuera de ese entorno.
- Los tags incluyen referencias a `neurips-2026` y `arxiv:2602.02358`; la fecha de creacion del repositorio (2026-12-11) y el contexto del experimento deben tenerse en cuenta al citarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sor0ush/table4-grpo-qwen3-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Entorno OpenEnv (Space): https://huggingface.co/spaces/Sor0ush/table4-repro-gym
- Space de reproduccion (organizacion): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/repro-2602-02358-tlcqm
- Space OpenEnv (organizacion): https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/openenv-2602-02358-tlcqm
- Dataset de la Tabla 4: https://huggingface.co/datasets/Sor0ush/tlcqm-table4-repro
- Traza del agente Cursor: https://huggingface.co/datasets/Neurips-2026-MLIntern-Repro/trace-2602-02358-tlcqm-cursor
- Articulo *Transfer Learning Through Conditional Quantile Matching*: https://arxiv.org/abs/2602.02358
- Articulo referenciado en tags (GRPO): https://arxiv.org/abs/2402.03300
- Dashboard de metricas (Trackio): https://Sor0ush-table4-openenv-grpo-trackio.hf.space?project=table4-openenv-grpo&runs=Sor0ush-1797033151&sidebar=collapsed
- Job de entrenamiento: https://huggingface.co/jobs/Sor0ush/6b1c8c5583f78225c49f260d
