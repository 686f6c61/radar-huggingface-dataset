# netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit

## Resumen

`netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit` es una cuantización de 3 bits en formato MLX del modelo Qwen4 35B-A3B, con el adaptador `omp` de Harness Hub fusionado en los pesos. Lo publica NetProjects (25 de diciembre de 2026) para ejecución en Apple Silicon mediante oMLX, y no necesita adaptador separado. El modelo base, Qwen4-35B-A3B, es un transformer MoE de 35.000 millones de parámetros totales y unos 3.000 millones activos, según el identificador; el adaptador lo ajusta para actuar como cerebro del agente de programación oh-my-pi (`omp`) en los tres niveles de esfuerzo de razonamiento: `low`, `high` y `xhigh`.

La relevancia de esta build está en la combinación de tres factores: el recorte de tokens de salida por intento resuelto que reporta Harness Hub (entre un 21% y un 42% menos en SWE-bench Pro y hasta un 49% menos en Terminal-Bench 2.1 a esfuerzo `high`), un tamaño de repo de 30,9 GB que permite cargarlo en Macs de gama alta con memoria unificada, y la receta LayerFit, que asigna más bits a las capas sensibles y menos a las que no lo son. Incluye entrada de imagen, tool calling y la cabeza MTP.

El autor advierte de un compromiso medido por Harness Hub sobre el modelo sin cuantizar: la precisión baja en dos de los seis ajustes evaluados, con una caída de 5,7 puntos en Terminal-Bench 2.1 a `high` y de 5,2 puntos en SWE-bench Pro a `xhigh`, mientras que en los otros cuatro queda a menos de 3 puntos del modelo base. Además, la cuantización introduce su propia pérdida frente al BF16 fusionado, cuantificada en la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo `qwen4_moe` (transformer con atención estándar, atención lineal, expertos compartidos, enrutados y hyper-connections) |
| Parametros totales | 35B (según identificador del modelo; el recuento de parámetros no está verificado) |
| Parametros activos | 3B (A3B, según identificador) |
| Longitud de contexto | 131.072 tokens (configurado en el ejemplo de `models.yml` para omp); contexto máximo de generación sugerido: 65.536 tokens |
| Tipos de cuantizacion | 3-bit LayerFit MLX: rutados a 3 bits, atención y atención lineal a 4-8 bits por capa, expertos compartidos y hyper-connections a 8 bits, tabla n-gram de 12,8 GB a 4 bits (mapeable en memoria) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), librería `mlx` |
| Pipeline | image-text-to-text |
| Tamano del repo | 30,9 GB |
| Modelo base | `harness-hub/Qwen4-35B-A3B-omp-adapted` (y este sobre `Qwen/Qwen4-35B-A3B`) |
| Cabeza MTP | Incluida |
| Descargas / likes | 64 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen4 MoE: 35B de parámetros totales con unos 3B activos por token, con rutado de expertos y una mezcla de atención estándar y atención lineal en las capas, más expertos compartidos y hyper-connections. El adaptador `omp` tunea el modelo base para el agente de programación oh-my-pi en los esfuerzos `low`, `high` y `xhigh`; la ficha no detalla el dataset de entrenamiento del adaptador ni si se empleó RLHF, DPO u otra técnica.

La fusión se realizó como W + (alpha/r)·B·A en float32 sobre los pesos BF16 de Qwen4 (revisión `e45bb952`, con los pesos MTP actualizados), aplicando el adaptador `7a7e860f` a las 40 proyecciones de atención que entrena. Sobre ese modelo fusionado se aplica la receta LayerFit de NetProjects: asignación de bits por capa según sensibilidad medida. La fidelidad de la cuantización se midió contra el BF16 fusionado con los mismos token ids: 85,6% de acuerdo top-1 y KL medio de 0,104 en texto y código (7.488 posiciones en 24 ventanas), y 88,5% de acuerdo top-1 y KL de 0,146 en respuestas de chat (451 posiciones en 12 prompts).

## Capacidades

