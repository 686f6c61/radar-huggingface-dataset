# Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA es un adaptador LoRA de tipo PEFT publicado por Provider sobre el modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, un checkpoint de arquitectura Mistral con mezcla de expertos (MoE) de 95.000 millones de parametros totales y 7.000 millones activos segun la nomenclatura A7B. El adaptador esta especializado en rol, escritura creativa y direccion de partidas de rol de mesa (TTRPG), con enfasis declarado en reducir rechazos y frases genericas ("slop") y en emitir llamadas a herramientas estructuradas.

El adaptador tiene un tamano de repositorio de 0,1 GB y contiene 24,05 millones de parametros entrenables distribuidos en 184 capas de atencion del modelo de lenguaje, atencion lineal GDP y expertos compartidos, dejando congelados los 512 expertos enrutados en MXFP4 y la torre de vision. Se entrena con pares DPO (`dpo_pairs_alpha_v33.jsonl`, 212 pares auditados) y esta pensado para integrarse en Open Game Master y SillyTavern, donde necesita mantener el personaje en aventuras multi-turno largas y emitir acciones de combate, tiradas de habilidad y generacion de imagenes sin filtrar respuestas falsas de herramientas dentro de la prosa.

Su relevancia actual es acotada pero especifica: el ecosistema de modelos "uncensored" orientados a rol suele sacrificar fiabilidad en tool calling, y este adaptador documenta explicitamente pruebas de 5/5 en llamadas a herramientas sin formato y 0 frases "slop" en escenarios de rol y ciencia ficcion. La licencia es la Mistral 5 Ecosystem Open Weight License, con la etiqueta "other" en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre arquitectura Mistral (checkpoint convertido a Hugging Face que corresponde a la arquitectura Mistral5Nemochonk); adaptador LoRA PEFT |
| Parametros totales | 95B en el modelo base (aproximado segun nomenclatura); 24,05M de parametros entrenables en el adaptador |
| Parametros activos | 7B (nomenclatura A7B del modelo base; no se detalla desglose) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors; el modelo base usa expertos enrutados en MXFP4 y existe una version GGUF MXFP4_MOE del proyecto completo |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta `other`) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en el repositorio hermano del proyecto completo |

Detalles adicionales del adaptador: rango `r=16`, `α=32`, 24,05 millones de parametros entrenables en 184 capas. Tamano del repositorio: 0,1 GB. Libreria declarada: peft.

## Arquitectura y entrenamiento

El adaptador se aplica sobre un modelo base de arquitectura Mistral con mezcla de expertos: 95.000 millones de parametros totales, 7.000 millones activos y 512 expertos enrutados cuantizados en MXFP4, que permanecen congelados durante el entrenamiento del LoRA. Las capas adaptadas son las de atencion del modelo de lenguaje, las de atencion lineal GDP y los expertos compartidos, 184 capas en total con rango 16 y alpha 32. La torre de vision del modelo base tambien queda congelada, de modo que el adaptador no anade capacidades visuales nuevas.

El entrenamiento combina datasets publicos de rol y llamadas a herramientas (PIPPA, datasets de rol estilo Stheno/Kalo, trazas de herramientas de SillyTavern y Open Game Master, y datos de function calling estilo Toolmaxx) con datasets privados de rol, narrativa y "permissive superalignment". La version v3.3 anade una fase DPO con 212 pares auditados para fugas (`dpo_pairs_alpha_v33.jsonl`, 1 epoca, `beta=0.10`, `nll_w=0.20`, `anchor_w=0.50`, `lr=6e-6`), con margen maximo de +5,521 y margen asentado de +1,255. El objetivo declarado de esa fase es eliminar frases genericas, nombres y lugares genericos, construcciones del tipo "no X sino Y" y bucles de etiquetas think excesivamente largos, manteniendo 5/5 en llamadas a herramientas sin formato (por ejemplo `GenerateImage tc=2`).

