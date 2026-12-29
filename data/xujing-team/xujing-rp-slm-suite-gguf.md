# xujing-team/xujing-rp-slm-suite-gguf

## Resumen

XuJing RP Local SLM Suite (GGUF) es un conjunto de cuatro pesos GGUF ligeros publicados por el equipo XuJing / Loomvale (xujing.org) para construir infraestructura local de roleplay en chino sobre `llama.cpp` (`llama-server`). No es un unico modelo generativo, sino una suite de piezas complementarias: un modelo de embeddings (`bge-m3-xj-v1-Q8_0.gguf`, derivado de BAAI/bge-m3), un reranker de memoria narrativa (`bge-reranker-xj-v2-Q8_0.gguf`, derivado de BAAI/bge-reranker-v2-m3) y dos LoRA incrementales de 14 MB sobre `Qwen/Qwen3.5-2B` (`lora_q35_cons_r4.gguf` para arbitrar fusion y deduplicacion de memoria, y `lora_q35_pres_v2.gguf` para etiquetar segmentos de texto en accion, dialogo, pensamiento y narracion).

La relevancia del paquete es practica: cubre el ciclo completo de memoria a largo plazo en roleplay (vectorizacion, recuperacion, reordenacion, resolucion de conflictos entre recuerdos y etiquetado semantico de la respuesta) con un consumo de disco total de 1,9 GB en el repositorio, de modo que todo el stack puede residir de forma permanente en un Mac mini M4 con 16 GB de RAM. Incluye codigo de acompanamiento para levantar tres endpoints locales compatibles con OpenAI (embeddings en :8090, rerank en :8092, multi-LoRA en :8093), un servidor MCP sin dependencias y una gramatica GBNF llamada Exact-Key para forzar JSON valido al 100 % en las tareas de clasificacion.

La licencia es MITNC-1.0 (MIT + NO CLAUDE), que excluye explicitamente el rastreo, entrenamiento y uso por parte de Anthropic/Claude. Los modelos base conservan sus licencias originales (MIT para los modelos de BAAI, Apache-2.0 para Qwen3.5-2B).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de 4 componentes: encoder de embeddings BERT-style (bge-m3), cross-encoder reranker (bge-reranker-v2-m3) y adaptadores LoRA sobre transformer decoder Qwen3.5-2B |
| Parametros totales | No disponible de forma desglosada por componente; el repo ocupa 1,9 GB. El recuento de parametros no esta verificado por el autor |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (embeddings, reranker v1 y v2), LoRA incrementales de 14 MB sin cuantizacion adicional documentada |
| Idiomas soportados | zh, en |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE) |
| Formato de pesos | GGUF (compatible con llama.cpp / llama-server) |

Desglose de pesos del repositorio (v1.3.1):

| Archivo | Tamano | Base | Funcion |
|---|---:|---|---|
| `bge-m3-xj-v1-Q8_0.gguf` | 605 MB | BAAI/bge-m3 | Vectorizacion de memoria a largo plazo |
| `bge-reranker-xj-v2-Q8_0.gguf` | 606 MB | BAAI/bge-reranker-v2-m3 | Reranking de recuerdos (recomendado) |
| `bge-reranker-xj-v1-Q8_0.gguf` | 606 MB | BAAI/bge-reranker-v2-m3 | Baseline inicial (archivado) |
| `lora_q35_cons_r4.gguf` | 14 MB | Qwen/Qwen3.5-2B | Arbitraje de fusion y deduplicacion de memoria (recomendado) |
| `lora_q35_pres_v2.gguf` | 14 MB | Qwen/Qwen3.5-2B | Etiquetado semantico de segmentos RP |
| `lora_q35_cons_v1.gguf` | 14 MB | Qwen/Qwen3.5-2B | Primera generacion (archivado) |

## Arquitectura y entrenamiento

La suite agrega tres componentes heterogeneos: por un lado, `bge-m3-xj-v1-Q8_0.gguf` es un encoder de embeddings derivado de BAAI/bge-m3 orientado a vectorizar memoria narrativa y de personajes en chino; por otro, `bge-reranker-xj-v2-Q8_0.gguf` es un cross-encoder de reranking derivado de BAAI/bge-reranker-v2-m3 y construido, segun la model card, mediante Model Soup sin entrenamiento adicional (combinacion de pesos). Los dos LoRA son adaptadores de 14 MB sobre `Qwen/Qwen3.5-2B`: el de consolidacion (`lora_q35_cons_r4.gguf`) se entreno con una fase unica de ORPO para arbitrar que recuerdo debe sobrevivir cuando aparece informacion contradictoria o duplicada; el de presentacion (`lora_q35_pres_v2.gguf`) etiqueta texto en cuatro clases (`action`, `dialogue`, `thought`, `narration`).

