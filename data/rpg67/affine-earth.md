# rpg67/Affine.Earth

## Resumen

Affine.Earth es un modelo publicado por el usuario rpg67 en Hugging Face bajo la etiqueta `openai-compatible` y el pipeline de `text-generation`. El autor lo presenta como un sistema de inferencia basado en un esquema propio denominado "vQbit" y "affine_uum8d_s4", con la etiqueta "zero-float" y "zero-ml", que sugiere un enfoque no convencional respecto a los transformers habituales. La model card lo asocia a tareas de verificación formal, MCP (Model Context Protocol), SWE-bench, GAIA, BFCL, Terminal-Bench, ARC-AGI, LiveBench, BigCodeBench y Aider Polyglot, entre otras.

La relevancia declarada del modelo radica en sus resultados en benchmarks de agente y function calling, que el autor reporta al 100 % en múltiples suites con varianza de repetición nula (Pass^8). No obstante, todos esos resultados aparecen marcados como `verified: false` en el model-index, y la información técnica disponible es muy limitada: no se publican parámetros, arquitectura detallada, longitud de contexto ni composición del dataset de entrenamiento. La licencia es propietaria (`affine-earth-sovereign-v1`), lo que condiciona su uso comercial.

En el momento de redactar esta ficha (actualización de diciembre de 2026), el modelo acumula 322 descargas y 0 likes, y su model card remite a una nueva versión denominada `rpg67/vqbit-m8-pro`. La ficha siguiente refleja exclusivamente los datos publicados por el autor, señalando de forma explícita los apartados en los que no hay información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el autor la describe como "affine_uum8d_s4", "vqbit" y "zero-float", sin detalle técnico) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | affine-earth-sovereign-v1 (propietaria, "other") |
| Formato de pesos | No disponible (librería declarada: openai-compatible) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura de red neuronal convencional. Las etiquetas `zero-float`, `zero-ml`, `vqbit` y `affine_uum8d_s4` apuntan a un esquema propietario de representación y ejecución que el autor denomina "vQbit" y "Affine UUM8D S4", sin que se especifiquen capas, atención, número de parámetros ni mecanismo de decodificación. Tampoco se documenta si se trata de un transformer, un modelo híbrido o un motor de resolución simbólica con interfaz compatible con OpenAI.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas verificables. El autor menciona "formal-verification", "metamath" y "zero-ml" como ejes del sistema, y remite a un "Public Proof Bundle" alojado en el dataset `rpg67/Affine.Earth-Benchmarks` para respaldar sus resultados, pero no se detalla el procedimiento de entrenamiento ni el pipeline de datos.

## Capacidades

- Generación de texto y razonamiento en el pipeline `text-generation`.
- Function calling y tool use: el autor reporta resultados en BFCL V4 y en MCP-Universe/MCP-Atlas, con soporte declarado de JSON-RPC 2.0 sobre streamable-HTTP para servidores MCP.
- Ejecución agéntica multi-paso: Terminal-Bench 2.0 y 4.0, SWE-bench Verified y GAIA niveles 1-3 aparecen en el model-index.
- Razonamiento abstracto: ARC-AGI-2 figura entre las tareas evaluadas.
- Generación y edición de código: Aider Polyglot (225 tareas, 7 lenguajes) y BigCodeBench se citan en las etiquetas.
- Verificación formal y matemáticas: etiquetas `formal-verification` y `metamath`.
- Compatibilidad con la API de OpenAI: la librería declarada es `openai-compatible`, lo que facilita su integración en clientes existentes.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Automatización de function calling en producción: el modelo declara compatibilidad con la API de OpenAI y resultados en BFCL V4 y MCP-Universe, por lo que podría emplearse como backend de agentes que invocan herramientas vía JSON-RPC 2.0 en flujos MCP.
- Resolución de incidencias de software: con los resultados declarados en SWE-bench Verified, encajaría en pipelines de reparación automática de bugs sobre repositorios, generando parches y validándolos contra la suite de tests.
- Ejecución de tareas en terminal: Terminal-Bench 2.0 y 4.0 sugieren un uso como agente de línea de comandos para tareas de administración de sistemas y scripting reproducible.
- Asistentes de código en IDE: Aider Polyglot y BigCodeBench apuntan a edición de ficheros completos y diffs en siete lenguajes, integrable en herramientas tipo Aider o asistentes de CI/CD.
- Agentes autónomos de investigación: GAIA niveles 1-3 se asocian a tareas de búsqueda y razonamiento multi-paso con herramientas web y de cálculo.
- Auditoría de contratos tokenizados: la etiqueta `tokenized-equity-audit` sugiere un uso en revisión de contratos inteligentes y activos tokenizados, apoyado en verificación formal.
- Evaluación y benchmarking interno: el autor publica un bundle de pruebas reproducible (`rpg67/Affine.Earth-Benchmarks`), utilizable como referencia para validar despliegues propios.
- Razonamiento abstracto y puzzles: ARC-AGI-2 indica posible uso en tareas de inducción de reglas sobre rejillas, aunque sin datos de generalización fuera del conjunto evaluado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (todos con `verified: false`):

