# xujing-team/xujing-rp-slm-suite-gguf

## Resumen

XuJing RP Local SLM Suite (GGUF) es un conjunto de cuatro pesos GGUF ligeros distribuidos por el equipo XuJing / Loomvale (xujing-team) para construir infraestructura local de roleplay (RP) en chino. No es un unico modelo generativo, sino una suite que combina un vectorizador de memoria a largo plazo (bge-m3), un reranker de relevancia (bge-reranker-v2-m3) y dos adaptadores LoRA de 14 MB sobre Qwen/Qwen3.5-2B: uno para etiquetado semantico de texto RP en cuatro clases y otro para arbitrar conflictos de memoria de personaje.

La suite esta pensada para ejecutarse integramente en local con `llama.cpp` (`llama-server`), Apple Silicon (un Mac mini M4 de 16 GB puede mantener los cuatro pesos residentes) y cadenas de herramientas MCP o flujos de trabajo de agentes. El repo ocupa 1,3 GB y se distribuye bajo la licencia `MITNC-1.0` (MIT con exclusion explicita de Anthropic/Claude), con los modelos base bajo MIT y Apache-2.0.

Su relevancia radica en empaquetar en un unico repositorio la recuperacion vectorial, el reranking, la segmentacion estructurada de texto narrativo y la resolucion de contradicciones de memoria, que son los cuellos de botella tipicos de los sistemas de roleplay con memoria persistente. El repo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de 4 modelos: embeddings (bge-m3), reranker (bge-reranker-v2-m3) y dos LoRA sobre transformer Qwen3.5-2B |
| Parametros totales | no disponible (el autor indica que el recuento de parametros no esta verificado; los LoRA pesan 14 MB cada uno, los embeddings/reranker 605-606 MB en Q8_0) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (para bge-m3 y bge-reranker); LoRA en GGUF de 14 MB |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (`MIT + NO CLAUDE`, licencia `other`); bases: bge-m3 y bge-reranker-v2-m3 MIT, Qwen3.5-2B Apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp / llama-server) |

Pesos y volumentes:

| Archivo | Tamano | Base | Funcion |
|---|---|---|---|
| `bge-m3-xj-v1-Q8_0.gguf` | 605 MB | BAAI/bge-m3 | Vectorizacion de memoria a largo plazo en RP en chino (Metal GPU: 23-26 ms en frases cortas) |
| `bge-reranker-xj-v1-Q8_0.gguf` | 606 MB | BAAI/bge-reranker-v2-m3 | Reranking Top-10 de memoria en zona gris (Metal GPU: 145 ms) |
| `lora_q35_pres_v2.gguf` | 14 MB | Qwen/Qwen3.5-2B | Etiquetado semantico en 4 clases (`action / dialogue / thought / narration`) con GBNF exacto para JSON 100% valido |
| `lora_q35_cons_v1.gguf` | 14 MB | Qwen/Qwen3.5-2B | Arbitraje JSON de fusiones / sustituciones / cancelaciones de memoria de personaje con guardia temporal determinista |

## Arquitectura y entrenamiento

La suite combina dos componentes de recuperacion basados en transformers BERT/encoder de BAAI (bge-m3 para embeddings y bge-reranker-v2-m3 para cross-encoder de reranking) con dos adaptadores LoRA sobre un transformer decoder Qwen3.5-2B. Los LoRA tienen un rol muy acotado: el primero clasifica segmentos de texto de roleplay en cuatro categorias (accion, dialogo, pensamiento, narracion) generando JSON; el segundo resuelve conflictos de memoria generando decisiones JSON de fusionar, reemplazar o cancelar entradas.

