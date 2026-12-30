# Xylolabs/Agent-Venus-35BA3B-MLX-6bit

## Resumen

Agent-Venus-35BA3B-MLX-6bit es una cuantizacion en 6 bits en formato MLX del modelo inclusionAI/Agent-Venus-35BA3B, una familia de modelos MoE multimodales orientados a agentes que trabajan con herramientas, ficheros, navegadores y aplicaciones de escritorio. El modelo original lo desarrolla Venus Team (Ant Group) y esta version cuantizada la publica Xylolabs para ejecucion en Apple Silicon mediante mlx-lm.

El modelo base tiene 35.000 millones de parametros totales y 3.000 millones activos por token, lo que permite inferencia eficiente en hardware de consumo de Apple. El repositorio pesa 46,8 GB en safetensors, incluyendo un drafter MTP de 913 MB para decodificacion especulativa.

Su relevancia actual radica en que combina un MoE de activacion dispersa con entrenamiento especifico para agentes (tool use, uso de navegador, CUA) y una optimizacion explicita del equilibrio entre capacidad y seguridad, un punto critico para despliegues de agentes autonomos en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) multimodal, familia Qwen4 (tag qwen4_moe) |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX (esta release); el autor ofrece tambien 4-bit y 3-bit en MLX |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-lm) |
| Tamano del repositorio | 46,8 GB (incluye drafter MTP de 913 MB) |
| Proposito declarado | text-generation, agent, tool-use, conversational |
| Modelo base | inclusionAI/Agent-Venus-35BA3B |
| Region | US |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal de la familia Qwen4 (el modelo base figura como Qwen4-35B-A3B). Con 35.000 millones de parametros totales y 3.000 millones activos por token, la familia emplea activacion dispersa para reducir el coste computacional por token manteniendo la capacidad representacional de un modelo de 35B. El paquete incluye un drafter MTP (multi-token prediction) de 913 MB, lo que sugiere soporte para decodificacion especulativa en el pipeline de mlx-lm. Los detalles exactos de dimensiones, numero de expertos, top-k y ventana de contexto no aparecen en la informacion proporcionada.

El entrenamiento de la familia Agent-Venus se describe como orientado a agentes: tareas con herramientas, ficheros, navegadores y aplicaciones de escritorio, con enfasis en completar tareas de forma eficiente respetando el alcance de la peticion del usuario. La model card enuncia el objetivo de "avanzar en la frontera capacidad-seguridad" y menciona evaluaciones separadas de capacidad, seguridad y eficiencia. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO.

La cuantizacion de Xylolabs aplica peso de 6 bits sobre los pesos BF16 originales. El autor reporta una divergencia KL media de 0,0984 frente a BF16 y una tasa de coincidencia top-1 del 91,04 % sobre 218 textos repartidos en seis grupos de igual peso.

## Capacidades

- Generacion de texto conversacional y razonamiento en ingles y chino.
- Uso de herramientas (tool calling / function calling) y ejecucion de tareas en varios pasos como agente.
- Interaccion con ficheros, navegadores y aplicaciones de escritorio (agentica de tipo computer use); la familia incluye un CUA Skill con comprobaciones de herramientas de escritorio y una demo de clic en macOS.
- Capacidad multimodal segun la descripcion de la familia (multimodal MoE agents); no se detallan las modalidades concretas soportadas en la informacion disponible.
- Decodificacion especulativa mediante el drafter MTP incluido (913 MB).
- La cuantizacion 6-bit conserva el 91,04 % de coincidencia top-1 con la distribucion BF16, con una KL media de 0,0984.

## Casos de uso

- Automatizacion de tareas de escritorio en macOS: el modelo puede actuar como agente CUA para hacer clic, navegar por interfaces y ejecutar acciones, apoyandose en la CUA Skill y la demo de clic publicada por el equipo.
- Agentes de navegador para investigacion y extraccion de datos: la familia esta entrenada para operar con navegadores; un desarrollador puede orquestar llamadas de tool calling para abrir paginas, leer contenido y consolidar resultados en flujos multi-paso.
- Asistentes de edicion de ficheros y refactorizacion asistida: el modelo puede leer y modificar ficheros dentro de un workspace coordinado por herramientas externas, algo que la model card original evalua con Workspace-Bench-Lite (split en ingles).
- Atencion al cliente y asistentes conversacionales bilingues (en/zh): su naturaleza conversacional y su licencia Apache 2.0 permiten desplegar agentes de soporte en produccion sin restricciones comerciales, aunque la longitud de contexto no esta documentada en la informacion disponible.
- Prototipado rapido de agentes en portatiles Apple Silicon: al estar cuantizado en 6-bit y en formato MLX, puede ejecutarse localmente con mlx-lm sin GPU dedicada, util para desarrolladores que prueban pipelines de agentes antes de escalar.
- Evaluacion de trade-offs de cuantizacion: el repositorio publica comparativas de 3-bit, 4-bit y 6-bit con KL y coincidencia top-1, lo que permite elegir el nivel de cuantizacion segun presupuesto de memoria y tolerancia de fidelidad.

