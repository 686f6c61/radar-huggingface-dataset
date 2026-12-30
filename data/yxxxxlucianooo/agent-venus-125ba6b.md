# YxxxxLucianooo/Agent-Venus-125BA6B

## Resumen

Agent-Venus-125BA6B es un modelo multimodal de tipo mixture-of-experts (MoE) desarrollado por el Venus Team de Ant Group, publicado bajo el identificador `inclusionAI/Agent-Venus-125BA6B` (la copia enlazada en la informacion es `YxxxxLucianooo/Agent-Venus-125BA6B`). Esta disenado especificamente para tareas de agente: uso de herramientas, manejo de ficheros, navegacion web y control de aplicaciones de escritorio, con un enfasis explicito en equilibrar capacidad y seguridad ("Advancing the Capability-Safety Frontier in Efficient Agentic Intelligence").

El modelo parte de un finetune sobre Qwen3.8-Flash-Next y cuenta con 125.000 millones de parametros totales y 6.000 millones activos por token, lo que lo situa en la categoria de MoE eficiente: capacidad de un modelo de 125B con coste de inferencia cercano al de un 6B activo. Su pipeline es `image-text-to-text`, por lo que acepta entradas de imagen y texto, y esta orientado a entornos de agente con soporte de tool calling, function calling y computer use (GUI).

Su relevancia actual radica en que la familia Agent-Venus reporta resultados lideres en 17 de 20 benchmarks de capacidad de agente frente a alternativas como DeepSeek-V4.1-Flash, GLM-5.3-Flash, Hy4-Flash y Qwen3.8-Flash-Next, con una licencia de comunidad Qwen (qwen-community-1.0) que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 125B |
| Parametros activos | 6B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

Agent-Venus-125BA6B es un modelo de mezcla de expertos (MoE) multimodal construido como finetune de Qwen3.8-Flash-Next. La model card confirma la naturaleza MoE (tag `moe`) y la relacion de finetune con el modelo base, pero no detalla el numero de expertos, la estrategia de enrutamiento ni la arquitectura interna del encoder visual. El pipeline declarado (`image-text-to-text`) implica un componente de vision que procesa imagenes junto al texto, necesario para las tareas de computer use y navegacion visual.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras. La model card menciona un "Codebook" y un informe tecnico (arXiv:2612.39625) donde presumiblemente se documentan estos detalles, pero su contenido no esta incluido en la informacion proporcionada. El entrenamiento se orienta explicitamente a tareas de agente (tool use, terminal, navegador, escritorio) y a respetar el alcance de la peticion del usuario, lo que sugiere datos de entrenamiento centrados en trayectorias de agente y evaluacion de seguridad.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto).
- Tool calling y function calling, con soporte declarado para MCP (Model Context Protocol).
- Uso de agentes multi-paso: planificacion y ejecucion de tareas encadenadas.
- Computer use (CUA): control de aplicaciones de escritorio y GUI, con una "CUA Skill" publicada por el equipo.
- Navegacion web y busqueda web (benchmarks WebArena, BrowseComp, MMSearch).
- Operaciones de terminal y ficheros (Terminal-Bench, ALE-CLI, SpreadsheetBench).
- Seguimiento de habilidades y skills (SkillsBench, Skill-Use).
- Capacidades multilingues limitadas a ingles y chino.
- Enfoque explicito en seguridad y respeto del alcance de la peticion del usuario.
- No se documenta modo de razonamiento extendido ni etiquetas think en la informacion disponible.

## Casos de uso

- Automatizacion de escritorio y GUI: el modelo puede operar aplicaciones de escritorio mediante entradas visuales y acciones de raton/teclado, adecuado para tareas de RPA donde se requiere interpretar la interfaz en lugar de usar APIs (OSWorld-Verified 85,9).
- Agentes de terminal y gestion de ficheros: con 88,8 en Terminal-Bench 2.1 y 34,9 en ALE-CLI, es apto para agentes que ejecutan comandos, editan ficheros y resuelven tareas de linea de comandos en pipelines de desarrollo.
- Navegacion web autonoma: con 67,2 en WebArena-Verified y 60,0 en BrowseComp-V3, puede usarse para extraccion de informacion, rellenado de formularios y automatizacion de flujos web.
- Orquestacion de herramientas via MCP: con 89,8 en MCP-Atlas, encaja como cerebro de agentes que invocan servidores MCP y APIs externas en entornos empresariales.
- Automatizacion de hojas de calculo y documentos: con 31,2 en SpreadsheetBench 2 y 71,7 en Workspace-Bench-Lite, sirve para agentes que manipulan hojas de calculo y ficheros de oficina.
- Asistentes de busqueda multimodal: con 65,2 en MMSearch-Plus, puede responder consultas que combinan imagenes y busqueda web, util en atencion al cliente con soporte visual.
- Agentes de automatizacion de flujos SaaS: con 81,5 en SaaS-Bench, es adecuado para integrar acciones entre aplicaciones SaaS mediante tool calling.

## Benchmarks y rendimiento