El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO. Si se especifica una innovacion operativa: el LoRA de segmentacion se usa junto con una gramatica GBNF de "Exact-Key" que restringe la generacion a JSON valido al 100 %, y el LoRA de consolidacion de memoria se combina con una "guardia temporal determinista" que evita que entradas antiguas sobreescriban a nuevas. Tampoco se documentan tecnicas de decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de embeddings densos para memoria a largo plazo en narrativa de roleplay en chino (bge-m3-xj).
- Reranking de candidatos Top-10 en zona gris de relevancia (bge-reranker-xj).
- Clasificacion semantica de texto RP en cuatro etiquetas (`action`, `dialogue`, `thought`, `narration`) con salida JSON forzada por gramatica.
- Consolidacion de memoria: arbitraje JSON de operaciones de fusion, sustitucion y cancelacion con guardia temporal.
- Compatible con `llama-server` en puertos locales OpenAI-compatibles (`:8090` embed, `:8092` rerank, `:8093` multi-lora).
- Integracion como servidor MCP sin dependencias (`tools/local-slm/mcp-server.mjs`) y flujos tipo SillyTavern.
- Idiomas: chino y en; no se documentan capacidades multilingues adicionales.
- No se documentan tool calling generico, function calling ni capacidades de vision/audio. La unica forma de "function calling" es la emision de JSON estructurado de los dos LoRA.
- No hay confirmacion de modo de razonamiento (etiquetas think) ni de agentes multi-paso mas alla del flujo de MCP.

## Casos de uso

- Memoria persistente de personajes en roleplay local: usar bge-m3-xj para vectorizar recuerdos nuevos (23-26 ms por frase corta en Metal) y bge-reranker-xj para recuperar Top-10 en 145 ms, manteniendo la latencia interactiva en un Mac mini M4.
- Etiquetado estructurado de turnos de RP: aplicar `lora_q35_pres_v2` con gramatica GBNF para separar accion, dialogo, pensamiento y narracion en JSON legal, facilitando pipelines de analisis, renderizado o entrenamiento posterior.
- Consolidacion de memoria contradictoria: pasar nuevos hechos junto a entradas existentes a `lora_q35_cons_v1` para que emita operaciones de fusion/sustitucion/cancelacion, con guardia temporal que impida que datos antiguos pisen a recientes.
- Integracion en MCP / cadenas de herramientas de agentes: exponer el suite como servidor MCP sin dependencias (`mcp-server.mjs`) para que un agente orquestador consuma embeddings, reranking y clasificacion sin salir del bucle local.
- Evaluacion de benchmarks de RP: usar el dataset OOC publicado (`xujing-rp-benchmark-presets`) para medir en local recall de memoria, precision de segmentacion y consistencia temporal.
- Despliegue privado/air-gapped: al ejecutarse con llama.cpp sin salida a la red, encaja en entornos con requisitos de privacidad (RP personal, prototipos de narrativa interactiva, investigacion con datos no publicos).
- Prototipado de infraestructura de memoria para otros dominios en chino: los bloques de embedding + reranker + consolidacion son reutilizables para diarios, registros de conversaciones largas o agentes de personaje en juegos de mesa, siempre que el operador verifique la calidad del chino hablado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta latencias medidas en Apple Metal (23-26 ms para embedding de frase corta y 145 ms para reranking Top-10) y la garantia de JSON valido al 100 % del adaptador de segmentacion junto con la gramatica GBNF. No hay cifras comparativas de MMLU, HumanEval, GSM8K ni de tareas de RP frente a otros modelos.

## Requisitos de hardware

- Suite completa en disco: 1,3 GB (repo). Los pesos suman aproximadamente 1,24 GB en Q8_0.
- VRAM/RAM estimada en inferencia: los cuatro pesos Q8_0 ocupan ~1,24 GB; suma margen para KV cache de Qwen3.5-2B y buffers de llama-server. El autor indica que un Mac mini M4 con 16 GB mantiene toda la suite residente.
- GPU recomendadas: Apple Silicon (Metal) es el objetivo declarado; no se documentan pruebas en A100/H100/RTX 4090.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo con 4-8 GB de VRAM, siempre que se ejecute via llama.cpp con backends CUDA/Metal/Vulkan; no hay requisitos documentados mas alla del autor.
- Despliegue: `llama.cpp` / `llama-server` (3 puertos OpenAI-compatibles: :8090 embed, :8092 rerank, :8093 multi-lora), script `start-llama-stack.sh`, CLI `cli.mjs` y servidor MCP `mcp-server.mjs`. No se documentan recetas para vLLM, TGI ni Ollama.
- Latencia/throughput documentados: embedding 23-26 ms por frase corta y reranking 145 ms para Top-10 en Metal; throughput del LoRA de Qwen3.5-2B no disponible.

