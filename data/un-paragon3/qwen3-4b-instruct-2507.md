# Un-Paragon3/Qwen3-4B-Instruct-2507

## Resumen

Qwen3-4B-Instruct-2507 es un modelo de lenguaje causal de 4.022 millones de parametros (4,0B, de los cuales 3,6B son no-embedding) desarrollado por el equipo Qwen de Alibaba. Se trata de la version actualizada del modo no-thinking de la familia Qwen3, orientada a generacion de texto, razonamiento, codigo y uso de herramientas, con una ventana de contexto nativa de 262.144 tokens. El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para despliegues ligeros donde el coste computacional y la latencia importan.

La propuesta de valor de esta revision 2507 es un salto cualitativo en capacidades generales respecto al Qwen3-4B original: mejora en seguimiento de instrucciones, razonamiento logico, comprension de texto, matematicas, ciencia, codigo y uso de herramientas, ademas de una mejor cobertura de conocimiento de cola larga en multiples idiomas y un alineamiento mas fino con preferencias subjetivas del usuario. Todo ello manteniendo un tamano que cabe en GPU de consumo.

El modelo es relevante ahora porque demuestra que un transformer denso de 4B puede competir en varios benchmarks con modelos notablemente mayores (incluido GPT-4.1-nano en tareas de conocimiento y agente) y porque su contexto de 256K lo habilita para tareas de documentacion larga y agentes con historial extenso sin necesidad de infraestructura de datacenter. Esta ficha se basa en la model card oficial replicada por el repositorio Un-Paragon3/Qwen3-4B-Instruct-2507.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), 36 capas, GQA con 32 cabezas Q y 8 cabezas KV |
| Parametros totales | 4.022.468.096 (4,0B); 3,6B no-embedding |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (soporte habitual via llama.cpp/Ollama/MLX, no confirmado en la model card) |
| Idiomas soportados | no disponible de forma explicita; la model card menciona mejoras en conocimiento multilingue de cola larga y benchmarks multilingues (MultiIF, MMLU-ProX, INCLUDE, PolyMATH) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 8,1 GB) |

## Arquitectura y entrenamiento

Qwen3-4B-Instruct-2507 es un transformer causal denso con 36 capas y atencion con Grouped Query Attention (32 cabezas de query y 8 de key/value), lo que reduce el coste de memoria del KV cache frente a atencion multi-cabeza completa. El modelo se entrena en dos etapas: preentrenamiento y post-entrenamiento. La model card no detalla el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas concretas de RLHF o DPO; solo indica que el post-entrenamiento busca un mejor alineamiento con preferencias del usuario en tareas subjetivas y abiertas.

La innovacion principal de esta revision es la eliminacion del modo thinking: el modelo solo opera en modo no-thinking y no genera bloques con etiquetas think, por lo que ya no es necesario pasar `enable_thinking=False`. Ademas, incorpora comprension de contexto largo de 256K tokens de forma nativa y mejoras sustanciales en uso de herramientas y razonamiento multi-paso. La model card recomienda `transformers>=4.51.0` (con versiones anteriores se produce un `KeyError: 'qwen3'`) y ofrece despliegue via SGLang (>=0.4.6.post1) o vLLM (>=0.8.5) con API compatible con OpenAI.

## Capacidades

