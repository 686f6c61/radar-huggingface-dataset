# Xylolabs/Agent-Venus-35BA3B-NVFP4

## Resumen

Agent-Venus-35BA3B-NVFP4 es una cuantizacion en NVFP4 del modelo inclusionAI/Agent-Venus-35BA3B, publicado por Xylolabs. El modelo base es un agente multimodal de mezcla de expertos (MoE) desarrollado por Venus Team (Ant Group), orientado a tareas con herramientas, ficheros, navegadores y aplicaciones de escritorio. Este checkpoint cuantizado conserva la arquitectura del original (35B parametros totales, 3B activos, backbone derivado de Qwen4-35B-A3B) y reduce el tamano de los pesos en disco a 46,88 GB para su despliegue con vLLM.

La cuantizacion aplica 4 bits a los expertos y FP8 a la tabla de n-gramas, mientras que el codificador de vision y el borrador MTP permanecen en BF16. Segun los datos del autor, la variante W4A16 con solo pesos redondeados mantiene una KL media de 0,1368 frente al original BF16 (89,0% de coincidencia top-1), lo que la hace especialmente interesante para inferencia de agentes en produccion con requisitos de memoria reducidos.

Su relevancia actual radica en que combina un modelo agentico multimodal con un formato de cuantizacion optimizado para GPUs Blackwell, uniendo soporte de razonamiento, uso de herramientas y entrada de imagen y texto en un despliegue compatible con OpenAI endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, backbone Qwen4 |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (expertos en 4 bits, tabla n-grama en FP8, vision encoder y MTP drafter en BF16) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers / vLLM) |

## Arquitectura y entrenamiento

Se trata de un transformer de mezcla de expertos multimodal con 35B parametros totales y 3B activos por token, procedente de Qwen4-35B-A3B. El pipeline es `image-text-to-text`, por lo que admite entradas conjuntas de imagen y texto. Incorpora un codificador de vision y un borrador MTP (multi-token prediction) para decodificacion especulativa; ambos se mantienen en BF16 en este checkpoint.

La informacion disponible no detalla la composicion del dataset de preentrenamiento, el numero de tokens, ni si se aplicaron RLHF o DPO. La model card del modelo base menciona una orientacion especifica hacia la frontera "capacidad-seguridad" en agentes eficientes y publica una guia de habilidades CUA (computer-use agent skill) para escritorio. La cuantizacion NVFP4 se ha generado con ModelOpt y esta pensada para vLLM 0.36.0 o superior; las metricas de deterioro (KL por chat, herramientas, codigo y textos largos) estan documentadas por el autor.

## Capacidades

- Generacion de texto, razonamiento y tareas agenticas multi-paso.
- Uso de herramientas (tool calling / function calling) con parser dedicado `qwen4` en vLLM.
- Entradas multimodales de imagen y texto (image-text-to-text) mediante codificador de vision en BF16.
- Modo de razonamiento gestionado por `--reasoning-parser qwen4`.
- Agentes de uso de ordenador (CUA Skill) con comprobaciones de herramientas de escritorio y demostracion de clic en macOS.
- Operacion sobre ficheros, navegadores y aplicaciones de escritorio segun el modelo base.
- Soporte multilingue en ingles y chino.
- Decodificacion especulativa mediante borrador MTP.
- Compatibilidad con endpoints OpenAI en vLLM.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con razonamiento y tool calling, llamando a APIs internas para consultar pedidos o abrir tickets.
- Agente de programacion en pipelines CI/CD: con parser de tool calling `qwen4`, puede integrarse en vLLM para invocar comandos, revisar diffs y aplicar correcciones dentro de un flujo automatizado.
- Automatizacion de escritorio con CUA: la skill oficial incluye comprobaciones de herramientas y una demo de clic en macOS, util para agentes que interactuan con interfaces graficas.
- Asistente multimodal sobre capturas: al aceptar image-text-to-text, puede interpretar pantallazos y responder preguntas o ejecutar acciones contextuales.
- Trabajo con ficheros y navegadores: agentes que leen documentos, resumen o transforman contenido y luego aplican acciones sobre el sistema.
- Despliegue economico en GPU Blackwell: la cuantizacion NVFP4 reduce los pesos a 46,88 GB, permitiendo servir el modelo 35B MoE con 3B activos en un unico nodo de gama alta.
- Evaluacion comparativa de agentes: util para investigadores que quieran reproducir el modelo base con menor requisito de memoria manteniendo un delta de KL medido.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al original BF16 (KL menor es mejor; Top-1 = coincidencia del siguiente token):

