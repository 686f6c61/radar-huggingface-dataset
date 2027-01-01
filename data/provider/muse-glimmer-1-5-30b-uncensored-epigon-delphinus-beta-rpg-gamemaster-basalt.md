# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt es un paquete de cuantizacion en formato nativo `.basalt` (`v2`) del modelo Muse-Glimmer-1.5 30B en la variante Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster, publicada por el usuario Provider. Se trata de un ajuste fino orientado a rol (roleplay), escritura creativa y direccion de partidas de rol de mesa (TTRPG/Open Game Master), con llamada a herramientas nativa para SillyTavern y Open Game Master, y con un pipeline declarado `image-text-to-text` (vision integrada).

Su relevancia radica en que empaqueta tres perfiles de cuantizacion (NVFP4, STQ 3.00 bpw y STQ 2.50 bpw) que permiten ejecutar un modelo de 30B en tarjetas de 24 GB, 16 GB y 12 GB respectivamente, e incorpora Vision (`ViT-G/14`) y DFlash 2 (`--spec 16`, 1.74 GiB) sin modificar respecto a las publicaciones originales. La libreria de ejecucion es Basalt y el destino hardware declarado son GPU NVIDIA Blackwell (`sm_120`/`sm_121`).

El paquete pertenece a la serie "Epigon Delphinus Constellation", que agrupa varias bases (NemoChonk-Nano 95B-A7B, Muse-Glimmer-1.5 30B y Gemma-4 en 12B, E4B y E2B) con variantes BF16, GGUF, Basalt y LoRA. El repositorio pesa 47.6 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimedia de texto e imagen, base Muse-Glimmer-1.5 30B; el empaquetado incluye codificador Vision `ViT-G/14` y modulo DFlash 2) |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K para texto y 64K para vision (segun la tabla de packs, paquete STQ 3.00 bpw) |
| Tipos de cuantizacion | NVFP4 (`NVFP4_PLANES`, 4.0 bpw), STQ `PAIR1` 3.00 bpw con atencion a 3.50, STQ `PAIR1` 2.50 bpw con atencion a 3.00 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (`v2`, autocontenido); existen tambien BF16, GGUF y LoRA en la misma serie |

## Arquitectura y entrenamiento

No se dispone de la arquitectura detallada del modelo base: la informacion disponible describe exclusivamente el proceso de cuantizacion. Se sabe que las proyecciones densas de texto (260 proyecciones: 52 capas x `attn_qgkv`, `attn_output`, `ffn_gate`, `ffn_up` y `ffn_down`) se cuantizan directamente desde los pesos BF16 de la variante Beta `v3.3` mediante un esquema Hessian-LDLQ con calibracion de 65K tokens, procesado incoherente Hadamard-128 y codificacion trellis PAIR1 Viterbi de 16 bits ("tail-biting", `pair1-w16-v1`). El paquete NVFP4 emplea `NVFP4_PLANES` a 4.0 bpw.

El ajuste fino declarado incluye DPO (etiqueta `dpo`) y una etapa de "deslopped" orientada a reducir muletillas repetitivas y sermonenes, ademas de una reduccion de rechazos (`uncensored`). El modelo tiene llamada a herramientas nativa orientada a acciones de combate, tiradas de habilidad y generacion de imagenes, y se menciona un modo de decodificacion especulativa DFlash 2 (`--spec 16`) empaquetado en cada `.basalt`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF adicional.

## Capacidades

- Generacion de texto para rol multi-turno y escritura creativa (novela, narrativa interactiva).
- Direccion de partidas de rol de mesa (TTRPG/D&D) con mantenimiento de personaje a lo largo de aventuras largas.
- Llamada a herramientas y funciones nativa: acciones de combate, comprobaciones de habilidad y generacion de imagenes.
- Soporte multimodal texto-imagen (pipeline `image-text-to-text`, codificador Vision `ViT-G/14`).
- Capacidades de agente: el autor indica que el modelo emite llamadas estructuradas limpias sin filtrar respuestas falsas de herramienta en la prosa.
- Reduccion de rechazos y de "slop" linguistico (clichés y aleccionamiento moral), segun el autor.
- Compatibilidad declarada con SillyTavern y Open Game Master.
- Decodificacion especulativa DFlash 2 incluida en el paquete (`--spec 16`).
- Capacidades multilingues: no disponibles.

## Casos de uso

