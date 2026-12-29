# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit es una cuantizacion de 3 bits en formato MLX del modelo Qwen4 35B A3B (arquitectura MoE) con el adaptador OpenCode de Harness Hub ya fusionado en los pesos. Lo distribuye NetProjects y esta pensado para ejecutarse en Apple Silicon, sin necesidad de cargar un adaptador externo. El paquete ocupa 30,9 GB en el repositorio.

El adaptador OpenCode ajusta el modelo base para actuar como motor detras del agente de programacion OpenCode en todos los niveles de esfuerzo de razonamiento (low, high y xhigh). Segun Harness Hub, en el modelo sin cuantizar el adaptador reduce entre un 24 y un 34 % los tokens de salida por intento resuelto en SWE-bench Pro (con un cambio de precision de -2,6 / -2,6 / +1,3 puntos) y entre un 30 y un 45 % en Terminal-Bench 2.1 (-3,0 / -1,4 / +2,4 puntos). Es relevante porque permite desplegar un agente de codigo con capacidad multimodal y tool calling en equipos Mac con memoria unificada, mediante una receta de cuantizacion por capas sensible a la precision.

La cuantizacion LayerFit asigna 8 bits a las rutas siempre activas (expertos compartidos e hyper-connections), entre 4 y 8 bits por capa a la atencion y atencion lineal, y 3 bits a los expertos enrutados. La tabla n-gram de 12,8 GB se almacena a 4 bits y puede mapearse en memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo Qwen4 (transformer con atencion lineal y head MTP); cuantizada con LayerFit, formato MLX |
| Parametros totales | 35B (segun la nomenclatura del modelo base; no verificado) |
| Parametros activos | 3B (segun la nomenclatura del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (experto enrutado), 4-8 bits (atencion y atencion lineal), 8 bits (expertos compartidos e hyper-connections), 4 bits (tabla n-gram de 12,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors MLX (libreria mlx); tamano del repo: 30,9 GB |

## Arquitectura y entrenamiento

Modelo base Qwen4 35B A3B con arquitectura de mezcla de expertos (MoE) que incorpora atencion lineal, hyper-connections, expertos compartidos y una head MTP (multi-token prediction). Sobre este modelo base se fusionó el adaptador OpenCode de Harness Hub (revision 2061455f) aplicado a las 40 proyecciones de atencion, mediante W + (alpha/r)·B·A en float32, sobre los pesos BF16 de Qwen4 (revision e45bb952, con pesos MTP actualizados).

El adaptador fue ajustado por Harness Hub para que el modelo funcione como motor de OpenCode a distintos niveles de esfuerzo de razonamiento. Los datos de entrenamiento y la composicion del dataset no estan disponibles en la informacion proporcionada. La cuantizacion LayerFit no reentrena: selecciona la precision por capa segun la sensibilidad medida. Respecto al modelo BF16 fusionado, la ficha reporta una concordancia top-1 del 85,5 % y una KL media (top-64) de 0,102 en texto y codigo (24 ventanas, 7.488 posiciones), y del 89,6 % con KL 0,140 en respuestas de chat (12 prompts, 451 posiciones).

## Capacidades

- Generacion de texto y codigo para tareas de programacion.
- Entrada de imagen (pipeline image-text-to-text), con soporte de preguntas sobre imagenes.
- Tool calling y function calling estructurado; el paquete soporta structured tool calls y el uso del resultado de la herramienta.
- Uso como agente de programacion dentro de OpenCode en los niveles de esfuerzo low, high y xhigh.
- Razonamiento de varios pasos orientado a tareas de ingenieria (resolucion de issues y terminal).
- Head MTP incluida en los pesos.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion en escritorio Mac: ejecutar OpenCode con el modelo como motor local, sin conectar a una API externa, aprovechando el adaptador ya fusionado y el soporte de tool calling.
- Automatizacion de resolucion de issues en repositorios: el adaptador optimiza la reduccion de tokens de salida por intento resuelto en SWE-bench Pro, lo que reduce coste y latencia por tarea.
- Asistencia en terminal (CLI agents): usa el modelo para interpretar comandos y encadenar pasos, con los datos reportados para Terminal-Bench 2.1 como referencia.
- Revision de codigo con capturas o diagramas: la entrada de imagen permite analizar pantallazos de errores o diagramas junto al texto.
- Prototipado en equipos con memoria unificada limitada: las opciones de offload de oMLX (`qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`) permiten ejecutarlo en Macs mas pequenos.
- Integracion en pipelines de herramientas estructuradas: el tool calling verificado en el paquete permite encadenar llamadas a herramientas y procesar sus resultados.
- Evaluacion y comparativa de cuantizaciones: las mismas fuentes ofrecen builds de 2,5, 4, 5, 6 y 8 bits y GGUF, utiles para medir el equilibrio precision-memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del build cuantizado en la informacion disponible. La ficha recoge las cifras del adaptador medidas por Harness Hub sobre el modelo sin cuantizar bajo OpenCode:

| Benchmark | Metrica | low | high | xhigh |
|---|---|---|---|---|
| SWE-bench Pro | Reduccion de tokens de salida por intento resuelto | 24-34 % | 24-34 % | 24-34 % |
| SWE-bench Pro | Cambio de precision (puntos) | -2,6 | -2,6 | +1,3 |
| Terminal-Bench 2.1 | Reduccion de tokens de salida | 30-45 % | 30-45 % | 30-45 % |
| Terminal-Bench 2.1 | Cambio de precision (puntos) | -3,0 | -1,4 | +2,4 |

| Prueba de fidelidad (frente a BF16 fusionado) | Posiciones | Concordancia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 85,5 % | 0,102 |
| Respuestas de chat (12 prompts) | 451 | 89,6 % | 0,140 |

## Requisitos de hardware

- Pensado exclusivamente para Apple Silicon (formato MLX); no se indican VTIR para cuantizacion en otras plataformas.
- Tamano del repositorio: 30,9 GB; la tabla n-gram de 12,8 GB puede mapearse en memoria, lo que reduce la memoria unificada necesaria.
- Entorno verificado: runtime Qwen4 de oMLX 0.8.5 instalado via Homebrew, con `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Para Macs mas pequenos: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` permiten descargar parte del modelo a SSD o fuera de la GPU.
- Opciones de despliegue: oMLX o el runner offline incluido `run_qwen4.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Precision | Tamano | Licencia | Notas |
|---|---|---|---|---|
| Este build (LayerFit MLX 3-bit) | Mixta: 3 bits expertos enrutados, 4-8 bits atencion, 8 bits rutas activas, 4 bits tabla n-gram | 30,9 GB | Apache 2.0 | Adaptador OpenCode fusionado; fidelidad 85,5 % top-1 en texto/codigo |
| OpenCode adapted LayerFit MLX 2.5-bit | 2,5 bits expertos enrutados (segun el nombre del build) | no disponible | Apache 2.0 | Mismo adaptador; menor huella a costa de mas perdida de precision |
| OpenCode adapted LayerFit MLX 4/5/6/8-bit | 4, 5, 6 y 8 bits | no disponible | Apache 2.0 | Mismo adaptador; progresivamente mayor calidad y tamano |
| OpenCode adapted GGUF | Cuantizacion GGUF | no disponible | Apache 2.0 | Para llama.cpp; incluye archivo de imagen |
| Qwen4 35B A3B base (BF16) | BF16 | no disponible | Apache 2.0 | Sin adaptador; sirve de referencia para las mediciones de fidelidad |

## Limitaciones y advertencias

- Las cifras de SWE-bench Pro y Terminal-Bench 2.1 corresponden al modelo sin cuantizar medido por Harness Hub; el autor del build declara no haber evaluado el modelo cuantizado.
- La concordancia top-1 del 85,5 % frente a BF16 implica divergencia relevante en la salida token a token, no solo errores de formato.
- Modelo pensado para Apple Silicon (MLX); no hay soporte declarado para CUDA ni para despliegue en vLLM o TGI.
- Idiomas soportados, longitud de contexto y datos de entrenamiento no disponibles.
- Sesgos conocidos y riesgo de alucinacion: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0, igual que Qwen4 y el adaptador; no existe afiliacion del build con Alibaba Group, el equipo Qwen, Harness Hub ni el proyecto OpenCode.
- `LayerFit` es marca registrada de NetProjects.
- Para uso en produccion conviene validar el comportamiento del build cuantizado en las tareas reales antes de sustituir una referencia BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
- Modelo base (adaptador OpenCode): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Qwen4 35B A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Qwen4 LayerFit MLX 3-bit (sin adaptador): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build 2,5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Build 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Variante pi-adapted MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Variante pi-adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Variante hermes-adapted MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Variante hermes-adapted GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
