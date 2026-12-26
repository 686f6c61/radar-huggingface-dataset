# zenlm/zen7-coder-35b-a3b-loop-lora

## Resumen

Zen7-Coder-35B-A3B Looped LoRA (`zenlm/zen7-coder-35b-a3b-loop-lora`) es un adaptador LoRA de codigo agentico publicado por ZenLM (Hanzo AI y Zoo Labs Foundation) el 15 de diciembre de 2026. No es un modelo autonomo: es un paquete de adaptadores que debe cargarse sobre el checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit`, un modelo MoE hibrido de 35B parametros totales y 3B activos en cuantizacion de 3 bits para MLX.

El adaptador anade dos piezas: un LoRA de rango 16 (5,014M parametros entrenables) orientado a tareas de programacion y un adaptador de profundidad recurrente "Looped-Zen 7" que reutiliza las capas fisicas L12-L27 con T=3 pasadas, generando 72 capas virtuales efectivas. El resultado es un modelo con profundidad efectiva ampliada sin incrementar el numero de pesos, una tecnica de eficiencia computacional relevante para despliegue en Apple Silicon.

Su relevancia practica es limitada pero especifica: sirve como referencia reproducible de entrenamiento LoRA sobre un MoE hibrido con atencion lineal Gated DeltaNet, e incluye un runner MLX fijado por commit y hashes SHA-256 verificables. El propio autor advierte que es un "pinned research adapter bundle" y remite a la release canonica `zenlm/zen7-coder-35b-a3b-mlx-4bit` para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated DeltaNet + atencion completa; LoRA sobre modelo base; profundidad recurrente (looped transformer) L12-L27 |
| Parametros totales | Modelo base: 35B (MoE). Adaptador LoRA: 5,014M parametros entrenables (0,009% del total); adaptador de bucle: 24.515.568 bytes (~24,5 MB) |
| Parametros activos | 3B (A3B del modelo base) |
| Longitud de contexto | No disponible en la informacion del adaptador (la API alojada del autor anuncia 1M de contexto) |
| Tipos de cuantizacion | Base en 3 bits MLX (ternaria AbsMean 1,58-bit segun la model card); el adaptador se enlaza estrictamente a esa cuantizacion |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (adaptador LoRA); adaptador de bucle MIT |
| Formato de pesos | safetensors (MLX): `adapters.safetensors` (20.076.542 bytes) y `loop_adapter_mlx.safetensors` (24.515.568 bytes) |

## Arquitectura y entrenamiento

El modelo base es `zen7_hybrid_moe`: 40 capas fisicas, 256 expertos MoE enrutados, combinacion de atencion lineal Gated DeltaNet con atencion completa y PLE. El adaptador LoRA tiene rango 16, escala 16,0 y 24 capas, y ataca a las proyecciones `self_attn.{q,k,v,o}_proj` y a `mlp.shared_expert.{gate,up,down}_proj`, dejando congelados los expertos MoE dispersos y las capas GDN. El adaptador de profundidad recurrente configura `core_start=12, core_end=28`, `num_passes=3` y `mixer_layers=[15, 19, 23, 27]`, lo que da 72 capas virtuales (`12 + 3*16 + 12`); pasar de 3 pasadas es experimental y las compuertas de bucle se saturan en `max_trained_passes - 1`.

El entrenamiento se realizo con MLX en un Apple M1 Max: 180 iteraciones sobre el subconjunto `data/zen7-coder` de `hanzoai/zen-agentic-dataset`, optimizador AdamW, decaimiento coseno de 1e-4 a 1e-5 con warmup de 15 pasos, `max_seq_length=384`, `seed=43`, `grad_checkpoint=true` y `mask_prompt=true`. La perdida de validacion bajo de 4,286 a 1,245/1,267 (una reduccion de entre -3,02 y -3,04 nats). No se documenta RLHF, DPO ni datos de entrenamiento adicionales mas alla de ese dataset.

## Capacidades

- Generacion de texto y de codigo orientada a tareas de programacion agentica (pipeline `text-generation`).
- Profundidad recursiva efectiva de 72 capas virtuales con 3 pasadas sobre el nucleo L12-L27, sin coste adicional de parametros.
- Compresion ternaria 1,58-bit AbsMean heredada del modelo base, pensada para ejecucion en memoria unificada de Apple Silicon.
- Capacidad de ejecucion end-to-end verificada en MLX con el runner `zen7_loop_ternary.py` (script fijado por commit).
- Soporte de tool calling, function calling, uso de agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Investigacion de arquitecturas looped transformer: el bundle permite reproducir un adaptador de profundidad recurrente con metadatos y pesos verificables (SHA-256), lo que facilita comparar T=3 frente a un modelo no recursivo.
- Experimentos de eficiencia en Apple Silicon: el punto de referencia medido (16,1-16,4 tok/s con 24,69-24,71 GB de RAM unificada en un M1 Max) sirve para calibrar expectativas de despliegue local de un MoE de 35B en 3 bits.
- Pruebas de enrutamiento LoRA sobre MoE congelado: permite experimentar con adaptadores de rango bajo en `shared_expert` y proyecciones de atencion sin tocar los 256 expertos.
- Evaluacion de fallos de generacion de codigo: los smoke tests publicados documentan un fallo concreto de empaquetado en base 3 en Rust, util como caso de estudio de modos de fallo en modelos cuantizados y bucles recurrentes.
- Reproduccion de pipelines de entrenamiento LoRA con `mlx_lm.lora`: la configuracion portatil y los hiperparametros exactos permiten repetir el experimento en un entorno limpio.
- Integracion en pipelines de investigacion de agentes de codigo: el adaptador esta etiquetado como `coder` y entrenado sobre un dataset agentico, aunque su uso en produccion requiere validar antes la release canonica de 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card proporciona perdida de validacion y tests de arranque sin puntuacion, que el propio autor declara explicitamente que no son benchmarks de capacidad:

| Metrica | Valor |
|---|---|
| Perdida de validacion (inicio -> final, 180 iteraciones) | 4,286 -> 1,267 |
| Mejor perdida de validacion | 1,245 |
| Throughput de generacion (T=3, 72 capas virtuales) | 16,1-16,4 tok/s (16,3 tok/s en generacion de Rust) |
| Memoria pico en M1 Max | 24,69-24,71 GB de RAM unificada |
| Test de codigo Rust (empaquetado de 5 trits en u8) | FAIL (desplazamiento incorrecto en lugar de acumulacion Horner en base 3) |

## Requisitos de hardware

- Memoria pico medida del conjunto (base 3-bit + LoRA + bucle T=3): 24,69-24,71 GB de RAM unificada en Apple M1 Max.
- Ejecucion en GPU consumer con arquitectura NVIDIA: no disponible; el adaptador esta ligado a la libreria MLX y no se documenta soporte fuera de Apple Silicon.
- GPU Apple Silicon: recomendable al menos 32 GB de memoria unificada dado el pico medido.
- El script `zen7_loop_ternary.py` bloquea la carga entre cuantizaciones distintas (por ejemplo, sobre un base ternario) salvo que se pase `--allow-parent-mismatch`.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este adaptador.
- Latencia y throughput: 16,1-16,4 tok/s de generacion; 25,9-110,0 tok/s de prefill segun el test.
- El modelo base debe obtenerse por separado: el repositorio ocupa 0,0 GB y solo contiene el payload de adaptadores (~44,6 MB) y el runner.

## Comparativa con modelos similares

No hay datos de benchmarks ni de modelos comparables en la informacion proporcionada. La referencia natural es la propia familia Zen 7, cuyo autor cita como release canonica `zenlm/zen7-coder-35b-a3b-mlx-4bit`:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Uso recomendado segun el autor |
|---|---|---|---|---|---|
| zenlm/zen7-coder-35b-a3b-loop-lora | 35B totales / 3B activos + 5,014M LoRA | No disponible | Base 3 bits MLX | Apache-2.0 (bucle: MIT) | Investigacion con adaptador fijado |
| zenlm/zen7-coder-35b-a3b-mlx-4bit | 35B totales / 3B activos | No disponible | 4 bits MLX | Apache-2.0 | Release canonica para produccion |
| zenlm/zen7-35b-a3b-mlx-3bit | 35B totales / 3B activos | No disponible | 3 bits MLX | No disponible | Checkpoint base requerido |

Contexto anunciado para la API alojada del autor: 1M tokens en los modelos `zen7-mini`, `zen7`, `zen7-coder` y `zen7-cyber`.

## Limitaciones y advertencias

- No es un modelo autonomo: sin `zenlm/zen7-35b-a3b-mlx-3bit` en el commit exacto `0616102dbedf4746b6f5174344029de1a59f9a6e` no puede cargarse; el script bloquea desajustes de cuantizacion.
- Entrenamiento muy corto: 180 iteraciones con secuencia maxima de 384 tokens, lo que limita la profundidad de las capacidades adquiridas.
- Mas de 3 pasadas de bucle es experimental y las compuertas se saturan en `max_trained_passes - 1`.
- El unico test de generacion de codigo publicado con veredicto falla (empaquetado de trits en `u8`), por lo que no hay evidencia publicada de calidad de codigo.
- El autor lo etiqueta explicitamente como bundle de investigacion y remite a la release de 4 bits para la version canonica.
- Sin descargas ni likes en el momento de la consulta (0/0), lo que implica ausencia de validacion externa.
- Idiomas soportados no disponibles; no se puede asumir cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible, pero no hay evaluaciones independientes que los descarten.
- Licencia Apache-2.0 permite uso comercial del adaptador; el adaptador de bucle se declara MIT, sin restricciones adicionales conocidas.

## Enlaces

- Repositorio principal: https://huggingface.co/zenlm/zen7-coder-35b-a3b-loop-lora
- Modelo base (MLX 3-bit): https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Release canonica de 4 bits: https://huggingface.co/zenlm/zen7-coder-35b-a3b-mlx-4bit
- Organizacion ZenLM: https://huggingface.co/zenlm
- API alojada: https://api.hanzo.ai
- Dataset y runner: https://github.com/hanzoai/zen-agentic-dataset (repo citado; no se ha verificado en la busqueda web)
- Paper, blog o demo: no disponibles en la informacion proporcionada.
