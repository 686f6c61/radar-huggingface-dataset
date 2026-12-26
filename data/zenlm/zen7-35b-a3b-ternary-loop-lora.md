# zenlm/zen7-35b-a3b-ternary-loop-lora

## Resumen

Zen7-35B-A3B Ternary + Looped LoRA (`zenlm/zen7-35b-a3b-ternary-loop-lora`) es un paquete de adaptadores LoRA publicado por Hanzo AI y Zoo Labs Foundation para el modelo base Zen 7 35B-A3B. No es un modelo completo: combina un adaptador LoRA de identidad y runtime nativo con un adaptador recurrente "Looped-Zen 7" que extiende la profundidad efectiva de la red de 40 a 72 capas virtuales mediante tres pasadas sobre el nucleo de capas 12 a 27. El paquete se distribuye en formato MLX, pensado para ejecutarse en Apple Silicon, y requiere descargar por separado el checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit`.

El modelo subyacente es un transformer hibrido con mezcla de expertos (`zen7_hybrid_moe`): 40 capas fisicas, 256 expertos enrutados y atencion combinada Gated DeltaNet (lineal) mas atencion completa, con PLE. Sobre ese tronco se aplica una compresion ternaria de 1,58 bits mediante cuantizacion Lloyd-Max sobre los 25,77B de parametros MoE enrutados, y los adaptadores LoRA (rank 16, 5,014M de parametros entrenables) se entrenan sobre la base ya cuantizada.

Su relevancia es fundamentalmente de investigacion: documenta de forma reproducible una receta de compresion ternaria y profundidad recurrente sobre un MoE de ~35B, con trazabilidad de commits y hash de pesos. El autor advierte explicitamente de que la base ternaria se obtuvo por doble PTQ (BF16 a 3 bits y despues a 1,58 bits), lo que introduce ruido de cuantizacion en tareas de recuperacion estructurada y generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE (`zen7_hybrid_moe`): 40 capas fisicas, 256 expertos enrutados, atencion Gated DeltaNet lineal + atencion completa, PLE; profundidad recurrente con 3 pasadas sobre capas 12-27 (72 capas virtuales) |
| Parametros totales | 35B (denominacion del modelo); 25,77B de parametros MoE enrutados en 96 tensores (capas 4-35) |
| Parametros activos | A3B (3B activos, segun la nomenclatura del modelo) |
| Longitud de contexto | No disponible en la informacion del adaptador (la API alojada mencionada anuncio 1M de contexto) |
| Tipos de cuantizacion | Ternaria 1,58 bits (Lloyd-Max / TWN sobre {-gamma, 0, +gamma}, group_size=32), almacenada como MLX 2-bit affine sin perdida; base de origen en 3 bits MLX |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (`adapters.safetensors`, `loop_adapter_mlx.safetensors`); requiere checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit` |

## Arquitectura y entrenamiento

El tronco es `zen7_hybrid_moe` con 40 capas fisicas y 256 expertos MoE enrutados. Las capas 0-3 y 36-39, ademas de la atencion densa, la Gated DeltaNet y el experto compartido, se conservan sin cuantizar en ternario; la compresion se aplica a los 96 tensores de las capas 4-35, que suman 25,77B de parametros. El cuantizador ternario usa Lloyd-Max / TWN con convergencia en 3 iteraciones, `group_size=32`, una densidad media de ceros de 0,3223 y una entropia media de 1,5846 bits por trit. El resultado ocupa 22,96 GB en MLX 2-bit affine, frente a 24,57 GB de la fuente de 3 bits (1,070x de compresion) y 20,06 GB en base 3 teorica (1,225x).

La componente recurrente ("looped transformer") define `core_start=12`, `core_end=28`, `num_passes=3`, `max_trained_passes=3` y mixers en las capas 15, 19, 23 y 27, con Open-Channel v4 (`delta_rms_match=true`). Esto produce 72 capas virtuales (`12 + 3*16 + 12`); mas de 3 pasadas se marca como experimental porque las puertas de bucle se saturan a `max_trained_passes - 1`. El adaptador LoRA tiene `rank=16`, `scale=16.0`, `num_layers=24` y ataca `self_attn.{q,k,v,o}_proj` y `mlp.shared_expert.{gate,up,down}_proj`; los 256 expertos dispersos y la GDN `linear_attn` quedan congelados.

