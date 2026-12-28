# Oranjuice/qwen4-35b-a3b-luau-lora

## Resumen

Qwen4-35B-A3B Luau Game Systems LoRA es un adaptador LoRA (PEFT) en BF16 desarrollado por el usuario Oranjuice que especializa el modelo base Qwen/Qwen4-35B-A3B en ingenieria de sistemas de juego en Luau, el lenguaje de scripting tipado de Roblox. El adaptador pesa 38,4 MB por variante, con rango r=16 y lora_alpha=32, y se ha entrenado sobre el dataset Oranjuice/luau-game-systems con el objetivo de producir codigo Luau estrictamente tipado (directiva --!strict) y funcional para sistemas de juego como combate, economia, inventario, progresion o guardado de datos.

El modelo base Qwen4-35B-A3B es un transformer hibrido con arquitectura MoE (35.000 millones de parametros totales, 3.000 millones activos segun la nomenclatura A3B) que combina capas de atencion lineal (linear_attn) y atencion estandar (self_attn) en 40 capas. El adaptador congela los expertos enrutados del MoE y la tabla de embeddings n-gram por capa, entrenando unicamente 250 modulos de proyeccion (19.169.280 parametros entrenables) en las ramas de atencion y en el shared_expert del MLP.

La relevancia practica del adaptador radica en que mejora el rendimiento del modelo base en tareas de generacion de codigo Luau verificadas con luau-lsp y lune: pasa de 61/79 (77,2 %) a 64/79 (81,0 %) en pass@1 y de 68/79 (86,1 %) a 73/79 (92,4 %) en validacion con luau-lsp, con el menor numero de flips respecto al base (15) entre las variantes evaluadas. El entrenamiento se realizo en una unica GPU consumer RTX 4070 SUPER de 12 GB mediante offloading GGUF con Unsloth, lo que demuestra la viabilidad de especializar modelos MoE grandes en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer hibrido MoE Qwen4-35B-A3B; 40 capas con linear_attn y self_attn |
| Parametros totales | 35B en el modelo base; adaptador con 19.169.280 parametros entrenables (250 modulos, 500 tensores BF16) |
| Parametros activos | 3B (nomenclatura A3B del modelo base); expertos enrutados congelados en el adaptador |
| Longitud de contexto | no disponible en la informacion proporcionada (la configuracion de ejemplo usa max-context 1048576 con kv-resident 65536) |
| Tipos de cuantizacion | Adaptador en BF16; el modelo base se puede cuantizar (entrenamiento con UD-Q4_K_XL; ejemplo de despliegue con NVFP4) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: adapter_model.safetensors + adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer hibrido con 40 capas que alterna o combina mecanismos de atencion lineal (linear_attn) y atencion estandar (self_attn), con arquitectura MoE de 35B parametros totales y 3B activos. Los modulos objetivo del LoRA son 250 proyecciones: in_proj_qkv, in_proj_z y out_proj en las capas linear_attn; q_proj, k_proj, v_proj y o_proj en las capas self_attn; y gate_proj, up_proj y down_proj en mlp.shared_expert. Se mantienen congelados los expertos enrutados del MoE y la tabla de embeddings n-gram por capa. El adaptador emplea rango r=16 y alpha=32, sin rslora, dora, alpha_pattern, rank_pattern, bias ni modules_to_save.

El entrenamiento se realizo en local sobre una RTX 4070 SUPER (12 GB VRAM) con 64 GB de RAM, mediante offloading GGUF empaquetado de Unsloth (unsloth/Qwen4-35B-A3B-GGUF, cuantizacion UD-Q4_K_XL), sobre el dataset verificado por maquina Oranjuice/luau-game-systems. Se incluyen tres variantes: el adaptador raiz v4-1k (1.000 filas, lr=1e-4, 2 epocas), variants/v2-hard (492 filas, lr=1e-4, 2 epocas) y variants/pilot-e2 (492 filas, lr=2e-4, 2 epocas). El informe documenta resultados negativos como la mezcla entre modelos (v2.1), el blending aproximado de LoRA y la saturacion con lr=1.5e-4. No se indica en la informacion proporcionada si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo Luau (Roblox) para sistemas de juego: combate, economia, inventario, progresion, guardado de datos, UI y visuales.
- Cumplimiento de tipado estricto (--!strict) validado con luau-lsp analyze --platform=standard.
- Ejecucion de codigo generado verificada con lune run en el benchmark.
- Generacion de texto y razonamiento de codigo heredados del modelo base Qwen4-35B-A3B.
- Especializacion one-shot: el benchmark evalúa generacion en un solo intento con decodificacion greedy (temperature=0.0), sin reintentos ni feedback de errores.
- Compatibilidad con Basalt-4070S (opcion --lora) y con el ecosistema transformers + PEFT.
- Capacidades generales del modelo base (razonamiento, codigo general, vision, tool calling, agentes) no estan documentadas en la informacion proporcionada para el adaptador.
- No se documenta soporte de tool calling, agentes multi-paso ni capacidades multilingues adicionales en el adaptador.

