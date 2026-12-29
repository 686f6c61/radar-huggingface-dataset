# rAVEUK/Agent-Venus-35BA3B

## Resumen

Agent-Venus-35BA3B es un modelo de lenguaje multimodal de tipo mezcla de expertos (MoE) desarrollado por el Venus Team de Ant Group (repositorio comunitario en `rAVEUK/Agent-Venus-35BA3B`, con origen en `inclusionAI/Agent-Venus-35BA3B`). Se construye como un ajuste fino (`finetune`) del modelo base Qwen4-35B-A3B y está orientado a agentes que operan herramientas, ficheros, navegador y aplicaciones de escritorio. Su pipeline es `image-text-to-text`, es decir, acepta imagen y texto como entrada y genera texto.

El problema que aborda es doble: por un lado, la eficiencia de inferencia de agentes multimodales (35 000 millones de parámetros totales con solo 3000 millones activos por token, lo que reduce el coste de cómputo); por otro, el equilibrio entre capacidad y seguridad en tareas agénticas (`Advancing the Capability–Safety Frontier in Efficient Agentic Intelligence`). Es relevante ahora porque el ajuste supera al modelo base Qwen4-35B-A3B en 19 de los 20 benchmarks de capacidad publicados y empata en WebArena-Verified, con una media de 64,3 frente a los 57,3 del base.

El repositorio ocupa 113,7 GB, se distribuye bajo licencia Apache 2.0 y soporta inglés y chino.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal (`qwen4_moe`), ajuste fino de Qwen/Qwen4-35B-A3B |
| Parámetros totales | 35 B (según la model card del autor) |
| Parámetros activos | 3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de 35 B de parámetros totales y 3 B activos, derivado por ajuste fino del Qwen4-35B-A3B de Qwen. La pipeline declarada es `image-text-to-text`, por lo que el modelo combina entrada visual y textual y pertenece a la familia de modelos agénticos multimodales Agent-Venus, junto al hermano mayor Agent-Venus-125BA6B (125 B totales, 6 B activos, base Qwen3.8-Flash-Next).

La model card describe un entrenamiento orientado a capacidades agénticas —uso de herramientas, seguimiento de skills, operación de terminal, navegación web y control de escritorio— y a la vez a seguridad agéntica y fundacional, con 11 benchmarks de seguridad y una reproducción local de AA Safety Index v1. No se detalla en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO. El modelo dispone de un informe técnico (`arXiv:2612.39625`) y de un `codebook` y resultados completos en el repositorio GitHub del proyecto, pero esos contenidos no se han proporcionado en detalle.

## Capacidades

- Razonamiento multimodal: acepta imágenes y texto como entrada y genera texto.
- Uso de herramientas y function calling: orientado a MCP, uso de herramientas de terceros y seguimiento de skills.
- Agentes multi-paso: operación de terminal, gestión de ficheros, hojas de cálculo y automatización de tareas.
- Navegación web: búsqueda, navegación y recuperación de información en entornos web (`WebArena-Verified`, `VisBrowse`, `BrowseComp-V³`, `MMSearch-Plus`).
- Computer use / GUI: interacción con aplicaciones de escritorio y control de ratón y teclado (skill CUA con demo en macOS).
- Multilingüe limitado a inglés y chino.
- Enfoque en seguridad agéntica y fundacional como eje de entrenamiento.

## Casos de uso

- Automatización de escritorio y control de GUI: el modelo obtiene 83,1 en OSWorld-Verified y 79,0 en WeaveBench en la variante de 35 B, por lo que es adecuado para agentes que pulsan, escriben y navegan por aplicaciones de escritorio a partir de capturas de pantalla.
- Agentes de navegador y búsqueda web: con 72,8 en VisBrowse y 76,9 en SaaS-Bench, puede usarse para completar flujos en aplicaciones SaaS y buscar información en la web con contexto visual.
- Operación de terminal y gestión de ficheros: con 86,7 en Terminal-Bench 2.1 y 33,7 en ALE-CLI, encaja en agentes de línea de comandos que ejecutan tareas de DevOps o manipulación masiva de ficheros.
- Automatización de hojas de cálculo y documentos de oficina: 69,2 en Workspace-Bench-Lite y 26,8 en SpreadsheetBench 2, útil para asistentes que editan libros de cálculo y documentos ofimáticos.
- Orquestación de herramientas MCP y function calling: 85,7 en MCP-Atlas y 75,3 en Toolathlon-Verified, para integrar el modelo como capa de decisión sobre herramientas externas en pipelines de agentes.
- Seguridad agéntica y evaluación de riesgo: al estar entrenado explícitamente en el eje de seguridad con 11 benchmarks y reproducción local de AA Safety Index v1, puede usarse como primera barrera en agentes que operan sobre sistemas reales.
- Investigación en eficiencia de MoE: con 3 B de parámetros activos y licencia Apache 2.0, es un candidato para estudios de despliegue de agentes multimodal en hardware limitado.

