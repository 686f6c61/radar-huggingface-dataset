# netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit

## Resumen

Agent-Venus-35BA3B LayerFit MLX 8-bit es una cuantizacion a 8 bits en formato MLX del modelo Agent-Venus-35BA3B, desarrollado por el Venus Team de Ant Group (inclusionAI) y publicado por NetProjects (Paris Michalas). El modelo original es un ajuste fino completo de Qwen4-35B-A3B orientado al trabajo con agentes: herramientas, ficheros, navegadores y aplicaciones de escritorio, con capacidad de entrada de texto e imagen. Es un modelo de mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token.

Esta build esta pensada para Apple Silicon y se distribuye con el runtime Qwen4 de la instalacion de Homebrew de oMLX (probada con oMLX 0.8.7), o mediante el ejecutor offline incluido `run_qwen4.py`. El repositorio ocupa 62,1 GB y mantiene las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hiperconexiones) en 8 bits, ademas de los expertos enrutados; la tabla de n-gramas de 23,0 GB tambien esta a 8 bits y puede mapearse en memoria.

Su relevancia radica en el salto declarado por el editor original en tareas de uso de ordenador: 83,1 frente a 61,2 en OSWorld-Verified respecto al modelo base Qwen4-35B-A3B, con 64,3 de media en 20 benchmarks de capacidad frente a 57,3. La cuantizacion busca conservar ese rendimiento en equipos Mac, con una fidelidad declarada del 92,2 % de coincidencia top-1 en texto y codigo plano y 96,2 % en respuestas de chat respecto a los pesos BF16 originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atencion lineal, hiperconexiones y cabeza MTP; entrada image-text-to-text |
| Parametros totales | 35B (etiqueta del modelo; recuento sin verificar) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); existen builds 2,5, 3, 4, 5 y 6 bits y GGUF del mismo autor |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (libreria mlx); repositorio de 62,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Agent-Venus-35BA3B, un ajuste fino completo de Qwen/Qwen4-35B-A3B realizado por el Venus Team de Ant Group. La arquitectura es de mezcla de expertos con 35B parametros totales y 3B activos por token, e incluye rutas de atencion lineal y hiperconexiones, ademas de una cabeza MTP (multi-token prediction) que esta incluida en esta build junto con la entrada de imagen, el texto y el soporte de tool calling. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

La cuantizacion la realiza NetProjects con la receta LayerFit y una matriz de importancia recogida sobre el propio Agent-Venus-35BA3B. Las rutas siempre activas y los expertos enrutados se mantienen a 8 bits. Frente a los pesos BF16 originales, con los mismos token ids, se declaran 7.488 posiciones evaluadas en 24 ventanas de texto y codigo con 92,2 % de coincidencia top-1 y KL media (top-64) de 0,029, y 451 posiciones en 12 prompts de chat con 96,2 % de coincidencia top-1 y KL media de 0,022. En 50 preguntas GSM8K con modo de razonamiento desactivado y muestreo voraz se obtienen 48 aciertos.

## Capacidades

- Generacion de texto y respuesta conversacional, con plantilla de chat y niveles de esfuerzo de razonamiento configurables (`low`, `high`, `xhigh`; el valor por defecto del modelo es `xhigh`).
- Entrada de imagen y texto (pipeline image-text-to-text).
- Tool calling y uso de resultados de herramientas, verificado en esta build junto con generacion de texto y una pregunta sobre imagen.
- Uso de ordenador: el editor recomienda proporcionar las 19 herramientas de escritorio propias de Agent-Venus con cada peticion (definiciones en `codebook/osworld-verified/tools.json` y skill CUA en `skills/agent-venus-cua/SKILL.md`).
- Operacion sobre ficheros, navegadores y aplicaciones de escritorio, segun la descripcion del modelo base.
- Capacidad multimodal en dos idiomas: ingles y chino.
- Cabeza MTP incluida en la build.
- Ejecucion offline con verificacion de integridad del paquete y compatibilidad con el servidor oMLX.

## Casos de uso

- Automatizacion de escritorio en Mac: servir el modelo con oMLX y enviar las 19 herramientas de Agent-Venus en cada peticion para que el modelo ejecute acciones sobre aplicaciones y ventanas; es el escenario para el que fue ajustado, con 83,1 en OSWorld-Verified segun el editor original.
- Asistentes de terminal y operaciones con ficheros: el modelo obtiene 86,7 en Terminal-Bench 2.1 y 69,9 en SkillsBench, por lo que encaja en flujos de creacion y modificacion de ficheros, ejecucion de comandos y tareas multietapa de shell.
- Orquestacion de herramientas MCP: con 85,7 en MCP-Atlas, puede actuar como planificador que invoca herramientas externas encadenadas y consume sus resultados en pipelines de agentes.
- Revision de capturas de pantalla y documentos: al aceptar imagen y texto, sirve para responder preguntas sobre capturas de interfaz o imagenes adjuntas en un asistente local.
- Prototipado de agentes en local para desarrolladores con Apple Silicon: el paquete incluye un ejecutor offline (`run_qwen4.py`) y funciona sin red, lo que facilita pruebas reproducibles de tool calling y razonamiento estructurado.
- Generacion de codigo y resolucion de problemas matematicos con razonamiento controlado: se puede reducir el esfuerzo a `low` para respuestas cortas o mantener `xhigh` para tareas complejas; de referencia, 48 de 50 aciertos en GSM8K con razonamiento desactivado y muestreo voraz.
- Despliegue en Macs de menor memoria: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar capas a disco y expertos Offload, segun la guia de ejecucion de Qwen4 enlazada por el autor.

## Benchmarks y rendimiento

Los datos publicados corresponden al modelo original completo en BF16, no a esta build cuantizada. Los valores son los reportados por el Venus Team.

