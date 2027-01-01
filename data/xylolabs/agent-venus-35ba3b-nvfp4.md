# Xylolabs/Agent-Venus-35BA3B-NVFP4

## Resumen
Agent-Venus-35BA3B-NVFP4 es una version cuantizada en NVFP4 de Agent-Venus-35BA3B, un modelo multimodal de mezcla de expertos (MoE) desarrollado por Venus Team (Ant Group) dentro de la familia inclusionAI. El modelo base esta disenado para tareas agenticas: uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio, con un enfoque explicito en completar tareas de forma eficiente y respetar el alcance de la peticion del usuario. La cuantizacion la publica Xylolabs (commit `b462b7c0`) y se distribuye para inferencia con vLLM.

La arquitectura es un MoE multimodal de tipo imagen-texto-a-texto con 35.000 millones de parametros totales y 3.000 millones activos, construida sobre Qwen4-35B-A3B. El modelo base esta entrenado para agentes con soporte de tool calling, razonamiento multi-paso y entrada de imagenes. Esta version NVFP4 reduce el repositorio a 46,88 GB: los expertos se almacenan en 4 bits, la tabla de n-gramas en FP8 y el resto (incluido el codificador de vision y el drafter MTP) permanece en BF16.

Su relevancia practica es que permite ejecutar un MoE multimodal de 35B activando solo 3B de parametros con un formato de cuantizacion de 4 bits orientado a GPUs Blackwell (W4A4) o a decodificacion W4A16, con una divergencia KL media de 0,1368 en W4A16 y 0,2045 en W4A4 frente al original en BF16, segun las mediciones publicadas por Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal imagen-texto-a-texto, base Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens recomendados en el ejemplo de vLLM (`--max-model-len 32768`); longitud maxima nativa no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos, FP8 en tabla de n-gramas, BF16 en vision encoder y drafter MTP; variantes W4A16 y W4A4 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (46,88 GB), compatible con transformers y vLLM |
| Modelo base | inclusionAI/Agent-Venus-35BA3B |
| Pipeline | image-text-to-text |
| Libreria | transformers |
| vLLM minimo | 0.36.0 |

## Arquitectura y entrenamiento
El modelo base emplea una arquitectura de mezcla de expertos multimodal de tipo transformer, con 35B parametros totales y 3B activos por token, construida sobre Qwen4-35B-A3B. El pipeline `image-text-to-text` indica que acepta imagenes junto con texto y genera texto. La arquitectura concreta de atencion, el numero de expertos, el detalle de la capa de vision y el enrutado no estan disponibles en la informacion proporcionada.

En cuanto al entrenamiento del modelo base, la model card menciona que Agent-Venus es una familia entrenada para completar tareas de forma eficiente y respetar el alcance de la peticion del usuario, con evaluacion en 20 benchmarks repartidos en cuatro dominios (capacidad, seguridad y eficiencia). No se publican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon metodos como RLHF o DPO. La cuantizacion de Xylolabs, por su parte, mantiene el drafter MTP (multi-token prediction) en BF16 y una tabla de n-gramas en FP8, lo que sugiere soporte de decodificacion especulativa o prediccion multi-token en el modelo base.

## Capacidades
- Generacion de texto multimodal: acepta imagenes y texto como entrada (`image-text-to-text`) y devuelve texto.
- Uso de herramientas (tool calling / function calling): soportado explicitamente con el parser `qwen4` de vLLM y `--enable-auto-tool-choice`.
- Razonamiento multi-paso y modo de razonamiento: soporte mediante `--reasoning-parser qwen4`, lo que implica que el modelo puede emitir etiquetas think gestionadas por el parser.
- Comportamiento agentico: disenado para operar con herramientas, ficheros, navegadores y aplicaciones de escritorio; la familia incluye un "CUA Skill" con comprobaciones de herramientas de escritorio y una demo de clic en macOS.
- Multilingue en ingles y chino.
- Razonamiento y codigo: la evaluacion publicada por Xylolabs mide divergencia KL en textos de chat, uso de herramientas, codigo y textos largos, lo que confirma cobertura de codigo.
- Prediccion multi-token: el drafter MTP se conserva en BF16 en la version cuantizada.