## Benchmarks y rendimiento

La model card del autor publica los resultados de capacidad sobre 20 benchmarks agrupados en cuatro dominios. La tabla siguiente reproduce los datos disponibles donde aparece Agent-Venus-35BA3B y sus comparadores directos. Todas las puntuaciones son porcentajes (mayor es mejor).

| Benchmark | DeepSeek-V4.1-Flash-1017 | GLM-5.3-Flash | Hy4-Flash | Qwen3.8-Flash-Next | Qwen4-35B-A3B | Agent-Venus-35BA3B | Agent-Venus-125BA6B |
|---|---:|---:|---:|---:|---:|---:|---:|
| MCP-Atlas | 83,9 | 81,0 | 78,0 | 78,5 | 83,0 | 85,7 | 89,8 |
| Toolathlon-Verified | 75,3 | 75,3 | 73,5 | 73,5 | 73,1 | 75,3 | 77,5 |
| AutomationBench | 55,7 | 46,5 | 52,5 | 48,3 | 53,0 | 59,8 | 63,7 |
| GAIA2 | 58,5 | 61,0 | 60,9 | 61,0 | 60,3 | 62,1 | 64,1 |
| SkillsBench | 64,9 | 54,0 | 66,9 | 63,4 | 58,9 | 69,9 | 73,2 |
| Skill-Use | 75,7 | 72,9 | 75,1 | 70,1 | 67,8 | 76,3 | 76,3 |
| Terminal-Bench 2.1 | 87,6 | 84,3 | 83,1 | 86,5 | 85,4 | 86,7 | 88,8 |
| Terminal-Bench 4.1 | 39,4 | 25,3 | 11,6 | 24,2 | 5,6 | 12,1 | 34,3 |
| TUA-Bench | 67,8 | 61,4 | 67,2 | 57,2 | 64,0 | 67,8 | 69,5 |
| ALE-CLI | 36,0 | 29,1 | 31,4 | 26,7 | 27,9 | 33,7 | 34,9 |
| SpreadsheetBench 2 | 27,4 | 30,8 | 29,9 | 27,4 | 24,9 | 26,8 | 31,2 |
| Workspace-Bench-Lite | 63,8 | 68,3 | 66,3 | 68,7 | 65,8 | 69,2 | 71,7 |
| SaaS-Bench | 78,3 | 71,6 | 62,3 | 75,8 | 61,6 | 76,9 | 81,5 |
| WebArena-Verified | 67,1 | 62,1 | 66,1 | 64,9 | 65,5 | 65,5 | 67,2 |
| VisBrowse | 70,4 | 68,1 | 71,0 | 69,2 | 64,5 | 72,8 | 74,6 |
| BrowseComp-V³ | 56,0 | 55,7 | 58,7 | 58,3 | 52,3 | 57,0 | 60,0 |
| MMSearch-Plus | 61,9 | 59,0 | 62,9 | 63,9 | 55,8 | 58,1 | 65,2 |
| OSWorld-Verified | 75,2 | 78,6 | 72,2 | 74,2 | 61,2 | 83,1 | 85,9 |
| OSWorld 2.1 | 69,6 | 64,0 | 68,1 | 58,8 | 60,1 | 68,5 | 70,4 |
| WeaveBench | 80,4 | 77,9 | 57,4 | 68,4 | 55,7 | 79,0 | 83,6 |
| **Media** | 64,7 | 61,3 | 60,8 | 61,0 | 57,3 | 64,3 | 68,2 |