## Capacidades

- Generacion de texto narrativo y de rol multi-turno, orientada a mantener el personaje en aventuras largas.
- Escritura creativa y narrativa de ficcion con reduccion declarada de cliches y de tono aleccionador.
- Direccion de partidas de rol de mesa (TTRPG, D&D): acciones de combate, tiradas de habilidad y gestion de escenas.
- Llamadas a herramientas y function calling nativo, con 5/5 documentado en el caso `GenerateImage tc=2` sin formato.
- Emision de llamadas a herramientas estructuradas sin filtrar respuestas falsas de herramientas dentro de la prosa.
- Integracion con SillyTavern y Open Game Master.
- Modo de razonamiento con etiquetas think: el autor recomienda mantenerlo activado con `reasoning_effort: "low"` y `max_tokens >= 2048`.
- Reduccion de rechazos ("reduced refusals") en contenido de rol y ficcion.
- Capacidades multilingues: no disponible.
- Vision: no disponible en el adaptador (la torre de vision del modelo base queda congelada; el repositorio Basalt del proyecto incluye vision).

## Casos de uso

- Direccion de partidas de D&D en Open Game Master: el adaptador esta entrenado con trazas de herramientas de esa aplicacion y emite llamadas estructuradas para acciones de combate y tiradas de habilidad, lo que permite automatizar la resolucion de turnos sin que el modelo invente resultados dentro de la narracion.
- Sesiones de rol en SillyTavern: mantiene el personaje en conversaciones multi-turno y reduce frases genericas y respuestas aleccionadoras, dos problemas habituales en modelos alineados de forma agresiva para este tipo de uso.
- Generacion de imagenes durante una partida: el modelo emite llamadas `GenerateImage` limpias (5/5 documentado) que un orquestador puede ejecutar para ilustrar escenas sin mezclar la respuesta de la herramienta con la prosa.
- Escritura de ficcion por capitulos: la fase DPO de v3.3 ataca explicitamente construcciones repetitivas del tipo "no X sino Y" y nombres o lugares genericos, adecuado para borradores largos de narrativa.
- Simulacion de mundo persistente en un backend de juego: la combinacion de tool calling nativo y etiquetas think permite separar razonamiento interno y accion estructurada en un bucle de agente de varios pasos.
- Evaluacion de tecnicas de reduccion de "slop" y de calibracion de rechazos: los datos de entrenamiento y los pares DPO estan documentados, lo que sirve como referencia para experimentos de alineacion permisiva.
- Prototipado de asistentes de narracion en castellano: no recomendado como uso principal, ya que la model card no declara idiomas soportados y el entrenamiento documentado es en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos cuantitativos de evaluacion que aparecen en la model card son internos del autor: margen DPO de +5,521 en pico y +1,255 asentado, 5/5 en llamadas a herramientas sin formato (`GenerateImage tc=2`), 0 frases "slop" en 3x3 tarjetas de rol, 10 turnos de fantasia oscura y un escenario de ciencia ficcion dura. No hay MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia de orden de magnitud, un modelo MoE de 95B totales con 7B activos en MXFP4 requiere del orden de decenas de GB de VRAM si se mantienen todos los expertos residentes; el autor no publica cifras.
- GPU recomendadas: no disponible. El autor indica usar el GGUF MXFP4_MOE en `llama.cpp >= b13584` para 100-105 tk/s, lo que sugiere ejecucion con offload a memoria del sistema o configuracion multi-GPU, sin especificar modelo de GPU.
- Cabe en consumer GPU: no disponible. Con 95B totales en MXFP4 no es esperable que quepa completo en una GPU de consumo de 24 GB; no hay confirmacion en la informacion proporcionada.
- Opciones de despliegue: `llama.cpp >= b13584` con el GGUF MXFP4_MOE del repositorio hermano; el adaptador en si es un PEFT LoRA y debe cargarse sobre el modelo base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored.
- Latencia y throughput: 100-105 tk/s reportados por el autor en `llama.cpp >= b13584` con el GGUF MXFP4_MOE. No se especifica el hardware de medida.
- Ajustes recomendados: mantener las etiquetas think activadas con `reasoning_effort: "low"` y `max_tokens >= 2048`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Epigon Delphinus Alpha (este adaptador) | 95B totales / 7B activos (base) + 24,05M LoRA | no disponible | Sin benchmarks publicos; 100-105 tk/s en MXFP4 GGUF | mistral-5-ecosystem-open-weight-license | Hugging Face: LoRA, GGUF, Basalt |
| Epigon Delphinus Beta (Muse-Glimmer-1.5 30B) | 30B | no disponible | no disponible | no disponible | Hugging Face: BF16, GGUF, Basalt, LoRA |
| Epigon Delphinus Gamma (Gemma-4 12B) | 12B | no disponible | no disponible | no disponible | Hugging Face: BF16, GGUF, LoRA |
| Epigon Delphinus Delta (Gemma-4 E4B) | 4B efectivos | no disponible | no disponible | no disponible | Hugging Face: BF16, GGUF, LoRA |
| Epigon Delphinus Epsilon (Gemma-4 E2B) | 2B efectivos | no disponible | no disponible | no disponible | Hugging Face: BF16, GGUF, LoRA |