## Casos de uso
- Agentes de escritorio (computer use): el modelo se distribuye junto con una skill CUA y soporte de tool calling, por lo que puede controlar raton y teclado en macOS via herramientas y ejecutar flujos de clics y escritura supervisados.
- Automatizacion de navegador: con tool calling y razonamiento multi-paso puede decidir acciones sobre paginas web mediante un ejecutor de herramientas externo en vLLM, manteniendo contexto de hasta 32K tokens.
- Pipelines de CI/CD con agentes de codigo: el modo de razonamiento y el parser `qwen4` permiten separar trazas de pensamiento de la salida final, util en revisiones automatizadas de parches y generacion de codigo con validacion.
- Asistente multimodal de atencion tecnica: entrada de capturas de pantalla y texto para diagnostico, con ventana de 32K tokens y solo 3B parametros activos por token, lo que reduce coste por peticion.
- Agentes de manejo de ficheros y documentos: la familia se presenta para trabajar con ficheros; con tool calling se puede exponer un sistema de lectura/escritura y dejar al modelo planificar lecturas y escrituras.
- Despliegue de bajo coste en Blackwell: la variante W4A4 (4 bits en pesos y activaciones de expertos) aprovecha la aritmetica NVFP4 nativa de las GPU Blackwell y reduce huella frente a BF16, interesante para servir agentes multiusuario.
- Evaluacion de seguridad en agentes: el modelo base se entrena y evalua con una frontera capacidad-seguridad, util para probar politicas de alcance de peticiones antes de pasar a produccion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Lo que publica Xylolabs es divergencia KL frente al original en BF16:

| Variante | Tamano | Chat KL | Tool use KL | Code KL | Textos largos KL | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 46,88 GB | 0,1353 | 0,4071 | 0,0297 | 0,0628 | 0,1368 | 89,0% |
| Xylolabs NVFP4 (W4A4) | 46,88 GB | 0,2102 | 0,5513 | 0,0560 | 0,1013 | 0,2045 | 86,1% |

W4A16 redondea solo los pesos; W4A4 redondea tambien las entradas de los expertos a 4 bits, que es lo que hacen las GPU Blackwell. La media KL cubre estos cuatro tipos de texto, WikiText-2 y texto reservado; los textos de chat y de uso de herramientas se puntuan sobre todos los turnos, incluidos los prompts. La model card remite a `BENCHMARKS.md` para el resto de textos y la configuracion de pruebas. No se incluyen en la informacion disponible las puntuaciones absolutas del modelo base en los 20 benchmarks de capacidad.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 46,88 GB en NVFP4, por lo que se necesita al menos ~48 GB de VRAM para cargar los pesos, mas margen para cache KV y activaciones. Con 32K de contexto conviene contar con 60-80 GB. No se proporciona una estimacion oficial de VRAM ni infiero el tamano real a partir del conteo de parametros.
- GPU recomendadas: las variantes W4A4 estan orientadas a GPU Blackwell (que ejecutan FP4 de forma nativa). Las W4A16 son opciones mas portables en GPU con soporte de NVFP4 en vLLM.
- GPU consumer: no cabe en GPU de 24 GB (RTX 4090) ni en 32 GB por el peso de los pesos; no hay datos sobre versiones GGUF o de menor precision para GPU de consumo.
- Opciones de despliegue: vLLM 0.36.0 o superior con `--trust-remote-code --max-model-len 32768 --reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible; la libreria declarada es transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Agent-Venus-35BA3B-NVFP4 | 35B / 3B | 32K recomendado en vLLM | NVFP4 (W4A16 y W4A4) | Apache 2.0 | Hugging Face, 82 descargas, 1 like |
| inclusionAI/Agent-Venus-35BA3B | 35B / 3B | no disponible | BF16 (original) | Apache 2.0 | Hugging Face |
| inclusionAI/Agent-Venus-125BA6B | 125B / 6B | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B / 3B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Divergencia notable en textos de uso de herramientas: KL de 0,4071 (W4A16) y 0,5513 (W4A4) frente a 0,0297 y 0,0560 en codigo. Es el dominio mas degradado por la cuantizacion y el mas critico para comportamiento agentico.
- La variante W4A4 degrada mas que W4A16 (media KL 0,2045 frente a 0,1368; Top-1 86,1% frente a 89,0%). Solo es recomendable si la GPU ejecuta FP4 de forma nativa.
- Idiomas limitados a ingles y chino; el soporte en castellano no esta garantizado y no se ha evaluado en la informacion disponible.
- Riesgo de alucinacion: no se publican tasas de alucinacion ni evaluaciones especificas; el comportamiento agentico requiere validacion de los resultados de las herramientas.
- Requiere `--trust-remote-code`, lo que implica ejecutar codigo remoto del repositorio.
- La cuantizacion se orienta a vLLM 0.36.0+; versiones anteriores pueden no soportar NVFP4 ni los parsers `qwen4`.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de Ant Group/inclusionAI y conviene revisar `NOTICE`.
- Repositorio reciente (creado el 2026-12-28) con 82 descargas: poca validacion comunitaria en produccion.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-NVFP4
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/agent-venus-35ba3b-nvfp4/
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo hermano: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub: https://github.com/inclusionAI/Agent-Venus/
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Resultados completos: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Demo de clic en macOS: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/references/macos.md#click-demo
- Licencia del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/main/LICENSE
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
