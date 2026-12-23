# OSMIA/OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x

## Resumen

OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x es un fine-tune del modelo Qwen/Qwen4-35B-A3B, una arquitectura Mixture of Experts de 35B de parametros totales (A3B indica 3B activos) desarrollada originalmente por Alibaba. El modelo ha sido ajustado por OSMIA (reexportacion de un trabajo de DavidAU) sobre datasets propios ("Heavy Deckard", cinco datasets elaborados a mano) mediante Unsloth, con el objetivo de eliminar restricciones de contenido (uncensored/abliterated) y anadir un sistema propietario denominado "Turbo Brilliance 2.0 200x" que introduce modos de razonamiento e instruccion adicionales.

El modelo se presenta como multimodal (image-text-to-text) y con una longitud de contexto maxima declarada de 1 millon de tokens. Su relevancia actual radica en que combina un backbone MoE eficiente con una capa de "constructos" de IA (AGI, Agent, Coder, Teacher, Brainstorm) que el autor afirma ampliar el rendimiento y desbloquear capacidades del modelo base. El repositorio ocupa 113,7 GB (pesos en bfloat16, incluyendo un componente ngram de 41 GB) y cuenta con solo 62 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo Qwen4 (transformers, qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun metadatos del Hub; el nombre indica 35B-A3B) |
| Parametros activos | no disponible (A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1.000.000 tokens (maximo declarado); 32.000 recomendados como minimo; 100.000+ sugeridos |
| Tipos de cuantizacion | bfloat16 (pesos completos); Q4_K_M, Q5_0 (ngram), Q6, Q8, IQ4xs mencionados en la model card |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 113,7 GB en bfloat16, incluye 41 GB de ngram BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer Mixture of Experts con 35B de parametros totales y aproximadamente 3B activos por token (segun la nomenclatura A3B). Sobre esa base, OSMIA/DavidAU aplicaron un fine-tune ligero ("light tune", segun la model card) con cinco datasets propios denominados Heavy Deckard, entrenado con Unsloth en hardware local. El ajuste se describe como orientado a modificar el razonamiento, la salida y el "caracter" del modelo, e incluye tecnicas de abliteration para eliminar rechazos de contenido.

La innovacion principal declarada es el sistema "Turbo Brilliance 2.0 200x", una capa de instrucciones y modos que el autor afirma ampliar el rendimiento del modelo base. Segun la model card, ofrece 54 modos instruct, 54 modos de razonamiento bajo, 54 de razonamiento alto y 54 de razonamiento Xhigh, ademas de 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs" (Brainstorm, Brainstorm Business, Universal Teacher, Agent, Coder). La activacion se realiza mediante etiquetas en el prompt (por ejemplo, un prefijo REASON con un constructo) o escribiendo "help" en un chat nuevo. No se detalla el numero de tokens de entrenamiento, la composicion exacta de los datasets ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en cuatro modos de razonamiento del backbone Qwen4 (instruct, low, high, xhigh), seleccionables a nivel de prompt o de API.
- Capacidad multimodal image-text-to-text segun el pipeline declarado en el Hub.
- Soporte de tool calling y function calling, con ajustes recomendados de temperatura (0,6-0,7) y cuantizaciones minimas Q6/Q8.
- Soporte de agentes y razonamiento multi-paso mediante el constructo "Agent" (denominado "007" y sus versiones AGI).
- Capacidades multilingues en 16 idiomas, incluidos espanol, arabe, chino, hindi, tailandes y vietnamita.
- Escritura creativa, ficcion, roleplaying y generacion por generos, reforzada por los constructos Brainstorm y de escritura.
- Modo "uncensored"/abliterated: el modelo no aplica los filtros de rechazo tipicos del modelo base.
- Modos especializados declarados: Coder, Universal Teacher, Brainstorm Business y AGI Constructs.

## Casos de uso

- Generacion de codigo asistida: el constructo Coder y el soporte de tool calling permiten integrar el modelo en pipelines de CI/CD para autocompletar, revisar o generar pruebas, siempre que se use una cuantizacion Q6 o Q8 para mantener la fiabilidad del function calling.
- Agentes autonomos multi-paso: el constructo Agent ("007") y la ventana de hasta 1M tokens permiten mantener estado de tareas largas con muchas llamadas a herramientas, aunque la model card advierte de una posible reduccion de velocidad por el tamano del constructo.
- Atencion al cliente con contexto largo: la ventana recomendada de 100.000+ tokens permite gestionar conversaciones multi-turno e historiales extensos sin truncar, con el caveat de que el modelo no aplica filtros de contenido.
- Escritura creativa y roleplaying sin restricciones: los modos de ficcion, generos y los constructos Brainstorm estan pensados para generacion narrativa larga donde el modelo base rechazaria ciertos temas.
- Investigacion sobre abliteration y seguridad: util como caso de estudio para evaluar el efecto de eliminar salvaguardas en un MoE de 35B y comparar con el Qwen4-35B-A3B original.
- Generacion multimodal image-text-to-text: descripcion de imagenes y razonamiento sobre contenido visual, segun el pipeline declarado, aunque no hay ejemplos ni benchmarks publicados que lo validen.
- Docencia y explicaciones tecnicas: el constructo Universal Teacher esta orientado a generar explicaciones estructuradas en cualquiera de los 16 idiomas soportados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye un ejemplo cualitativo de generacion (un roleplay con los constructos "vader" y "comedy") y afirma un rendimiento de "mas de 200 t/s" en cuantizacion Q4_K_M, sin especificar hardware ni metodologia de medicion.

## Requisitos de hardware

- VRAM estimada: 23,3 GB en Q4_K_M con contexto de 100K, segun la model card, con el componente ngram (14 GB) cargado en SSD o RAM.
- Pesos completos en bfloat16: 114 GB (incluyendo 41 GB de ngram BF16), por lo que la inferencia en precision completa requiere multiples GPU de 80 GB (A100/H100) o descarga por capas.
- GPU recomendadas: no disponible de forma explicita; por tamano, A100 80GB o H100 para BF16, y GPUs consumer de 24 GB (RTX 4090, RTX 3090) para Q4_K_M con contexto reducido.
- Cabe en GPU consumer: si, en Q4_K_M con contexto moderado (la model card cita 23,3 GB para 100K, lo que excede 24 GB si el ngram no se descarga a RAM/SSD).
- Opciones de despliegue: transformers (libreria declarada), llama.cpp/Ollama y LM Studio (mencionados en la model card), Unsloth; no se mencionan vLLM ni TGI.
- Latencia y throughput: el autor afirma mas de 200 t/s en Q4_K_M, sin hardware ni contexto especificados; no verificable.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B totales (A3B), 56,8B en metadatos | 1M tokens | apache-2.0 | Fine-tune uncensored con constructos Turbo Brilliance; 62 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | no disponible en esta ficha | no disponible en esta ficha | Modelo original de Alibaba; sin abliteration ni constructos |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B totales | 1M tokens (segun la card de OSMIA) | no disponible | Repositorio original del que OSMIA hace reupload |
| DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF | 35B totales | no disponible | no disponible | Version GGUF del mismo sistema Turbo Brilliance |

La comparativa se limita a variantes del mismo linaje; no se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- El modelo es uncensored/abliterated: no aplica filtros de rechazo, lo que lo hace inadecuado para aplicaciones en produccion orientadas al publico sin una capa de moderacion externa.
- Riesgo elevado de alucinacion y de generar contenido danino, sesgado o ilegal, especialmente en los modos AGI y Xhigh con constructos de roleplay.
- La model card no documenta el numero de tokens de entrenamiento, la composicion de los datasets ni si hubo alineacion (RLHF/DPO), lo que impide evaluar la calidad del ajuste.
- Los "constructos" anaden entre 6.000 y 8.000 tokens de instrucciones por prompt (segun el ejemplo de la card), lo que reduce el contexto efectivo y aumenta la latencia.
- El autor advierte de una posible reduccion de velocidad con el constructo Agent ("007") y recomienda cuantizaciones Q6/Q8 para tool calling, lo que eleva los requisitos de VRAM.
- La discrepancia entre el nombre (35B-A3B) y los metadatos del Hub (56,8B parametros) no se explica en la informacion disponible.
- El modelo tiene 62 descargas y 0 likes, sin benchmarks publicados; su fiabilidad en produccion no esta validada por la comunidad.
- Los enlaces de busqueda web encontrados corresponden a entidades no relacionadas (abejas del genero Osmia, una marca de jabon y una revista de himenopteros), por lo que no aportan informacion tecnica sobre el modelo.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no detalladas aqui.

## Enlaces

- Hugging Face (OSMIA): https://huggingface.co/OSMIA/OSM-IA-Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Repositorio original (DavidAU): https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- Version GGUF Turbo Brilliance V2.0 200x NEO: https://huggingface.co/DavidAU/Qwen4-35B-A3B-Turbo-Brilliance-V2.0-200x-NEO-GGUF
- Documentacion Turbo Brilliance (Qwen3.8-27B): https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-V2.0-50x-NEO-GGUF
- Documentacion Turbo Brilliance 50x AGI NEO: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Coleccion Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
- Discord del autor: https://discord.gg/hKrYsatX9X