## Comparativa con modelos similares

| Aspecto | XuJing RP SLM Suite | bge-m3 original | bge-reranker-v2-m3 | Qwen3.5-2B + LoRA |
|---|---|---|---|---|
| Tipo | Suite completa (embed + rerank + 2 LoRA) | Embeddings | Reranker | LLM generativo + adaptador |
| Parametros | No disponible (pesos: 1,24 GB) | No disponible en la ficha | No disponible en la ficha | Base Qwen3.5-2B (2B nominal) |
| Contexto | No disponible | No disponible | No disponible | No disponible |
| Idiomas | zh, en | Multi (upstream) | Multi (upstream) | zh, en en la ficha |
| Licencia | MITNC-1.0 | MIT | MIT | Apache-2.0 (base) |
| Disponibilidad | Hugging Face + GitHub tools | Hub | Hub | Hub |

Las alternativas equivalentes son los propios modelos base (bge-m3, bge-reranker-v2-m3, Qwen3.5-2B): esta suite aporta adaptaciones especificas de roleplay en chino, gramaticas GBNF y el flujo MCP, pero no se aportan benchmarks que demuestren la mejoria frente a los originales.

## Limitaciones y advertencias

- Licencia MITNC-1.0 ("MIT + NO CLAUDE"): prohibe explicitamente cualquier uso, scraping o entrenamiento por parte de Anthropic/Claude. Verificar el archivo LICENSE antes de uso en produccion o distribucion comercial derivada; las atribuciones upstream (MIT, Apache-2.0) son obligatorias.
- Recuento de parametros sin verificar: el autor advierte explicitamente que no se puede inferir tamano de pesos ni VRAM a partir del recuento publicado. Lo mismo aplica a este documento.
- Solo chino e ingles documentados; rendimiento en otras lenguas no se ha evaluado.
- No hay benchmarks, evaluaciones de sesgo ni tasas de alucinacion publicadas. El adaptador de consolidacion de memoria depende de una guardia temporal del lado del operador para evitar que informacion antigua pise a la nueva; ese guardia es codigo del usuario, no del modelo.
- La garantia de JSON 100 % valido del adaptador de segmentacion depende de la gramatica GBNF "Exact-Key"; sin ella, no hay evidencia de robustez.
- Modelo recien publicado (creado el 2026-12-26) con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes de fallos.
- El pipeline no esta definido en la ficha de Hugging Face; hay que ejecutar manualmente llama-server y los scripts MCP.
- Riesgos tipicos de roleplay: el LLM base Qwen3.5-2B puede generar contenido sensible o alucinar hechos del personaje; el suite solo estructura y recupera memoria, no filtra contenido.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xujing-team/xujing-rp-slm-suite-gguf
- Herramientas, prompts y gramaticas Exact-Key GBNF: https://github.com/XuJing-team/xujing-rp-prompts
- Subcarpeta de la CLI/MCP local-SLM: https://github.com/XuJing-team/xujing-rp-prompts/tree/main/tools/local-slm
- Dataset de benchmark OOC: https://huggingface.co/datasets/xujing-team/xujing-rp-benchmark-presets
- Plataforma XuJing / Loomvale: https://xujing.org/
- Comunidad Discord: https://discord.gg/cWTyj5PK2
- Modelos base: https://huggingface.co/BAAI/bge-m3 , https://huggingface.co/BAAI/bge-reranker-v2-m3 , https://huggingface.co/Qwen/Qwen3.5-2B