- Generación de texto y razonamiento en tres niveles de esfuerzo configurables (`low`, `high`, `xhigh`), gestionados por el chat template.
- Entrada de imagen junto con texto (pipeline `image-text-to-text`; la configuración de ejemplo de omp declara solo `input: [text]`).
- Tool calling y uso de herramientas de agente: `read`, `bash`, `edit`, `write`, `grep` y `glob`.
- Flujos de agente multi-turno con reenvío del razonamiento previo (`replayReasoningContent: true`).
- Cabeza MTP (multi-token prediction) incluida en los pesos, orientada a decodificación especulativa.
- Compresión de razonamiento: el adaptador reduce los tokens de salida por intento resuelto entre un 21% y un 42% en SWE-bench Pro y hasta un 49% en Terminal-Bench 2.1 (`high`), según Harness Hub.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación autónomo en local sobre Mac: el modelo se sirve con oMLX y se conecta a omp por API compatible con OpenAI; el adaptador está entrenado para el bucle de herramientas de omp (lectura, edición, shell, búsqueda) con reenvío de razonamiento entre turnos, lo que permite resolver tareas de repositorio sin salida a la nube.
- Corrección y edición de código en repositorios grandes: con 131.072 tokens de contexto en omp, el agente puede inspeccionar múltiples ficheros y mantener el estado de la tarea, y el ajuste a esfuerzo `low` o `high` reduce el gasto de tokens en intentos iterativos.
- Control de coste de tokens en agentes de CI: la reducción reportada del 21-42% en tokens por intento resuelto en SWE-bench Pro (modelo sin cuantizar) convierte la build en candidata para pipelines nocturnos de parcheo automático donde el volumen de salida domina el coste.
- Asistente de terminal con ejecución de comandos: el tool set evaluado (`read`, `bash`, `edit`, `write`, `grep`, `glob`) cubre diagnóstico y reparación de fallos de build desde una terminal controlada por el agente.
- Preguntas sobre imágenes dentro de un flujo conversacional: el pipeline `image-text-to-text` permite adjuntar capturas o diagramas a una conversación de depuración y usar el resultado en las llamadas a herramientas.
- Despliegue en portátil o equipo de escritorio Apple Silicon sin GPU dedicada: el formato MLX y las opciones de offload (`qwen4_ple_ssd_offload`, `moe_expert_offload_enabled`) permiten ejecutar la build en Macs con menos memoria unificada, descargando expertos o la tabla n-gram a SSD.
- Evaluación comparativa de cuantizaciones: las builds hermanas de 2,5, 4, 5, 6 y 8 bits permiten medir el equilibrio calidad/memoria con la receta LayerFit antes de fijar una versión de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks completos del modelo base Qwen4-35B-A3B en la información disponible. Los únicos datos numéricos proporcionados son del adaptador sin cuantizar medido por Harness Hub bajo omp 19.3.0, y la fidelidad de esta build frente al BF16 fusionado:

| Prueba | Métrica | Valor |
|---|---|---|
| SWE-bench Pro (51 tareas más duras) | Reducción de tokens de salida por intento resuelto | 21% a 42% menos |
| Terminal-Bench 2.1, `low` | Reducción de tokens de salida | 39% menos |
| Terminal-Bench 2.1, `high` | Reducción de tokens de salida | 49% menos |
| Terminal-Bench 2.1, `xhigh` | Reducción de tokens de salida | Aproximadamente igual |
| Terminal-Bench 2.1, `high` | Precisión frente al base | −5,7 puntos (IC 95%: −11,0 a −0,2) |
| SWE-bench Pro, `xhigh` | Precisión frente al base | −5,2 puntos (IC 95%: −11,1 a 0,0) |
| Otros cuatro ajustes | Precisión frente al base | Dentro de 3 puntos |
| Texto y código, BF16 fusionado vs. esta build (24 ventanas, 7.488 posiciones) | Acuerdo top-1 / KL medio (top-64) | 85,6% / 0,104 |
| Chat, BF16 fusionado vs. esta build (12 prompts, 451 posiciones) | Acuerdo top-1 / KL medio (top-64) | 88,5% / 0,146 |

