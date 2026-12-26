# netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit

## Resumen

Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit es una cuantizacion de 5 bits en formato MLX del modelo Qwen4-35B-A3B con el adaptador "pi" de Harness Hub fusionado en los pesos. Lo publica NetProjects en Hugging Face para Apple Silicon, con pesos de 41,9 GB y sin necesidad de cargar un adaptador aparte. El adaptador pi entrena al modelo para actuar como motor del agente de programacion pi en todos los niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`).

El modelo resuelve el despliegue local en Mac de un MoE de 35B parametros totales y 3B activos pensado para tareas de agente: codigo, uso de herramientas y razonamiento multi-paso. Los pesos resultantes pesan 41,9 GB y admiten mapeo en memoria para la tabla n-gram de 15,4 GB. Incluye entrada de texto e imagen, tool calling y la cabeza MTP.

Es relevante por tres motivos: LayerFit aplica precision variable por capa para reducir el coste de memoria sin degradar tanto como una cuantizacion uniforme; fusiona el adaptador pi, por lo que no hay que gestionar un LoRA aparte; y esta construido especificamente sobre el runtime Qwen4 de oMLX 0.8.5 para Macs con memoria limitada, con offload de expertos MoE y de MTP a SSD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe con atencion, atencion lineal, expertos enrutados, expertos compartidos, hyper-connections y cabeza MTP |
| Parametros totales | 35B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | 3B (segun el nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (LayerFit): expertos enrutados a 5 bits; expertos compartidos y hyper-connections a 8 bits; atencion y atencion lineal a 6-8 bits segun capa; tabla n-gram a 5 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (libreria `mlx`) |

Tamano del repositorio: 81,4 GB. Tamano de los pesos descritos en la model card: 41,9 GB.

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B de Qwen, un transformer MoE con 35B parametros totales y 3B activos, al que se anaden mecanismos de atencion lineal, hyper-connections y una cabeza de prediccion multi-token (MTP). Sobre los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) se fusiono el adaptador pi de Harness Hub (revision `a611deb0`) mediante la formula W + (alpha/r)·B·A en float32 en las 40 proyecciones de atencion que entrena, sin cambiar los token ids.

La cuantizacion aplicada es LayerFit, la receta propia de NetProjects: mas bits donde la sensibilidad medida es alta y menos donde es baja. Los caminos siempre activos (expertos compartidos y hyper-connections) se mantienen a 8 bits, atencion y atencion lineal a 6-8 bits por capa y los expertos enrutados a 5 bits. La tabla n-gram de 15,4 GB se guarda a 5 bits y se puede mapear en memoria. Segun Harness Hub, sobre el modelo sin cuantizar el adaptador mantiene la precision dentro del margen de ruido con 9-11% menos tokens de salida en Terminal-Bench 2.1 y 19-33% menos en SWE-bench Pro, con menos llamadas a herramientas por intento resuelto.

## Capacidades

- Generacion de texto y de codigo con soporte de razonamiento ajustado a los niveles `low`, `high` y `xhigh`.
- Entrada multimodal de imagen y texto (`image-text-to-text`).
- Tool calling y function calling; la model card confirma una llamada estructurada y el uso del resultado.
- Comportamiento de agente de programacion multi-paso, optimizado para el agente pi de Earendil.
- Cabeza MTP (multi-token prediction), con pesos actualizados y soporte de offload en oMLX.
- Soporte de structured output mediante xgrammar en el runner incluido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de programacion local en Mac: ejecutar pi sobre oMLX con el adaptador ya fusionado, sin gestionar LoRA aparte, para tareas de edicion y resolucion de issues.
- Automatizacion de repositorios en un portatil Apple Silicon: el MoE de 3B activos mantiene coste por token bajo mientras la memoria en disco se gestiona con el mapeo de la tabla n-gram.
- Analisis de capturas de pantalla y diagramas: la entrada de imagen permite pasar errores de compilacion, UML o disenos de interfaz junto con la instruccion de codigo.
- Pipelines de structured output con xgrammar para extraccion de JSON y llamadas a herramientas en aplicaciones de backend.
- Asistente de refactorizacion con reduccion de tokens: segun Harness Hub, el adaptador reduce 9-33% los tokens de salida en benchmarks de agente con la misma precision, lo que ahorra tiempo de generacion.
- Investigacion y educacion: evaluar cuantizacion LayerFit comparando la salida local contra el BF16 fusionado (92,4% de coincidencia top-1 en texto y codigo).
- Despliegue en Macs con menos memoria: usando `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX, los expertos y la cabeza MTP se descargan a SSD.

