# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit

## Resumen

Agent-Venus-35BA3B es un modelo de mezcla de expertos (MoE) de 35 000 millones de parametros, de los cuales 3 000 millones estan activos por token, desarrollado por el equipo Venus de Ant Group como ajuste fino completo de Qwen4-35B-A3B. Esta orientado a tareas de agente: uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio, y acepta tanto texto como imagenes como entrada.

La ficha corresponde a una cuantizacion de 5 bits en formato MLX realizada por NetProjects (Paris Michalas) con la receta LayerFit, pensada para Apple Silicon. El repositorio ocupa 41,9 GB e incluye entrada de texto e imagen, tool calling y cabezal MTP. La cuantizacion mantiene los expertos enrutados a 5 bits, los expertos compartidos y las hiperconexiones a 8 bits y la atencion entre 6 y 8 bits segun la capa.

Su relevancia radica en que permite ejecutar en Mac un modelo de agente de 35B con calidad cercana al original en BF16 (90,6 % de coincidencia top-1 en texto y codigo, 95,8 % en respuestas de chat) y con soporte de computer use, una capacidad poco frecuente en modelos de este tamano para hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con atencion y atencion lineal, expertos compartidos e hiperconexiones |
| Parametros totales | 35B |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits en expertos enrutados y tabla n-gram; 8 bits en expertos compartidos e hiperconexiones; 6-8 bits en atencion y atencion lineal |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base, Agent-Venus-35BA3B, es un ajuste fino completo de Qwen4-35B-A3B. Se trata de una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token, que combina capas de atencion con atencion lineal, expertos compartidos e hiperconexiones. El ajuste fino esta especializado en tareas de agente con herramientas, ficheros, navegadores y aplicaciones de escritorio, e incorpora entrada multimodal de texto e imagen, tool calling y un cabezal MTP (multi-token prediction). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La version de esta ficha es una cuantizacion MLX de 5 bits generada por NetProjects con la receta LayerFit, aplicando una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B para decidir el redondeo. Los expertos enrutados se cuantizan a 5 bits, los expertos compartidos y las hiperconexiones se mantienen a 8 bits, y la atencion y la atencion lineal usan entre 6 y 8 bits segun la capa. La tabla n-gram de 15,4 GB se cuantiza a 5 bits y se puede mapear en memoria. El modelo base procede de la revision `b462b7c093d38d35e2fb877cf90a160667fc4a34`.

## Capacidades

- Generacion de texto y razonamiento en ingles y chino.
- Entrada multimodal: lectura de texto e imagenes (pipeline image-text-to-text).
- Tool calling y function calling, con ejecucion en cadena de resultados de herramientas.
- Computer use: manejo de escritorio con las 19 herramientas de escritorio propias de Agent-Venus.
- Uso de agentes con navegadores, ficheros y aplicaciones de escritorio.
- Razonamiento por pasos con niveles de esfuerzo configurables (`low`, `high`, `xhigh`), siendo `xhigh` el valor por defecto del modelo.
- Cabezal MTP (multi-token prediction) incluido en el build.
- Capacidad matematica verificada: 48 de 50 respuestas correctas en el conjunto GSM8K usado por el autor del build, con thinking desactivado y muestreo greedy.

## Casos de uso

- Automatizacion de escritorio (computer use): el modelo puede recibir las 19 definiciones de herramientas de escritorio de Agent-Venus y la skill CUA para ejecutar tareas sobre aplicaciones de escritorio y navegadores, con un rendimiento reportado de 83,1 en OSWorld-Verified en el modelo original.
- Agentes con herramientas MCP: con 85,7 en MCP-Atlas en el modelo original, es adecuado para orquestar llamadas a herramientas externas y encadenar resultados en flujos de varios pasos.
- Automatizacion de terminal y operaciones: con 86,7 en Terminal-Bench 2.1, encaja en tareas de linea de comandos y gestion de ficheros dentro de pipelines de desarrollo.
- Asistente de codigo y gestion de repositorios: el modelo mantiene un 90,6 % de acuerdo top-1 con el original en pruebas de texto y codigo, y puede integrarse en flujos de edicion de ficheros y ejecucion de comandos.
- Analisis de documentos e imagenes: al aceptar texto e imagen como entrada, sirve para extraer informacion de capturas, diagramas o documentos escaneados en flujos de agente.
- Ejecucion local en Mac para prototipado de agentes: el formato MLX con cuantizacion 5 bits permite probar un modelo de agente de 35B en Apple Silicon, con opciones de descarga a SSD de la tabla PLE y de expertos MoE para equipos pequenos.
- Evaluacion de capacidades de agente con distintos niveles de esfuerzo: el parametro `reasoning_effort` permite ajustar entre `low`, `high` y `xhigh` segun la latencia aceptable.

