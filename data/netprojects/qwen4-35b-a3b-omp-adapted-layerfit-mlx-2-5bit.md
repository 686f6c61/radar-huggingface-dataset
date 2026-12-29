# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit

## Resumen

Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit es una distribucion cuantizada en 2,5 bits del modelo Qwen4-35B-A3B de Qwen, con el adaptador omp de Harness Hub ya fusionado en los pesos y empaquetada en formato MLX para Apple Silicon. La publica el usuario netprojects (NetProjects) el 25 de diciembre de 2026. Su proposito es ejecutar el agente de programacion oh-my-pi (omp) en Macs, sin necesidad de cargar un adaptador LoRA por separado.

El modelo base es un MoE de 35.000 millones de parametros totales y 3.000 millones activos (de ahi la nomenclatura A3B), con atencion estandar y atencion lineal en un esquema hibrido. Esta build aplica la receta de cuantizacion propietaria LayerFit: mantiene en 8 bits las rutas siempre activas (atencion, atencion lineal, expertos compartidos y hyper-connections), baja los expertos enrutados a 2 bits (con 16 de sus 120 matrices en 3 bits) y guarda la tabla n-gram de 12,8 GB en 4 bits con posibilidad de mapeo en memoria. El repositorio ocupa 27,8 GB en safetensors.

