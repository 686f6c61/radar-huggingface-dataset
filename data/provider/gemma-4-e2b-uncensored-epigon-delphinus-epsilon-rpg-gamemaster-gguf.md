# Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF

## Resumen

Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF es una coleccion de cuantizaciones GGUF calibradas con imatrix de Epigon-Delphinus-Epsilon, un fine-tune DPO (con normalizacion de longitud) sobre `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic`, que a su vez deriva de Gemma-4 E2B. El modelo esta orientado a rol en vivo (roleplay), escritura creativa y direccion de partidas de rol de mesa (TTRPG/D&D) como Game Master, con enfasis en reducir rechazos, reducir "slop" (clichés y prosa repetitiva) y emitir llamadas a herramientas limpias para Open Game Master y SillyTavern.

El paquete incluye un proyector multimodal `mmproj` en BF16 que conserva sin modificar las torres de vision y audio del modelo base. La cuantizacion Q4_K_M ocupa 3,18 GiB, lo que permite ejecutarlo en GPU de consumo de 4-6 GB de VRAM, y la ventana de contexto practica en los ejemplos del autor llega a 32768 tokens con cache KV cuantizada a q8_0.

Es relevante porque demuestra un caso de uso especializado (Game Master automatizado con tool calling) sobre un modelo pequeno, con una tabla de benchmarks propia comparando frente al baseline en modo no-thinking, y porque el ecosistema de cuantizaciones (Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M) cubre desde 4 GB hasta 8 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma-4 E2B, con torres de vision y audio; detalles internos no disponibles) |
| Parametros totales | 4.628.569.635 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 32768 tokens (configuracion de ejemplo del autor con `-c 32768`); contexto nativo no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ4_XS, Q3_K_M (GGUF; las de menor bit calibradas con `llama-imatrix`) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (mas `mmproj` BF16 para multimodal) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic` mediante DPO con normalizacion de longitud ("direct length-normalized De-Slop DPO"). Segun la model card, el ajuste eleva el tool calling nativo de 3/5 a 5/5 y reduce las apariciones de "slop" un 39 %, manteniendo intactas las torres de vision y audio del modelo base. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas adicionales de RLHF.

Las cuantizaciones de menor bit (Q6_K, Q4_K_M, IQ4_XS, Q3_K_M) se calibraron con `llama-imatrix` usando 48 chunks de texto de calibracion ajeno a Epigon, con una perplejidad final de 31,6584 ± 1,21245. El paquete incluye un proyector multimodal `mmproj` en BF16 de 0,92 GiB. La model card menciona etiquetas think (`<|channel>thought`) y recomienda desactivar el razonamiento con `--reasoning off` o `chat_template_kwargs: {"enable_thinking": false}` para que las respuestas vayan directas al roleplay y a las llamadas a herramientas.

## Capacidades

- Generacion de texto orientada a roleplay multi-turno, escritura creativa y narrativa de partidas de rol.
- Tool calling y function calling nativos (acciones de combate, tiradas de habilidad, generacion de imagenes), con restriccion para no filtrar respuestas falsas de herramientas en la prosa.
- Soporte de agentes y razonamiento multi-paso en el contexto de un Game Master que gestiona estado de partida.
- Capacidades multimodales: vision y audio mediante el proyector `mmproj` en BF16.
- Modo de razonamiento (etiquetas think) activable o desactivable por peticion.
- Reduccion de rechazos ("uncensored") y de prosa repetitiva ("deslopped").
- Integracion declarada con Open Game Master y SillyTavern.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Direccion de partidas de rol de mesa (TTRPG/D&D) automatizada: el modelo actua como Game Master que mantiene personajes y estado de la partida a lo largo de turnos multiples, emitiendo llamadas a herramientas para tiradas de habilidad y acciones de combate gracias a su tool calling nativo.
- Roleplay conversacional en SillyTavern: se usan fichas de personaje en `role: system` y el modelo mantiene el personaje con menos clichés y menos respuestas moralizantes, segun los benchmarks del autor.
- Generacion de imagenes dentro de la narrativa: el modelo emite llamadas `GenerateImage` integradas en la escena sin mezclar respuestas falsas de herramienta en el texto.
- Escritura creativa y narrativa larga: con 32768 tokens de contexto configurados y cache KV en q8_0, es adecuado para historias con continuidad de trama y personajes.
- Asistente multimodal en local: con el `mmproj` BF16 puede procesar imagenes y audio en equipos de 6-8 GB de VRAM, util para prototipos de agentes con entrada visual.
- Despliegue en hardware de consumo: la cuantizacion Q4_K_M (3,18 GiB) cabe en GPU de 4-6 GB, lo que permite ejecutar un Game Master local sin servidor dedicado.
- Evaluacion de tecnicas de reduccion de "slop" y de DPO con normalizacion de longitud: el paquete publica comparativas apples-to-apples frente al baseline en Q8_0.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Q8_0, `temp=0.7-0.75`, `top_p=0.9`, `min_p=0.05`, `rep_pen=1.0`, modo no-thinking):

| Metrica | E2B baseline | Epigon-Delphinus-Epsilon |
|---|---|---|
| Tool calling y contencion | 3/5 (fallaba `request_roll`, `GenerateImage`) | 5/5 (`content_len=0`) |
| Media de palabras por ficha (9 fichas) | 183,1 w | 178,8 w (97,6 %) |
| Aciertos de slop en 9 fichas (3 pasadas) | 6, 3, 9 (media 6,00) | 4, 6, 1 (media 3,67; -39 %) |
| `JP`/`Asmongold`/`Harriet`/`Butler`/`Dan-01` (15 pasadas) | 4 aciertos | 0 aciertos |
| Aciertos de slop en `CYOA` (3 pasadas) | 6 aciertos | 1 acierto (2/3 limpio) |
| Roleplay multi-turno 3x3 | 1 acierto | 0 aciertos |
| Roleplay de fantasia oscura a 10 turnos | 58,2 w/turno, 2 aciertos | 40,9 w/turno, 0 aciertos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tabla de benchmarks de la model card aparece truncada en la ultima fila (`5× ...`).

## Requisitos de hardware

- VRAM estimada para inferencia (segun tabla del autor):
  - Q8_0 (4,61 GiB): 6-8 GB o mas de VRAM, calidad casi sin perdida.
  - Q6_K (3,57 GiB): 6 GB de VRAM (texto o con `mmproj`).
  - Q4_K_M (3,18 GiB): 4-6 GB de VRAM; encaja con `mmproj` en 6 GB.
  - IQ4_XS (3,07 GiB): 4 GB de VRAM o contexto largo en 6 GB.
  - Q3_K_M (2,97 GiB): 4 GB de VRAM o maximo margen de contexto.
  - `mmproj` BF16 (0,92 GiB): proyector multimodal opcional.
- GPU recomendadas: no se especifican modelos concretos; por tamano, el rango de 4-8 GB cubre GPU de consumo como RTX 3060, RTX 4060 o RTX 4070. GPU de datacenter (A100, H100) no son necesarias para este tamano.
- Cabe en GPU de consumo: si, desde 4 GB de VRAM con Q3_K_M/IQ4_XS.
- Opciones de despliegue: `llama-server` (ejemplo oficial con `-ngl 99 -c 32768 --flash-attn on --jinja --reasoning off --cache-type-k q8_0 --cache-type-v q8_0`), y por formato GGUF es compatible con llama.cpp y Ollama; vLLM y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon (este) | 4.628.569.635 | 32768 en ejemplo | Roleplay, Game Master, tool calling, multimodal | apache-2.0 | GGUF (esta repo), BF16 y LoRA enlazados |
| Gemma-4-E2B-it-ultra-uncensored-heretic (base) | no disponible | no disponible | Base sin censura | no disponible | Hugging Face |
| Gemma-4-E4B-Uncensored-Epigon-Delphinus-Delta | no disponible | no disponible | Misma familia, mayor tamano | apache-2.0 | BF16, GGUF, LoRA |
| Gemma-4-12B-Uncensored-Epigon-Delphinus-Gamma | no disponible | no disponible | Misma familia, 12B | apache-2.0 | BF16, GGUF, LoRA |

Los datos de parametros y contexto de los modelos de la misma familia no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": el ajuste reduce rechazos de forma deliberada, por lo que puede generar contenido sensible o inapropiado sin las salvaguardas del modelo original; requiere moderacion propia en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad ni de benchmarks estandar; los datos disponibles son de estilo, slop y tool calling.
- Idiomas soportados no disponibles: no hay garantia de calidad multilingue fuera del idioma de entrenamiento.
- La licencia declarada es apache-2.0, pero el modelo base y su cadena de fine-tunes pueden tener condiciones adicionales no detalladas; conviene verificar antes de uso comercial.
- Los benchmarks son del propio autor, en Q8_0 y modo no-thinking, con muestras pequenas (3 pasadas, 9 fichas, 10 turnos); no son comparables con evaluaciones estandar.
- El modo de razonamiento (etiquetas think) consume tokens adicionales; la model card recomienda desactivarlo para roleplay y tool calling.
- La tabla de benchmarks de la model card esta truncada, por lo que faltan metricas.
- El repo ocupa 19,7 GB por incluir todas las cuantizaciones; descargar solo el archivo necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-GGUF
- Modelo base: https://huggingface.co/llmfan46/gemma-4-E2B-it-ultra-uncensored-heretic
- Version BF16: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster
- LoRA: https://huggingface.co/Provider/Gemma-4-E2B-Uncensored-Epigon-Delphinus-Epsilon-RPG-GameMaster-LoRA
- Dataset Permissive Superalignment: https://huggingface.co/datasets/Provider/Epigon-Permissive-Superalignment-Dataset
- Dataset Provider Universe Book: https://huggingface.co/datasets/Provider/Provider-Universe-Book-Dataset
- Open Game Master: https://opengamemaster.com
- Open Game Master (GitHub): https://github.com/Lebbitheplow/open-game-master
- SillyTavern: https://sillytavern.app
- SillyTavern (GitHub): https://github.com/SillyTavern/SillyTavern
