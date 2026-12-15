# zenlm/zen7-35b-a3b-ternary-loop-lora

## Resumen

Zen7-35B-A3B es un adaptador LoRA de identidad general y runtime nativo para el modelo base Qwen/Qwen4-35B-A3B, desarrollado por Hanzo AI y Zoo Labs Foundation (501(c)(3)) y publicado bajo licencia Apache-2.0. Se distribuye como un paquete compacto de unos 19 MB con 5,014 millones de parametros entrenables (rank 16, scale 16,0), pensado para acoplarse a una base Qwen4-35B-A3B comprimida a 1,58 bits mediante cuantizacion ternaria Lloyd-Max y a un adaptador de profundidad recurrente (looped transformer) que expande el modelo a 72 capas virtuales con T=3 pasadas.

El modelo resuelve dos problemas concretos: por un lado, fija una identidad estable y un comportamiento de runtime nativo ("Zen 7") sobre el modelo base sin reentrenar los expertos MoE; por otro, demuestra un pipeline de compresion ternaria de 1,58 bits sobre los 25,77B de parametros enrutados del MoE, reduciendo el peso a 22,71 GB en MLX 2-bit o 19,81 GB en PTQ1_0 base-3. Es relevante ahora porque combina tecnicas emergentes (cuantizacion ternaria de MoE, looped depth, LoRA de bajo rango) en un flujo reproducible sobre Apple Silicon (MLX), con recibos empiricos de entrenamiento y de inferencia publicados.

El alcance es experimental: el propio autor advierte que la base ternaria se genero con doble PTQ (BF16 -> 3-bit -> 1,58-bit) sin QAT sobre los expertos MoE, lo que introduce ruido en tareas de recuperacion de listas y generacion de codigo estructurado. La ficha refleja esa naturaleza experimental y la ausencia de datos publicos sobre benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Gated DeltaNet linear attention + full attention, PLE) con looped depth en capas L12..27; base Qwen4-35B-A3B, 40 capas fisicas, 256 expertos MoE enrutados |
| Parametros totales | 35B en el modelo base; 25,77B de parametros MoE enrutados comprimidos a ternario; adaptador LoRA de 5,014M parametros (0,009 % del total) |
| Parametros activos | No disponible de forma explicita; el sufijo A3B del base sugiere ~3B activos, pero el dato no figura en la informacion proporcionada |
| Longitud de contexto | No disponible (max_seq_length de entrenamiento del adaptador: 384) |
| Tipos de cuantizacion | Ternaria 1,58 bits Lloyd-Max/TWN sobre {-gamma, 0, +gamma} (group_size=32, 3 iteraciones L2-optimas); MLX 2-bit affine sin perdida (u = q + 1, 0,0 ULP round-trip); base-3 PTQ1_0 (1,60 bpw) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (el metadato upstream loop_adapter_mlx.json es MIT) |
| Formato de pesos | adapters.safetensors (MLX LoRA, ~19 MB), adapter_config.json, ternary_manifest.json, loop_adapter_mlx.json |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un MoE de 40 capas fisicas con 256 expertos enrutados y atencion hibrida Gated DeltaNet (lineal) mas atencion completa, con PLE. Sobre esa base se aplican tres piezas: (1) compresion ternaria de 25.769.803.776 parametros enrutados en 96 tensores (capas L4..35), preservando las capas de borde 0..3 y 36..39, la atencion densa, GDN y el experto compartido; (2) profundidad recurrente en el bloque L12..27 (core_start=12, core_end=28, num_passes=3, mixer_layers=[15, 19, 23, 27], Open-Channel v4 con delta_rms_match=true), que produce 72 capas virtuales (12 + 3*16 + 12); y (3) un adaptador LoRA de rango 16 y escala 16,0 sobre 24 capas, dirigido a self_attn.{q,k,v,o}_proj y mlp.shared_expert.{gate,up,down}_proj, con todos los expertos MoE dispersos y la linear_attn GDN congelados.

El cuantizador ternario es un Lloyd-Max/TWN de forma cerrada con 3 iteraciones L2-optimas sobre el conjunto {-gamma, 0, +gamma} con group_size=32. Las estadisticas publicadas son densidad media de ceros del 32,23 % y entropia media de 1,5846 bits/trit, con un peso resultante de 22,71 GB en MLX 2-bit o 19,81 GB en PTQ1_0 base-3 (1,60 bpw, 1,228x frente a la fuente de 3 bits). El entrenamiento del adaptador se realizo en Apple M1 Max con MLX: 180 iteraciones, AdamW, decaimiento coseno de 1e-4 a 1e-5 con warmup de 15, max_seq_length=384, seed=42, grad_checkpoint=true y mask_prompt=true. La perdida de validacion paso de 4,833 a 0,763 (-4,07 nats en 180 iteraciones: iter 1 = 4,833, iter 45 = 2,036, iter 90 = 1,086, iter 180 = 0,763). El autor indica explicitamente que no hubo QAT sobre los expertos MoE y que la base ternaria proviene de doble PTQ.