No se detallan en la model card los volumentes de datos de entrenamiento, la composicion de los datasets ni si se aplico RLHF o DPO aparte de la mencionada fase ORPO en el LoRA de consolidacion. Como innovacion tecnica destaca el uso de una gramatica GBNF denominada Exact-Key que obliga al modelo a emitir un JSON legal en el 100 % de los casos para las tareas de clasificacion y de fusion de memoria, lo que evita postprocesado y reintentos en un flujo de agente local. La integracion se hace a traves de `llama-server` con multi-LoRA, de modo que un unico proceso de Qwen3.5-2B sirve ambos adaptadores e incluso puede alternar con el base segun el paso del pipeline.

## Capacidades

- Generacion de texto y razonamiento conversacional: el LoRA de presentacion (`lora_q35_pres_v2.gguf`) devuelve segmentos clasificados en accion, dialogo, pensamiento y narracion, util para renderizar texto de roleplay estructurado.
- Razonamiento sobre memoria: el LoRA de consolidacion (`lora_q35_cons_r4.gguf`) decide si un recuerdo nuevo sustituye, fusiona o descarta a uno previo, con resolucion de fechas y sinonimos.
- Retrieval denso: `bge-m3-xj-v1-Q8_0.gguf` produce embeddings multilingues zh/en orientados a pasajes narrativos y fichas de personaje.
- Reranking: `bge-reranker-xj-v2-Q8_0.gguf` reordena candidatos recuperados por el encoder y filtra ruido en una segunda etapa.
- Salida estructurada garantizada: la gramatica Exact-Key GBNF fuerza JSON valido en las tareas de clasificacion (100 % de salidas legales, segun la model card).
- Soporte de agentes y MCP: se distribuye un `mcp-server.mjs` sin dependencias y una CLI `cli.mjs` que se conectan a endpoints locales de OpenAI-compatible.
- Compatibilidad con SillyTavern y flujos de roleplay locales.
- Capacidades multilingues limitadas a zh y en, con foco en chino.
- No se documentan capacidades de vision, audio, tool calling nativo ni modo de razonamiento tipo etiquetas think.

## Casos de uso

- Compania de chat offline en Mac mini M4 con 16 GB: el stack completo (encoder, reranker y multi-LoRA) cabe en disco en 1,9 GB y en RAM dentro del margen disponible, de modo que un usuario domestico puede mantener un personaje persistente sin conexion a la nube.
- Memoria a largo plazo en roleplay: el encoder vectoriza fichas de personaje y pasajes de la historia, el reranker reordena los top-k y el LoRA de consolidacion decide si una nueva afirmacion sobre el personaje sustituye a la antigua o convive con ella, evitando incoherencias a lo largo de sesiones.
- Segmentacion estructural de texto RP: el LoRA de presentacion clasifica cada fragmento en `action`, `dialogue`, `thought` o `narration`, lo que permite al front-end aplicar estilos distintos sin reglas basadas en regex ni postprocesado.
- Atencion al cliente o soporte conversacional local con historial tipo diario: reutilizando el encoder y el reranker como capa de recuerdo, cualquier asistente puede recuperar fragmentos relevantes de conversaciones pasadas sin exponer datos a terceros.
- Integracion en pipelines de agentes via MCP: el `mcp-server.mjs` expone las cuatro tareas al agente anfitrion, que puede invocar rerank, consolidate o tag sin escribir codigo de pegado y con endpoints locales OpenAI-compatibles.
- Trazabilidad y filtrado de ruido en cordura de memoria: el reranker v2 reporta PR-AUC(neg) 3x, intercepta el 28 % de ruido (7x la version base) y baja la latencia P50 a 150,9 ms en M4, lo que lo hace apto para decidir que entradas persistir y cuales descartar antes de escribirlas en la base vectorial.
- Evaluacion comparativa de prompts de roleplay: con el dataset publico `xujing-rp-benchmark-presets` se puede puntuar la calidad de respuestas de distintos modelos o LoRA sin salir del entorno local.
- Prototipado rapido de herramientas para SillyTavern: la gramatica GBNF y los LoRA permiten construir extensiones con salida JSON estricta y ejecutarlas contra `llama-server` en un puerto local.

## Benchmarks y rendimiento

Los unicos datos numericos publicados en la model card son internos a la suite (no frente a modelos externos):

| Metrica | Base | v1 | v2 |
|---|---:|---:|---:|
| ROC-AUC (reranker) | 0,5139 | 0,5751 | **0,7901** |
| PR-AUC (negativo, reranker) | no disponible | no disponible | 0,4479 (3x) |
| Interceptacion de ruido | no disponible | no disponible | 28 % (7x) |
| Latencia P50 reranker (M4) | no disponible | no disponible | 150,9 ms |
| Latencia de embeddings (Metal, frase corta) | no disponible | 23-26 ms | no disponible |

| Metrica (LoRA consolidacion) | v1 | r4 (recomendado) |
|---|---:|---:|
| Cumplimiento en casos dificiles | no disponible | 100 % |
| F1 de sustitucion en casos dificiles | 0,219 | 0,538 |
| F1 en caso base | no disponible | 0,667 |

