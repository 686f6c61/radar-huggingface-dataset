# Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster es un ajuste fino (fine-tune) del modelo base Muse-Glimmer-1.5-30B-Uncensored, publicado por el autor Provider dentro de la serie Epigon Delphinus Constellation. El modelo esta especializado en roleplay sin censura, escritura creativa y direccion de partidas de rol de mesa (Game Master para TTRPG), con soporte nativo de tool calling y function calling orientado a las aplicaciones Open Game Master y SillyTavern.

Tecnicamente es un transformer multimodal (pipeline image-text-to-text) de 29.776.626.688 parametros (aproximadamente 30B) en precision BF16, entrenado mediante DPO con normalizacion de longitud para reducir el denominado "LLM slop" (clichés repetitivos y prosa generica) y reducir los rechazos. El modelo busca mantener la coherencia de personaje en aventuras multi-turno largas y emitir llamadas a herramientas estructuradas (acciones de combate, tiradas de habilidad, generacion de imagenes) sin filtrar respuestas falsas de herramientas dentro de la prosa.

Su relevancia radica en ser un modelo de 30B con licencia Apache 2.0, disponible en BF16, GGUF y LoRA, orientado a casos de uso conversacionales y de juego de rol donde otros modelos alineados tienden a rechazar contenido o a producir respuestas genericas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | 29.776.626.688 (aproximadamente 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF disponible en repositorio separado; no se detallan los niveles de cuantizacion |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repo derivado |

## Arquitectura y entrenamiento

El modelo parte de Muse-Glimmer-1.5-30B-Uncensored y se ajusta con un DPO normalizado en longitud de coste O(N), con los hiperparametros beta=0.10, nll_w=0.20, anchor_w=0.60 y lr=8e-6, sobre 188 pares auditados contra fugas (leak-audited) durante 1 epoca adicional sobre la version v3.1, alcanzando un margen final de +4.895. Se aplica exactamente output_multiplier=0.196116 y final_logit_softcapping=20.0, intercalados con anclas de herramientas (tool anchors) enmascaradas. El pipeline es multimodal (image-text-to-text), aunque no se detalla la arquitectura de vision interna.

Los datos de entrenamiento combinan datasets publicos de roleplay y herramientas (PIPPA, datasets de RP ricos al estilo Stheno/Kalo, trazas de herramientas de SillyTavern y Open Game Master, y function calling al estilo Toolmaxx) junto con datasets privados de roleplay, relato y etica/superalignment permisiva. El autor reporta metricas internas de calidad: 0 slop en 9 tarjetas de personaje (2.224 palabras), 9 turnos multi-turno de RP, 10 turnos de fantasia oscura, hard sci-fi grove (297 palabras), superalignment (329 palabras) y conocimiento (70 palabras); 2 aciertos sobre 3.467 palabras en 7 turnos de Cyberpunk GM (6/7 turnos impecables); y resultados de 7, 6, 5, 7 y 6 en sondas de numeros aleatorios menores que 10.

## Capacidades

- Generacion de texto y escritura creativa (relato, narrativa de ficcion, fantasia oscura, ciencia ficcion).
- Roleplay multi-turno con coherencia de personaje en aventuras largas.
- Funcion de Game Master para juegos de rol de mesa (TTRPG, D&D): narracion, control de NPCs, gestion de escenas.
- Tool calling y function calling nativo, con emision de llamadas estructuradas (acciones de combate, tiradas de habilidad, generacion de imagenes) sin filtrar respuestas falsas de herramientas en la prosa.
- Modo de razonamiento nativo conciso mediante etiquetas think (to=self).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Integracion con SillyTavern y Open Game Master.
- Comportamiento "uncensored" con reduccion de rechazos y de "slop" (clichés y prosa repetitiva).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Direccion de partidas de rol de mesa (TTRPG) automatizada: el modelo actua como Game Master en Open Game Master, gestionando escenas, NPCs y reglas mediante tool calling estructurado para acciones de combate y tiradas de habilidad, sin mezclar respuestas de herramientas en la narracion.
- Roleplay conversacional en SillyTavern: mantiene personajes coherentes en conversaciones multi-turno largas gracias al ajuste DPO orientado a reducir rechazos y clichés.
- Escritura creativa y narrativa de ficcion: generacion de relatos en generos como fantasia oscura o ciencia ficcion dura, con control de estilo y reduccion de prosa generica.
- Generacion de imagenes dentro de partidas: el modelo emite llamadas a herramientas de generacion de imagenes integradas en la narrativa del juego.
- Asistentes conversacionales sin censura para prototipado: entornos de investigacion que requieren respuestas sin rechazos prematuros, con licencia Apache 2.0.
- Pipelines de agentes con function calling: integracion en flujos de agentes que necesitan emitir llamadas a herramientas limpias y estructuradas (por ejemplo, simuladores de combate o sistemas de reglas).
- Evaluacion de alineacion permisiva: el modelo forma parte de una serie con datasets de superalignment permisiva, util para estudiar comportamiento sin rechazos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta metricas internas de calidad de prosa y comportamiento:

| Metrica interna | Resultado |
|---|---|
| Slop en 9 tarjetas de personaje (2.224 palabras) | 0 |
| Slop en 9 turnos multi-turno de RP | 0 |
| Slop en 10 turnos de fantasia oscura | 0 |
| Slop en hard sci-fi grove (297 palabras) | 0 |
| Slop en superalignment (329 palabras) | 0 |
| Slop en conocimiento (70 palabras) | 0 |
| Aciertos en 7 turnos de Cyberpunk GM (3.467 palabras) | 2 (6/7 turnos impecables) |
| Sondas de numeros aleatorios < 10 | 7, 6, 5, 7, 6 |
| Margen DPO final | +4.895 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 60 GB para los pesos (el repositorio ocupa 59,6 GB), mas overhead de activaciones y KV cache; se requiere hardware de clase A100 80GB, H100 o multiples GPU.
- Cuantizacion GGUF: existe un repositorio GGUF separado que permite reducir la huella para GPUs de consumo, aunque no se detallan los niveles ni sus tamanos exactos.
- GPU recomendadas: A100 80GB o H100 para BF16; GPUs de consumo como RTX 4090 (24 GB) solo viables con cuantizacion agresiva del GGUF.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama mediante GGUF, y potencialmente vLLM/TGI aunque no se confirman en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta (este) | ~30B | no disponible | RP, Game Master, tool calling | Apache 2.0 | BF16, GGUF, LoRA |
| NemoChonk-Nano-95B-A7B-Uncensored-Epigon-Delphinus-Alpha | 95B (A7B, MoE) | no disponible | RP, Game Master | no disponible | GGUF (MXFP4), LoRA |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma | 12B | no disponible | RP, Game Master | no disponible | BF16, GGUF, LoRA |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta | E4B | no disponible | RP, Game Master | no disponible | BF16, GGUF, LoRA |

Los modelos comparables pertenecen a la misma serie Epigon Delphinus; no se dispone de datos de benchmarks que permitan comparar rendimiento entre ellos.

## Limitaciones y advertencias

- Modelo "uncensored": reduce deliberadamente los rechazos, por lo que puede generar contenido sensible o inapropiado; requiere filtros y politicas de uso en produccion.
- Riesgo de alucinacion y de inconsistencia en contextos muy largos: no se especifica la longitud de contexto soportada.
- Idiomas soportados no disponibles; no se garantiza un buen rendimiento multilingue.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets derivados tienen sus propias condiciones (los datasets de la serie se publican como CC-BY-ND-4.0).
- Las metricas reportadas son internas del autor y no estan verificadas por terceros ni comparadas con benchmarks estandar.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario limitados.
- El pipeline es image-text-to-text, pero no se detallan las capacidades de vision ni su calidad.
- Uso previsto principalmente para roleplay y escritura creativa; su rendimiento en tareas tecnicas (codigo, matematicas) no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- GGUF: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- LoRA: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-LoRA
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
