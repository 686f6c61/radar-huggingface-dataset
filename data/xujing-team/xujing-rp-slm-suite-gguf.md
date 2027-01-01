# xujing-team/xujing-rp-slm-suite-gguf

## Resumen

XuJing RP Local SLM Suite (GGUF) es un conjunto de cuatro componentes ligeros en formato GGUF publicados por el equipo de XuJing / Loomvale para construir infraestructura de roleplay (RP) local en chino. No es un unico modelo generativo, sino una suite que combina un modelo de embeddings (`bge-m3`), un reranker (`bge-reranker-v2-m3`) y dos adaptadores LoRA sobre `Qwen3.5-2B`, orientados a memoria a largo plazo, segmentacion semantica de narrativa y resolucion de conflictos de memoria. Todo ello esta disenado para ejecutarse con `llama.cpp` (`llama-server`) y en Apple Silicon (el autor indica que la suite completa cabe en un Mac mini M4 con 16 GB de RAM).

El valor diferencial es la integracion con flujos de trabajo de agentes mediante un servidor MCP sin dependencias y decodificacion restringida con gramaticas GBNF Exact-Key, lo que garantiza salidas JSON 100 % validas en las tareas de clasificacion. El repositorio pesa 1,9 GB y se distribuye bajo una licencia modificada MITNC-1.0 (MIT con exclusion explicita de Anthropic/Claude), con soporte para chino y ingles.

La suite es relevante porque aborda los tres cuellos de botella tipicos de un asistente de roleplay local: recuperacion de memoria (embeddings + reranking), estructura de la narrativa (clasificacion de parrafos) y coherencia temporal de la memoria (fusion y deduplicacion). Los resultados de reranking reportados mejoran de forma notable respecto a la linea base nativa (ROC-AUC 0,7901 frente a 0,5139).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multiple: basado en transformers (bge-m3, bge-reranker-v2-m3, Qwen3.5-2B) con adaptadores LoRA integrados en GGUF; un componente de reranking emplea Model Soup sin entrenamiento |
| Parametros totales | No disponible de forma agregada; los LoRA son de ~14 MB cada uno y los modelos base no se declaran en parametros en la informacion proporcionada |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (embeddings y rerankers); LoRA en F16/precision nativa GGUF |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | MITNC-1.0 (MIT + NO CLAUDE); modelos base: MIT (bge-m3, bge-reranker-v2-m3) y Apache-2.0 (Qwen3.5-2B) |
| Formato de pesos | GGUF (compatible con llama.cpp); LoRA en GGUF para multi-LoRA |

## Arquitectura y entrenamiento

La suite esta compuesta por tres familias de artefactos. Primero, dos modelos de recuperacion derivados de `BAAI/bge-m3` y `BAAI/bge-reranker-v2-m3` en GGUF Q8_0, ajustados o combinados por el equipo XuJing: el `bge-m3-xj-v1-Q8_0.gguf` produce embeddings de memoria a largo plazo y el `bge-reranker-xj-v2-Q8_0.gguf` realiza el reordenado de memoria narrativa (ROC-AUC 0,7901 frente a 0,5751 en v1 y 0,5139 nativo). El reranker v2 es un Model Soup sin entrenamiento.

Segundo, dos adaptadores LoRA sobre `Qwen3.5-2B`: `lora_q35_cons_r4.gguf` es un LoRA de resolucion de fusion/deduplicacion de memoria entrenado con ORPO de una sola fase (F1 en casos dificiles de reemplazo 0,538, conformidad del 100 % en casos que no deben sobrescribir); `lora_q35_pres_v2.gguf` es un clasificador de parrafos de narrativa en cuatro categorias (accion, dialogo, pensamiento, narracion) que se usa junto a gramaticas Exact-Key GBNF para garantizar JSON 100 % valido. Todo el entrenamiento es incremental; no se redistribuyen los modelos base originales.

## Capacidades

- Generacion de embeddings de memoria y reranking semantico para narrativa en chino e ingles.
- Clasificacion de parrafos de texto de roleplay en cuatro categorias (`action`, `dialogue`, `thought`, `narration`) con salida JSON forzada mediante GBNF.
- Resolucion de conflictos y deduplicacion de entradas de memoria (evita sobrescribir anomalias y marca vencimientos).
- Integracion nativa con un servidor MCP sin dependencias para orquestacion de agentes.
- Compatibilidad con el ecosistema `llama-server` via hasta tres puertos compatibles con OpenAI (embed :8090, rerank :8092, multi-LoRA :8093).
- Compatible con herramientas de roleplay como SillyTavern.
- No se declaran capacidades de vision, audio, tool calling generativo ni modo de pensamiento.

## Casos de uso

