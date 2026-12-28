# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit

## Resumen

Agent-Venus-35BA3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, desarrollado por el Venus Team de Ant Group (inclusionAI) como un ajuste fino completo de Qwen4-35B-A3B. Esta orientado a tareas de agente: uso de herramientas, manejo de ficheros, navegadores y aplicaciones de escritorio, con entrada de texto e imagen. Su relevancia radica en que combina un coste de inferencia bajo (3B activos) con capacidades de computer use y tool calling cercanas al estado del arte.

La ficha describe la variante `netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit`, una cuantizacion de 6 bits en formato MLX para Apple Silicon, publicada por NetProjects el 27 de diciembre de 2026. Mantiene las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) en 8 bits y los expertos enrutados en 6 bits, con una matriz de importancia propia recogida sobre el modelo original. El repositorio ocupa 48,7 GB e incluye texto, imagen, tool calling y la cabeza MTP.

El modelo resulta especialmente interesante para desarrolladores que trabajen en Mac con chip Apple Silicon y necesiten un agente multimodas local sin depender de APIs externas, dado que la variante 6 bits conserva el 91,8 % de acuerdo top-1 con el modelo BF16 original en texto y codigo y el 97,1 % en respuestas de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4, con atencion lineal, expertos compartidos, hyper-connections y cabeza MTP) |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits MLX (expertos enrutados y tabla n-gram en 6 bits; rutas siempre activas en 8 bits); otras variantes LayerFit MLX en 2.5, 3, 4, 5 y 8 bits y GGUF |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); variante GGUF disponible por separado |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 3B activos por token. La arquitectura Qwen4 incorpora atencion lineal junto con atencion estandar, expertos compartidos, hyper-connections y una cabeza de prediccion multi-token (MTP) que permite decodificacion especulativa. Agent-Venus-35BA3B es un ajuste fino completo (full fine-tune) de Qwen4-35B-A3B realizado por el Venus Team de Ant Group, orientado a agentes con herramientas, ficheros, navegadores y aplicaciones de escritorio. No hay datos disponibles sobre el numero de tokens ni la composicion del dataset de entrenamiento, ni sobre si se uso RLHF o DPO.

La variante publicada por NetProjects aplica la receta LayerFit de cuantizacion a 6 bits: las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) permanecen en 8 bits, los expertos enrutados se cuantizan a 6 bits y la tabla n-gram de 17,9 GB tambien se cuantiza a 6 bits y puede mapearse en memoria. El redondeo emplea una matriz de importancia recogida sobre Agent-Venus-35BA3B. Respecto a los pesos BF16 originales con los mismos token ids, el acuerdo top-1 es del 91,8 % en texto y codigo (24 ventanas, 7.488 posiciones) y del 97,1 % en respuestas de chat (12 prompts, 451 posiciones), con una KL media (top-64) de 0,033 y 0,028 respectivamente. En GSM8K acerto 49 de 50 preguntas con el pensamiento desactivado y muestreo greedy.

## Capacidades

- Generacion de texto en ingles y chino.
- Entrada de imagen junto con texto (pipeline image-text-to-text).
- Tool calling y function calling estructurado.
- Razonamiento de agente multietapa y uso de herramientas con persistencia de resultados.
- Computer use: interaccion con escritorio mediante las 19 herramientas especificas de Agent-Venus (definidas en su repositorio) y la habilidad CUA.
- Modo de pensamiento con niveles de esfuerzo (`low`, `high`, `xhigh`), con `xhigh` como valor por defecto del modelo.
- Razonamiento matematico y generacion de codigo.
- Cabeza MTP para decodificacion especulativa incluida en el paquete.

## Casos de uso

- Automatizacion de escritorio en macOS: usando las 19 herramientas de escritorio de Agent-Venus y la habilidad CUA, el modelo puede ejecutar flujos sobre aplicaciones nativas en un Mac con Apple Silicon sin salir del entorno local.
- Agentes de navegacion web con control de interfaz: permite combinar entrada visual y texto para interpretar pantallas y emitir acciones, adecuado para tareas de relleno de formularios o extraccion de datos guiados.
- Asistentes de edicion de ficheros y terminal: con soporte de tool calling y razonamiento multietapa, se puede integrar en pipelines que lean, editen y validen codigo en proyectos locales.
- Automatizacion MCP: el modelo esta afinado para entornos MCP (85,7 en MCP-Atlas segun el publicador) y puede servir como backend de agentes que orquestan multiples servidores de herramientas en flujos de trabajo internos.
- Analisis multimodal de documentacion tecnica: al aceptar imagen y texto en la misma solicitud, puede revisar capturas de pantalla, diagramas o interfaces junto con documentacion escrita para generar resumenes o diagnosticos.
- Entornos offline y con requisitos de privacidad: al ejecutarse localmente en Apple Silicon en formato MLX, permite procesar informacion sensible sin enviar datos a APIs externas, algo critico para sectores regulados.
- Prototipado rapido en Mac de agentes de codigo y terminal: la ventana de cuantizacion a 6 bits con 48,7 GB de repo y opciones de offload en oMLX permite probar agentes en equipos con memoria unificada reducida frente a la version BF16.

## Benchmarks y rendimiento