| Cuantizacion | Tamano | Chat KL | Tool use KL | Code KL | Long texts KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 46,88 GB | 0,1353 | 0,4071 | 0,0297 | 0,0628 | 0,1368 | 89,0% |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,2102 | 0,5513 | 0,0560 | 0,1013 | 0,2045 | 86,1% |

W4A16 redondea solo los pesos; W4A4 tambien cuantiza las entradas de los expertos a 4 bits, comportamiento nativo de GPUs Blackwell.

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) en la informacion proporcionada para este checkpoint cuantizado; la model card del modelo base remite a `BENCHMARKS.md` del repositorio original para el resto de textos y el setup de pruebas.

## Requisitos de hardware

- Peso en disco del checkpoint: 46,88 GB, por lo que la VRAM real de inferencia sera algo superior al anadir KV cache y buffers.
- GPU recomendadas: GPUs Blackwell con soporte nativo FP4 para aprovechar W4A4; en otras arquitecturas se emplearia W4A16 (solo pesos en 4 bits).
- No cabe en GPUs de consumo tipo RTX 4090 (24 GB) en su configuracion completa; requeriria multipla GPU o un nodo con al menos dos aceleradores de gran memoria.
- Despliegue recomendado con vLLM 0.36.0 o superior: `vllm serve Xylolabs/Agent-Venus-35BA3B-NVFP4 --trust-remote-code --max-model-len 32768 --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`.
- Otros motores (llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible; el formato NVFP4 esta orientado a vLLM.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Base | Parametros totales / activos | Contexto | Cuantizacion / tamano | Licencia |
|---|---|---|---|---|---|
| Xylolabs Agent-Venus-35BA3B-NVFP4 | Qwen4-35B-A3B | 35B / 3B | no disponible | NVFP4, 46,88 GB | Apache 2.0 |
| inclusionAI Agent-Venus-35BA3B | Qwen4-35B-A3B | 35B / 3B | no disponible | BF16 original | Apache 2.0 |
| inclusionAI Agent-Venus-125BA6B | Qwen3.8-Flash-Next | 125B / 6B | no disponible | no disponible | Apache 2.0 |

La comparacion se limita a la propia familia Agent-Venus por falta de datos sobre alternativas externas en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no documentado en la model card; al tratarse de un agente, conviene validar salidas antes de ejecutar acciones sobre ficheros o escritorio.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta verificado.
- Cualquier uso en GPUs no Blackwell obliga a la variante W4A16 (solo pesos en 4 bits); W4A4 solo es aplicable en Blackwell.
- Licencia Apache 2.0: permite uso comercial siempre que se cumpla con LICENSE y NOTICE del repositorio.
- Contexto: la ventana real no se especifica; el ejemplo de despliegue fija `--max-model-len 32768`, por lo que no se recomienda asumir ventanas mayores.
- Requiere vLLM 0.36.0 o superior y `--trust-remote-code`, lo que implica ejecucion de codigo remoto en el entorno de inferencia.

## Enlaces

- Modelo cuantizado: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo hermano 125BA6B: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub: https://github.com/inclusionAI/Agent-Venus/
- Technical Report (arXiv): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Agent-Venus CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- BENCHMARKS.md del checkout cuantizado: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-NVFP4/blob/main/BENCHMARKS.md