- Generacion de texto conversacional y de formato largo, con mejoras notables en creatividad y escritura (Creative Writing v3: 83,5; WritingBench: 83,4).
- Razonamiento logico y resolucion de problemas, incluyendo tareas de logica tipo ZebraLogic (80,2) y matematicas de competicion (AIME25: 47,4; HMMT25: 31,0).
- Conocimiento general y cientifico (MMLU-Pro: 69,6; GPQA: 62,0; SuperGPQA: 42,8).
- Generacion de codigo y tareas de programacion (LiveCodeBench v6: 35,1; MultiPL-E: 76,8).
- Tool calling y function calling, con soporte recomendado a traves de Qwen-Agent y compatibilidad con configuracion MCP.
- Razonamiento agentico multi-paso (BFCL-v3: 61,9; TAU1-Retail: 48,7; TAU2-Retail: 40,4).
- Capacidades multilingues mejoradas en conocimiento de cola larga (MultiIF: 69,0; MMLU-ProX: 61,6; INCLUDE: 60,1; PolyMATH: 31,1).
- Comprension de contexto largo de hasta 262.144 tokens.
- Modo unico no-thinking: no genera bloques de razonamiento con etiquetas think.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta, y su puntuacion en TAU1-Retail (48,7) y TAU2-Retail (40,4) lo hace adecuado para agentes de soporte con acceso a herramientas.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revision de parches y generacion de tests, con un rendimiento solido en MultiPL-E (76,8) y LiveCodeBench v6 (35,1).
- Agentes autonomos con herramientas: mediante Qwen-Agent o MCP se pueden definir funciones externas (APIs, bases de datos, buscadores) y el modelo orquesta llamadas multi-paso, con BFCL-v3 de 61,9.
- Analisis de documentos largos: contratos, informes o expedientes de hasta 256K tokens pueden procesarse en una sola pasada sin chunking, aprovechando la ventana nativa.
- Asistencia matematica y cientifica: resolucion de problemas de competicion y explicaciones paso a paso, respaldado por AIME25 (47,4) y GPQA (62,0).
- Generacion de contenido creativo y marketing: redaccion de articulos, guiones y copys con mejor alineamiento subjetivo (Creative Writing v3: 83,5; Arena-Hard v2: 43,4).
- Despliegue en edge o en GPU de consumo: al ser un modelo de 4B en safetensors de 8,1 GB, es viable en estaciones de trabajo y portatiles con GPU consumer para prototipado e inferencia local.
- Traduccion y tareas multilingues: cobertura de cola larga en varios idiomas segun los benchmarks multilingues reportados.

## Benchmarks y rendimiento

Resultados reportados en la model card (modo no-thinking):

| Benchmark | GPT-4.1-nano-2025-04-14 | Qwen3-30B-A3B Non-Thinking | Qwen3-4B Non-Thinking | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| MMLU-Pro | 62,8 | 69,1 | 58,0 | 69,6 |
| MMLU-Redux | 80,2 | 84,1 | 77,3 | 84,2 |
| GPQA | 50,3 | 54,8 | 41,7 | 62,0 |
| SuperGPQA | 32,2 | 42,2 | 32,0 | 42,8 |
| AIME25 | 22,7 | 21,6 | 19,1 | 47,4 |
| HMMT25 | 9,7 | 12,0 | 12,1 | 31,0 |
| ZebraLogic | 14,8 | 33,2 | 35,2 | 80,2 |
| LiveBench 20241125 | 41,5 | 59,4 | 48,4 | 63,0 |
| LiveCodeBench v6 (25.02-25.05) | 31,5 | 29,0 | 26,4 | 35,1 |
| MultiPL-E | 76,3 | 74,6 | 66,6 | 76,8 |
| Aider-Polyglot | 9,8 | 24,4 | 13,8 | 12,9 |
| IFEval | 74,5 | 83,7 | 81,2 | 83,4 |
| Arena-Hard v2 | 15,9 | 24,8 | 9,5 | 43,4 |
| Creative Writing v3 | 72,7 | 68,1 | 53,6 | 83,5 |
| WritingBench | 66,9 | 72,2 | 68,5 | 83,4 |
| BFCL-v3 | 53,0 | 58,6 | 57,6 | 61,9 |
| TAU1-Retail | 23,5 | 38,3 | 24,3 | 48,7 |
| TAU1-Airline | 14,0 | 18,0 | 16,0 | 32,0 |
| TAU2-Retail | - | 31,6 | 28,1 | 40,4 |
| TAU2-Airline | - | 18,0 | 12,0 | 24,0 |
| TAU2-Telecom | - | 18,4 | 17,5 | 13,2 |
| MultiIF | 60,7 | 70,8 | 61,3 | 69,0 |
| MMLU-ProX | 56,2 | 65,1 | 49,6 | 61,6 |
| INCLUDE | 58,6 | 67,8 | 53,8 | 60,1 |
| PolyMATH | 15,6 | 23,3 | 16,6 | 31,1 |

