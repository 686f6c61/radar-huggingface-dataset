# Oranjuice/qwen4-35b-a3b-luau-lora

## Resumen

El modelo `Oranjuice/qwen4-35b-a3b-luau-lora` es un conjunto de adaptadores LoRA de precision BF16 desarrollados por Oranjuice sobre el modelo base `Qwen/Qwen4-35B-A3B`, un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos. El objetivo del proyecto es especializar el modelo base en ingenieria de sistemas de juego en Roblox/Luau con tipado estricto (`--!strict`), un dominio de programacion historico en el que los modelos generalistas cometen errores sintacticos y de API con frecuencia. Los adaptadores tienen un tamano de repositorio de 0,2 GB y fueron entrenados localmente con Unsloth, usando GGUF cuantizado en Q4_K_XL y la tecnica QLoRA con un unico GPU RTX 4070 SUPER (12 GB).

La especializacion cubre nueve categorias del dominio: batallas, card-pulls, data-saving, economia, progresion, ranked, seguridad, diseno de UI y visuales. En la evaluacion determinista sobre 79 tareas, el adaptador raiz (`v5-v31`) alcanza un 89,9 % de `pass@1` frente al 86,1 % del modelo base, con 0 errores de sintaxis y 0 errores de consola en Roblox Studio en una prueba A/B en vivo.