Su relevancia practica es concreta: permite que un agente de codigo con tool calling, entrada de imagen y modo de razonamiento configurable se ejecute en local sobre hardware Apple Silicon, ofreciendo el ajuste que Harness Hub hizo para reducir el numero de tokens de salida por intento resuelto en tareas de ingenieria de software, a cambio de una perdida medible de fidelidad frente al modelo BF16 fusionado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE hibrida (atencion estandar + atencion lineal, expertos compartidos y enrutados, hyper-connections, cabeza MTP) |
| Parametros totales | 35B (segun nomenclatura del modelo; recuento no verificado por el autor del repo) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 131.072 tokens (valor configurado en el ejemplo de integracion con omp); maxTokens de salida 65.536 |
| Tipos de cuantizacion | LayerFit 2,5 bits: rutas siempre activas en 8 bits; expertos enrutados en 2 bits con 16/120 matrices en 3 bits; tabla n-gram (12,8 GB) en 4 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (la libreria declarada es `mlx`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 en su variante MoE 35B-A3B: capas con atencion estandar combinadas con atencion lineal, expertos compartidos de activacion permanente, expertos enrutados dispersos y hyper-connections, ademas de una cabeza MTP (multi-token prediction) incluida en esta build. El adaptador omp de Harness Hub se fusiono en los pesos BF16 de Qwen4 (revision `e45bb952`, con los pesos MTP actualizados) mediante la formula W + (alpha/r)·B·A en float32, sobre las 40 proyecciones de atencion que entrena el adaptador (revision `7a7e860f`).

Sobre entrenamiento no se publican datos en la informacion disponible: no consta el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO. Lo que si se documenta es el proceso de cuantizacion LayerFit, que asigna mas bits donde la sensibilidad medida es mayor y menos donde no afecta. El resultado frente a los pesos BF16 fusionados, con los mismos token ids, es una coincidencia top-1 del 77,5% (KL medio top-64 de 0,271) en texto y codigo plano sobre 7.488 posiciones, y del 83,8% (KL medio 0,297) en respuestas de chat sobre 451 posiciones.

## Capacidades

- Generacion de texto y respuestas conversacionales en formato chat.
- Entrada de imagen (pipeline `image-text-to-text`); la model card confirma que la entrada de imagen esta incluida en esta build.
- Tool calling y function calling: la build paso una llamada estructurada a herramienta y el uso del resultado de esa herramienta.
- Uso como agente de programacion con oh-my-pi (omp) con el conjunto de herramientas evaluado por Harness Hub: read, bash, edit, write, grep y glob.
- Modo de razonamiento configurable en tres niveles: `low`, `high` y `xhigh`, seleccionables por peticion o como valor por defecto del modelo en oMLX.
- Reenvio del contenido de razonamiento entre turnos (`replayReasoningContent: true`), tal como se entreno el adaptador.
- Cabeza MTP incluida, pensada para decodificacion especulativa.
- Capacidades multilingues: no disponible (el repo no declara idiomas).

## Casos de uso

- Agente de programacion local en Mac: con oMLX sirviendo el modelo en `http://localhost:8000/v1` y omp configurado como proveedor, el modelo ejecuta ciclos de lectura, edicion y ejecucion de comandos sobre un repositorio, con 131.072 tokens de ventana para sostener el contexto de varios ficheros.
- Refactorizacion asistida de codebases medianas: la ventana de 131.072 tokens permite cargar varios ficheros y el historial de cambios en una sola conversacion, y el modo `replayReasoningContent` mantiene la coherencia entre pasos.
- Automatizacion de tareas de terminal: el modelo fue ajustado con Terminal-Bench 2.1 como referencia; con las herramientas bash y read puede encadenar comandos y verificar resultados dentro del mismo turno agente.
- Inferencia offline sin red: el runner incluido `run_qwen4.py` se ejecuta con `HF_HUB_OFFLINE=1`, adecuado para entornos aislados o auditorias de codigo que no pueden salir a Internet.
- Asistente multimodal sobre capturas: el pipeline image-text-to-text permite preguntar sobre imagenes (por ejemplo, capturas de error o diagramas) junto con texto, sin cambiar de modelo.
- Despliegue en Macs con memoria limitada: las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX descargan parte de los pesos a SSD, lo que permite servir la build en equipos con menos memoria unificada que la requerida para tenerla entera en RAM.
- Evaluacion comparativa de cuantizaciones: al existir builds de 2,5, 3, 4, 5, 6 y 8 bits del mismo modelo fusionado, sirve para medir el intercambio entre tamano y fidelidad antes de fijar una version en produccion.

## Benchmarks y rendimiento

Resultados reportados por Harness Hub para el modelo completo sin cuantizar bajo omp 19.3.0 (no son mediciones de esta build):

| Metrica | Resultado |
|---|---|
| Tokens de salida por intento resuelto, SWE-bench Pro (51 tareas mas dificiles) | 21 a 42% menos que el modelo base |
| Tokens de salida por intento resuelto, Terminal-Bench 2.1 | 39% menos en `low`, 49% menos en `high`, aproximadamente igual en `xhigh` |
| Precision, Terminal-Bench 2.1 en `high` | -5,7 puntos frente al base (IC 95%: -11,0 a -0,2) |
| Precision, SWE-bench Pro en `xhigh` | -5,2 puntos frente al base (IC 95%: -11,1 a 0,0) |
| Precision en los otros cuatro ajustes | dentro de 3 puntos del base |

Fidelidad de esta build frente a los pesos BF16 fusionados del mismo modelo adaptado:

| Conjunto de prueba | Posiciones | Coincidencia top-1 | KL medio (top-64) |
|---|---|---|---|
| Texto y codigo plano (24 ventanas) | 7.488 | 77,5% | 0,271 |
| Respuestas de chat (12 prompts) | 451 | 83,8% | 0,297 |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: Apple Silicon; la libreria declarada es MLX y el runtime probado es el Qwen4 de oMLX 0.8.7 instalado via Homebrew.
- Tamano del repo: 27,8 GB, lo que marca una cota inferior de memoria unificada; el autor no indica un minimo verificado.
- Alivio de memoria: oMLX ofrece `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` para Macs pequenos; la tabla n-gram de 12,8 GB, al estar en 4 bits, puede mapearse en memoria desde disco.
- GPU NVIDIA y consumer de escritorio: no disponible; no se documenta ejecucion fuera de Apple Silicon ni pesos GGUF en este repositorio (existe una build GGUF aparte del mismo autor).
- Opciones de despliegue: servidor `omlx serve` con API compatible con OpenAI (`/v1`), o el runner offline incluido `run_qwen4.py`.
- Dependencias del runner: `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0` y `torchvision==0.29.2`, instaladas en un directorio `.processor-deps` y lanzadas con el interprete de oMLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Esta build (omp adapted LayerFit MLX 2,5 bits) | 35B totales / 3B activos | 131.072 tokens (configurado) | LayerFit 2,5 bits | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit | 35B / 3B activos | no disponible | LayerFit 3 bits | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit | 35B / 3B activos | no disponible | LayerFit 4 bits | Apache 2.0 | MLX safetensors |
| Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit | 35B / 3B activos | no disponible | LayerFit 8 bits | Apache 2.0 | MLX safetensors |
| harness-hub/Qwen4-35B-A3B-omp-adapted | 35B / 3B activos | no disponible | BF16 sin cuantizar | no disponible | safetensors |
| Qwen4-35B-A3B-omp-adapted GGUF | 35B / 3B activos | no disponible | GGUF (bits no detallados) | Apache 2.0 | GGUF |

Todas las builds del mismo autor comparten la receta LayerFit y difieren unicamente en los bits asignados; la 2,5 bits es la mas agresiva de la familia publicada por netprojects, y la GGUF es la alternativa para runtimes fuera de MLX.

## Limitaciones y advertencias

- La coincidencia top-1 frente al BF16 fusionado es del 77,5% en texto y codigo y del 83,8% en chat: una parte apreciable de las predicciones diverge, algo esperable en una cuantizacion de 2,5 bits en los expertos enrutados.
- Los ahorros de tokens y las perdidas de precision que cita la model card fueron medidos por Harness Hub sobre el modelo sin cuantizar bajo omp 19.3.0; no son mediciones de esta build.
- El adaptador reduce la precision en dos de los seis ajustes reportados, con Terminal-Bench 2.1 en `high` y SWE-bench Pro en `xhigh` por debajo del modelo base; no conviene asumir ganancia uniforme en todas las tareas.
- El ejemplo de configuracion de omp usa `supportsReasoningEffort: false` y `--thinking off` para que el nivel de razonamiento lo fije el servidor; omitirlo en el cliente puede producir un comportamiento de razonamiento distinto al entrenado.
- La build solo se ha probado con el runtime Qwen4 de oMLX 0.8.7 y con MLX; no hay evidencia publicada de funcionamiento en llama.cpp, vLLM o TGI.
- Idiomas soportados: no disponible; no debe asumirse cobertura multilingue sin verificar el modelo base Qwen4-35B-A3B.
- Riesgo de alucinacion en generacion de codigo no evaluado en los datos proporcionados.
- El recuento de parametros, el tamano de pesos y la VRAM no estan verificados por el autor del repositorio; el dato verificable es el tamano del repo, 27,8 GB.
- La licencia Apache 2.0 la declara el repositorio, no la model card de Qwen4-35B-A3B en la informacion disponible; conviene contrastar las condiciones del modelo base antes de uso comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit
- Modelo base adaptado: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados reportados por Harness Hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Modelo Qwen4 original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente oh-my-pi (omp): https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Build LayerFit 2,5 bits sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Build LayerFit 3 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit
- Build LayerFit 4 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit
- Build LayerFit 5 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit
- Build LayerFit 6 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit
- Build LayerFit 8 bits: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit
- Build GGUF: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GG
- Guia de ejecucion de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Web de NetProjects: https://netprojects.com