## Casos de uso

- Generacion de sistemas de combate en Roblox: el adaptador fue entrenado y evaluado en la categoria battles (13 tareas), produciendo modulos Luau tipados para logica de peleas, guardas y dano que pasan luau-lsp y lune antes de integrarse en Roblox Studio.
- Sistemas de economia y tiendas in-game: la categoria economy (12 tareas) cubre logica de impuestos marginales, precios y transacciones; el adaptador mejora la tasa de exito del base y puede usarse para generar hot-reload de modulos de economia en servidores de juego.
- Guardado y persistencia de datos de jugador: la categoria data-saving (11 tareas, hasta 11/11 en pilot-e2 y v2-hard) es adecuada para generar capas de serializacion y migracion de datos compatibles con DataStoreService (validando la logica offline en lune antes del despliegue).
- Sistemas de progresion y logros: la categoria progression (4 tareas) sirve para generar trackers de hitos y recompensas tipados que se integran en el bucle de gameplay.
- Diseno de layout de interfaz (UI): la categoria ui-layout alcanza 8/8 (100 %) en la variante raiz, por lo que es util para generar estructuras de UI declarativas y tipadas para Roblox.
- Efectos visuales y sistemas de gacha: las categorias visuals (8/8, 100 % en la raiz) y card-pulls (hasta 7/8 en v2-hard) permiten generar logica de tiradas, probabilidades y efectos visuales.
- Asistencia a desarrolladores en pipelines de contenido: dado el bajo coste del adaptador (38,4 MB) y su compatibilidad con Basalt-4070S o transformers+PEFT, se puede servir como modelo de autocompletado o generacion de modulos Luau en un servidor local.
- Proteccion de servidor y validacion de seguridad: la categoria safety (hasta 7/8 en la raiz) cubre validaciones anti-trampas y comprobaciones de servidor en Luau.

## Benchmarks y rendimiento

Evaluacion one-shot con 79 tareas congeladas (eval.jsonl), decodificacion greedy, cero reintentos y sin feedback de errores; cada solucion debe pasar luau-lsp analyze --platform=standard y lune run.

