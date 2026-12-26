# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit

## Resumen
`netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit` es una cuantizacion MLX en 5 bits del modelo Qwen4 35B-A3B con el adaptador omp de Harness Hub fusionado en los pesos. Maneja texto e imagen, tool calling y la cabeza MTP. Su proposito es servir como backend del agente de programacion oh-my-pi (omp) en Apple Silicon, sin necesidad de cargar un adaptador separado. El build preserva los distintos niveles de cuantizacion LayerFit: expertos compartidos y hyper-connections a 8 bits, atencion y atencion lineal a 6-8 bits por capa, expertos enrutados a 5 bits y una tabla n-gram de 15,4 GB a 5 bits mapeable en memoria.

El modelo base es `Qwen/Qwen4-35B-A3B`, una arquitectura MoE con 35B parametros totales y 3B activos; el adaptador omp se entreno para reducir tokens de salida en tareas de agente. Segun los datos del autor del adaptador, con el modelo sin cuantizar se obtienen reducciones de 21-42% en tokens de salida en SWE-bench Pro y de hasta 49% en Terminal-Bench 2.1 a esfuerzo `high`, a cambio de ligeras caidas de exactitud en 2 de 6 configuraciones. Este build MLX concreto logra 91,9% de acuerdo top-1 y 94,2% en respuestas de chat respecto al modelo BF16 fusionado.