Para el LoRA de presentacion (`lora_q35_pres_v2.gguf`) no se publian metricas cuantitativas; solo se afirma que con la gramatica Exact-Key GBNF se obtiene el 100 % de JSON valido.

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM en disco: los pesos suman 1,9 GB en el repositorio, con pesos GGUF Q8_0 de ~605 MB para encoder y reranker y LoRA de 14 MB cada uno.
- Mac mini M4 con 16 GB: escenario objetivo declarado por el autor, con todo el stack residente de forma permanente y latencia de reranker P50 de 150,9 ms y embeddings en 23-26 ms en frases cortas con Metal.
- GPU de consumo: por tamano de los pesos (Q8_0, 605 MB por modelo de encoder/reranker y LoRA de 14 MB sobre Qwen3.5-2B), el conjunto cabe en GPUs de consumo como RTX 4090, RTX 4080, RTX 3090 o incluso tarjetas de gama media; no se han publicado VRAM especifica ni curva de rendimiento.
- GPU de centro de datos: A100, H100 o L40S son validas por compatibilidad con llama.cpp, aunque sobredimensionan para la carga (no se publican throughput ni numeros de tokens por segundo).
- Opciones de despliegue: `llama.cpp` (`llama-server`), endpoints compatibles con OpenAI en :8090 (embeddings), :8092 (rerank) y :8093 (multi-LoRA); script `start-llama-stack.sh` y servidor MCP incluidos. Compatible con Ollama, vLLM o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: solo se documentan las latencias del reranker y del encoder citadas arriba; no hay datos de generacion de tokens de Qwen3.5-2B para este caso.

## Comparativa con modelos similares

| Modelo | Componente | Parametros/Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|
| XuJing RP Local SLM Suite (GGUF) | Encoder + reranker + 2 LoRA sobre Qwen3.5-2B | No disponible por componente; contexto no disponible | Reranker ROC-AUC 0,7901; embedding 23-26 ms | MITNC-1.0 |
| BAAI/bge-m3 (modelo base) | Encoder de retrieval | No disponible en la informacion | Base del encoder de la suite | MIT |
| BAAI/bge-reranker-v2-m3 (modelo base) | Cross-encoder reranker | No disponible en la informacion | ROC-AUC base 0,5139 (segun la suite) | MIT |
| Qwen/Qwen3.5-2B (modelo base) | LLM decoder | 2B nominales; contexto no disponible | Base de los LoRA | Apache-2.0 |

No se ha documentado comparativa contra otras suites de roleplay o infraestructura de memoria en la informacion proporcionada.

## Limitaciones y advertencias

- Restriccion de licencia: MITNC-1.0 impide explicitamente cualquier rastreo, entrenamiento o uso por parte de Anthropic/Claude; para el resto de organizaciones y personas las condiciones son MIT. Conviene revisar el archivo LICENSE antes de distribuir en un producto comercial.
- Los modelos base conservan sus propias licencias (MIT para BAAI y Apache-2.0 para Qwen); las atribuciones deben mantenerse en redistribuciones.
- Sesgos conocidos: no se documentan analisis de sesgo; el foco en chino y roleplay implica sesgos de dominio y estilo que no estan evaluados.
- Riesgo de alucinacion: los LoRA de clasificacion y consolidacion fuerzan salida JSON estricta, pero la calidad de la decision depende de los casos de entrenamiento; los casos fuera de dominio no han sido evaluados.
- Limitacion de idioma: solo zh y en; el rendimiento en castellano u otros idiomas no esta documentado y no deberia asumirse.
- Pobre cobertura de contexto: la longitu de contexto no esta publicada, lo cual complica el dimensionado para conversaciones largas.
- Tamano y recuento de parametros sin verificar: el autor indica que el recuento de parametros no esta verificado; no se deben inferir cifras de VRAM o throughput a partir de el.
- Latencia: las cifras de latencia se han medido en Apple Silicon M4 con Metal; en CPU o GPU discreta pueden variar.
- La suite no es un chatbot autonomo: es una coleccion de componentes que debe orquestarse con un LLM base compatible (Qwen3.5-2B en el caso documentado) y el codigo de `xujing-rp-prompts`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xujing-team/xujing-rp-slm-suite-gguf
- Repositorio GitHub de herramientas, prompts y GBNF: https://github.com/XuJing-team/xujing-rp-prompts
- Herramientas CLI/MCP locales: https://github.com/XuJing-team/xujing-rp-prompts/tree/main/tools/local-slm
- Dataset de benchmark OOC: https://huggingface.co/datasets/xujing-team/xujing-rp-benchmark-presets
- Plataforma XuJing / Loomvale: https://xujing.org/
- Comunidad en Discord: https://discord.gg/cWTyj5PK2
- Modelo base de embeddings: https://huggingface.co/BAAI/bge-m3
- Modelo base de reranking: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Modelo base LLM: https://huggingface.co/Qwen/Qwen3.5-2B
