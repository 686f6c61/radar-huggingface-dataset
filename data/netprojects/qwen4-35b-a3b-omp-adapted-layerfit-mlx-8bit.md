# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo Qwen4-35B-A3B (arquitectura MoE, 35B parámetros totales y 3B activos) con el adaptador `omp` de Harness Hub ya fusionado en los pesos. Lo publica NetProjects el 25 de diciembre de 2026 y está pensado para ejecutarse en Apple Silicon (Mac con chip M), sirviendo como modelo base del agente de programación oh-my-pi (`omp`) en los tres niveles de esfuerzo de razonamiento (`low`, `high`, `xhigh`).

El problema que resuelve es doble: por un lado, el adaptador de Harness Hub reduce entre un 21% y un 42% los tokens de salida por intento resuelto en SWE-bench Pro y ahorra tokens en Terminal-Bench 2.1, lo que abarata cada tarea de agente; por otro, la receta LayerFit de NetProjects asigna bits de forma desigual según la sensibilidad medida de cada módulo, manteniendo las rutas siempre activas (atención, atención lineal, expertos compartidos, hyper-connections) y los expertos enrutados en 8 bits, mientras comprime a 8 bits la tabla n-gram de 23,0 GB que puede mapearse en memoria.

El resultado es un repositorio de 62,0 GB (frente a un BF16 que sería sensiblemente mayor) con soporte de texto, imagen, tool calling y cabeza MTP incluidos, que conserva una fidelidad muy alta respecto al BF16 fusionado: 93,5% de acuerdo top-1 en texto/código y 95,6% en respuestas de chat. Es relevante ahora porque permite ejecutar un agente de programación de ~35B MoE localmente en Mac sin necesidad de un adaptador separado ni de GPU NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`qwen4_moe`) con atención, atención lineal, expertos compartidos y hyper-connections; cabeza MTP incluida |
| Parametros totales | 35B (denominación del modelo base; recuento exacto no verificado) |
| Parametros activos | 3B (denominación A3B) |
| Longitud de contexto | 131.072 tokens (valor `contextWindow` configurado en la integración con omp; `maxTokens` 65.536) |
| Tipos de cuantizacion | 8 bits (LayerFit); variantes oficiales del mismo autor en 2.5-bit, 3-bit, 4-bit, 5-bit, 6-bit y GGUF |
| Idiomas soportados | No disponible (la model card no declara idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (librería `mlx`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer disperso (MoE) de 35B parámetros con 3B activos por token, en la familia `qwen4_moe`. El modelo incorpora atención lineal junto a la atención estándar, expertos compartidos además de los expertos enrutados y hyper-connections, y conserva la cabeza de predicción multi-token (MTP) del modelo original. Todas las rutas siempre activas (atención, atención lineal, expertos compartidos y hyper-connections) y los expertos enrutados se han cuantizado a 8 bits con la receta LayerFit, que reparte bits según la sensibilidad medida de cada módulo; la tabla n-gram de 23,0 GB también está en 8 bits y puede mapearse en memoria.

El adaptador `omp` (`harness-hub/Qwen4-35B-A3B-omp-adapted`, revisión `7a7e860f`) se fusionó sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados) mediante la formula W + (alpha/r)·B·A en float32 sobre las 40 proyecciones de atención que entrena el adaptador. Ese adaptador afina el modelo para operar como backend de oh-my-pi en todos los niveles de esfuerzo. Según las mediciones de Harness Hub sobre el modelo sin cuantizar con omp 19.3.0, el adaptador logra entre un 21% y un 42% menos de tokens de salida por intento resuelto en las 51 tareas más difíciles de SWE-bench Pro, y un 39% menos en Terminal-Bench 2.1 en `low`, un 49% menos en `high` y aproximadamente lo mismo en `xhigh`; la precisión baja en dos de los seis ajustes (Terminal-Bench 2.1 en `high`: −5,7 puntos, IC 95% de −11,0 a −0,2; SWE-bench Pro en `xhigh`: −5,2 puntos, IC 95% de −11,1 a 0,0) y en los otros cuatro queda a menos de 3 puntos del modelo base.

## Capacidades

- Generación de texto y código, con modo de razonamiento configurable en tres niveles de esfuerzo (`low`, `high`, `xhigh`) vía `chat_template_kwargs` sobre etiquetas think.
- Entrada de imagen (pipeline `image-text-to-text`); la model card indica que imagen y texto están incluidos, pero la configuración de omp recomienda `input: [text]`.
- Tool calling estructurado: la verificación del autor pasa por una llamada estructurada a herramienta y por el uso del resultado devuelto.
- Integración específica con el agente de programación oh-my-pi (`omp`) con el conjunto de herramientas `read, bash, edit, write, grep, glob` que evaluó Harness Hub; admite el reenvío del razonamiento entre turnos (`replayReasoningContent: true`).
- Cabeza MTP (multi-token prediction) incluida en los pesos, útil para decodificación especulativa.
- Soporte multilingüe: no disponible en la información del repositorio.
- Capacidades de audio o vídeo: no disponibles.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con oMLX y conectarlo a omp mediante `http://localhost:8000/v1` con la configuración `supportsReasoningEffort: false` y `replayReasoningContent: true`, tal como recomienda Harness Hub, para tareas de lectura, edición y ejecución de código con un intercambio medio de tokens más bajo que el modelo base.
- Revisión y edición de código en repositorios medianos: los 131.072 tokens de contexto permiten cargar ficheros y diffs extensos en una sola petición, y la reducción de tokens de salida del adaptador reduce el coste por intento en tareas al estilo SWE-bench.
- Evaluación de agentes con presupuesto de tokens ajustado: el adaptador demuestra entre un 21% y un 42% menos de tokens por intento resuelto en SWE-bench Pro con omp 19.3.0, lo que abarata las iteraciones en suites de evaluación continua.
- Asistente de terminal con ejecución de herramientas: el conjunto `read,bash,edit,write,grep,glob` permite que el modelo inspeccione el sistema de archivos y ejecute comandos, con el resultado realimentado en la conversación.
- Prototipado de pipelines multimodales ligeros: aunque la integración recomendada con omp es solo de texto, el pipeline `image-text-to-text` y la verificación de una pregunta sobre imagen en el servidor oMLX habilitan consultas sobre capturas o diagramas en local.
- Inferencia offline sin conexión: el runner `run_qwen4.py` y la variable `HF_HUB_OFFLINE=1` permiten ejecutar generación de texto, imagen y llamadas a herramientas en entornos aislados de red.
- Despliegue en Macs con memoria limitada: los ajustes `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX descargan partes del modelo a SSD, permitiendo servir esta build de 62 GB en equipos con menos memoria unificada que la necesaria para cargarla completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos cuantitativos proceden de la model card del adaptador y de la medición de fidelidad de la cuantización frente al BF16 fusionado:

| Test set | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y código (24 ventanas) | 7.488 | 93,5% | 0,018 |
| Respuestas de chat (12 prompts) | 451 | 95,6% | 0,031 |

Resultados del adaptador sobre el modelo sin cuantizar con omp 19.3.0 (según Harness Hub, no medidos sobre esta build):

| Benchmark | Ajuste | Efecto del adaptador frente a Qwen4 base |
|---|---|---|
| SWE-bench Pro (51 tareas más difíciles) | — | 21–42% menos tokens de salida por intento resuelto |
| SWE-bench Pro | `xhigh` | −5,2 puntos de precisión (IC 95% −11,1 a 0,0) |
| Terminal-Bench 2.1 | `low` | 39% menos tokens; precisión a menos de 3 puntos del base |
| Terminal-Bench 2.1 | `high` | 49% menos tokens; −5,7 puntos (IC 95% −11,0 a −0,2) |
| Terminal-Bench 2.1 | `xhigh` | Tokens similares; precisión a menos de 3 puntos del base |

## Requisitos de hardware

- VRAM/memoria unificada: el repositorio ocupa 62,0 GB en disco con pesos de 62,0 GB en safetensors MLX de 8 bits; para cargarlo completo en memoria unificada hacen falta al menos ~62 GB más el overhead de contexto, lo que encaja en Mac Studio con 64 GB o más. No se dispone de cifras oficiales de VRAM exacta.
- GPU recomendadas: no aplica GPU dedicada; el destino es Apple Silicon (chip M). No hay versión CUDA en este repositorio (existe una build GGUF del mismo autor para llama.cpp).
- Modelos de Mac: una build de 62 GB a 8 bits no cabe en MacBook con 32 GB; para equipos más pequeños el autor remite a las variantes de 2,5 a 6 bits y a los ajustes de offload a SSD (`qwen4_ple_ssd_offload`, `moe_expert_offload_enabled`) de oMLX.
- Despliegue: servidor oMLX (probado con oMLX 0.8.7, runtime Qwen4 de la instalación Homebrew) o runner offline `run_qwen4.py` con dependencias `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`. Compatible con la API OpenAI-completions que consume omp.
- Latencia y throughput: no disponibles; no hay cifras publicadas de tokens por segundo para esta build.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit | 35B (3B activos) | 131.072 (config omp) | 8 bits MLX | Apache-2.0 | HF, 62 GB, etiqueta Apple Silicon |
| Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit | 35B (3B activos) | 131.072 | 4 bits MLX | Apache-2.0 | HF (mismo autor) |
| Qwen4-35B-A3B-LayerFit-MLX-8bit (sin adaptador) | 35B (3B activos) | no disponible | 8 bits MLX | Apache-2.0 | HF (mismo autor) |
| Qwen4-35B-A3B-omp-adapted-GGUF | 35B (3B activos) | no disponible | GGUF | Apache-2.0 | HF, para llama.cpp |

No se dispone en la información proporcionada de tablas comparativas contra modelos de terceros con la misma tarea (agentes de programación) o el mismo tamaño.

## Limitaciones y advertencias

- El adaptador reduce la precisión frente al Qwen4 base en dos de seis ajustes: Terminal-Bench 2.1 en `high` (−5,7 puntos) y SWE-bench Pro en `xhigh` (−5,2 puntos); en el resto se mantiene a menos de 3 puntos.
- Las cifras de reducción de tokens y de precisión son mediciones de Harness Hub sobre el modelo sin cuantizar con omp 19.3.0, no sobre esta build cuantizada a 8 bits; la fidelidad medida es del 93,5% de acuerdo top-1 en texto/código, por lo que existe una deriva de calidad respecto al BF16 fusionado.
- Riesgo de alucinación: no se han publicado evaluaciones de seguridad o alucinación; en tareas de agente con acceso a `bash` y edición de ficheros conviene revisar las operaciones antes de aplicar cambios destructivos.
- La configuración con omp espera `supportsReasoningEffort: false` y `--thinking off` para que el servidor aplique su nivel de esfuerzo; usarla incorrectamente cambia el comportamiento entrenado y debe mantenerse `replayReasoningContent: true` para reproducir el entrenamiento del adaptador.
- Licencia Apache-2.0 permite uso comercial, siempre que se respeten las obligaciones de atribución y el archivo LICENSE incluido; verificad que el modelo base Qwen4-35B-A3B mantiene también Apache-2.0 (así consta en los metadatos del repositorio).
- Idiomas soportados no declarados: el comportamiento multilingüe no está verificado.
- La model card indica que la build pasó pruebas de generación de texto, pregunta sobre imagen, llamada estructurada a herramienta y uso del resultado, pero no se detallan resultados de robustez ni de latencia.
- El repositorio es muy reciente (creado el mismo 25 de diciembre de 2026), con 0 descargas y 0 likes; la validación comunitaria es todavía inexistente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit
- Modelo base con adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados del adaptador: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente oh-my-pi (omp): https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Build sin adaptador (LayerFit MLX 8-bit): https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Otras builds del adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit, https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
