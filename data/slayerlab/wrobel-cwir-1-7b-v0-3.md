# SlayerLab/Wrobel-Cwir-1.7B-v0.3

## Resumen

Wrobel-Cwir-1.7B-v0.3 es un modelo de lenguaje de 1,73 mil millones de parametros desarrollado por Arkadiusz Słota (Fabryka AI / SlayerLab) a partir de `LiquidAI/LFM3-1.7B-Base`. Su objetivo no es el chat conversacional generico, sino operar como agente autonomo de ingenieria de software dentro de arneses multi-turno con llamadas a herramientas (`Oh-My-Pi` / OMP y runtimes compatibles con OpenAI), evaluandose sobre decisiones de uso de herramientas en lugar de respuestas de un solo turno.

La version 0.3 se obtiene por fine-tuning supervisado directo sobre v0.2 con trayectorias verificadas de 32.768 tokens de contexto, donde el modelo debe sostener bucles de herramientas de 11K-32K tokens con 12 esquemas concurrentes, emitir parches de ficheros en sintaxis unificada `@@`, coordinar subagentes (`task` → `wait`) y abstenerse de invocar herramientas durante dialogo plano en polaco. El resultado es un salto de precision en accion del 24,64% al 62,32% en el benchmark interno OMP, con una huella de inferencia de 1,02-1,72 GiB en cuantizaciones Q4_K_M y Q8_0.

