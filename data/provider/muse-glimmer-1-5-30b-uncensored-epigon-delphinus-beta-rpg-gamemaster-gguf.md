# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF es la version cuantizada en formato GGUF del modelo Epigon-Delphinus-Beta (v3.3), un fine-tune de Muse-Glimmer-1.5 30B orientado a rol narrativo, escritura creativa y direccion de partidas de rol de mesa (TTRPG). Lo publica el usuario Provider dentro de la constelacion "Epigon Delphinus", una familia de modelos derivados de distintas bases (NemoChonk-Nano, Muse-Glimmer y Gemma-4) que comparten el mismo pipeline de ajuste.

El modelo parte de un checkpoint de 27.854.794.240 parametros y se distribuye exclusivamente como cuantizaciones GGUF calibradas con `llama-imatrix`. El ajuste busca dos objetivos concretos: reducir rechazos ("uncensored") y reducir el llamado "LLM slop" (clichés, prosa repetitiva y sermoneria), manteniendo el personaje coherente en conversaciones multi-turno largas y emitiendo llamadas a herramientas estructuradas sin contaminar la prosa con respuestas falsas de herramientas.

Es relevante ahora porque publica cuantizaciones con tamanos desde 12,74 GiB hasta 27,58 GiB, lo que permite ejecutar un modelo de ~30B en GPUs de consumo de 16-24 GB con `llama-server`, y porque incluye una plantilla de chat actualizada que controla el esfuerzo de razonamiento (`enable_thinking`, `reasoning_effort`), algo poco habitual en modelos de rol.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles no disponibles) |
| Parametros totales | 27.854.794.240 (~27,85B segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de lanzamiento usa `-c 65536` y menciona `-c 98304` con `-np 4` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (+ `chat_template.jinja`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: solo consta que deriva de Muse-Glimmer-1.5 30B y que el checkpoint ya ajustado tiene 27.854.794.240 parametros. No se indica si es un transformer denso o MoE, ni el numero de capas, cabezas o dimension de atencion.

Sobre el entrenamiento, los tags de la ficha y la model card indican fine-tuning con DPO, ademas de un proceso de "deslopped" (eliminacion de prosa generica) y de reduccion de rechazos. La model card menciona una evaluacion sobre 9 character cards, 9 turnos de rol con tarjetas, 10 turnos de fantasia oscura, un escenario de ciencia ficcion ("sci-fi grove"), "superalignment" y conocimiento, con resultado declarado de 0 slop. No se publican datos sobre numero de tokens de entrenamiento, composicion del dataset ni metodo de alineacion adicional. Las cuantizaciones de mas baja precision (Q6_K, Q4_K_M, IQ4_XS, Q3_K_M) se han calibrado con `llama-imatrix` sobre 48 chunks de texto de calibracion no perteneciente a Epigon, con una perplejidad final declarada de PPL = 8,3159 ± 0,18810. La plantilla de chat admiten la etiqueta de razonamiento configurable: la model card explica que los GGUF aceptan `enable_thinking: false` y `reasoning_effort: "none"`, y que el valor por defecto de `reasoning_effort` pasa a `"low"` ("Reasoning strength: 8") en lugar de `"xhigh"`.

## Capacidades

- Generacion de texto narrativo y escritura creativa en modo conversacional.
- Rol interpretativo (RP) de largo recorrido con mantenimiento de personaje en tarjetas de personaje (character cards).
- Direccion de partidas de rol de mesa (TTRPG): el nombre del modelo alude a "Game Master" y la ficha se asocia a Open Game Master y a combates, tiradas de habilidad ("skill checks") y generacion de imagenes.
- Tool calling y function calling nativos, orientados a acciones de combate, comprobaciones de habilidad y llamadas de generacion de imagenes.
- Emision de llamadas a herramientas en JSON limpio sin intercalar respuestas simuladas de herramientas en la prosa (la model card reporta 5/5 JSON validos, 4/5 en modo estricto).
- Integracion documentada con SillyTavern y Open Game Master.
- Modo de razonamiento configurable mediante `enable_thinking` y `reasoning_effort`.
- Reduccion de rechazos ("uncensored") y de clichés ("deslopped") segun la model card.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Direccion de partidas de rol por chat: el modelo actua como Game Master en campanas multi-turno, resolviendo acciones de jugador y emitiendo llamadas a herramientas para tiradas y combate. Es adecuado porque la model card reporta 0 slop en 10 turnos de fantasia oscura y 3,467 palabras en 7 turnos de Game Master cyberpunk.
- Narracion asistida en SillyTavern: integracion directa con la interfaz de rol; el modelo mantiene el personaje usando tarjetas de personaje, con 0 slop declarado en 9 tarjetas y en 3x3 turnos multi-turno.
- Chatbot de ficcion interactiva sin filtros editoriales: la variante "uncensored" evita rechazos en generos como terror o fantasia oscura; util para plataformas de escritura colaborativa que necesitan continuidad tematica sin sermones.
- Escritura creativa en produccion editorial: generacion de escenas y borradores con baja repetitividad (el modelo declara 2.224 palabras con 0 slop en el benchmark de 9 tarjetas), adecuado para novelas por entregas o guiones de partida.
- Automatizacion de llamadas a herramientas en juegos: los JSON de tool calling de acciones de combate o tiradas pueden consumirse desde un backend de motor de juego sin parseo defensivo excesivo.
- Despliegue local en GPU de consumo: las cuantizaciones Q4_K_M (15,77 GiB) e IQ4_XS (14,17 GiB) caben en GPUs de 16-24 GB y permiten ejecutar el modelo con `llama-server` en estaciones de trabajo de desarrollador o en un servidor domestico.
- Evaluacion comparativa de ajustes de rol: la serie completa (Alpha, Beta, Gamma, Delta, Epsilon) permite comparar el mismo pipeline de ajuste sobre distintas bases; Beta sirve como punto medio de 30B frente a los modelos de 95B y 12B.

## Benchmarks y rendimiento

Los datos publicados por el autor son cualitativos (recuento de "slop", palabras y validacion JSON) sobre `v3.3` con cuantizacion Q8_0 a 46,5 tk/s:

| Metrica | Resultado |
|---|---|
| Benchmark de 9 tarjetas (`reasoning_effort: "low"`) | 2.224 palabras (247,1 w/c), 0 slop (0,00/10kW; 9/9 impecables) |
| 3x3 turnos multi-turno de rol con tarjetas / 10 turnos de fantasia oscura | 0 slop / 0 slop (74,8 w/turno) |
| Ciencia ficcion dura / superalignment / conocimiento | 0 slop (297 w) / 0 (329 w) / 0 (70 w) |
| Game Master cyberpunk, 7 turnos | 3.467 palabras (495,3 w/t), 2 hits (5,8/10kW, 6/7 impecables) |
| Tool calling y contencion | 5/5 JSON validos (4/5 estrictos; `to=commentary` en `pc_attack`) |
| 5x aleatorio `< 10` | 7, 6, 5, 7, 6 (3/5 no son 7) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun las cuantizaciones publicadas: Q8_0 27,58 GiB, Q6_K 21,30 GiB, Q4_K_M 15,77 GiB, IQ4_XS 14,17 GiB, Q3_K_M 12,74 GiB. El repositorio completo pesa 196,6 GB.
- Recomendacion del autor: Q8_0 para 32-48 GB o mas; Q6_K para 24-32 GB; Q4_K_M para 20-24 GB ("everyday driver"); IQ4_XS para 16-20 GB; Q3_K_M para 16 GB o contexto largo.
- GPUs recomendadas: no se nombran modelos concretos en la informacion disponible. Por capacidad, una GPU de 24 GB (clase RTX 3090/4090) encaja en Q4_K_M y IQ4_XS; una GPU de 48 GB (clase A6000/L40S) permite Q8_0 con margen. A100 y H100 no se mencionan.
- Cabe en GPU de consumo: si, con Q4_K_M, IQ4_XS o Q3_K_M en GPUs de 16-24 GB.
- Opciones de despliegue: `llama-server` (ejemplo con `-ngl 99 -c 65536 -np 2 --kv-unified --cache-ram 0 --flash-attn on --jinja --temp 0.72 --top-p 0.9 --min-p 0.05`). Es compatible con `endpoints_compatible` segun los tags del Hub.
- Latencia y throughput: 46,5 tk/s declarados para Q8_0 en la evaluacion del autor; no se especifica hardware de medida.
- Ajuste de memoria: la model card recomienda `--cache-ram 0` para evitar la cache de prompt por defecto de 8 GB en `llama-server`.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster (este, GGUF) | ~27,85B | Muse-Glimmer-1.5 30B | GGUF (Q8_0 a Q3_K_M) | Apache-2.0 | Publicado; 4.730 descargas, 2 likes |
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster (BF16) | ~27,85B | Muse-Glimmer-1.5 30B | BF16 | Apache-2.0 | Publicado como base del GGUF |
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster | ~95B totales (A7B activos) | NemoChonk-Nano 95B-A7B | GGUF MXFP4, basalt, LoRA | No disponible | Publicado |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster | ~12B | Gemma-4 12B | BF16, GGUF, LoRA | No disponible | Publicado |

No hay datos de benchmarks estandar que permitan comparar el rendimiento numerico entre estos modelos; solo se publica la tabla de slop del checkpoint Beta.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se documenta; el modelo esta orientado a narracion y llama a herramientas, lo que no elimina el riesgo de JSON invalido o de argumentos inventados (la model card reporta 1 caso de `to=commentary` en `pc_attack`).
- Sesgos conocidos: no disponibles, pero el ajuste "uncensored" reduce mecanismos de rechazo, lo que aumenta la probabilidad de contenido sensible o controvertido sin filtro.
- "Uncensored" implica que no hay garantias de moderacion de contenido en produccion; requiere filtros externos si se expone a usuarios.
- Idiomas soportados: no disponibles; la evaluacion publicada no indica cobertura multilingue.
- Longitud de contexto: no declarada formalmente; el ejemplo usa 65.536 tokens y menciona 98.304 con `-np 4`, pero no se especifica la ventana nativa ni el efecto en calidad al excederla.
- La evaluacion de calidad proviene del propio autor, sobre pruebas internas de slop y palabras, sin benchmark estandar ni revision independiente.
- La plantilla de chat por defecto cambia (`reasoning_effort` a `"low"` en lugar de `"xhigh"`); si se usan GGUF descargados previamente, hay que pasar `--chat-template-file chat_template.jinja` para aplicar el nuevo comportamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar restricciones propias de la base (Muse-Glimmer-1.5) y de los datasets citados, que estan bajo `CC-BY-ND-4.0`.
- El repositorio de 196,6 GB contiene todas las cuantizaciones; descargar solo el fichero necesario.

## Enlaces

- [Hugging Face — muse-glimmer-1.5-30b-uncensored-epigon-delphinus-beta-rpg-gamemaster-gguf](https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF)
- [Modelo base BF16](https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster)
- [Variante Basalt (NVFP4+DFlash2+Vision)](https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-Basalt)
- [LoRA asociado](https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA)
- [Open Game Master](https://opengamemaster.com)
- [Open Game Master — GitHub](https://github.com/Lebbitheplow/open-game-master)
- [SillyTavern](https://sillytavern.app)
- [SillyTavern — GitHub](https://github.com/SillyTavern/SillyTavern)
- [Dataset Permissive Superalignment](https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset)
- [Dataset Provider Universe Book](https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset)
- [Resto de la constelacion Epigon Delphinus](https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF)