## Benchmarks y rendimiento

| Prueba | Posiciones | Coincidencia top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y codigo (24 ventanas) | 7.488 | 92,4% | 0,027 |
| Respuestas de chat (12 prompts) | 451 | 93,8% | 0,043 |

Estos datos comparan los pesos cuantizados con el modelo BF16 fusionado, usando los mismos token ids. El autor no ha hecho benchmarks de tareas sobre el build cuantizado. Los datos de ahorro de tokens del adaptador (9-11% en Terminal-Bench 2.1 y 19-33% en SWE-bench Pro) los aporta Harness Hub y corresponden al modelo sin cuantizar.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos son 41,9 GB, mas el margen del runtime (unificada en Apple Silicon).
- Destinatario: Apple Silicon (series M, mac). No es un formato para GPU Nvidia; aqui "GPU recomendada" no aplica.
- En Macs con menos memoria unificada que los pesos, los parametros `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar expertos MoE y la cabeza MTP a SSD.
- Software: oMLX 0.8.5 (instalacion Homebrew `jundot/omlx/omlx`) con el runtime Qwen4; runner offline `run_qwen4.py`.
- Dependencias de procesador del runner: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput: no disponibles; el autor no publica cifras.
- Otras opciones de despliegue: el repositorio no esta preparado para vLLM, llama.cpp ni Ollama; hay builds GGUF del mismo modelo, pero con adaptador pi, en otro repo.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit (este) | 35B totales / 3B activos | 5 bits LayerFit, pesos 41,9 GB | MLX safetensors | Apache 2.0 | Con adaptador pi fusionado, runtime oMLX |
| Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit | 35B / 3B | 4 bits LayerFit | MLX safetensors | Apache 2.0 | Mas compacto, misma familia y adaptador |
| Qwen4-35B-A3B-pi-adapted-GGUF | 35B / 3B | GGUF | GGUF | Apache 2.0 | Para llama.cpp, con archivo de imagen |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B | sin cuantizar | BF16 | Apache 2.0 | Sin adaptador de agente |
| harness-hub/Qwen4-35B-A3B-pi-adapted | 35B / 3B | sin cuantizar | BF16 + adaptador | Apache 2.0 | Modelo base del que parte este build |

## Limitaciones y advertencias

- Destinado a Apple Silicon con MLX; no se puede ejecutar en GPU Nvidia sin conversion.
- El lector debe tener en cuenta que el recuento de parametros no esta verificado por el repo y que este no publica benchmarks de tareas sobre los pesos cuantizados, solo coincidencia top-1 y KL frente al BF16.
- Riesgo de alucinacion no medido; como cualquier modelo de codigo y agente, requiere verificacion de la salida.
- Idiomas soportados no declarados en la ficha.
- La tabla n-gram de 15,4 GB y el offload a SSD implican que en Macs con poca memoria la latencia puede ser sensiblemente mayor; no hay cifras publicadas.
- Requiere el runtime especifico Qwen4 de oMLX 0.8.5 y las dependencias exactas listadas; versiones distintas no estan soportadas por el autor.
- Licencia Apache 2.0 compatible con uso comercial, pero el autor advierte que no tiene afiliacion con Alibaba, Qwen, Harness Hub ni Earendil.
- Las builds alternativas (4 bits, GGUF, otros adaptadores) no son intercambiables: el adaptador pi esta fusionado y condiciona el comportamiento de agente.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-5bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- Qwen4-35B-A3B base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del agente pi: https://github.com/earendil-works/pi
- Repositorio de LayerFit: https://github.com/internet-projects/layerfit
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Builds alternativas:
  - 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-2.5bit
  - 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-3bit
  - 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
  - 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-6bit
  - 8-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-MLX-8bit
  - GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
  - OpenCode 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
  - OpenCode GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
  - Hermes 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
  - Hermes GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Web de NetProjects: https://netprojects.com