Su relevancia actual radica en que demuestra que un modelo de menos de 2B parametros, entrenado especificamente para bucles de agente y con licencia abierta LFM v1.0, puede ejecutarse localmente en hardware de consumo manteniendo tasas de conformidad del 100% en campos obligatorios de intencion y sintaxis de parches, algo que los checkpoints de function-calling de un solo turno no sostienen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM` hibrida: 24 capas con convolucion de corto alcance con compuertas (`ShortConv`) y atencion de consultas agrupadas (GQA); RoPE a 128.000 |
| Parametros totales | 1.728.801.536 (1,73B), con embeddings de entrada y salida atados |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en entrenamiento; ventana nativa RoPE 128.000 |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (en el repo GGUF hermano `SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF`); pesos bf16 en el repo principal |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (repo Hugging Face de 3,5 GB); GGUF (repo cuantizado) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM3 (Liquid AI) y combina 24 capas hibridas de `ShortConv` con compuertas y atencion GQA, con embeddings atados y RoPE configurado a 128.000. La linea de ascendencia documentada es `LiquidAI/LFM3-1.7B-Base` → `SlayerLab/Wrobel-1.7B-Preview` → `SlayerLab/Wrobel-Cwir-1.7B-v0.2` → SFT multi-turno v0.3.

El ajuste se hizo en 2 epocas (30 pasos de optimizador, batch global 16, learning rate pico 2e-5, decaimiento coseno, warmup 0,10, bf16) sobre 1 GPU NVIDIA H200 (141 GB), con 586 s de reloj de pared y 36,85 GiB de VRAM pico. Las secuencias emplean ventana de 32.768 tokens con formateo aislado de un episodio por secuencia (sin empaquetado entre episodios) para evitar que el estado convolucional de `ShortConv` se filtre a traves de fronteras de episodio; la perdida de entropia cruzada se enmascara exclusivamente a tramos de decision del asistente y de llamada a herramientas (0,31M tokens con perdida sobre 3,30M tokens totales por epoca). La validacion fuera de muestra en OMP baja de 0,9029 (`v0.2` inicial) a 0,6673 (epoca 1) y 0,6496 (epoca 2, seleccionada).

Los datos provienen de un conjunto congelado de N = 266 episodios (239 de entrenamiento y 27 de validacion estratificada) en 7 familias de tarea: `code_edit_lark` (70), `html_game_fix` (38), `delegate` (37), `ask_design` (31), `web_lookup` (30), `find_read_raw` (20), `chat_pl` (23) e `identity` (17). Se generaron localmente con un profesor denso de 27,85B de pesos abiertos (`Muse-Glimmer-1.0-30B`, Apache-2.0) y se filtraron con pruebas unitarias en dos etapas bajo `bubblewrap` (`unittest` / `node --test`), comprobaciones de DOM y eventos en Chromium sin cabeza, y 15 puertas deterministas de protocolo, descontaminacion y PII, sin salidas de modelos cerrados o propietarios.

## Capacidades

- Generacion de texto con foco en polaco como idioma principal y soporte de ingles.
- Ejecucion de bucles de herramientas multi-turno sobre 12 esquemas concurrentes (`read, bash, edit, ask, eval, glob, grep, task, wait, todo, web_search, write`).
- Emision de llamadas a herramientas en sintaxis XML de LFM3 (validas en el 98,55% de los turnos evaluados).
- Generacion de parches de ficheros en sintaxis de hunks unificados `@@` (presente en el 100% de los turnos `edit` evaluados).
- Campo obligatorio de intencion `i` en cada decision (presencia del 100%).
- Coordinacion de subagentes mediante `task` y `wait` (100% de acierto en la familia `delegate`, n = 12).
- Formulacion de preguntas de aclaracion estructuradas via `ask` (4/6 en `ask_design`).
- Restriccion de invocacion de herramientas durante dialogo plano en polaco (2/2 en `chat_pl`).
- Identidad consistente del arnes en la TUI de OMP (`Wróbel-Ćwir` en forma NFC, 100%).
- No dispone de capacidades de vision, audio ni modo de razonamiento explicito (los experimentos se ejecutaron con `enable_thinking = False`).

## Casos de uso

- Edicion de ficheros guiada en repositorios: el modelo genera parches con hunks `@@` en el 100% de los turnos `edit`, de modo que puede integrarse en un agente que aplica cambios directamente con `git apply` sin postprocesado sintactico.
- Delegacion de subtareas a subagentes: en la familia `delegate` acierta 12/12 (frente a 4/12 en v0.2), lo que lo hace util como planificador de bajo coste en arquitecturas `task` → `wait` con varios trabajadores.
- Orquestacion de busquedas web y sintesis: en `web_lookup` obtiene 5/8, suficiente para arneses de investigacion con verificacion posterior del resultado.
- Reparacion guiada de juegos HTML: con `html_game_fix` (6/12) puede usarse en bucles de prueba-ejecucion sobre Chromium sin cabeza, iterando hasta que las comprobaciones de DOM y eventos pasan.
- Aclaraciones antes de codificar: `ask` resuelve 4/6 casos de `ask_design`, util en entornos donde se prefiere una pregunta estructurada a un cambio especulativo.
- Asistente local de conversacion en polaco con generacion aumentada por herramientas: al abstenerse de llamar herramientas en dialogo plano (2/2), sirve como interfaz de usuario de un agente sin disparar acciones de forma indebida.
- Automatizacion de CI local en equipos con poca VRAM: cabe en 1,02-1,72 GiB (Q4_K_M / Q8_0) y sostiene ventanas de 11K-32K tokens en bucles de reparacion iterativa.

## Benchmarks y rendimiento

El autor publica evaluacion en GGUF `Q8_0` bajo `llama.cpp` (build b13561, `--jinja`) con decodificacion greedy (`temperature = 0.0`, `enable_thinking = False`). El punto porcentual marcado en negrita en la model card corresponde a diferencias superiores a la varianza de muestra pequena.

Benchmark interno `OMP v19.7.1` fuera de muestra (27 episodios, 69 turnos de decision):

| Metrica | 1.7B v0.2 | 1.7B v0.3 | 2.5B v0.3 |
|---|---:|---:|---:|
| `action_acc` global (n = 69) | 24,64% (17/69) | 62,32% (43/69) | 60,87% (42/69) |
| Presencia del campo obligatorio `i` | 73,21% | 100,00% | 100,00% |
| Sintaxis `@@` de parche en `edit` | 66,67% | 100,00% | 100,00% |
| Sintaxis XML LFM3 valida de llamada a herramienta | 91,30% | 98,55% | 98,55% |
| Identidad TUI de OMP (`Wróbel-Ćwir` NFC) | 0,00% | 100,00% | 100,00% |

Desglose por familia de tarea (recuentos exactos; los `n` por familia son pequenos):

| Familia (n turnos) | 1.7B v0.2 | 1.7B v0.3 | 2.5B v0.3 |
|---|---:|---:|---:|
| `code_edit_lark` (n = 21) | 8/21 (38,1%) | 10/21 (47,6%) | 10/21 (47,6%) |
| `delegate` (n = 12) | 4/12 (33,3%) | 12/12 (100,0%) | 12/12 (100,0%) |
| `html_game_fix` (n = 12) | 2/12 (16,7%) | 6/12 (50,0%) | 5/12 (41,7%) |
| `web_lookup` (n = 8) | 3/8 (37,5%) | 5/8 (62,5%) | 6/8 (75,0%) |
| `ask_design` (n = 6) | 0/6 (0,0%) | 4/6 (66,7%) | 2/6 (33,3%) |
| `find_read_raw` (n = 6) | 0/6 (0,0%) | 2/6 (33,3%) | 3/6 (50,0%) |
| `chat_pl` restriccion (n = 2) | 0/2 (0,0%) | 2/2 (100,0%) | 2/2 (100,0%) |
| `identity` (n = 2) | 0/2 (0,0%) | 2/2 (100,0%) | 2/2 (100,0%) |

Benchmarks en polaco:

| Benchmark / eje | 1.7B v0.2 | 1.7B v0.3 | 2.5B v0.3 |
|---|---:|---:|---:|
| `NARZĘDZIA-PL` macro (N = 160, 40×4) | 84,38% | 81,25% | 69,37% |
| — eje `A`: llamada directa a herramienta (n = 40) | 72,5% (29/40) | 80,0% (32/40) | 85,0% (34/40) |

No hay resultados publicados de MMLU, GSM8K, HumanEval ni de otros benchmarks academicos en la informacion disponible; la evaluacion se limita a los ejes propios del arnes y al conjunto `IFEVAL-PL v4` y `NARZĘDZIA-PL`. El desglose completo por eje de dichos conjuntos no esta disponible mas alla de lo recogido arriba.

## Requisitos de hardware

- VRAM de inferencia: 1,02-1,72 GiB segun cuantizacion (`Q4_K_M` la mas baja, `Q8_0` la mas alta), segun indica el autor.
- Entrenamiento de referencia: 1 GPU NVIDIA H200 (141 GB) con 36,85 GiB de VRAM pico y 586 s de reloj de pared para 2 epocas de SFT.
- GPU recomendadas: cualquier GPU NVIDIA de consumo con al menos 2-3 GB de VRAM libre para cuantizaciones Q4_K_M / Q8_0; los datos publicados no detallan latencias por modelo de GPU.
- Cabe en GPU de consumo: si, en las gamas RTX 30xx y superiores con cuantizacion Q4_K_M o Q8_0, al ocupar menos de 2 GiB solo en pesos.
- Opciones de despliegue: `llama.cpp` (build b13561 con `--jinja`, configuracion de los benchmarks), servidores compatibles con OpenAI para llamadas a herramientas; el tag `endpoints_compatible` indica compatibilidad con endpoints gestionados; el repo GGUF dedicado aporta los artefactos `Q4_K_M` y `Q8_0`. Soporte en vLLM, TGI u Ollama: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponibles; solo se reporta el coste de entrenamiento y el tamano de ventana manejada en produccion (11K-32K tokens por bucle de herramientas).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OMP `action_acc` | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Wrobel-Cwir-1.7B-v0.3 | 1,73B (24 capas) | 32.768 (RoPE 128.000) | 62,32% (43/69) | LFM v1.0 | Hugging Face (safetensors y GGUF) |
| Wrobel-Cwir-2.5B-v0.3 | 2,46B (36 capas, escalado en profundidad) | no disponible | 60,87% (42/69) | LFM v1.0 | Hugging Face |
| Wrobel-Cwir-1.7B-v0.2 | 1,73B | no disponible | 24,64% (17/69) | LFM v1.0 | Hugging Face |
| `Muse-Glimmer-1.0-30B` (profesor) | 27,85B densos | no disponible | no disponible | Apache-2.0 | pesos abiertos, no disponible en el Hub indicado |

Frente a su hermano de 2,5B, la version de 1,7B obtiene mejor macro en `NARZĘDZIA-PL` (81,25% frente a 69,37%) y mejor `action_acc` en OMP (62,32% frente a 60,87%), con la mitad de memoria por la escalada de profundidad de 36 a 24 capas. No se han publicado comparaciones con otros agentes de codigo locales en la informacion disponible.

## Limitaciones y advertencias

- El conjunto de evaluacion es muy pequeno: 27 episodios y 69 turnos de decision, con familias de apenas 2 a 21 turnos; los porcentajes por familia tienen varianza de muestra alta y no son extrapolables a repositorios arbitrarios.
- El benchmark principal es interno y propio del autor (`OMP v19.7.1`), con 12 esquemas de herramientas concretos; fuera de ese contrato de herramientas el rendimiento no esta caracterizado.
- No hay resultados en benchmarks academicos estandar (MMLU, HumanEval, GSM8K), por lo que no se puede situar frente a modelos generales del mismo tamano.
- El conjunto de datos (266 episodios) procede de un unico profesor de pesos abiertos y puede heredar sus sesgos de estilo y de contenido.
- La licencia LFM Open License v1.0 es distinta de una licencia permisiva al uso (Apache/MIT): antes de uso comercial o de redistribucion hay que revisar sus terminos en el fichero `LICENSE`.
- Requiere `custom_code` en `transformers` (arquitectura `Lfm3ForCausalLM`), lo que implica `trust_remote_code`; conviene auditar el codigo antes de cargarlo.
- El soporte de idiomas declarado es polaco e ingles; otros idiomas no estan evaluados.
- El modelo prioriza el contrato de herramientas sobre el chat abierto: puede emitir estructuras de llamada en contextos donde no se esperaba herramienta, aunque la restriccion en `chat_pl` evaluo 2/2.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no existe validacion por terceros ni soporte comunitario documentado.
- Investigar el repo de GGUF: los benchmarks se ejecutaron en `Q8_0`; no hay datos publicados de degradacion en cuantizaciones menores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Repo GGUF cuantizado: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3-GGUF
- Hermano de 2,5B: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Checkpoint previo v0.2: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Modelo base de la familia LFM3: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia (referenciada en la model card como `LICENSE` en el repo): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3/blob/main/LICENSE
- Arnes de agente objetivo `Oh-My-Pi` (OMP): no disponible (no se proporciona URL en la informacion de la model card)