- Direccion de partidas de rol de mesa automatizada: el modelo puede actuar como Game Master consumiendo la biblia de la partida y el estado del mundo en una ventana larga (hasta 128K tokens de texto) y emitir llamadas estructuradas a funciones para resolver tiradas, daño y movimiento sin romper la narrativa.
- Rol y narrativa interactiva en SillyTavern: encaja en el ecosistema porque el ajuste preserva el personaje en conversaciones multi-turno extensas y evita clichés repetitivos, lo que reduce la edicion manual de las respuestas.
- Escritura creativa asistida y novelacion: para borradores largos donde se necesita coherencia de personajes y estilo, con la opcion de desactivar el filtro de rechazos (el paquete esta marcado como `uncensored`) y usar DFlash 2 para reducir la latencia en bucle autoregresivo.
- Generacion de imagenes dentro del bucle de juego: el modelo emite la llamada a herramienta de generacion de imagen y el pipeline `image-text-to-text` permite rever la imagen resultante en el turno siguiente.
- Despliegue en estaciones de trabajo de consumo: los packs STQ permiten correr un 30B en GPU de 16 GB o 12 GB (NVIDIA Blackwell), util para pruebas locales de juego y prototipado sin acceso a nube.
- Integracion de pipelines de agentes con `tool-calling`: el modelo encaja en entornos de agentes donde se necesita que las llamadas a funciones sean validas y que no contaminen el texto generado con respuestas falsas.
- Servicio de asistencia a grupos de juego en tiempo real: con 34.2 GB de latencia baja en 24 GB y el modulo especulativo, se puede desplegar por instancia de mesa en un servidor con una unica GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun pack (pesos en GPU / total con DFlash 2):
  - NVFP4 (`NVFP4_PLANES`, 4.0 bpw): 16.33 GiB / 18.07 GiB totales; archivo 17.98 GiB; recomendado para GPU de 24 GB o mas; requiere Basalt `v0.9.0+`.
  - STQ 3.00 bpw (`PAIR1`, atencion 3.50): 12.26 GiB / 14.00 GiB totales; archivo 13.93 GiB; recomendado para 16 GB (128K texto / 64K vision); requiere Basalt `v0.11.0+`.
  - STQ 2.50 bpw (`PAIR1`, atencion 3.00): 10.80 GiB / 12.54 GiB totales; archivo 12.46 GiB; recomendado para 16 GB con contexto maximo y vision, o 12 GB con `--spec 0`; requiere Basalt `v0.11.0+`.
- GPU objetivo: NVIDIA Blackwell (`sm_120`/`sm_121`). No se declara compatibilidad con arquitecturas anteriores (Ampere, Hopper) en la informacion disponible.
- Cabe en GPU de consumo: si, categorias de 24 GB, 16 GB y 12 GB segun el pack elegido, siempre que la tarjeta sea Blackwell.
- Opciones de despliegue: Basalt (`v0.9.0+` para NVFP4, `v0.11.0+` para STQ). Existen alternativas en la misma serie en formato BF16, GGUF y LoRA, pero no se detallan runtimes adicionales (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles. Se incluye DFlash 2 (`--spec 16`, 1.74 GiB) como mecanismo de decodificacion especulativa para reducir latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B Uncensored Epigon Delphinus Beta RPG GameMaster Basalt (este) | 30B | 128K texto / 64K vision | `.basalt` (NVFP4, STQ 3.00 y 2.50 bpw) | Apache 2.0 | Vision + DFlash 2, tool calling, orientado a RPG |
| Muse-Glimmer-1.5-30B Uncensored Epigon Delphinus Beta RPG GameMaster BF16 | 30B | No disponible | BF16 | Apache 2.0 | Version sin cuantizar del mismo ajuste |
| Muse-Glimmer-1.5-30B Uncensored Epigon Delphinus Beta RPG GameMaster GGUF | 30B | No disponible | GGUF | Apache 2.0 | Version GGUF del mismo ajuste |
| NemoChonk-Nano 95B-A7B Uncensored Epigon Delphinus Alpha RPG GameMaster Basalt | 95B (A7B MoE) | No disponible | `.basalt` (MXFP4 + MTP + vision) | No disponible | Miembro Alpha de la misma serie |
| Gemma-4 12B Uncensored Epigon Delphinus Gamma RPG GameMaster | 12B | No disponible | BF16 / GGUF / LoRA | No disponible | Miembro Gamma de la misma serie, sin pack Basalt publicado |

No se dispone de comparativas frente a modelos externos a la serie "Epigon Delphinus Constellation".

## Limitaciones y advertencias

- El modelo esta marcado como `uncensored`: los filtros de rechazo estan reducidos deliberadamente, por lo que no es adecuado para entornos con requisitos de moderacion sin capas adicionales.
- El ajuste esta orientado a rol y escritura creativa; el rendimiento en tareas tecnicas (codigo, matematicas, razonamiento formal) no esta documentado y no debe asumirse.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- El formato `.basalt` es especifico del proyecto Basalt y depende de version de runtime (`v0.9.0+` para NVFP4, `v0.11.0+` para STQ); la cuantizacion solo es aplicable a GPU NVIDIA Blackwell (`sm_120`/`sm_121`), lo que excluye gran parte del parque de GPU instalado.
- El pack STQ 2.50 bpw solo garantiza 12 GB si se desactiva la decodificacion especulativa (`--spec 0`), con la perdida de rendimiento que implique.
- El repositorio ocupa 47.6 GB porque contiene los tres packs; conviene descargar solo el archivo `.basalt` necesario en vez del repositorio completo.
- Los datasets de la serie se publican bajo `CC-BY-ND-4.0`, con la restriccion de no derivados que ello implica si se reutilizan.
- La licencia de los pesos es Apache 2.0, pero no se detalla si el ajuste fino o los datasets imponen condiciones adicionales en produccion.
- Los idiomas soportados no estan declarados; el castellano no se menciona en la informacion disponible.
- El sumidero de procedencia cadena de derivaciones (base Muse-Glimmer-1.5 30B, ajuste Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster, cuantizacion Basalt) implica que conviene fijar la revision del modelo base en despliegues reproducibles.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt
- Modelo base: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Variante BF16: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Variante GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Variante LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Miembro Alpha de la serie: https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-Basalt
- Miembro Gamma de la serie: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster
- Miembro Delta de la serie: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- Miembro Epsilon de la serie: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Basalt (runtime): https://github.com/jesdga95/basalt
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