| Checkpoint | pass@1 | luau-lsp | Easy (46) | Med (21) | Hard (12) | Flips vs base | Decode (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B-NVFP4 | 61/79 (77,2 %) | 68/79 (86,1 %) | 39 | 14 | 8 | — | — |
| pilot-e1 (492, lr=2e-4, 1 ep) | 63/79 (79,8 %) | 72/79 (91,1 %) | 39 | 16 | 8 | 18 | 231,5 |
| variants/pilot-e2 (492, lr=2e-4, 2 ep) | 64/79 (81,0 %) | 74/79 (93,7 %) | 41 | 15 | 8 | 19 | 264,7 |
| variants/v2-hard (492, lr=1e-4, 2 ep) | 64/79 (81,0 %) | 73/79 (92,4 %) | 40 | 14 | 10 | 17 | 192,7 |
| Root v4-1k (1.000, lr=1e-4, 2 ep) | 64/79 (81,0 %) | 73/79 (92,4 %) | 40 | 16 | 8 | 15 | 246,7 |

Desglose por categoria de pass@1:

| Categoria | Tareas | Base | pilot-e2 | v2-hard | Root (v4-1k) |
|---|---:|---:|---:|---:|---:|
| battles | 13 | 9 | 10 | 9 | 9 |
| card-pulls | 8 | 5 | 6 | 7 | 6 |
| data-saving | 11 | 10 | 11 | 11 | 10 |
| economy | 12 | 8 | 9 | 8 | 7 |
| progression | 4 | 3 | 4 | 3 | 2 |
| ranked | 7 | 6 | 6 | 5 | 7 (100 %) |
| safety | 8 | 6 | 5 | 6 | 7 |
| ui-layout | 8 | 6 | 7 | 8 | 8 (100 %) |
| visuals | 8 | 8 | 6 | 7 | 8 (100 %) |

La variante raiz registra 15 flips respecto al base, la cifra mas baja entre los adaptadores evaluados, frente a 17-19 del resto. De los 15 fallos de la raiz, 5 corresponden a contratos de error no documentados o a mensajes de error exactos, dejando 10 fallos genuinos de codigo/tipo/logica (64/74 = 86,5 % sobre tareas fielmente especificadas).

## Requisitos de hardware

- Entrenamiento: realizado en una RTX 4070 SUPER de 12 GB con 64 GB de RAM mediante offloading GGUF (unsloth/Qwen4-35B-A3B-GGUF, UD-Q4_K_XL).
- Inferencia con adaptador LoRA PEFT + transformers: requiere cargar el modelo base Qwen4-35B-A3B; con 35B parametros en BF16 el peso completo ocupa aproximadamente 70 GB, no cabe en GPU consumer sin cuantizacion u offloading.
- Despliegue de referencia: Basalt-4070S con el modelo base en NVFP4 (Qwen4-35B-A3B-NVFP4.basalt) y opcion lora apuntando a adapter_model.safetensors; kv en NVFP4, max-context 1048576, kv-resident 65536.
- Rendimiento de decodificacion reportado en el benchmark: 192,7 tok/s (v2-hard), 231,5 tok/s (pilot-e1), 246,7 tok/s (raiz v4-1k) y 264,7 tok/s (pilot-e2), con el adaptador cargado.
- Opciones de despliegue mencionadas: Basalt-4070S (basalt serve), transformers + PEFT (PeftModel.from_pretrained). No se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion proporcionada.
- El adaptador en si ocupa 38,4 MB por variante, por lo que su coste de almacenamiento y carga es marginal frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 (79 tareas) | licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | 61/79 (77,2 %) | Apache-2.0 (segun el adaptador) | Hugging Face (Qwen/Qwen4-35B-A3B) |
| qwen4-35b-a3b-luau-lora (root v4-1k) | 35B / 3B activos + LoRA 19,2M entrenables | no disponible | 64/79 (81,0 %) | Apache-2.0 | Hugging Face (Oranjuice/qwen4-35b-a3b-luau-lora) |
| qwen4-35b-a3b-luau-lora (pilot-e2) | 35B / 3B activos + LoRA 19,2M entrenables | no disponible | 64/79 (81,0 %) | Apache-2.0 | Hugging Face (variants/pilot-e2) |
| qwen4-35b-a3b-luau-lora (v2-hard) | 35B / 3B activos + LoRA 19,2M entrenables | no disponible | 64/79 (81,0 %) | Apache-2.0 | Hugging Face (variants/v2-hard) |

No se dispone de datos de otros modelos especializados en Luau o modelos comparables de terceros en la informacion proporcionada. Las tres variantes del adaptador comparten el mismo pass@1 (64/79) y difieren en luau-lsp (74/79 en pilot-e2 frente a 73/79 en las otras), en el reparto por dificultad (v2-hard llega a 10/12 en hard) y en el numero de flips respecto al base (15 en la raiz, 17-19 en las demas).

## Limitaciones y advertencias

- Ambito de evaluacion limitado: los benchmarks se ejecutan en Luau standalone con luau-lsp analyze --platform=standard y lune run. Las API nativas de Roblox Studio (DataStoreService, MemoryStoreService, TextService, Workspace:Raycast, layouts fisicos moviles) no se ejecutan durante la evaluacion, por lo que la compatibilidad con el entorno real no esta verificada.
- Split de evaluacion saturado: 5 de los 15 fallos de la raiz corresponden a contratos de error no documentados o a mensajes de error exactos; la tasa real sobre tareas fielmente especificadas es 64/74 (86,5 %).
- Especializacion estrecha: el adaptador esta entrenado solo para Luau/Roblox en ingles; puede degradar el comportamiento general del modelo base en otras tareas si se aplica con fuerza alta.
- Idioma: el dataset y la evaluacion estan en ingles; no hay datos sobre rendimiento en castellano ni en otros idiomas.
- Alucinacion de API: como en cualquier modelo de generacion de codigo, existe riesgo de inventar funciones o firmas de API de Roblox que compilen pero no existan en el entorno real.
- Licencia Apache-2.0 con copyright 2026 Ryan Ven; usar el modelo base Qwen/Qwen4-35B-A3B conlleva ademas las condiciones de su licencia, no detalladas en la informacion proporcionada.
- Gran diferencia de calidad entre variantes: en progression la raiz cae a 2/4 y en economy a 7/12, mientras pilot-e2 alcanza 4/4 y 9/12; elegir la variante segun la categoria objetivo.
- No hay datos sobre sesgos del adaptador ni sobre latencia en entornos de produccion distintos del benchmark local; el rendimiento de decodificacion (192,7-264,7 tok/s) se midio en la configuracion descrita, no en GPU de servidor.
- Advertencia de despliegue: el adaptador requiere el modelo base completo; no es un modelo autonomo y no puede servirse sin Qwen4-35B-A3B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oranjuice/qwen4-35b-a3b-luau-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Oranjuice/luau-game-systems
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF usado en el entrenamiento: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Informe de metodologia: report/luau_qwen4_report.md (dentro del repositorio)
- Documentacion/paper del modelo base Qwen4-35B-A3B: no disponible en la informacion proporcionada
- Demos o blogs adicionales: no disponible en la informacion proporcionada
