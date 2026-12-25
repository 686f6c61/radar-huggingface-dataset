# Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF

## Resumen
Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF es una cuantizacion GGUF calibrada con imatrix del modelo Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster, un fine-tune de rol y narracion creativa publicado por el autor "Provider" dentro de la serie "Epigon Delphinus Constellation". Parte de `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic` y aplica DPO de longitud normalizada orientado a reducir "slop" y rechazos, con tool calling nativo y torres de vision y audio intactas.

El modelo esta afinado para usarse como Game Master de rol de mesa (TTRPG) y para escritura creativa en entornos como Open Game Master y SillyTavern: mantiene personaje a lo largo de aventuras multi-turno, evita muletillas repetitivas y emite llamadas a herramientas estructuradas (acciones de combate, tiradas de habilidad, generacion de imagenes) sin filtrar respuestas falsas de herramientas al texto narrativo.

El repo GGUF ocupa 30,3 GB y contiene varias cuantizaciones (Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M) mas un proyector multimodal (`mmproj`) BF16 de 0,92 GB. Es relevante ahora por su enfoque especifico en juego de rol abierto con soporte de herramientas y multimodalidad en un tamano que cabe en GPUs de consumo de 6-12 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma-4 E4B (atencion hibrida y comparticion de KV segun la model card); el detalle de capas y atencion no esta disponible |
| Parametros totales | 7.463.013.674 segun metadatos del Hub (etiqueta "E4B", interpretable como ~4B efectivos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible como cifra oficial; la configuracion de ejemplo usa `-c 65536` |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS y Q3_K_M (con `llama-imatrix`, 48 chunks, PPL final 17,0046 +/- 0,57236); el proyector multimodal `mmproj` se ofrece en BF16 |
| Idiomas soportados | no disponibles (la model card no enumera idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento
La model card describe el modelo como un fine-tune DPO "De-Slop" directo con normalizacion por longitud sobre `llmfan46/gemma-4-E4B-it-ultra-uncensored-heretic`, con tool calling nativo (calificado como 5/5) y las torres de vision y audio sin modificar. La arquitectura subyacente es Gemma-4 E4B; la model card menciona atencion hibrida y comparticion de KV, lo que reduce la sobrecarga de la cache KV incluso en contextos largos.

No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni la presencia de RLHF adicional. Las cuantizaciones Q6_K, Q4_K_M, IQ4_XS y Q3_K_M se calibraron con `llama-imatrix` usando 48 chunks de texto de calibracion no perteneciente a Epigon, con una perplejidad final de 17,0046 +/- 0,57236. El modelo expone un canal de razonamiento con etiquetas think que la model card recomienda desactivar (`--reasoning off` o `chat_template_kwargs: {"enable_thinking": false}`) para respuestas directas de rol y llamadas a herramientas.

## Capacidades
- Generacion de texto narrativo y creativo, con enfasis en escritura de historias y rol multi-turno.
- Game Master de TTRPG y D&D: gestion de escenas, PNJ y coherencia de personaje en aventuras largas.
- Tool calling y function calling nativos: acciones de combate, tiradas de habilidad y generacion de imagenes.
- Emision de llamadas estructuradas sin inyectar respuestas falsas de herramientas en la prosa.
- Capacidades multimodales: vision y audio mediante el proyector `mmproj` BF16.
- Reduccion de rechazos y de "slop" (muletillas, cliches y sermonazos) segun la model card.
- Modo de razonamiento opcional con etiquetas think, desactivable por peticion o en arranque.
- Conversacional, compatible con endpoints y orientado a SillyTavern y Open Game Master.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso
- Sesiones de rol de mesa con Open Game Master: el modelo actua como Game Master emitiendo llamadas a herramientas para tiradas, combate y generacion de imagenes, con el prompt de historia cacheado en servidor.
- Personajes persistentes en SillyTavern: la descripcion y los rasgos de la ficha de personaje se colocan en el rol `system`, y el modelo mantiene la voz del personaje con menos cliches repetitivos.
- Narracion interactiva de ficcion: escritura por turnos de historias largas aprovechando la comparticion de KV para mantener contexto extenso en 8 GB de VRAM.
- Asistentes de partida con entrada de voz o imagen: el `mmproj` BF16 permite describir mapas, fichas escaneadas o transcripciones de audio del grupo.
- Generacion de contenido de campana: creacion de PNJ, encuentros y descripciones de localizaciones con llamadas a herramientas para registrar estadisticas o generar ilustraciones.
- Despliegue local en portatil o mini-PC con 6-8 GB de VRAM: las cuantizaciones Q4_K_M e IQ4_XS permiten inferencia en GPUs de consumo con proyector multimodal incluido.
- Servidor de inferencia multiusuario ligero con `llama-server`: `-np 2 --kv-unified` con `-c 65536` y `--cache-ram 0` evita que las llamadas cortas expulsen la cache del prompt de la historia en equipos con 16 GB de memoria unificada.

## Benchmarks y rendimiento
La model card incluye un apartado "Benchmark Summary (vs. Baseline, 3-Pass Apples-to-Apples)" evaluado en Q8_0 con `temp=0.7-0.75, top_p=0.9, min_p=0.05, rep_pen=1.0`, pero los resultados numericos no aparecen en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Q8_0 (7,43 GB): 10-12 GB de VRAM o mas; calidad casi sin perdida.
- Q6_K (5,75 GB): recomendado para 8 GB de VRAM con texto, o con `mmproj` y contexto moderado.
- Q4_K_M (4,94 GB): 6-8 GB de VRAM, opcion diaria y compatible con el proyector multimodal.
- IQ4_XS (4,69 GB): 6 GB de VRAM o contexto largo en 8 GB.
- Q3_K_M (4,49 GB): 6 GB de VRAM o maximo margen de contexto.
- Proyector multimodal `mmproj` BF16: 0,92 GB adicionales de VRAM.
- Opciones de despliegue: `llama-server` (ejemplo con `-ngl 99`, `-c 65536`, `-np 2`, `--kv-unified`, `--cache-ram 0`, `--flash-attn on`, `--jinja`, `--reasoning off`, cache K/V en q8_0); no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo indica que la cache KV es pequena gracias a la atencion hibrida y la comparticion de KV.
- Muestreo recomendado: `temp=0.7-0.75`, `top_p=0.9`, `min_p=0.05`, `repetition_penalty=1.0`.

## Comparativa con modelos similares

| Modelo | Base | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF (este) | Gemma-4 E4B | 7.463.013.674 | no disponible (ejemplo con 65.536) | Apache-2.0 | GGUF (Q8_0 a Q3_K_M) + `mmproj` BF16 | Fine-tune DPO de rol con tool calling y vision/audio |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster | Gemma-4 E4B | 7.463.013.674 | no disponible | Apache-2.0 | BF16 | Modelo base sin cuantizar del mismo fine-tune |
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF | Gemma-4 E2B | no disponible | no disponible | Apache-2.0 | GGUF | Version mas pequena de la misma constelacion |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF | Gemma-4 12B | no disponible | no disponible | Apache-2.0 | GGUF | Version mayor de la misma serie |

No se dispone de datos de benchmarks para establecer una comparativa de rendimiento numerica con modelos alternativos.

## Limitaciones y advertencias
- Modelo explicitamente "uncensored": puede producir contenido sensible o inapropiado; requiere moderacion propia en aplicaciones expuestas a usuarios.
- Riesgo de alucinacion por tamano (E4B) y por el dominio creativo; las llamadas a herramientas deben validarse en el cliente.
- La model card no enumera idiomas soportados; el comportamiento fuera de ingles no esta documentado.
- El canal de razonamiento con etiquetas think consume tokens si no se desactiva mediante `--reasoning off` o `enable_thinking: false`.
- Licencia Apache-2.0 en esta cuantizacion; los datasets asociados se publican como CC-BY-ND-4.0, lo que puede condicionar la redistribucion de material derivado.
- La etiqueta E4B y el conteo de 7,46 mil millones de parametros en metadatos no coinciden con un modelo de 4B clasico; verificar el conteo real antes de dimensionar infraestructura.
- El nombre ambiguo del autor en esta ficha ("Provider") corresponde al identificador que aparece en el Hub y no a una entidad organizativa identificada; conviene verificar el origen antes de uso en produccion.
- En equipos con memoria unificada de 16 GB es necesario `--cache-ram 0` para evitar la cache de prompt por defecto de `llama-server` (8 GB).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-GGUF
- Modelo base BF16: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster
- LoRA: https://huggingface.co/Provider/Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta-RPG-GameMaster-LoRA
- Variante Epsilon (E2B) GGUF: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Variante Gamma (12B) GGUF: https://huggingface.co/Provider/Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma-RPG-GameMaster-GGUF
- Variante Alpha GGUF (MXFP4): https://huggingface.co/Provider/NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha-RPG-GameMaster-GGUF
- Variante Beta GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
