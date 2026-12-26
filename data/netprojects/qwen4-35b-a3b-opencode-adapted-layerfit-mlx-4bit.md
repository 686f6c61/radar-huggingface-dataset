# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit

## Resumen

Este repositorio contiene una cuantizacion de 4 bits en formato MLX del modelo Qwen4-35B-A3B, con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 23 de diciembre de 2026 y el resultado pesa 35,2 GB, sin necesidad de cargar un adaptador separado. El adaptador orienta el modelo al agente de programacion OpenCode en los tres niveles de esfuerzo de razonamiento (`low`, `high` y `xhigh`).

La arquitectura es un MoE de Qwen (tag `qwen4_moe`) con atencion hibrida: el autor menciona que las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections) se mantienen en 8 bits, mientras los expertos enrutados se cuantizan a 4 bits. El build incluye entrada de texto e imagen, tool calling y el cabezal MTP, y su pipeline declarado es `image-text-to-text`.

La relevancia inmediata es que permite ejecutar un 35B-A3B adaptado a un harness de agentes concreto en Apple Silicon sin necesidad de fusionar el adaptador ni de mantener componentes separados. La cuantizacion se mide contra los pesos BF16 fusionados con una concordancia top-1 del 90,4 % en texto y codigo plano y del 94,2 % en respuestas de chat. A la fecha de la ficha cuenta con 76 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`), con atencion y atencion lineal en rutas siempre activas |
| Parametros totales | En el nombre del build consta 35B (NO verificado: se indica mas abajo que el recuento de parametros del Hub no esta verificado) |
| Parametros activos | Nombre del build: A3B (3B activos); dato heredado del nombre, no publicado de forma independiente en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos enrutados y en la tabla n-gram de 12,8 GB; 8 bits en atencion, atencion lineal, expertos compartidos y hyper-connections. Existen variantes LayerFit MLX de 2,5, 3, 4, 5, 6 y 8 bits, y GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX), 35,2 GB |

## Arquitectura y entrenamiento

El modelo es un MoE de la familia Qwen4 combinado con ajuste por adaptadores de bajo rango. Harness Hub entrena el adaptador OpenCode sobre Qwen4-35B-A3B; NetProjects lo fusiona como W + (alpha/r)·B·A en float32 en las 40 proyecciones de atencion que entrena el adaptador, sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con cabezales MTP actualizados). No se dispone de detalles sobre el dataset de preentrenamiento, el numero de tokens, la composicion de los datos ni sobre si hubo RLHF o DPO.

La innovacion tecnica principal de este build es la cuantizacion LayerFit (marca de NetProjects), que asigna mas bits a las capas con mayor sensibilidad medida y menos a las menos sensibles. Las rutas siempre activas se mantienen en 8 bits y solo los expertos enrutados pasan a 4 bits; la tabla n-gram de 12,8 GB tambien se cuantiza a 4 bits y puede mapearse en memoria. El autor mide la fidelidad frente al BF16 fusionado: 90,4 % de concordancia top-1 y KL media 0,043 sobre 7.488 posiciones de texto y codigo, y 94,2 % con KL 0,064 sobre 451 posiciones de 12 prompts de chat. El build conserva el cabezal MTP y soporta entrada multimodal.

## Capacidades

- Generacion de texto y codigo orientada a tareas de agente de programacion.
- Entrada de imagen (pipeline `image-text-to-text`).
- Tool calling y function calling: el autor confirma una llamada estructurada a herramienta y el uso del resultado de la herramienta en las pruebas de validacion.
- Ragazonamiento multinivel: el adaptador cubre los niveles `low`, `high` y `xhigh`.
- Cabezal MTP (multi-token prediction) incluido en los pesos.
- Ejecucion en Apple Silicon mediante MLX y el runtime Qwen4 de oMLX 0.8.5.
- Capacidades multilingues: no disponible.
- No se documentan capacidades de audio ni modo de razonamiento adicionales al margen de los niveles del adaptador.

## Casos de uso

- Agente de programacion en local sobre macOS: el modelo puede atender tareas de OpenCode sin conexion y con pesos ya fusionados, eliminando la necesidad de gestionar el adaptador aparte y usando el runtime de oMLX.
- Refactorizacion de repositorios con tool calling: las llamadas a herramientas y el tratamiento de sus resultados estan validados, de modo que el modelo encaja en un bucle de edicion de archivos y ejecucion de comandos.
- Revision de capturas o diagramas tecnicos: al aceptar imagen y texto, el modelo puede comentar errores de UI o diagramas de arquitectura en un flujo de revision.
- Asistencia en Terminal-Bench y tareas de consola: Harness Hub reporta 30-45 % menos tokens de salida en Terminal-Bench 2.1 con el adaptador (medido sobre el modelo sin cuantizar).
- Despliegue en Macs con memoria limitada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` del runtime permiten descargar partes del modelo a SSD y ejecutar en equipos mas pequenos.
- Prototipado de agentes en pipelines locales: el formato MLX con tabla n-gram mapeable en memoria facilita pruebas sobre texto largo sin separar el modelo de su adaptador.
- Evaluacion rapida de cuantizacion: con concordancia top-1 del 90,4 % en texto y codigo y 94,2 % en chat, sirve de referencia para decidir entre 4 bits y las variantes de 2,5, 3, 5, 6 u 8 bits.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantizacion frente a los pesos BF16 fusionados (mismos token ids en ambos lados):

