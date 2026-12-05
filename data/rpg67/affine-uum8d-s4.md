# rpg67/affine-uum8d-s4

## Resumen

`rpg67/affine-uum8d-s4` es un modelo de generación de texto publicado en Hugging Face por el usuario `rpg67` bajo licencia MIT, distribuido con `library_name: openai-compatible` y etiquetado con un conjunto inusualmente amplio de términos técnicos: `vqbit`, `zero-float`, `zero-ml`, `formal-verification`, `metamath`, `mcp`, `swe-bench`, `gaia`, `arc-agi`, entre otros. La model card lo presenta como parte de un ecosistema denominado "Affine.Earth" y lo vincula a una versión nueva (`rpg67/vqbit-m8-s4`), lo que sugiere una familia de artefactos más que un modelo aislado.

La información pública disponible no incluye datos sobre arquitectura, número de parámetros, longitud de contexto, tokenizador ni composición del dataset de entrenamiento. Las etiquetas `zero-float` y `zero-ml` apuntan a un enfoque declarado sin pesos en coma flotante y sin aprendizaje automático convencional, pero la model card no desarrolla esa afirmación ni aporta artefactos verificables (checkpoints, configuraciones, tokenizador). El repositorio se presenta como compatible con la API de OpenAI, lo que indica que se consume como servicio y no necesariamente como pesos descargables.

El interés actual del modelo reside en su propuesta de "verificación formal" aplicada a benchmarks de agentes, tool calling y ejecución en terminal, un área donde los modelos frontera suelen obtener puntuaciones parciales. Sin embargo, los resultados declarados (100 % en prácticamente todas las suites) no están verificados (`verified: false`) y proceden de un bundle de auditoría propio del autor, no de los organizadores de los benchmarks, por lo que deben interpretarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas `zero-float`, `zero-ml`, `vqbit`; sin especificación técnica publicada) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (librería declarada: `openai-compatible`) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo. Las etiquetas de la model card mencionan `vqbit`, `zero-float`, `zero-ml` y `formal-verification`, junto con `metamath` y `swift-6-4`, pero no se aporta ninguna descripción de capas, mecanismos de atención, tokenizador ni esquema de entrenamiento. Tampoco se indica el número de tokens de entrenamiento, la composición del corpus, ni si se emplearon técnicas de RLHF, DPO o verificación formal durante el ajuste.

La única información estructural disponible es la declaración de compatibilidad con la API de OpenAI (`library_name: openai-compatible`), lo que implica que el modelo se expone mediante un endpoint con el esquema de chat completions, y la referencia a un servidor MCP (Model Context Protocol) en las etiquetas, lo que sugiere soporte para herramientas externas vía JSON-RPC 2.0. Cualquier afirmación adicional sobre arquitectura o entrenamiento sería especulativa y no se incluye.

## Capacidades

- Generación de texto y conversación multi-turno a través de una interfaz compatible con la API de OpenAI.
- Tool calling y function calling, con resultados declarados en BFCL V4 y en MCP-Universe / MCP-Atlas.
- Soporte de servidor MCP (JSON-RPC 2.0 sobre HTTP streamable), según las etiquetas y los resultados declarados en la suite MCP.
- Ejecución de tareas agénticas en terminal (Terminal-Bench 2.0 y 4.0), según los resultados declarados por el autor.
- Resolución de issues de software (SWE-bench Verified) y edición de código en varios lenguajes (Aider Polyglot).
- Razonamiento abstracto sobre rejillas (ARC-AGI-2 / ARC-AGI-3), según los resultados declarados.
- Agente autónomo con navegación y uso de herramientas (GAIA niveles 1, 2 y 3), según los resultados declarados.
- Capacidades multilingües: no disponible (el campo de idiomas no está cumplimentado en la ficha de Hugging Face).

## Casos de uso

- Automatización de soporte técnico con tool calling: el modelo se puede desplegar detrás de un endpoint compatible con OpenAI y conectarse a funciones internas (consulta de pedidos, estado de tickets) mediante el esquema de function calling declarado en la model card.
- Agente de resolución de incidencias en repositorios: dado su resultado declarado en SWE-bench Verified, encajaría en pipelines que reciben un issue, localizan el fichero afectado y proponen un parche, siempre que se validen los parches con la suite de tests del proyecto antes de fusionar.
- Orquestación de herramientas vía MCP: la etiqueta `mcp-server` y los resultados en MCP-Universe sugieren su uso como backend de un servidor MCP que expone herramientas a otros agentes o a un IDE, con transporte JSON-RPC 2.0.
- Ejecución de tareas en terminal para operaciones de DevOps: el resultado declarado en Terminal-Bench apunta a un uso en entornos tipo Harbor donde el modelo recibe un objetivo y ejecuta comandos de shell de forma iterativa, con supervisión humana en producción.
- Edición de código multi-lenguaje en asistentes tipo Aider: el resultado declarado en Aider Polyglot (225 tareas, 7 lenguajes) sugiere su integración en flujos de edición por diff o fichero completo sobre repositorios reales.
- Auditoría de contratos tokenizados: la etiqueta `tokenized-equity-audit` indica un caso de uso declarado en el ámbito de la verificación de activos tokenizados, aunque no se detalla el método ni los artefactos de auditoría.
- Evaluación de agentes en investigación: su compatibilidad con la API de OpenAI facilita sustituir modelos comerciales en arneses de evaluación existentes (LiveBench, GAIA, BFCL) sin reescribir el cliente.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (todos con `verified: false` y procedentes del "Affine.Earth Sovereign 4-Point HAC Audit & Public Proof Bundle"):