Esta ficha se refiere al checkout de 5 bits para Apple Silicon; el tamaño del repo es 41,9 GB y el pipeline declarado es `image-text-to-text`. La relevancia practica radica en disponer de un modelo de agente de codigo util en equipos macOS con memoria unificada, sin dependencias CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4), con atencion y atencion lineal, hyper-connections, expertos compartidos y cabeza MTP; runtime MLX |
| Parametros totales | 35B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | 131 072 tokens (configuracion del autor para omp); sin verificar en este build |
| Tipos de cuantizacion | 5-bit LayerFit (mixta: 8 bits en siempre-activo, 6-8 bits en atencion, 5 bits en expertos enrutados y tabla n-gram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 41,9 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer MoE con 35B parametros totales y 3B activos, segun la nomenclatura del modelo base `Qwen/Qwen4-35B-A3B`. Segun la model card, el modelo combina atencion y atencion lineal, usa hyper-connections y expertos compartidos, e incluye una cabeza MTP (multi-token prediction). El adaptador omp de Harness Hub (revision `7a7e860f`) se fusiono como `W + (alpha/r)·B·A` en float32 para las 40 proyecciones de atencion entrenadas, sobre los pesos BF16 del modelo base (revision `e45bb952`, con pesos MTP actualizados).

La cuantizacion LayerFit es una receta MLX del mismo autor: asigna mas bits a las rutas sensibles y menos a las que toleran error. En este build se mantienen los expertos compartidos y las hyper-connections a 8 bits, la atencion y la atencion lineal a 6-8 bits por capa, los expertos enrutados a 5 bits y la tabla n-gram (15,4 GB) a 5 bits, con posibilidad de memory-map. Frente a los pesos BF16 fusionados, el build mide 91,9% de acuerdo top-1 y KL medio 0,028 en 7 488 posiciones de texto y codigo, y 94,2% de acuerdo top-1 con KL 0,035 en 451 posiciones de respuestas de chat.

## Capacidades
- Generacion de texto y codigo.
- Entrada de imagen (pipeline `image-text-to-text`).
- Tool calling / function calling estructurado.
- Uso de agentes multi-paso para tareas de programacion (entrenado para oh-my-pi).
- Niveles de razonamiento `low`, `high` y `xhigh` controlados por la plantilla de chat.
- Cabeza MTP incluida en los pesos.
- Reenvio del contenido de razonamiento entre turnos, tal y como se entreno el adaptador.
- Soporte multilingue: no disponible en la informacion del modelo.

## Casos de uso
- Agente de programacion en macOS: el build esta pensado para omp y se sirve via oMLX (`omlx serve`) con los parametros `supportsReasoningEffort: false` y `replayReasoningContent: true`, permitiendo ejecutar tareas de edicion y shell en local sobre Apple Silicon.
- Reduccion de coste de tokens en CI de agentes: el adaptador reporta 21-42% menos tokens de salida por intento resuelto en SWE-bench Pro, lo que reduce latencia y gasto computacional en pipelines de agentes.
- Automatizacion de terminal y tareas de sistema: con Terminal-Bench 2.1 como referencia y tool calling activo, el modelo puede encadenar lectura, edicion y ejecucion de comandos.
- Atencion con entrada de imagen: el pipeline `image-text-to-text` permite consultas sobre capturas o diagramas tecnicos en un unico modelo de agente.
- Servidor local OpenAI-compatible: oMLX expone un endpoint `/v1` compatible con `openai-completions`, utilizable desde cualquier cliente HTTP que necesite tool calling.
- Despliegue en Macs con memoria unificada limitada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX permiten descargar partes a SSD y RAM en equipos mas pequeños.

## Benchmarks y rendimiento
Los datos disponibles son los reportados por Harness Hub para el modelo sin cuantizar bajo omp 19.3.0, no para este build MLX:

| Metrica | Resultado | Intervalo 95% |
|---|---|---|
| Tokens de salida, SWE-bench Pro (51 tareas) | 21-42% menos | no disponible |
| Tokens de salida, Terminal-Bench 2.1 a `low` | 39% menos | no disponible |
| Tokens de salida, Terminal-Bench 2.1 a `high` | 49% menos | no disponible |
| Tokens de salida, Terminal-Bench 2.1 a `xhigh` | aproximadamente igual | no disponible |
| Exactitud, Terminal-Bench 2.1 a `high` | -5,7 puntos | -11,0 a -0,2 |
| Exactitud, SWE-bench Pro a `xhigh` | -5,2 puntos | -11,1 a 0,0 |
| Resto de configuraciones (4) | dentro de 3 puntos del base | no disponible |

Fidelidad respecto al modelo BF16 fusionado:

| Conjunto | Posiciones | Acuerdo top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7 488 | 91,9% | 0,028 |
| Respuestas de chat (12 prompts) | 451 | 94,2% | 0,035 |

## Requisitos de hardware
- Plataforma: exclusivamente Apple Silicon (runtime MLX), probado con oMLX 0.8.7.
- Memoria: el repo ocupa 41,9 GB; el autor menciona que las opciones de offload de oMLX permiten ejecutarlo en Macs mas pequenos, sin cifras concretas de VRAM o memoria unificada.
- GPUs recomendadas: no aplica en el sentido CUDA; no se especifican Macs minimas.
- Opciones de despliegue: `oMLX` (servidor) y runner offline `run_qwen4.py` incluido en el repo. Se requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponible.
- No se ofrece build GGUF en esta variante (existe `netprojects/Qwen4-35B-A3B-omp-adapted-GGUF` como alternativa).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este build (LayerFit MLX 5-bit) | 35B totales / 3B activos | 131 072 (config omp) | 91,9% top-1 vs BF16; datos de SWE-bench solo del modelo base | Apache 2.0 | Apple Silicon, oMLX |
| `netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit` | 35B / 3B | no disponible | misma receta LayerFit, sin adaptador omp | Apache 2.0 | Apple Silicon |
| `netprojects/Qwen4-35B-A3B-omp-adapted-GGUF` | 35B / 3B | no disponible | adaptador omp en GGUF para llama.cpp | Apache 2.0 | multiplataforma |
| `harness-hub/Qwen4-35B-A3B-omp-adapted` (BF16) | 35B / 3B | no disponible | el de mayor fidelidad, sirve de referencia | Apache 2.0 | multiplataforma |

## Limitaciones y advertencias
- Los benchmarks publicados (SWE-bench Pro, Terminal-Bench 2.1) corresponden al modelo sin cuantizar; no hay evaluaciones independientes de este build.
- La cuantizacion a 5 bits introduce divergencia (KL 0,028 en texto y 0,035 en chat) y errores acumulables en razonamiento largo; el autor recomienda esfuerzo y reenvio de razonamiento especificos.
- Requiere el runtime Qwen4 de oMLX; no es compatible de forma directa con llama.cpp, vLLM o TGI.
- El modelo esta optimizado para oh-my-pi (omp) con un conjunto de herramientas concreto; el rendimiento fuera de ese agente no esta caracterizado.
- Idiomas soportados: no documentados; puede haber sesgos y menor rendimiento fuera del ingles y del chino.
- Riesgo de alucinacion de codigo y comandos: no se documenta ningun guardarrail en la model card.
- Alcance del recuento de parametros sin verificar: las cifras 35B/3B provienen de la nomenclatura del modelo base.
- Licencia Apache 2.0 sin restricciones comerciales conocidas, pero los pesos derivan de Qwen4 y del adaptador de Harness Hub; conviene verificar terminos de los modelos originales.

## Enlaces
- Hugging Face (este build): https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador omp: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Repositorio oh-my-pi: https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Guia de ejecucion Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Variantes LayerFit MLX: [2.5-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit), [3-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit), [4-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit), [6-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit), [8-bit](https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit)
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