## Benchmarks y rendimiento

Resultados publicados por el equipo Venus para el modelo original (no para este build cuantizado):

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual, media de 10 benchmarks | 81,6 | 77,7 |

Resultados de fidelidad de la cuantizacion frente a los pesos BF16 originales:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7 488 | 90,6 % | 0,045 |
| Respuestas de chat (12 prompts) | 451 | 95,8 % | 0,035 |

En matematicas, 48 de 50 respuestas correctas en el mismo conjunto de 50 preguntas GSM8K que los ficheros GGUF del autor, con thinking desactivado y muestreo greedy.

## Requisitos de hardware

- Tamano del repositorio: 41,9 GB, lo que da una cota inferior aproximada de memoria unificada necesaria para cargar los pesos.
- Disenado para Apple Silicon (formato MLX); no se especifican GPU NVIDIA compatibles.
- Se mencionan las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` en el servidor oMLX para ejecutar en Mac mas pequenos, descargando la tabla PLE (15,4 GB en el original) y expertos MoE a SSD.
- Despliegue: servidor oMLX (probado con oMLX 0.8.7) con el runtime Qwen4 de la instalacion de Homebrew, o el ejecutor offline incluido `run_qwen4.py`.
- Dependencias indicadas: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- No se proporcionan cifras de latencia ni de throughput.
- Existe una version GGUF para llama.cpp en el repositorio del mismo autor, con fichero de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B LayerFit MLX 5-bit (este) | 35B totales, 3B activos | no disponible | 90,6 % acuerdo top-1 con BF16 en texto/codigo | Apache 2.0 | Hugging Face, MLX |
| Agent-Venus-35BA3B (original) | 35B totales, 3B activos | no disponible | OSWorld-Verified 83,1; MCP-Atlas 85,7 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B | 35B totales, 3B activos | no disponible | OSWorld-Verified 61,2; MCP-Atlas 83,0 | Apache 2.0 | Hugging Face |
| Agent-Venus-35BA3B GGUF (NetProjects) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face, llama.cpp |

## Limitaciones y advertencias

- Los benchmarks de capacidad (OSWorld, SkillsBench, MCP-Atlas, Terminal-Bench) son cifras del editor original medidas sobre el modelo completo, no sobre este build cuantizado.
- La cuantizacion introduce desviacion: un 9,4 % de posiciones sin coincidencia top-1 en texto y codigo y un 4,2 % en respuestas de chat respecto al BF16 original.
- Solo se declaran ingles y chino como idiomas soportados; no hay datos sobre otros idiomas.
- No se ha publicado la longitud de contexto del modelo.
- Para computer use el modelo requiere las 19 herramientas de escritorio y la skill CUA de Agent-Venus; el autor advierte de que las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo.
- El modelo por defecto usa esfuerzo `xhigh`, lo que implica mayor latencia y consumo de tokens; para reducir el razonamiento hay que enviar `"chat_template_kwargs": {"reasoning_effort": "low"}`.
- Es un modelo especializado en agentes: su uso fuera de tareas de herramienta y escritorio no esta documentado.
- No es un modelo oficial de Ant Group, inclusionAI, Alibaba Group ni el equipo Qwen; la cuantizacion la realiza NetProjects.
- Riesgo de alucinacion y sesgos: no se aportan datos especificos en la informacion disponible, aunque aplican los riesgos habituales de los modelos de lenguaje en tareas de agente con ejecucion de acciones.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion correspondiente.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Evaluacion del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B#evaluation
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Qwen4 LayerFit MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Herramientas de escritorio (OSWorld-Verified): https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Sitio de NetProjects: https://netprojects.com