La relevancia actual del modelo estriba en que demuestra un flujo de entrenamiento reproducible y de bajo coste en hardware de consumo, y en que documenta resultados negativos del proceso (mezcla cruzada entre modelos, saturacion con `lr=1.5e-4`, sobreespecializacion en variantes como `v5b`) que aportan valor practico. El modelo se publica con licencia Apache 2.0 y los adaptadores se distribuyen como ficheros `adapter_model.safetensors` de 38,4 MB cada uno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PEFT LoRA sobre un transformer MoE de Qwen (modelo base Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (modelo base); adaptadores LoRA de tamano reducido |
| Parametros activos | 3.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 para los adaptadores; el modelo base admite cuantizacion GGUF (UD-Q4_K_XL empleado en el entrenamiento) y NVFP4 (variante evaluada) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El model base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. Sobre el se entrenan adaptadores LoRA de rango bajo (rank 16, `lora_alpha=32`, BF16) que conservan la arquitectura original del modelo base sin modificar los pesos principales.

El entrenamiento se realizo en local con Unsloth, usando de forma combinada QLoRA y GGUF cuantizado en Q4_K_XL, sobre el dataset verificado de 1.000 filas `Oranjuice/luau-game-systems` en la version v3.1. No se reporta el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; lo que si se documenta es que el ajuste fino empleo una tasa de aprendizaje de `1e-4`, `grad_accum=4`, 158 pasos y longitud de secuencia 2560. El estudio incluye resultados negativos relevantes: la reduccion de `grad_accum` de 4 a 3 (variante `v5b`) bajo la perdida de validacion (0,4295 a 0,4193) pero sobreespecializo el modelo en el formato de entrenamiento y redujo el `pass@1` en tareas no vistas a 64/79.

## Capacidades

- Generacion de codigo Luau estrictamente tipado (`--!strict`) para sistemas de juego en Roblox.
- Generacion de scripts completos para Roblox Studio (por ejemplo, scripts compartidos, de servidor y de cliente).
- Razonamiento paso a paso y ejecucion multi-paso sobre requisitos de juego (el benchmark usa decodificacion determinista con temperatura 0).
- Cobertura de las nueve categorias del dominio de juego: combate/duelo, tiradas de cartas, guardado de datos, economia, progresion, ranked, seguridad y anti-trampas, layout de interfaz y visuales.
- Cumplimiento de restricciones de seguridad: en la sonda de explotacion y rate-limit, el adaptador raiz supera las 8 de 8 comprobaciones en modo fail-closed (frente al modelo base, que queda bloqueado en todas).
- Multilingue: solo ingles.
- No se documentan capacidades de vision, audio ni tool calling.

## Casos de uso

- Generacion de minijuegos completos para Roblox: el adaptador es capaz de producir los tres scripts de un minijuego (shared, server y client) dentro de un presupuesto de 6.144 tokens por turno y sin errores de sintaxis en `luau-lsp`, como demuestra el benchmark `Pocket Duel Arena`.
- Revision y correccion de codigo Luau estricto: en la evaluacion sobre 79 tareas el modelo pasa 74/79 analisis de `luau-lsp` (93,7 %), por encima del 87,3 % del modelo base, lo que lo hace utilizable como asistente de analisis estatico en proyectos de Roblox Studio.
- Implementacion de guardado de datos y sistemas de economia: la variante raiz obtiene 11/11 (100 %) en `data-saving` y 9/12 en `economia`, con requisitos de persistencia y anti-abuso documentados.
- Sistemas de combate y duelos: la variante `v4-1k` logra 12/13 en la categoria `battles`, y el modelo base 11/13; el adaptador es adecuado para generar logica de turnos y efectos de habilidad.
- Seguridad y anti-trampas: el adaptador raiz obtiene 8/8 en `safety` (100 %) y supera 8 de 8 pruebas de explotacion y rate-limit, lo que lo hace apropiado para generar validaciones cliente-servidor.
- Interfaz de usuario en Roblox: 8/8 en `ui-layout` (100 %) para las variantes raiz y `v4-1k`, util en la generacion de layouts de inventario, tiendas y HUD.
- Prototipado rapido en Roblox Studio: la prueba A/B en vivo demuestra que los scripts generados arrancan en Play Solo (0.751.0.7511608) sin errores de consola, lo que reduce el ciclo de iteracion.

## Benchmarks y rendimiento

Evaluacion determinista `v3.1` sobre 79 tareas (`eval.jsonl`), con modo bloqueado (`reproducible=true`, `adapt-swaps=0`, `expert-cache=3200`, `temperature=0.0`, `top_k=1`, `seed=42`):

| Checkpoint | pass@1 | pass@1 formato crudo | luau-lsp | Easy (46) | Med (21) | Hard (12) |
|---|---:|---:|---:|---:|---:|---:|
| Base `Qwen4-35B-A3B-NVFP4` | 68/79 (86,1 %) | 54/79 (68,4 %) | 69/79 (87,3 %) | 43 | 14 | 11 |
| Root (`v5-v31`) | 71/79 (89,9 %) | 68/79 (86,1 %) | 74/79 (93,7 %) | 44 | 18 | 9 |
| `variants/v4-1k/` | 71/79 (89,9 %) | 69/79 (87,3 %) | 74/79 (93,7 %) | 42 | 19 | 10 |
| `v5b` (no publicado) | 64/79 (81,0 %) | 61/79 (77,2 %) | 71/79 (89,9 %) | 40 | 17 | 7 |

Rendimiento por categoria (`v3.1` bloqueado):

| Categoria | Tareas | Base | v4-1k | Root (v5-v31) |
|---|---:|---:|---:|---:|
| battles | 13 | 11 | 12 | 11 |
| card-pulls | 8 | 8 | 8 (100 %) | 6 |
| data-saving | 11 | 10 | 11 (100 %) | 11 (100 %) |
| economia | 12 | 8 | 9 | 9 |
| progression | 4 | 4 | 3 | 4 (100 %) |
| ranked | 7 | 7 | 6 | 7 (100 %) |
| safety | 8 | 6 | 7 | 8 (100 %) |
| ui-layout | 8 | 7 | 8 (100 %) | 8 (100 %) |
| visuals | 8 | 7 | 7 | 7 |

Benchmark historico `v3.0` (decodificacion greedy, sin reintentos, `reference_solution` oculto):

| Checkpoint | pass@1 | luau-lsp | Easy (46) | Med (21) | Hard (12) | Flips vs Base | Decode (tok/s) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Base Qwen4-35B-A3B-NVFP4 | 61/79 (77,2 %) | 68/79 (86,1 %) | 39 | 14 | 8 | — | — |
| `pilot-e1` (492, lr=2e-4, 1 ep) | 63/79 (79,8 %) | 72/79 (91,1 %) | 39 | 16 | 8 | 18 | 231,5 |
| `variants/pilot-e2/` (492, lr=2e-4, 2 ep) | 64/79 (81,0 %) | 74/79 (93,7 %) | 41 | 15 | 8 | 19 | 264,7 |

Prueba A/B en vivo en Roblox Studio (`Pocket Duel Arena`, 3 scripts, Basalt v0.12.0, decodificacion determinista bloqueada):

| Metrica | Base qwen4 | v4-1k | Root (v5-v31) |
|---|---:|---:|---:|
| Terminados dentro de 6.144 tok/turno | 2/3 | 1/3 | 3/3 (finish=stop) |
| Tokens totales (sin limite, 3 scripts) | 16.358 | 14.416 | 12.739 |
| Errores de sintaxis en `luau-lsp` primer paso | 4 | 11 | 0 |
| Arranca en Studio Play Solo (0 errores) | No | No | Si (0 errores de consola) |
| Sonda de explotacion y rate-limit (8 comprobaciones) | Bloqueado | Bloqueado | 8/8 fail-closed |

## Requisitos de hardware

- VRAM estimada: el modelo base tiene 35.000 millones de parametros totales; con cuantizacion Q4_K_XL el peso ronda los 18-20 GB. El adaptador LoRA de 38,4 MB puede aplicarse en BF16 sobre el modelo base cuantizado por debajo de ese umbral.
- El entrenamiento se realizo en un unico RTX 4070 SUPER (12 GB) con 64 GB de RAM, usando Unsloth con offloading de GGUF Q4_K_XL, lo que demuestra que el ajuste fino es viable en GPU de consumo. La inferencia a 35.000 millones de parametros totales exige mayor capacidad o mayor grado de cuantizacion.
- GPU recomendadas para inferencia sin cuantizar: no disponible en la documentacion. Para cuantizacion agresiva, un RTX 4090 (24 GB) o superior es el punto de partida natural por tamano de pesos, aunque no se han publicado mediciones concretas. Para A100 y H100 no se aportan datos.
- No cabe en consumer GPU de menos de 16 GB sin cuantizacion intensiva.
- Opciones de despliegue: en el proyecto se emplea Basalt v0.12.0 con modo deterministico (`reproducible=true`, `adapt-swaps=0`, `expert-cache=3200`). Para otras opciones (vLLM, llama.cpp, Ollama, TGI) no se ha publicado configuracion ni soporte.
- Latencia y throughput: en el benchmark historico `v3.0` se midio decodificacion de 231,5 tok/s para `pilot-e1` y 264,7 tok/s para `pilot-e2`. Para la variante raiz no se publican tasas de decodificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | pass@1 Luau (79 tareas) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Base Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | 68/79 (86,1 %) | Apache 2.0 | Hugging Face |
| `Oranjuice/qwen4-35b-a3b-luau-lora` (Root v5-v31) | 35B + adaptador LoRA | no disponible | 71/79 (89,9 %) | Apache 2.0 | Hugging Face |
| `variants/v4-1k/` | 35B + adaptador LoRA | no disponible | 71/79 (89,9 %) | Apache 2.0 | dentro del mismo repo |
| `variants/pilot-e2/` | 35B + adaptador LoRA | no disponible | 64/79 (81,0 %) en v3.0 | Apache 2.0 | dentro del mismo repo |

No hay modelos comparables de otra familia publicados en la informacion disponible para la tarea especifica de generacion de Luau para Roblox.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado solo para sistemas de juego en Luau/Roblox; su uso fuera de ese dominio no esta evaluado y probablemente degrade el rendimiento del modelo base.
- Idiomas: solo ingles. No se documenta el comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar APIs de Roblox, nombres de servicios o firmas de funciones; el benchmark muestra que el modelo base ya comete 4 errores de sintaxis en la prueba de primer paso.
- Sobreespecializacion: la variante `v5b` (no publicada) mostro que reducir `grad_accum` de 4 a 3 baja la perdida de validacion pero reduce el `pass@1` a 64/79, un caveat sobre la seleccion de hiperparametros y el sobreajuste al formato.
- Dependencia de decodificacion determinista: los resultados publicados se obtuvieron con temperatura 0, `top_k=1` y `reproducible=true`; no se ha medido el rendimiento con decodificacion estocastica o con variacion en la cache de expertos del MoE.
- Contexto: no disponible. No se debe asumir ventana de contexto grande para conversaciones multi-turno.
- Licencia: Apache 2.0, compatible con uso comercial; aun asi, el modelo base y el dataset tienen sus propias condiciones que deben respetarse, y el rendimiento comercial con Roblox Studio no esta garantizado.
- Toolkit de evaluacion: los benchmarks `v3.0` y `v3.1` no son directamente comparables entre si (v3.1 incluye 28 tareas reforzadas), por lo que hay que mantener las puntuaciones separadas.
- No se han publicado tasas de decodificacion para la variante raiz ni pruebas en GPU A100/H100.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Oranjuice/qwen4-35b-a3b-luau-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/Oranjuice/luau-game-systems
- Version del dataset v3.1: https://huggingface.co/datasets/Oranjuice/luau-game-systems/tree/v3.1
- Informe tecnico del proyecto: [report/luau_qwen4_report.md](https://huggingface.co/Oranjuice/qwen4-35b-a3b-luau-lora/blob/main/report/luau_qwen4_report.md)
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF del modelo base: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