- Memoria a largo plazo en asistente de roleplay: los embeddings de `bge-m3-xj-v1` indexan episodios y fichas de personaje, y el reranker v2 recupera las entradas mas relevantes antes de cada turno, manteniendo coherencia narrativa en conversaciones multisesion.
- Segmentacion de la salida del modelo de roleplay: `lora_q35_pres_v2` junto con gramatica Exact-Key GBNF convierte parrafos libres en JSON tipado util para renderizado en interfaz (colores, iconos, estadisticas por tipo de parrafo).
- Consolidacion y deduplicacion de memoria: `lora_q35_cons_r4` decide si una nueva entrada reemplaza o fusiona una existente (por ejemplo, "el usuario ahora vive en Valencia" frente a "el usuario vive en Madrid"), evitando contradicciones en la memoria.
- Integracion con agentes MCP: el servidor MCP expone la suite como herramienta consumible por un LLM orquestador, que puede invocar `embed`, `rerank` y `classify` como pasos de un plan multi-paso.
- Despliegue local en Apple Silicon: el autor indica que la suite cabe en un Mac mini M4 con 16 GB, por lo que se puede operar como backend unico de un bot de roleplay personal sin dependencias en la nube.
- Benchmarking interno de sistemas de RP: el dataset OOC del autor (`xujing-rp-benchmark-presets`) permite evaluar sus propios pipelines de memoria y comparar el rendimiento del reranker antes y despues.
- Experimentacion con SillyTavern: sustitucion de backends en la nube por la suite local para escenarios privados con datos sensibles de la narrativa.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Componente | Metrica | Valor | Referencia comparativa |
|---|---|---|---|
| `bge-reranker-xj-v2-Q8_0.gguf` | ROC-AUC | 0,7901 | Nativo 0,5139 / v1 0,5751 |
| `bge-reranker-xj-v2-Q8_0.gguf` | PR-AUC (clase negativa) | 0,4479 | 3x respecto a la linea base segun el autor |
| `bge-reranker-xj-v2-Q8_0.gguf` | Interceptacion de ruido | 28 % | 7x respecto a la linea base segun el autor |
| `bge-reranker-xj-v2-Q8_0.gguf` | Latencia P50 en M4 | 150,9 ms | — |
| `bge-m3-xj-v1-Q8_0.gguf` | Latencia en Metal (frase corta) | 23–26 ms | — |
| `lora_q35_cons_r4.gguf` | F1 de reemplazo en casos dificiles | 0,538 | v1 0,219 |
| `lora_q35_cons_r4.gguf` | F1 en conjunto base | 0,667 | — |
| `lora_q35_cons_r4.gguf` | Conformidad en casos dificiles | 100 % | — |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Espacio en disco: repositorio completo de 1,9 GB; los pesos Q8_0 de embeddings y reranker pesan ~605–606 MB cada uno y los LoRA ~14 MB cada uno.
- Memoria residente: el autor indica que la suite completa (embedding + reranker + LoRA sobre Qwen3.5-2B) cabe y queda residente en un Mac mini M4 con 16 GB de RAM en Apple Silicon.
- GPU recomendadas: no se especifican. Por tamano, es compatible con GPU de consumo (RTX 3060 12 GB o superior son mas que suficientes para los Q8_0 y el LoRA sobre un 2B); no requiere A100/H100.
- Despliegue: `llama.cpp` (`llama-server`) con puertos compatibles OpenAI; integracion con SillyTavern y MCP. Se puede desplegar en CPU o Metal en Apple Silicon.
- Latencia reportada: `bge-m3-xj-v1` en Metal ~23–26 ms por frase corta; reranker v2 P50 150,9 ms en M4. No se reporta throughput agregado.
- VRAM estimada: no disponible de forma explicita; por los tamano de los pesos Q8_0, el pico por proceso ronda 1–2 GB por servidor.

## Comparativa con modelos similares

| Modelo / suite | Componentes | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `xujing-team/xujing-rp-slm-suite-gguf` | Embeddings + reranker + 2 LoRA | No disponible | ROC-AUC 0,7901 en reranker; F1 0,538 en LoRA de deduplicacion | MITNC-1.0 (base MIT/Apache-2.0) | Hugging Face + GitHub |
| `BAAI/bge-m3` (base nativo) | Embeddings multilingues | No disponible | ROC-AUC 0,5139 en la tarea de reranking del autor | MIT | Hugging Face |
| `BAAI/bge-reranker-v2-m3` (base nativo) | Reranker multilingue | No disponible | No disponible en la informacion del autor | MIT | Hugging Face |
| Qwen3.5-2B sin ajuste | LLM generalista 2B | No disponible | No disponible en la informacion del autor | Apache-2.0 | Hugging Face |

La comparativa directa con otras suites de RP en chino no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia MITNC-1.0 excluye explicitamente cualquier uso por parte de Anthropic / Claude; revisar el archivo LICENSE antes de integrar en productos comerciales.
- La tarea de reranking esta optimizada para narrativa de roleplay en chino; el rendimiento fuera de ese dominio no esta verificado.
- Los benchmarks provienen del propio autor y no de terceros; pueden variar en otros conjuntos de datos.
- No se declara longitud de contexto para ningun componente, lo que dificulta planificar pipelines con entradas largas.
- Riesgo de alucinacion en el clasificador LoRA cuando la entrada se aparta del dominio (parrafos no narrativos, otros idiomas distintos de zh/en).
- La integracion con MCP y la gramatica Exact-Key GBNF dependen de herramientas del repositorio GitHub; cambios en `llama.cpp` pueden romper la compatibilidad.
- Modelo de roleplay en chino: las salidas en ingles o en otros idiomas no estan garantizadas.
- El repositorio no publica una model card sobre seguridad, sesgos ni evaluaciones eticas; en produccion conviene anadir filtros.

## Enlaces

- Hugging Face: https://huggingface.co/xujing-team/xujing-rp-slm-suite-gguf
- Plataforma XuJing / Loomvale: https://xujing.org/
- Repositorio de herramientas, prompts y GBNF: https://github.com/XuJing-team/xujing-rp-prompts
- Herramientas locales SLM: https://github.com/XuJing-team/xujing-rp-prompts/tree/main/tools/local-slm
- Dataset de benchmark OOC: https://huggingface.co/datasets/xujing-team/xujing-rp-benchmark-presets
- Comunidad Discord: https://discord.gg/uzA8fMP8gm