| Benchmark | Agent-Venus-35BA3B | Qwen4-35B-A3B |
|---|---|---|
| OSWorld-Verified (uso de ordenador) | 83,1 | 61,2 |
| SkillsBench | 69,9 | 58,9 |
| MCP-Atlas (herramientas) | 85,7 | 83,0 |
| Terminal-Bench 2.1 | 86,7 | 85,4 |
| Media de 20 benchmarks de capacidad | 64,3 | 57,3 |
| Seguridad conductual, media de 10 benchmarks | 81,6 | 77,7 |

Fidelidad de esta build frente al BF16 original (mismos token ids):

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 92,2 % | 0,029 |
| Respuestas de chat (12 prompts) | 451 | 96,2 % | 0,022 |

Ademas, 48 de 50 respuestas correctas en 50 preguntas GSM8K con razonamiento desactivado y muestreo voraz, con los mismos ids de token que los ficheros GGUF del autor.

## Requisitos de hardware

- Tamano del repositorio: 62,1 GB en disco; la tabla de n-gramas ocupa 23,0 GB y puede mapearse en memoria.
- Inferencia en Apple Silicon: disenado para Mac con chip de la serie M; la libreria es MLX y el runtime es el Qwen4 de la instalacion de Homebrew de oMLX (probado con oMLX 0.8.7).
- VRAM / memoria unificada estimada: no disponible como cifra oficial; el peso descargado de 62,1 GB exige al menos esa cantidad y margen adicional para el estado de la KV cache y overhead del runtime. El autor no publica una cifra concreta.
- En Macs con menos memoria unificada se recomienda activar `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` en oMLX.
- GPU recomendadas: no disponible para GPU NVIDIA/AMD; el autor solo documenta ejecucion en Apple Silicon.
- Cabe en GPU de consumo: no disponible; la build es exclusiva de MLX y no se documenta su ejecucion en GPU NVIDIA. Existe una version GGUF del mismo modelo para llama.cpp.
- Opciones de despliegue: oMLX (servidor), ejecutor offline incluido `run_qwen4.py`; para otros entornos existe Agent-Venus-35BA3B GGUF para llama.cpp.
- Requisitos del ejecutor offline: Python del libexec de oMLX mas `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`, con `HF_HUB_OFFLINE=1`.
- Ajustes recomendados de muestreo: `temperature=1.0`, `top_p=0.95`, `top_k=20`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark destacado | Licencia | Notas |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B LayerFit MLX 8-bit (esta build) | 35B totales / 3B activos | no disponible | Fidelidad 92,2 % top-1 frente a BF16; 48/50 en GSM8K | Apache 2.0 | Solo Apple Silicon y runtime oMLX |
| Agent-Venus-35BA3B (original, BF16) | 35B totales / 3B activos | no disponible | OSWorld-Verified 83,1; MCP-Atlas 85,7 | Apache 2.0 | Referencia completa sin cuantizar |
| Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | OSWorld-Verified 61,2; MCP-Atlas 83,0 | no disponible en la informacion proporcionada | Modelo base del ajuste fino |
| Agent-Venus-35BA3B LayerFit MLX 4-bit / 3-bit / 2,5-bit | 35B totales / 3B activos | no disponible | no disponible en la informacion proporcionada | Apache 2.0 | Misma receta LayerFit; menor huella de memoria |
| Agent-Venus-35BA3B GGUF | 35B totales / 3B activos | no disponible | 48/50 en GSM8K (referencia del autor) | Apache 2.0 | Para llama.cpp, incluye imagen |

## Limitaciones y advertencias

- Las cifras de benchmarks del editor original se midieron sobre el modelo completo, no sobre esta build; la fidelidad real en produccion debe validarse en el conjunto de tareas propio.
- El paquete esta atado a Apple Silicon y al runtime Qwen4 de oMLX; no se documenta su uso en GPU NVIDIA ni en servidores x86.
- La longitud de contexto no se publica en la informacion disponible; no debe asumirse una ventana concreta.
- Idiomas: solo ingles y chino estan declarados; el rendimiento en castellano no esta documentado.
- Para uso de ordenador, el editor indica que las acciones GUI por defecto de Qwen4 pueden funcionar peor que las herramientas propias de Agent-Venus; es necesario inyectar las 19 definiciones y la skill CUA.
- El modo de razonamiento por defecto es `xhigh`, lo que incrementa la longitud de respuesta; para latencia baja hay que enviar `reasoning_effort: "low"`.
- Existe riesgo de alucinacion y de llamadas a herramientas mal formadas, como en cualquier modelo de agentes; las respuestas de seguridad conductual declaradas son 81,6 de media, no un 100 %.
- Licencia Apache 2.0 con atribucion a Ant Group e inclusionAI como autores del modelo original, Qwen como autores de la base y NetProjects como cuantizador; el autor declara no estar afiliado a Ant Group, inclusionAI, Alibaba Group ni al equipo Qwen.
- Los recuentos de parametros no estan verificados y no deben usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Revision usada del modelo base: b462b7c093d38d35e2fb877cf90a160667fc4a34
- Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Evaluacion del modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B#evaluation
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Runtime oMLX: https://github.com/jundot/omlx
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Herramientas de escritorio (Agent-Venus): https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/osworld-verified/tools.json
- Skill CUA (Agent-Venus): https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Build 4-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-4bit
- Build 3-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-2.5bit
- Build 5-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-5bit
- Build 6-bit: https://huggingface.co/netprojects/Agent-Venus-35BA3B-LayerFit-MLX-6bit
- Build GGUF: https://huggingface.co/netprojects/Agent-Venus-35BA3B-GGUF
- Qwen4-35B-A3B LayerFit MLX 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- NetProjects: https://netprojects.com