| Conjunto de prueba | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---:|---:|
| Texto y codigo plano (24 ventanas) | 7.488 | 90,4 % | 0,043 |
| Respuestas de chat (12 prompts) | 451 | 94,2 % | 0,064 |

Datos del adaptador reportados por Harness Hub sobre el modelo sin cuantizar (no medidos por NetProjects sobre este build):

| Benchmark | Reduccion de tokens por intento resuelto | Delta de precision (low / high / xhigh) |
|---|---:|---|
| SWE-bench Pro | 24-34 % | -2,6 / -2,6 / +1,3 puntos |
| Terminal-Bench 2.1 | 30-45 % | -3,0 / -1,4 / +2,4 puntos |

No se han publicado resultados de benchmarks de conocimiento general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Pesos en disco: 35,2 GB segun el tamano del repositorio.
- VRAM/unified memory: no disponible de forma oficial; el autor no publica un minimo, pero ofrece las opciones de descarga a SSD (`qwen4_ple_ssd_offload`) y de expertos (`moe_expert_offload_enabled`) para Macs mas pequenas.
- Plataforma objetivo: Apple Silicon; el build usa la libreria MLX y el runtime Qwen4 de oMLX 0.8.5 instalado via Homebrew.
- GPUs NVIDIA: no soportadas por este build (formato MLX). Para llama.cpp existe la variante GGUF enlazada por el autor.
- Opciones de despliegue: servidor oMLX, o el runner offline incluido `run_qwen4.py` con `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Lugar en la familia | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este build: Qwen4-35B-A3B OpenCode adapted LayerFit MLX 4-bit | Adaptador OpenCode fusionado, MLX | 4 bits (8 bits en rutas activas) | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B OpenCode adapted LayerFit MLX (2,5, 3, 5, 6 y 8 bits) | Misma arquitectura y adaptador | Variable | Apache 2.0 | Hugging Face, MLX |
| Qwen4-35B-A3B OpenCode adapted GGUF | Misma arquitectura y adaptador | GGUF (incluye archivo de imagen) | Apache 2.0 | Hugging Face, llama.cpp |
| Qwen4-35B-A3B pi-adapted y Hermes adapted (LayerFit MLX 4-bit y GGUF) | Adaptadores pi y Hermes en lugar de OpenCode | 4 bits | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | Modelo base sin adaptador | BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion introduce deriva medible: 90,4 % de concordancia top-1 en texto y codigo y 94,2 % en chat, con KL media de 0,043 y 0,064. No es equivalente bit a bit al BF16.
- NetProjects no ha evaluado con benchmarks de rendimiento el build cuantizado; las cifras de SWE-bench Pro y Terminal-Bench 2.1 son del adaptador sobre el modelo sin cuantizar.
- Los tamanos 35B y A3B provienen del nombre y del tag del repositorio; el Hub marca el recuento de parametros sin verificar.
- Idiomas soportados, longitud de contexto, VRAM minima y rendimiento de inferencia no estan documentados.
- Dependencias especificas: se requieren MLX, el runtime Qwen4 de oMLX 0.8.5 y versiones concretas de transformers, xgrammar, torch y torchvision para el runner offline.
- Licencia Apache 2.0 permite uso comercial con las condiciones del propio texto; NetProjects aclara que no esta afiliada a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode.
- LayerFit es marca de NetProjects y la receta de cuantizacion esta publicada en un repositorio de GitHub, pero no se detallan los criterios de sensibilidad aplicados capa por capa.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.

## Enlaces

- Repositorio: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Modelo base (adaptado): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 4-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variantes del mismo adaptador: 2.5-bit https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit, 3-bit https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit, 5-bit https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit, 6-bit https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit, 8-bit https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Otros adaptadores: pi https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit y GGUF https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF; Hermes https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit y GGUF https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- NetProjects: https://netprojects.com