La comparativa util mas directa es con los otros modelos de la misma constelacion Epigon Delphinus: todos comparten el objetivo de rol y direccion de partidas sin rechazos, pero solo Alpha usa el base de 95B-A7B y solo Alpha y Beta publican variantes Basalt con cuantizacion de baja precision, decodificacion especulativa MTP/DFlash2 y vision. No hay datos de rendimiento comparativos publicados entre ellos.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar el base OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored, por lo que el coste real de despliegue es el del modelo de 95B totales.
- El adaptador es "uncensored" y esta orientado a reducir rechazos: puede producir contenido sensible, violento o sexual en contextos de rol. El despliegue en produccion exige filtros y politicas de contenido propias.
- Riesgo de alucinacion en llamadas a herramientas: aunque el autor reporta 5/5 en `GenerateImage` sin formato, no hay evaluacion publica independiente de fiabilidad en tool calling ni de consistencia de esquemas.
- Sesgos conocidos: no disponible. Los datasets de entrenamiento incluyen fuentes publicas de rol (PIPPA, estilo Stheno/Kalo) cuyos sesgos no se documentan.
- Idiomas soportados: no disponible; el entrenamiento documentado es en ingles y no hay garantias de calidad en castellano.
- Longitud de contexto: no disponible. El autor recomienda `max_tokens >= 2048` para el modo de razonamiento, lo que implica un consumo de presupuesto de generacion considerable por turno.
- Las etiquetas think deben permanecer activadas segun el autor; desactivarlas o recortar `max_tokens` puede degradar la calidad de las llamadas a herramientas.
- Restricciones de licencia: la Mistral 5 Ecosystem Open Weight License impone condiciones de uso comercial y de redistribucion que deben revisarse antes de produccion; no es una licencia permisiva tipo Apache 2.0.
- Los datasets del proyecto se publican bajo CC-BY-ND-4.0, que prohibe obras derivadas si se reutilizan directamente.
- Repositorio con muy poca adopcion en la fecha de la ficha (91 descargas, 1 like), sin evaluaciones de terceros; tratalo como un experimento de la comunidad y no como un modelo validado para produccion.
- No hay soporte de vision en este adaptador: la torre de vision del base queda congelada.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-LoRA
- Modelo base: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- GGUF (MXFP4): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Basalt (MXFP4+MTP+Vision): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
- Dataset Epigon-Permissive-Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider-Universe-Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Repositorio Open Game Master: https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- Repositorio SillyTavern: https://github.com/SillyTavern/SillyTavern