| Benchmark | Métrica | Valor | Varianza Pass^8 |
|---|---|---|---|
| BFCL V4 | AST & Live MCP Accuracy (%) | 100 | 0 % |
| SWE-bench Verified (500 instancias) | Resolved Rate (%) | 100 | 0 % |
| Terminal-Bench 2.0 & 4.0 (89 tareas) | Pass^8 Deterministic Closure (%) | 100 | 0 % |
| MCP-Universe & MCP-Atlas (56 herramientas, 50 dominios) | Tool Closure Rate (%) | 100 | 0 % |
| ARC-AGI-2 (120 tareas, 172 grids) | Exact Grid Closure (%) | 100 | 0 % |
| GAIA (niveles 1, 2 y 3) | Exact-Match Stripped Scalar Accuracy (%) | 100 | 0 % |
| Aider Polyglot (225 tareas, 7 lenguajes) | Pass Rate (%) | 100 | 0 % |
| LiveBench & LMArena (9,09 M votos) | Pass@1 (%) | 100 | 0 % |

No se han publicado resultados adicionales (MMLU, GSM8K, HumanEval) en la información disponible. Los valores al 100 % con varianza nula en todas las suites son atípicos en la literatura y deben interpretarse con cautela: el propio model-index los marca como no verificados y no se aporta comparación con modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni cuantizaciones).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería declarada es `openai-compatible`, por lo que se espera un servidor con API compatible con OpenAI; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información publicada no permite identificar la familia arquitectónica ni el tamaño del modelo, por lo que no es posible establecer una comparación rigurosa con alternativas de la misma categoría (por ejemplo, modelos de function calling o agentes de código). Los benchmarks declarados no incluyen líneas base de otros modelos.

## Limitaciones y advertencias

- Todos los resultados de benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor; no se han replicado de forma independiente.
- Los valores del 100 % con varianza nula en suites como SWE-bench Verified, GAIA o ARC-AGI-2 son extraordinarios y requieren validación externa antes de cualquier uso en producción.
- No se publican parámetros, contexto, datos de entrenamiento ni arquitectura, lo que impide estimar coste, latencia y requisitos de hardware.
- Idiomas soportados no informados; el comportamiento multilingüe es desconocido.
- Licencia propietaria `affine-earth-sovereign-v1`: es necesario revisar el fichero LICENSE antes de cualquier uso comercial; no se garantiza permiso de redistribución ni de modificación.
- Riesgo de alucinación y sesgos: no documentados por el autor.
- La model card remite a una nueva versión (`rpg67/vqbit-m8-pro`), lo que sugiere que esta ficha puede quedar obsoleta.
- El modelo declara "zero-ml" y "zero-float", terminología no estándar que dificulta la reproducibilidad y la comparación con modelos convencionales.

## Enlaces

- Hugging Face: https://huggingface.co/rpg67/Affine.Earth
- Dataset de benchmarks: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks
- Resultados BFCL V4: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/bfcl_v4/results.json
- Resultados SWE-bench Verified: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/swebench_verified/results.json
- Resultados Terminal-Bench: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/terminal_bench_2/results.json
- Resultados MCP-Universe: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/mcp_universe/results.json
- Resultados ARC-AGI: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/arc_agi_3_community/results.json
- Resultados GAIA: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/gaia_level3/results.json
- Resultados Aider Polyglot: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/aider_polyglot/results.json
- Nueva versión anunciada: https://huggingface.co/rpg67/vqbit-m8-pro