Resultados de capacidad (porcentajes, mayor es mejor) extraidos de la model card. Se muestran los 20 benchmarks reportados y la media:

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| MCP-Atlas | 83,9 | 81,0 | 78,0 | 78,5 | 83,0 | 85,7 | **89,8** |
| Toolathlon-Verified | 75,3 | 75,3 | 73,5 | 73,5 | 73,1 | 75,3 | **77,5** |
| AutomationBench | 55,7 | 46,5 | 52,5 | 48,3 | 53,0 | 59,8 | **63,7** |
| GAIA2 | 58,5 | 61,0 | 60,9 | 61,0 | 60,3 | 62,1 | **64,1** |
| SkillsBench | 64,9 | 54,0 | 66,9 | 63,4 | 58,9 | 69,9 | **73,2** |
| Skill-Use | 75,7 | 72,9 | 75,1 | 70,1 | 67,8 | **76,3** | **76,3** |
| Terminal-Bench 2.1 | 87,6 | 84,3 | 83,1 | 86,5 | 85,4 | 86,7 | **88,8** |
| Terminal-Bench 4.1 | **39,4** | 25,3 | 11,6 | 24,2 | 5,6 | 12,1 | 34,3 |
| TUA-Bench | 67,8 | 61,4 | 67,2 | 57,2 | 64,0 | 67,8 | **69,5** |
| ALE-CLI | **36,0** | 29,1 | 31,4 | 26,7 | 27,9 | 33,7 | 34,9 |
| SpreadsheetBench 2 | 27,4 | 30,8 | 29,9 | 27,4 | 24,9 | 26,8 | **31,2** |
| Workspace-Bench-Lite | 63,8 | 68,3 | 66,3 | 68,7 | 65,8 | 69,2 | **71,7** |
| SaaS-Bench | 78,3 | 71,6 | 62,3 | 75,8 | 61,6 | 76,9 | **81,5** |
| WebArena-Verified | 67,1 | 62,1 | 66,1 | 64,9 | 65,5 | 65,5 | **67,2** |
| VisBrowse | 70,4 | 68,1 | 71,0 | 69,2 | 64,5 | 72,8 | **74,6** |
| BrowseComp-V3 | 56,0 | 55,7 | 58,7 | 58,3 | 52,3 | 57,0 | **60,0** |
| MMSearch-Plus | 61,9 | 59,0 | 62,9 | 63,9 | 55,8 | 58,1 | **65,2** |
| OSWorld-Verified | 75,2 | 78,6 | 72,2 | 74,2 | 61,2 | 83,1 | **85,9** |
| OSWorld 2.1 | 69,6 | 64,0 | 68,1 | 58,8 | 60,1 | 68,5 | **70,4** |
| WeaveBench | 80,4 | 77,9 | 57,4 | 68,4 | 55,7 | 79,0 | **83,6** |
| Media | 64,7 | 61,3 | 60,8 | 61,0 | 57,3 | 64,3 | no disponible en la informacion |

Segun la model card, Agent-Venus-125BA6B queda primero en 17 de 20 benchmarks y empata con Agent-Venus-35BA3B en Skill-Use (76,3). DeepSeek-V4.1-Flash-1017 lidera en Terminal-Bench 4.1 y ALE-CLI. No se han publicado en la informacion disponible resultados de benchmarks de seguridad ni de eficiencia (la model card los referencia pero no incluye las tablas).

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Con 125B parametros totales y 6B activos, la inferencia requiere cargar todos los pesos; en precision BF16 serian del orden de 250 GB, y en cuantizacion de 4 bits del orden de 60-70 GB, pero son estimaciones no confirmadas en la informacion.
- GPU recomendadas: no disponibles en la informacion. Por tamano, un despliegue en BF16 requeriria multiples GPU de 80 GB (A100/H100) o GPUs de mayor capacidad; no es viable en una GPU de consumo individual en precision completa.
- GPU de consumo: no cabe en GPUs de consumo (RTX 4090, 24 GB) en precision completa; solo seria posible con cuantizaciones agresivas y offloading, no documentado.
- Opciones de despliegue: la model card indica `transformers` y el tag `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Rendimiento (media de los 20 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-125BA6B | 125B / 6B | no disponible | Lidera 17/20 benchmarks; media no disponible | qwen-community-1.0 | Hugging Face |
| Agent-Venus-35BA3B | 35B / 3B | no disponible | 64,3 de media | qwen-community-1.0 | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | no disponible | no disponible | 64,7 de media | no disponible | no disponible |
| Qwen3.8-Flash-Next | no disponible | no disponible | 61,0 de media | no disponible | no disponible |
| Qwen4-35B-A3B | 35B / 3B | no disponible | 57,3 de media | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de informacion de contexto, licencia ni disponibilidad de los modelos rivales mas alla de lo indicado.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible.
- Riesgo de alucinacion: no se cuantifica; como modelo de agente con acceso a herramientas, el riesgo se mitiga parcialmente mediante verificacion externa, pero no hay datos publicados.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano no esta evaluado.
- Longitud de contexto: no disponible, lo que impide valorar tareas de agente con historiales largos.
- Licencia: qwen-community-1.0 (etiquetada como `other`); impone condiciones al uso comercial que deben revisarse antes de produccion. No es una licencia permisiva tipo Apache 2.0.
- Repositorio: la copia enlazada (`YxxxxLucianooo/Agent-Venus-125BA6B`) tiene 0 descargas y 0 likes, y el autor no coincide con el equipo original (`inclusionAI`); conviene verificar la procedencia antes de usarla en produccion.
- Seguridad: la model card enfatiza el equilibrio capacidad-seguridad, pero no se incluyen tablas de resultados de seguridad en la informacion disponible.
- Despliegue: no hay recetas oficiales de cuantizacion ni de servidores de inferencia de alto rendimiento, lo que dificulta la puesta en produccion.

## Enlaces

- Hugging Face (copia enlazada): https://huggingface.co/YxxxxLucianooo/Agent-Venus-125BA6B
- Hugging Face (repositorio original): https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Hugging Face (variante 35BA3B): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Licencia Qwen Community 1.0: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B/blob/main/LICENSE
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de control de voz: https://github.com/inclusionAI/Agent-Venus/blob/main/assets/llada-live-cua.mp4