Notas de la propia model card: Agent-Venus-35BA3B supera a Qwen4-35B-A3B en 19 benchmarks y empata en WebArena-Verified; DeepSeek-V4.1-Flash-1017 lidera en Terminal-Bench 4.1 y ALE-CLI; Agent-Venus-125BA6B queda primero en 17 de 20 y comparte el primer puesto con el modelo de 35 B en Skill-Use (76,3). Workspace-Bench-Lite usa solo el split en inglés. Los resultados de seguridad y eficiencia se anuncian en la model card pero no se han incluido en la información proporcionada.

## Requisitos de hardware

- Parámetros: 35 B totales y 3 B activos (dato declarado por el autor); el repositorio ocupa 113,7 GB, lo que sugiere pesos en precisión alta (bf16/fp16) para el conjunto completo.
- VRAM estimada: no disponible de forma exacta, ya que no se indican cuantizaciones oficiales. Como referencia, un MoE con 3 B activos consume memoria fundamentalmente por los pesos totales; con cuantización de 16 bits rondaría decenas de gigabytes, y en cuantizaciones de 8 o 4 bits bajaría sustancialmente, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. No hay recomendaciones de A100, H100 ni consumer en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Despliegue: librería `transformers`; la etiqueta `endpoints_compatible` aparece en el repositorio, lo que indica compatibilidad con endpoints gestionados. No se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Base / familia | Parámetros totales | Activos | Media de capacidad (20 benchmarks) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Agent-Venus-35BA3B | Qwen4-35B-A3B (finetune) | 35 B | 3 B | 64,3 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | Qwen4 | 35 B | 3 B | 57,3 | no disponible en esta ficha | Hugging Face (base) |
| Agent-Venus-125BA6B | Qwen3.8-Flash-Next (finetune) | 125 B | 6 B | 68,2 | Apache 2.0 | Hugging Face |
| DeepSeek-V4.1-Flash-1017 | DeepSeek | no disponible | no disponible | 64,7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | Qwen | no disponible | no disponible | 61,0 | no disponible | no disponible |

El modelo de 35 B se acerca a DeepSeek-V4.1-Flash-1017 en media (64,3 frente a 64,7) con 3 B de parámetros activos, y se queda por detrás del Agent-Venus de 125 B (68,2). En contexto, cuantización y formatos, los datos de los comparadores no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y chino; no hay soporte multilingüe verificado para castellano.
- Contexto: la longitud de ventana no está publicada en la información disponible, lo que impide garantizar tareas de contexto largo.
- Alucinación: no hay datos publicados sobre tasas de alucinación en esta ficha; el comportamiento en tareas agénticas abiertas debe validarse antes de producción.
- Datos de seguridad: la model card anuncia 11 benchmarks de seguridad y una reproducción local de AA Safety Index v1, pero no se han proporcionado las cifras concretas, por lo que no es posible evaluar el riesgo real.
- Riesgo de uso agéntico: un modelo con capacidad de operar GUI, terminal y navegador requiere sandbox y controles de permisos; los casos de uso con acceso a sistemas reales deben acotarse.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar el `LICENSE` del repositorio y las condiciones del modelo base Qwen4-35B-A3B.
- Repositorio: procede de un fork comunitario (`rAVEUK`) con 0 descargas y 0 likes en el momento de la consulta; el upstream del proyecto es `inclusionAI/Agent-Venus-35BA3B`, que debe preferirse para producción.
- Recuento de parámetros: la propia ficha del repositorio advierte de que el recuento de parámetros no está verificado y no debe inferirse VRAM ni tamaño de pesos a partir de él.
- Cuantizaciones oficiales: no disponibles, por lo que el despliegue en GPU de consumo no está garantizado.
- Rendimiento en Terminal-Bench 4.1: con 12,1 frente a 5,6 del base, sigue muy por detrás de DeepSeek-V4.1-Flash-1017 (39,4) en tareas de terminal complejas.

## Enlaces

- Hugging Face (repositorio comunitario): https://huggingface.co/rAVEUK/Agent-Venus-35BA3B
- Hugging Face (upstream, 35BA3B): https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Hugging Face (upstream, 125BA6B): https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe técnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- README en chino: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/README_CN.md
- AA Safety Index v1 (metodología): https://artificialanalysis.ai/methodology/saf