Cifras publicadas por el Venus Team para el modelo original completo (Agent-Venus-35BA3B frente a Qwen4-35B-A3B), no medidas sobre esta variante cuantizada:

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (computer use) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (tools) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual (media de 10 benchmarks) | 81,6 | 77,7 |

Metricas de fidelidad de la cuantizacion 6 bits frente a los pesos BF16 originales, con los mismos token ids:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 91,8 % | 0,033 |
| Respuestas de chat (12 prompts) | 451 | 97,1 % | 0,028 |

GSM8K en esta variante 6 bits: 49 de 50 aciertos con pensamiento desactivado y muestreo greedy.

## Requisitos de hardware

- El repositorio completo ocupa 48,7 GB, por lo que la memoria efectiva necesaria depende del mapeo en memoria de la tabla n-gram de 17,9 GB y de los parametros de cuantizacion; no se proporciona una cifra exacta de VRAM/RAM unificada minima.
- Plataforma objetivo: Apple Silicon con biblioteca MLX. No es un modelo utilizable en GPU NVIDIA/AMD sin reconvertir a otro formato (existe una variante GGUF del mismo autor para llama.cpp).
- Opciones de despliegue: servidor oMLX (probado con la version 0.8.7 usando el runtime Qwen4 de la instalacion Homebrew) y ejecutor offline `run_qwen4.py` incluido en el repo.
- Para Macs con menos memoria unificada, oMLX ofrece las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`, descritas en la guia de ejecucion Qwen4 del autor.
- Dependencias asociadas al ejecutor offline: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput no estan disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Agent-Venus-35BA3B (original) | 35B | 3B | no disponible | Apache 2.0 | BF16 | Modelo base multimodal de agente |
| Agent-Venus-35BA3B LayerFit MLX 6bit (este) | 35B | 3B | no disponible | Apache 2.0 | MLX safetensors | 48,7 GB; rutas activas 8 bits, expertos 6 bits |
| Agent-Venus-35BA3B LayerFit MLX 4bit | 35B | 3B | no disponible | Apache 2.0 | MLX safetensors | Misma receta LayerFit a 4 bits |
| Agent-Venus-35BA3B LayerFit MLX 8bit | 35B | 3B | no disponible | Apache 2.0 | MLX safetensors | Misma receta LayerFit a 8 bits |
| Agent-Venus-35BA3B GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF | Pensado para llama.cpp, con fichero de imagen |
| Qwen4-35B-A3B LayerFit MLX 6bit | 35B | 3B | no disponible | Apache 2.0 | MLX safetensors | Modelo base sin el ajuste fino de agente |
| Qwen4-35B-A3B (original) | 35B | 3B | no disponible | Apache 2.0 | no disponible | Puntuaciones inferiores en agenticos segun el publicador |

## Limitaciones y advertencias

- Las puntuaciones de benchmarks corresponden al modelo original completo publicado por el Venus Team, no a esta variante cuantizada a 6 bits; parte de la degradacion se refleja en los datos de acuerdo top-1 y KL respecto a BF16.
- El redondeo a 6 bits puede alterar ligeramente el comportamiento en tareas sensibles al formato, en particular en tool calling estructurado; se recomienda validar con pruebas propias antes de usar en produccion.
- Idiomas: solo se declaran ingles y chino. El rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no esta disponible en la informacion proporcionada.
- El modelo esta disenado para computer use con las 19 herramientas especificas de Agent-Venus y la habilidad CUA; segun el publicador, las acciones GUI por defecto de Qwen4 pueden funcionar peor con este modelo, por lo que conviene respetar el contrato de herramientas recomendado.
- Riesgo de alucinacion y sesgos: no se publican evaluaciones especificas de sesgo ni de alucinacion en esta ficha; el publicador si reporta 81,6 de media en 10 benchmarks de seguridad conductual, inferior al maximo posible.
- Licencia Apache 2.0 con permitida reutilizacion comercial, pero atribuir a sus autores: Agent-Venus-35BA3B pertenece al Venus Team de Ant Group, Qwen4 al equipo de Qwen, y la cuantizacion a NetProjects; no afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo Qwen.
- Restricciones practicas de despliegue: el paquete MLX solo funciona en Apple Silicon con oMLX o el ejecutor incluido; el paso a otros entornos requiere la variante GGUF o reconvertir a otro formato.
- El estructurador `xgrammar` se esta usando para tool calling; en produccion conviene fijar las versiones de dependencias indicadas por el autor.

## Enlaces

- [Ficha en Hugging Face de esta variante](https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit)
- [Modelo base Agent-Venus-35BA3B](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B)
- [Pagina de evaluacion del modelo base](https://huggingface.co/inclusionAI/Agent-Venus-35BA3B#evaluation)
- [Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Repositorio LayerFit](https://github.com/internet-projects/layerfit)
- [Repositorio Agent-Venus (definiciones de herramientas)](https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json)
- [Habilidad CUA de Agent-Venus](https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md)
- [Servidor oMLX](https://github.com/jundot/omlx)
- [Guia de ejecucion Qwen4](https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md)
- Variantes LayerFit MLX: [4 bits](https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit), [3 bits](https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit), [2.5 bits](https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit), [5 bits](https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit), [8 bits](https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit)
- [Variante GGUF del mismo autor](https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF)
- [Qwen4-35B-A3B LayerFit MLX 6bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit)
- [Sitio de NetProjects](https://netprojects.com)