Advertencia explícita del autor: las cifras de SWE-bench Pro y Terminal-Bench 2.1 son mediciones de Harness Hub sobre el modelo sin cuantizar, no de esta build.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo pesa 30,9 GB, por lo que la carga completa de pesos requiere al menos unos 32 GB de memoria unificada; el autor no publica una cifra oficial de VRAM. La información de parámetros no está verificada y no se debe inferir el tamaño de pesos ni la VRAM a partir de ella.
- GPU: Apple Silicon únicamente (formato MLX); no utilizable en GPUs NVIDIA o AMD con el runtime indicado.
- Disponibilidad en consumer: orientada a Macs con memoria unificada de gama alta; en Macs más pequeños el autor remite a las opciones `qwen4_ple_ssd_offload` y `moe_expert_offload_enabled` de oMLX para descargar a SSD la tabla n-gram (12,8 GB, 4 bits, mapeable en memoria) y los expertos MoE.
- Despliegue: oMLX (Homebrew, probado con la versión 0.8.7) con el runtime Qwen4, o el runner offline incluido `run_qwen4.py`; para GGUF existe la build hermana `Qwen4-35B-A3B-omp-adapted-GGUF` para llama.cpp. No está soportado en vLLM ni TGI según la información disponible.
- Dependencias probadas del runner offline: Python de oMLX, `transformers==5.25.1`, `xgrammar==0.2.9`, `torch==2.15.0`, `torchvision==0.29.2`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit` | 35B totales / 3B activos (no verificado) | 131.072 | 3-bit LayerFit, MLX, 30,9 GB | Apache 2.0 | Hugging Face, oMLX |
| `harness-hub/Qwen4-35B-A3B-omp-adapted` (base de esta build) | Igual que Qwen4-35B-A3B | No disponible | BF16 fusionado | Apache 2.0 | Hugging Face |
| `netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit` | Igual | 131.072 | 2,5-bit LayerFit, MLX | Apache 2.0 | Hugging Face |
| `netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit` | Igual | 131.072 | 4-bit LayerFit, MLX | Apache 2.0 | Hugging Face |
| `netprojects/Qwen4-35B-A3B-omp-adapted-GGUF` | Igual | No disponible | GGUF (llama.cpp) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks del modelo base ni de las builds hermanas para comparar rendimiento relativo entre ellas.

## Limitaciones y advertencias

- La precisión cae en dos de los seis ajustes evaluados por Harness Hub: −5,7 puntos en Terminal-Bench 2.1 a `high` y −5,2 puntos en SWE-bench Pro a `xhigh`, con intervalos de confianza que rozan cero en el límite superior. Para tareas donde la precisión en `xhigh` sea crítica, conviene validar contra la build de más bits o el BF16.
- Pérdida adicional por cuantización: frente al BF16 fusionado, el acuerdo top-1 es del 85,6% en texto/código y del 88,5% en chat, con KL de 0,104 y 0,146; el autor no publica la caída de precisión en benchmarks atribuible solo a los 3 bits.
- El recuento de parámetros no está verificado según la propia ficha; las cifras 35B/3B proceden del identificador y no han de usarse para inferir VRAM.
- Exclusivo de Apple Silicon con runtime oMLX: no hay soporte documentado para vLLM, TGI ni GPUs CUDA en esta build.
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe más allá de la del modelo base, que tampoco se detalla.
- Riesgo de alucinación no medido en la información disponible; como modelo de agente con acceso a `bash` y `write`, debe ejecutarse en un entorno aislado.
- Licencia Apache 2.0: permite uso comercial, pero las cifras de mejora del adaptador son mediciones de Harness Hub y el autor no las respalda para esta cuantización.
- El reenvío de razonamiento entre turnos (`replayReasoningContent: true`) es parte del comportamiento de entrenamiento del adaptador; desactivarlo cambia las condiciones de uso para las que el modelo fue ajustado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-3bit
- Modelo base (adaptador): https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted
- Resultados del adaptador según Harness Hub: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted#results
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Agente oh-my-pi (omp): https://github.com/can1357/oh-my-pi
- Runtime oMLX: https://github.com/jundot/omlx
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Guía de ejecución de Qwen4: https://huggingface.co/spaces/netprojects/README/blob/main/guides/qwen4.md
- Builds hermanas: https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-2.5bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-4bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-5bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-6bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-LayerFit-MLX-8bit · https://huggingface.co/netprojects/Qwen4-35B-A3B-omp-adapted-GGUF
- Build LayerFit MLX 3-bit sin adaptador: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Sitio del autor: https://netprojects.com