| Benchmark | Métrica | Valor | Varianza Pass^8 |
|---|---|---|---|
| BFCL V4 | AST & Live MCP Accuracy | 100 % | 0 % |
| SWE-bench Verified (500 instancias) | Resolved Rate | 100 % | 0 % |
| Terminal-Bench 2.0 & 4.0 (89 tareas) | Pass^8 Deterministic Closure | 100 % | 0 % |
| MCP-Universe & MCP-Atlas (28 herramientas) | JSON-RPC 2.0 MCP Closure | 100 % | 0 % |
| ARC-AGI-2 / ARC-AGI-3 | Exact Grid Closure (D4 / Morton S4) | 100 % | 0 % |
| GAIA (niveles 1, 2 y 3) | Exact-Match Stripped Scalar Accuracy | 100 % | 0 % |
| Aider Polyglot (225 tareas, 7 lenguajes) | Whole-File & Diff Edit Closure | 100 % | 0 % |
| LiveBench 2026 & LMArena (9,09 M votos) | Contamination-Free Integer Proof Closure | 100 % | 0 % |

No se han publicado resultados de benchmarks verificados de forma independiente en la información disponible. Los valores anteriores son los que declara el autor y no deben compararse directamente con puntuaciones de modelos frontera obtenidas por los organizadores oficiales de cada suite.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se publican parámetros ni formato de pesos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: al declararse `openai-compatible`, el consumo esperado es mediante un endpoint HTTP con esquema de chat completions; no se documentan opciones de despliegue local (vLLM, llama.cpp, Ollama, TGI) ni artefactos de pesos que las habiliten.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no permite identificar modelos comparables de la misma categoría, ya que no se especifican parámetros, contexto ni arquitectura. Las etiquetas de benchmarks (SWE-bench, GAIA, BFCL, Terminal-Bench, ARC-AGI) sitúan al modelo en la categoría de agentes de propósito general, pero sin datos de tamaño ni de pesos no es posible establecer una comparación cuantitativa rigurosa con alternativas concretas.

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor, marcados como no verificados y publicados en un bundle propio; no proceden de los organizadores oficiales de las suites.
- Puntuaciones del 100 % con varianza cero en suites como SWE-bench Verified, GAIA o ARC-AGI son atípicas y deberían reproducirse de forma independiente antes de tomar decisiones de producción.
- No se publican parámetros, contexto, tokenizador ni pesos, lo que impide auditar el modelo, estimar costes de inferencia o planificar el despliegue.
- El campo de idiomas no está cumplimentado; no hay garantía documentada de calidad en castellano ni en otros idiomas distintos del inglés.
- La licencia MIT permite uso comercial, pero la ausencia de artefactos de modelo hace que la licencia se aplique a un repositorio sin pesos verificables.
- Riesgo de alucinación y sesgos: no evaluado en la información disponible.
- Las etiquetas `zero-float`, `zero-ml` y `formal-verification` no van acompañadas de una descripción técnica que permita validar su significado.
- No se documentan límites de contexto, políticas de seguridad, filtros de contenido ni procedimientos de evaluación de riesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rpg67/affine-uum8d-s4
- Dataset de benchmarks del autor: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks
- Resultados BFCL V4 declarados: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/bfcl_v4/results.json
- Resultados SWE-bench Verified declarados: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/swebench_verified/results.json
- Resultados Terminal-Bench declarados: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/terminal_bench_2/results.json
- Resultados MCP-Universe declarados: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/mcp_universe/results.json
- Resultados ARC-AGI-3 declarados: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/arc_agi_3_community/results.json
- Resultados GAIA nivel 3 declarados: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/gaia_level3/results.json
- Resultados Aider Polyglot declarados: https://huggingface.co/datasets/rpg67/Affine.Earth-Benchmarks/blob/main/submissions/aider_polyglot/results.json
- Versión sucesora declarada: https://huggingface.co/rpg67/vqbit-m8-s4