## Benchmarks y rendimiento

La model card de esta cuantizacion no publica resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos disponibles son la fidelidad frente a BF16:

| Variante | Tamano (GB) | KL media | Coincidencia top-1 |
|---|---:|---:|---:|
| Xylolabs MLX 6-bit | 46,75 | 0,0984 | 91,04 % |
| Xylolabs MLX 4-bit | 35,73 | 0,1331 | 89,19 % |
| Xylolabs MLX 3-bit | 28,67 | 0,2249 | 85,50 % |

Los resultados cubren 218 textos con seis grupos de igual peso. Para detalle por grupo, preguntas cortas y configuracion de pruebas, el autor remite a BENCHMARKS.md y accuracy-by-size.csv. No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia: la cuantizacion pesa 46,8 GB en safetensors (incluido el drafter MTP de 913 MB). En Apple Silicon necesita al menos 64 GB de memoria unificada para cargar los pesos con holgura minima; 96 GB o 128 GB es recomendable para contexto y KV cache.
- GPU recomendadas: hardware Apple Silicon (series M, con memoria unificada). No es un formato compatible de forma nativa con CUDA, por lo que en GPUs NVIDIA la cuantizacion MLX no aplica.
- Cabe en GPU de consumo: si, siempre que sea Apple Silicon con 64 GB o mas de memoria unificada. No esta pensada para GPUs consumer NVIDIA en este formato.
- Opciones de despliegue: mlx-lm (requiere el soporte Qwen4 del PR 2140 de mlx-lm, en la revision usada en las pruebas); instalacion indicada: `pip install -U mlx 'git+https://github.com/ml-explore/mlx-lm.git@7b35ab57159442082a64f0a8282ea61b4940cd17'` y ejecucion con `mlx_lm.generate`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B (MLX 6-bit) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors MLX | Cuantizacion 6-bit de Xylolabs; KL 0,0984 y top-1 91,04 % frente a BF16 |
| Agent-Venus-35BA3B (base BF16) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original de inclusionAI; referencia de calidad |
| Agent-Venus-125BA6B | 125B totales / 6B activos | no disponible | Apache 2.0 | datos no disponibles | Hermano mayor de la familia; la model card indica que lidera 17 de 20 benchmarks de capacidad |
| Agent-Venus-35BA3B (MLX 4-bit) | 35B totales / 3B activos | no disponible | Apache 2.0 | safetensors MLX | 35,73 GB; menor huella de memoria a costa de KL 0,1331 |

Las alternativas de otros fabricantes de la misma categoria no aparecen en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- Idiomas: el modelo declara soporte solo para ingles y chino (en, zh); el rendimiento en castellano no esta documentado y no debe asumirse.
- Longitud de contexto no disponible: es un dato clave para dimensionar aplicaciones conversacionales y de agentes que operen con documentos o sesiones largas.
- La cuantizacion introduce divergencia frente a BF16: KL media 0,0984 y coincidencia top-1 del 91,04 %, lo que implica que alrededor de un 9 % de decisiones de siguiente token difieren del modelo de referencia. En tareas agenticas con llamadas a herramientas, esto puede traducirse en errores de formato o seleccion de herramientas.
- Requiere un fork especifico de mlx-lm (PR 2140) para soportar Qwen4; no funciona con una instalacion estandar de mlx-lm sin ese soporte.
- Formato MLX: atado al ecosistema Apple Silicon; no es directamente desplegable con vLLM, TGI, llama.cpp o similares.
- La model card original referencia un CUA Skill con acciones de escritorio, lo que implica riesgos operativos reales al ejecutar acciones sobre el sistema del usuario; el diseno de seguridad y los controles de permisos dependen de la orquestacion externa.
- Riesgo de alucinacion: no hay tasas publicadas en la informacion disponible; como en cualquier agente que invoca herramientas, se recomienda validacion de argumentos y limites de permisos.
- Licencia Apache 2.0: uso comercial permitido con las obligaciones habituales de notificacion y atribucion (ver LICENSE y NOTICE del repositorio).
- Metricas de popularidad nulas en el momento de la consulta (0 descargas, 0 likes) y fecha de creacion muy reciente, por lo que no hay evidencia comunitaria de estabilidad en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Hermano mayor: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Variante 4-bit: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-3bit
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clic en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- PR de soporte Qwen4 en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Licencia: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
