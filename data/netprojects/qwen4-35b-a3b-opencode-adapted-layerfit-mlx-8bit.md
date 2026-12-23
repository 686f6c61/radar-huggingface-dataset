# netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit

## Resumen

Qwen4 35B A3B OpenCode adapted LayerFit MLX 8-bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos) a la que se ha fusionado el adaptador OpenCode de Harness Hub. El adaptador ajusta el modelo para funcionar como el motor detrás del agente de programación OpenCode en todos los niveles de esfuerzo de razonamiento (low, high y xhigh). La build ha sido producida por NetProjects el 23 de diciembre de 2026 y está pensada exclusivamente para Apple Silicon mediante la librería MLX.

El interés de esta ficha radica en que combina tres piezas: el modelo base Qwen4, el adaptador de agente de Harness Hub y una receta de cuantización propia llamada LayerFit que asigna más bits a las capas sensibles y menos a las que no lo son. El resultado son 62,0 GB de pesos en un único repositorio, sin necesidad de cargar un adaptador por separado, con soporte de texto, imagen, tool calling y cabeza MTP. La licencia es Apache 2.0, la misma que el modelo base y el adaptador.

Es relevante ahora porque muestra una tendencia práctica: los modelos abiertos cada vez se distribuyen más como builds ya adaptadas a un harness concreto (en este caso OpenCode) y cuantizadas para hardware de consumo, en lugar de como pesos genéricos. El autor publica además variantes en 2.5, 3, 4, 5 y 6 bits, y una versión GGUF para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (mixture of experts) con atención, linear attention, shared experts, hyper-connections y cabeza MTP |
| Parámetros totales | 35B (según el nombre del modelo; el recuento de parámetros del repo está sin verificar) |
| Parámetros activos | 3B (A3B, según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit LayerFit MLX (rutas always-on y expertos enrutados a 8 bits; tabla n-gram de 12,8 GB a 4 bits, mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`), 62,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | harness-hub/Qwen4-35B-A3B-opencode-adapted (revisión `2061455f`), sobre Qwen/Qwen4-35B-A3B (revisión `e45bb952`) |
| Fecha de creación | 23 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos por token. La model card menciona explícitamente rutas de atención, linear attention, shared experts, hyper-connections y una cabeza MTP (multi-token prediction). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

Sobre ese modelo base, Harness Hub entrenó un adaptador LoRA de rango `r` y escala `alpha` para el agente OpenCode en los tres niveles de esfuerzo (low, high, xhigh). NetProjects fusionó ese adaptador en los pesos BF16 de Qwen4 mediante la operación W + (alpha/r)·B·A en float32, aplicada a las 40 proyecciones de atención que entrena el adaptador. Posteriormente aplicó la receta LayerFit: más bits donde la sensibilidad medida lo justifica y menos donde no, manteniendo a 8 bits las rutas always-on (atención, linear attention, shared experts, hyper-connections) y los expertos enrutados, y bajando a 4 bits la tabla n-gram de 12,8 GB, que puede mapearse en memoria.

La fidelidad frente al modelo fusionado en BF16 se midió con los mismos token ids en ambos lados: 93,2% de acuerdo top-1 y KL media (top-64) de 0,019 en 7.488 posiciones de texto y código plano (24 ventanas), y 94,2% de acuerdo top-1 y KL media de 0,029 en 451 posiciones de respuestas de chat (12 prompts).

## Capacidades

- Generación de texto y código, con modo de razonamiento configurable en tres niveles de esfuerzo: low, high y xhigh.
- Entrada de imagen (pipeline image-text-to-text); la model card confirma que la build pasa una pregunta sobre imagen.
- Tool calling y function calling estructurado; la build pasó una llamada a herramienta estructurada y el uso del resultado de la herramienta.
- Uso como agente de programación dentro de OpenCode, con razonamiento multi-paso.
- Cabeza MTP (multi-token prediction) incluida en los pesos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se mencionan capacidades de audio ni de vídeo.

## Casos de uso

- Agente de programación en OpenCode: el modelo está ajustado específicamente para ser el motor de OpenCode en los niveles low, high y xhigh, de modo que puede resolver tareas de edición de código con menos tokens de salida por intento resuelto (según Harness Hub, entre un 24% y un 34% menos en SWE-bench Pro y entre un 30% y un 45% menos en Terminal-Bench 2.1, medido sobre el modelo sin cuantizar).
- Automatización de tareas de terminal y shell: el ajuste para Terminal-Bench 2.1 indica que el modelo está entrenado para operar herramientas de línea de comandos dentro de un bucle agéntico, lo que lo hace adecuado para scripts de mantenimiento y tareas de DevOps asistidas.
- Asistente de código en un Mac con Apple Silicon: al estar en formato MLX y con opciones de offload (`qwen4_ple_ssd_offload` y `moe_expert_offload_enabled`), puede ejecutarse localmente en equipos con memoria unificada limitada, sin depender de la nube.
- Preguntas sobre capturas de pantalla o diagramas: al aceptar entrada de imagen, sirve para consultas sobre interfaces, errores en pantalla o documentación visual dentro de un flujo de desarrollo.
- Integración en pipelines de CI/CD con tool calling: la llamada estructurada a herramientas permite que el modelo invoque funciones del entorno (leer ficheros, ejecutar tests, consultar APIs) y use sus resultados en pasos posteriores.
- Despliegue en servidor local con oMLX: la build se sirve con oMLX 0.8.5 o con el runner offline `run_qwen4.py`, lo que permite exponer el modelo como servicio interno para un equipo pequeño sin salida a Internet.
- Evaluación comparativa de cuantizaciones: al existir variantes en 2.5, 3, 4, 5 y 6 bits del mismo modelo y adaptador, sirve para medir el compromiso entre tamaño y fidelidad en hardware Apple.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los de Harness Hub sobre el modelo sin cuantizar bajo OpenCode. NetProjects indica explícitamente que no ha medido benchmarks sobre la build cuantizada.

| Benchmark | Nivel low | Nivel high | Nivel xhigh | Métrica |
|---|---|---|---|---|
| SWE-bench Pro | −2,6 puntos de precisión; 24–34% menos tokens de salida por intento resuelto | −2,6 puntos; 24–34% menos tokens | +1,3 puntos; 24–34% menos tokens | Precisión y tokens por intento resuelto |
| Terminal-Bench 2.1 | −3,0 puntos de precisión; 30–45% menos tokens de salida | −1,4 puntos; 30–45% menos tokens | +2,4 puntos; 30–45% menos tokens | Precisión y tokens de salida |

Fidelidad de la cuantización frente al modelo fusionado en BF16 (mismos token ids):

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto y código plano (24 ventanas) | 7.488 | 93,2% | 0,019 |
| Respuestas de chat (12 prompts) | 451 | 94,2% | 0,029 |

No se han publicado resultados de benchmarks propios de la build cuantizada en la información disponible.

## Requisitos de hardware

- Espacio en disco y memoria: el repositorio ocupa 62,1 GB; los pesos son 62,0 GB. La tabla n-gram de 12,8 GB está a 4 bits y puede mapearse en memoria, por lo que no necesariamente se carga completa en RAM.
- Hardware objetivo: Apple Silicon exclusivamente, mediante MLX. No hay build para CUDA en este repositorio; para llama.cpp existe una variante GGUF publicada por el mismo autor.
- GPU recomendadas: no se especifican modelos concretos de GPU en la información disponible. Al ser MLX, el requisito es un Mac con Apple Silicon y memoria unificada suficiente para los pesos más el contexto.
- Equipos con memoria limitada: la model card indica que los ajustes de oMLX `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` funcionan con esta build en Mac más pequeños, descritos en la guía de ejecución de Qwen4 enlazada por el autor.
- Despliegue: oMLX 0.8.5 (instalación vía Homebrew) o el runner offline incluido `run_qwen4.py`, que requiere `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (Qwen4-35B-A3B OpenCode adapted, LayerFit MLX 8-bit) | 35B totales / 3B activos | no disponible | MLX safetensors, 8-bit, 62,0 GB | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Qwen4-35B-A3B OpenCode adapted, LayerFit MLX 4-bit (mismo autor) | 35B / 3B | no disponible | MLX safetensors, 4-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B OpenCode adapted, LayerFit MLX 2.5-bit (mismo autor) | 35B / 3B | no disponible | MLX safetensors, 2.5-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B OpenCode adapted GGUF (mismo autor) | 35B / 3B | no disponible | GGUF para llama.cpp, con fichero de imagen | Apache 2.0 | Hugging Face |
| harness-hub/Qwen4-35B-A3B-opencode-adapted (modelo base del adaptador) | 35B / 3B | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas frente a modelos de otros fabricantes de la misma categoría (por ejemplo, otros MoE de ~30–40B), por lo que no se incluyen cifras de terceros.

## Limitaciones y advertencias

- Solo Apple Silicon: la build usa MLX y no es ejecutable directamente en CUDA ni en CPU genérica; para otros entornos hay que recurrir a la variante GGUF.
- La cuantización introduce una pérdida medible de fidelidad frente al BF16: 93,2% de acuerdo top-1 en texto y código y 94,2% en chat, con KL media de 0,019 y 0,029 respectivamente. No es una copia exacta del modelo fusionado.
- Los datos de SWE-bench Pro y Terminal-Bench 2.1 son de Harness Hub y corresponden al modelo sin cuantizar; NetProjects declara no haber medido la build cuantizada, así que no hay evidencia publicada del rendimiento real de esta versión en esos benchmarks.
- El adaptador está entrenado específicamente para el agente OpenCode; fuera de ese harness el comportamiento puede degradarse respecto al Qwen4 base.
- El recuento de parámetros del repositorio está marcado como sin verificar; los 35B totales y 3B activos provienen del nombre del modelo, no de una medición del autor de la ficha.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni riesgos de alucinación específicos de esta build.
- La licencia Apache 2.0 permite uso comercial, pero el autor declara no estar afiliado a Alibaba Group, al equipo Qwen, a Harness Hub ni al proyecto OpenCode; conviene revisar el fichero `LICENSE` del repositorio.
- El modelo no está afiliado ni respaldado por los autores originales de Qwen4 ni del adaptador; es una build de terceros.
- La model card incluye instrucciones de instalación con versiones muy concretas de dependencias (`transformers==5.25.1`, `torch==2.15.0`, `xgrammar==0.2.9`); cambios de versión pueden romper la ejecución.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-8bit
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- OpenCode: https://opencode.ai
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit MLX 8-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Variante LayerFit MLX 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-2.5bit
- Variante LayerFit MLX 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-3bit
- Variante LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-4bit
- Variante LayerFit MLX 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-5bit
- Variante LayerFit MLX 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-LayerFit-MLX-6bit
- Variante GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-opencode-adapted-GGUF
- Variantes con adaptador pi (MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-LayerFit-MLX-4bit
- Variante con adaptador pi (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-pi-adapted-GGUF
- Variante con adaptador Hermes (MLX 4-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-LayerFit-MLX-4bit
- Variante con adaptador Hermes (GGUF): https://huggingface.co/netprojects/Qwen4-35B-A3B-hermes-adapted-GGUF
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Sitio del autor: https://netprojects.com