## Capacidades

- Generacion de texto general con identidad fijada ("Zen7-35B-A3B", atribuida a Hanzo AI y Zoo Labs Foundation) sin system prompt.
- Razonamiento de multiples pasos mediante profundidad recurrente (T=3, 72 capas virtuales) sobre el bloque central L12..27.
- Compresion ternaria de los expertos MoE enrutados, con manifiesto exacto de cuantizacion (densidad de ceros y entropia por tensor).
- Inferencia en Apple Silicon via MLX, con soporte de grad_checkpoint y cuantizacion 2-bit affine sin perdida.
- Adaptador LoRA de bajo rango intercambiable en caliente ("hot-swap") entre bases ternaria 1,58-bit, 3-bit y BF16, al compartir formas de self_attn y shared_expert.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning estructurado: no disponible en la informacion proporcionada (la profundidad recurrente habilita razonamiento iterativo interno, pero no se documenta soporte de agentes).
- Capacidades multilingues: no disponibles.
- Capacidades especiales: looped depth configurable (loop_passes, mixer_layers) y compresion ternaria selectiva por capas (--skip-edge-layers, --scope moe-experts).

## Casos de uso

- Investigacion en cuantizacion ternaria de MoE: el paquete incluye ternary_manifest.json con el recibo exacto (25,77B parametros, z=32,23 %, H=1,5846 bits/trit) y un script zen7_qwen4_loop_ternary.py con subcomandos compress y generate, lo que permite reproducir el pipeline BF16 -> 3-bit -> 1,58-bit y medir el impacto de la doble PTQ frente a QAT nativo.
- Experimentacion con looped transformers: el adaptador loop_adapter_mlx.json (Open-Channel v4, L12..27, T=3) permite variar num_passes y mixer_layers para estudiar el efecto de la profundidad virtual sobre calidad y coste en modelos MoE.
- Prototipado de identidad y system prompt en asistentes: el LoRA fija una identidad estable en prompts sin system prompt (recibo publicado: "Who are you?" devuelve la identidad Zen7 y describe su arquitectura), util como base para asistentes con personalidad controlada y trazable.
- Inferencia local en Apple Silicon: con 22,71 GB en MLX 2-bit o 19,81 GB en PTQ1_0, el modelo cabe en un Mac con 32 GB de memoria unificada (recibo: 23,08 GB de pico y 6,9 tok/s con T=3 y 1,58-bit), adecuado para desarrollo y evaluacion offline sin GPU dedicada.
- Evaluacion comparativa de bases cuantizadas: al compartir formas con self_attn y shared_expert, el mismo LoRA se puede intercambiar entre base ternaria, 3-bit y BF16 para medir degradacion por cuantizacion en tareas concretas (recuperacion de listas, codigo estructurado).
- Docencia y divulgacion tecnica: el bundle es autocontenido (adapters.safetensors, adapter_config.json, ternary_manifest.json, loop_adapter_mlx.json) y permite explicar en un caso real LoRA, PTQ ternaria, Lloyd-Max y looped depth con numeros verificables.
- Base para QAT sobre BF16: el autor recomienda ejecutar Lloyd-Max/QAT directamente desde los pesos BF16 de Qwen/Qwen4-35B-A3B para produccion; este adaptador sirve como punto de partida con formas compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos empiricos publicados son de entrenamiento e inferencia local:

| Metrica | Valor |
|---|---|
| Perdida de validacion (iter 1 -> 180) | 4,833 -> 0,763 (-4,07 nats) |
| Perdida de validacion (iter 45 / 90) | 2,036 / 1,086 |
| Velocidad de inferencia (M1 Max, MLX, T=3, 1,58-bit) | 6,9 tok/s |
| Memoria unificada pico | 23,08 GB |
| Velocidad smoke previa al adaptador | 20,0 tok/s |
| Tamano del adaptador LoRA | ~19 MB (5,014M parametros) |
| Peso de la base ternaria | 22,71 GB (MLX 2-bit) / 19,81 GB (PTQ1_0) |

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: 23,08 GB de pico medidos en Apple M1 Max con base ternaria 1,58-bit y looped T=3; la base ternaria ocupa 22,71 GB en MLX 2-bit y 19,81 GB en PTQ1_0 base-3.
- GPU recomendadas: Apple Silicon con al menos 32 GB de memoria unificada (M1 Max verificado por el autor); en GPU NVIDIA no hay datos publicados, aunque el modelo base Qwen4-35B-A3B y el formato MLX limitan el despliegue directo a entornos Apple o a conversiones adicionales no documentadas.
- Cabe en consumer GPU: si, en Apple Silicon de 32 GB o mas; en GPUs NVIDIA consumer (RTX 4090 de 24 GB) no hay confirmacion en la informacion proporcionada y el peso base de 19,81-22,71 GB dejaria margen muy ajustado.
- Opciones de despliegue: MLX (mlx_lm.lora y el script zen7_qwen4_loop_ternary.py con subcomandos compress y generate); vLLM, llama.cpp, Ollama y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: 6,9 tok/s con T=3 y 1,58-bit en M1 Max; 20,0 tok/s en el smoke previo al adaptador (sin looped depth). No hay datos de latencia por token ni de throughput en batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen7-35B-A3B (este) | 35B base, 25,77B MoE enrutados en ternario, LoRA 5,014M | No disponible (entrenamiento a 384) | 1,58-bit Lloyd-Max/TWN, MLX 2-bit, PTQ1_0 base-3 | Apache-2.0 | Hugging Face (zenlm/zen7-35b-a3b-ternary-loop-lora), 0 descargas, 0 likes |
| Qwen/Qwen4-35B-A3B (base) | 35B MoE, 256 expertos | No disponible | BF16/3-bit segun variante | Apache-2.0 | Hugging Face |
| mlx-community/Qwen4-35B-A3B-3bit-text | 35B MoE | No disponible | 3-bit MLX | Apache-2.0 (heredada) | Hugging Face (mlx-community) |
| sliderforthewin/Looped-Qwen4-35B-A3B | Adaptador de looped depth sobre el mismo base | No disponible | No aplica (metadatos de loop) | MIT | Hugging Face (sliderforthewin) |

La comparativa se limita a variantes del mismo modelo base porque no se han proporcionado datos de modelos comparables de otros autores con cuantizacion ternaria y looped depth simultaneas. No hay datos de rendimiento comparativo entre estas variantes en la informacion disponible.

## Limitaciones y advertencias

- La base ternaria se genero con doble PTQ (BF16 -> 3-bit MLX -> 1,58-bit Lloyd-Max) sin QAT sobre los expertos MoE; el propio autor advierte de ruido de cuantizacion en recuperacion de listas multi-elemento y generacion de codigo estructurado frente a la base 3-bit de un solo paso o a QAT nativo desde BF16.
- Para produccion en 1,58-bit se recomienda ejecutar Lloyd-Max/QAT directamente desde los pesos BF16 de Qwen/Qwen4-35B-A3B; este adaptador solo es compatible en formas (self_attn + shared_expert), no sustituye a un QAT completo.
- El adaptador LoRA tiene 5,014M parametros (0,009 % del total) y solo entrena self_attn y shared_expert; los 256 expertos MoE dispersos y la linear_attn GDN permanecen congelados, por lo que la adaptacion de dominio es limitada.
- La longitud de contexto efectiva durante el entrenamiento fue de 384 tokens; no hay datos publicados sobre el contexto maximo soportado en inferencia.
- No hay informacion sobre idiomas soportados, sesgos conocidos ni evaluaciones de seguridad; el modelo hereda los sesgos del base Qwen4-35B-A3B.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el unico recibo publicado es una respuesta de identidad, no una evaluacion de fidelidad factual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el metadato upstream loop_adapter_mlx.json es MIT y el modelo base Qwen/Qwen4-35B-A3B debe cumplir su propia licencia Apache-2.0; conviene verificar la compatibilidad de ambos al redistribuir.
- El despliegue esta documentado unicamente en MLX/Apple Silicon; no hay soporte confirmado para vLLM, llama.cpp, Ollama ni TGI, lo que limita su uso en infraestructura NVIDIA.
- El repositorio tiene 0 descargas y 0 likes y un tamano de 0,0 GB (los pesos base no se incluyen, solo el adaptador y los metadatos), por lo que el modelo no ha sido validado por la comunidad.
- El script de compresion y generacion (zen7_qwen4_loop_ternary.py) no aparece listado en los archivos incluidos del repositorio; el quickstart lo invoca pero su disponibilidad no esta confirmada en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-ternary-loop-lora
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base 3-bit MLX referenciada en el quickstart: mlx-community/Qwen4-35B-A3B-3bit-text (ruta Hugging Face, sin URL completa en la informacion proporcionada)
- Adaptador de looped depth: sliderforthewin/Looped-Qwen4-35B-A3B (ruta Hugging Face, sin URL completa en la informacion proporcionada)
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion proporcionada.