Nota: en Arena-Hard v2 los win rates se evaluan con GPT-4.1. El modelo supera al Qwen3-4B original en casi todas las categorias, con excepcion de Aider-Polyglot (12,9 frente a 13,8) y TAU2-Telecom (13,2 frente a 17,5).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial en la model card. Como referencia orientativa por tamano (4,0B parametros), en FP16/BF16 el modelo ocupa aproximadamente 8 GB de pesos, mas el KV cache del contexto; en cuantizacion de 8 bits alrededor de 4-5 GB; en 4 bits alrededor de 2,5-3 GB. Estas cifras son estimaciones por tamano, no datos oficiales.
- GPU recomendadas: para FP16 completo se recomienda una GPU con al menos 16 GB (RTX 4090, A100 40 GB, H100); para cuantizaciones de 8 o 4 bits basta con 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090).
- Cabe en GPU consumer: si, en modelos con 8 GB o mas de VRAM usando cuantizacion, y en 16 GB en precision completa.
- Opciones de despliegue: transformers (>=4.51.0), vLLM (>=0.8.5), SGLang (>=0.4.6.post1) con API compatible con OpenAI; para uso local, Ollama, LMStudio, MLX-LM, llama.cpp y KTransformers estan soportados segun la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card sugiere reducir el contexto a 32.768 tokens si se producen OOM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | AIME25 | LiveCodeBench v6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 | 4,0B | 262.144 | 69,6 | 47,4 | 35,1 | Apache 2.0 | Hugging Face |
| Qwen3-4B Non-Thinking | 4,0B | 256K (segun familia Qwen3) | 58,0 | 19,1 | 26,4 | Apache 2.0 | Hugging Face |
| Qwen3-30B-A3B Non-Thinking | 30B totales (3B activos, MoE) | 256K (segun familia Qwen3) | 69,1 | 21,6 | 29,0 | Apache 2.0 | Hugging Face |
| GPT-4.1-nano-2025-04-14 | no disponible | no disponible | 62,8 | 22,7 | 31,5 | propietaria | API OpenAI |

El modelo destaca frente al Qwen3-4B original en practicamente todas las dimensiones y compite con el Qwen3-30B-A3B (MoE) en conocimiento y agente, aunque este ultimo mantiene ventaja en algunas tareas de agente (Aider-Polyglot, TAU2-Telecom). Frente a GPT-4.1-nano, el modelo supera en la mayoria de benchmarks reportados, con excepcion de algunas tareas de agente.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la model card; como todo LLM entrenado con datos web, es probable que reproduzca sesgos sociales, culturales y linguisticos, pero no hay documentacion especifica.
- Riesgo de alucinacion: no se cuantifica en la informacion disponible; debe asumirse el riesgo habitual en modelos de este tamano, especialmente en conocimiento de cola larga y tareas factuales.
- Limitaciones de contexto o idioma: aunque el contexto nativo es de 262.144 tokens, la model card advierte que con contextos muy largos pueden producirse OOM y recomienda reducir a 32.768 tokens. La lista exacta de idiomas soportados no se detalla.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se indican restricciones adicionales en la informacion proporcionada.
- Caveat de produccion: el modelo solo opera en modo no-thinking y no genera bloques con etiquetas think; si el pipeline espera razonamiento explicito, debe ajustarse. Requiere `transformers>=4.51.0` para evitar errores de carga.
- El repositorio Un-Paragon3/Qwen3-4B-Instruct-2507 es una replica del modelo oficial Qwen/Qwen3-4B-Instruct-2507 (0 descargas, 0 likes en el momento de la consulta); para produccion conviene usar el repositorio oficial del autor Qwen.
- No se han publicado resultados de benchmarks propios del repositorio replica; los datos de rendimiento proceden de la model card oficial de Qwen.

## Enlaces

- Repositorio Hugging Face (replica): https://huggingface.co/Un-Paragon3/Qwen3-4B-Instruct-2507
- Modelo oficial: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Licencia oficial: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/blob/main/LICENSE
- Blog Qwen3: https://qwenlm.github.io/blog/qwen3/
- GitHub Qwen3: https://github.com/QwenLM/Qwen3
- Documentacion: https://qwen.readthedocs.io/en/latest/
- Qwen-Agent: https://github.com/QwenLM/Qwen-Agent
- Chat Qwen: https://chat.qwen.ai
- Paper de referencia: https://arxiv.org/abs/2505.09388