El entrenamiento del adaptador se hizo en Apple M1 Max con MLX: 180 iteraciones sobre `hanzoai/zen-agentic-dataset` (subconjunto `data/zen7-identity`), `AdamW`, decaimiento coseno de 1e-4 a 1e-5 con 15 de warmup, `max_seq_length=384`, `seed=42`, `grad_checkpoint=true` y `mask_prompt=true`. La perdida de validacion bajo de 4,833 a 0,763 en esas 180 iteraciones. No se menciona RLHF ni DPO. El runner `zen7_loop_ternary.py` exige compatibilidad de cuantizacion con el padre salvo que se pase `--allow-parent-mismatch`.

## Capacidades

- Generacion de texto autoregresiva en modo chat e identidad base (el adaptador se entreno sobre datos de identidad, no sobre instrucciones generales).
- Razonamiento y generacion de codigo heredados del tronco Zen 7 35B-A3B, aunque el propio autor advierte de degradacion por doble PTQ en listas de varios elementos y codigo estructurado.
- Profundidad de computo ampliable en inferencia: hasta 3 pasadas sobre el nucleo (72 capas virtuales) frente a 40 capas fisicas.
- Arquitectura Mixtral-like de enrutamiento disperso: 3B activos de 35B, lo que reduce el coste por token frente a un denso equivalente.
- Atencion hibrida GDN lineal mas completa: mezcla contextos largos con atencion exacta en capas seleccionadas.
- Etiquetas think: no documentadas en la model card del adaptador; no se puede confirmar soporte de modo pensamiento.
- Tool calling y function calling: no documentados en este adaptador.
- Capacidades de vision o audio: no disponibles (pipeline solo `text-generation`).
- Multilingue: no documentado; los idiomas del repositorio aparecen como no disponibles.

## Casos de uso

- Investigacion de compresion extrema: usar el bundle para reproducir la receta Lloyd-Max ternaria sobre un MoE de 25,77B de parametros enrutados y medir la perdida de calidad frente al base de 3 bits en M1 Max o equipos Apple.
- Experimentacion con transformers recurrentes: validar el efecto de 1, 2 y 3 pasadas sobre las capas 12-27 en tareas de razonamiento, comparando con el tronco de 40 capas sin bucle.
- Pruebas de identidad y papel en modelos base: el adaptador se entreno sobre `data/zen7-identity`, asi que sirve como caso de estudio de alineacion de identidad con LoRA de bajo rango (5,014M de parametros).
- Desarrollo de pipelines MLX locales: integrar `mlx_lm.lora` y el runner `zen7_loop_ternary.py` en entornos de investigacion sin GPU NVIDIA, aprovechando la memoria unificada de Apple Silicon (23,08 GB de pico observados).
- Analisis de cuantizacion: cuantificar la diferencia entre doble PTQ (usada aqui) y un QAT directo desde BF16, documentando el impacto en recuperacion de listas y generacion de codigo.
- Laboratorio de arquitectura hibrida GDN: estudiar como la atencion lineal combinada con atencion completa se comporta al reducir precision de pesos, util para disenar modelos de borde.
- Pruebas de velocidad en Apple Silicon: el propio autor registra 6,9 tok/s con adaptador y 20,0 tok/s sin adaptador como referencia de throughput en M1 Max.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los datos numericos reportados se limitan a la perdida de validacion del entrenamiento y a una comprobacion informal de humo:

| Metrica | Valor |
|---|---|
| Perdida de validacion (iter 1 a iter 180) | 4,833 -> 0,763 nats |
| Perdida de validacion (iter 45 / 90) | 2,036 / 1,086 |
| Throughput en Apple M1 Max con adaptador | 6,9 tok/s |
| Throughput en Apple M1 Max sin adaptador | 20,0 tok/s |
| Memoria unificada pico | 23,08 GB |
| Tamano del adaptador LoRA | 5.014M parametros (20.076.542 bytes) |
| Tamano del adaptador recurrente | 24.515.568 bytes |
| Densidad de ceros ternaria | 0,3223 |
| Entropia ternaria | 1,5846 bits/trit |

## Requisitos de hardware

- Inferencia solo sobre Apple Silicon con MLX: el bundle esta ligado a libreria `mlx` y al checkpoint `zenlm/zen7-35b-a3b-mlx-3bit`, no a safetensors estandar para CUDA.
- Memoria estimada: ~23 GB de memoria unificada en el equipo de referencia (Apple M1 Max); el peso base ternario ocupa 22,96 GB en MLX 2-bit affine.
- No cabe en GPU consumer de 24 GB convencionales (RTX 4090) sin portar los pesos fuera del flujo MLX, lo que la documentacion no cubre.
- Opciones de despliegue documentadas: `mlx_lm.lora` y el runner `zen7_loop_ternary.py`; no se documenta vLLM, TGI ni llama.cpp.
- Throughput estimado medido: 6,9 tok/s con adaptador activo y 20,0 tok/s en la comprobacion previa al adaptador; el bucle de 3 pasadas supone carga computacional adicional frente a un solo paso.
- Ajuste de memoria: `grad_checkpoint=true` y `mask_prompt=true` forman parte de la configuracion de entrenamiento, no de inferencia; el adaptador recurrente suma 24,5 MB.

## Comparativa con modelos similares

No hay datos de benchmarks del adaptador, asi que la comparativa es estructural.

| Modelo | Parametros / activos | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| `zenlm/zen7-35b-a3b-ternary-loop-lora` (este) | 35B / 3B activos, 25,77B enrutados en ternario | no disponible | Apache-2.0 | MLX safetensors (adaptador) + base MLX 3-bit | Investigacion, doble PTQ, solo Apple Silicon |
| `zenlm/zen7-35b-a3b-mlx-3bit` | 35B / 3B activos | no disponible | Apache-2.0 | MLX 3-bit | Base de la que deriva el adaptador; sin ruido de doble PTQ |
| `zenlm/zen7-35b-a3b` (release canonico) | 35B / 3B activos | 1M en API alojada | Apache-2.0 | checkpoint completo | Release de produccion con `hanzo-engine`, Polar KV, DFlash-2 |
| Mixtral 8x7B | 46,7B / 12,9B activos | 32k | Apache-2.0 | safetensors, GGUF | MoE densamente disponible en ecosistema CUDA; mucho mas coste por token |

El bundle no se compara con modelos como Qwen o DeepSeek porque la informacion disponible no aporta resultados que permitan una comparacion numerica fiable.

## Limitaciones y advertencias

- No es un modelo autonomo: el adaptador requiere obligatoriamente el checkpoint base `zenlm/zen7-35b-a3b-mlx-3bit` y un entorno MLX; sin ese emparejamiento no funciona.
- Doble PTQ documentado: la base ternaria se genero cuantizando de BF16 a 3 bits y luego a 1,58 bits, sin QAT de MoE. El autor advierte de degradacion en recuperacion de listas de varios elementos y en generacion de codigo estructurado.
- Mas de 3 pasadas de bucle son experimentales: las puertas se saturan a `max_trained_passes - 1` y no se garantiza la coherencia.
- Entrenamiento corto: 180 iteraciones con `max_seq_length=384` y solo 5,014M de parametros entrenables; el adaptador cubre identidad, no capacidad general.
- La comprobacion de humo es "no evaluada": no constituye una medida de calidad.
- Riesgo de alucinacion: no cuantificado en la informacion; al tratarse de un modelo base con adaptador de identidad, conviene asumir riesgo alto en datos factuales.
- Idiomas y sesgos: no disponibles en la documentacion.
- Licencia Apache-2.0: uso comercial permitido en principio, pero el peso ternario derivado puede heredar condiciones del checkpoint base; conviene revisar la ficha de `zenlm/zen7-35b-a3b-mlx-3bit`.
- Sin resultados de benchmarks: no hay base publicada para elegir este paquete frente a alternativas en produccion.
- Repo de 0,0 GB y 0 descargas: el paquete de adaptadores es pequeno (~45 MB) y su adopcion es practicamente nula en el momento de la ficha.
- Arquitectura hibrida GDN: el soporte en herramientas de terceros (vLLM, llama.cpp) no esta documentado.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Checkpoint base MLX 3-bit: https://huggingface.co/zenlm/zen7-35b-a3b-mlx-3bit
- Release canonico Zen 7 35B-A3B: https://huggingface.co/zenlm/zen7-35b-a3b
- Organizacion en Hugging Face: https://huggingface.co/zenlm
- API alojada: https://api.hanzo.ai
- Dataset y configuraciones: `hanzoai/zen-agentic-dataset` (commit `935aaa93a52055ee78cb96961c42dcf95a9a6533`)
- Paper, blog o demo especificos del adaptador: no disponibles en la informacion proporcionada.
