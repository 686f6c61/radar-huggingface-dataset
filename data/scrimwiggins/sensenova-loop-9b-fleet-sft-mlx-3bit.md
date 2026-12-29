# scrimWiggins/SenseNova-Loop-9B-Fleet-SFT-MLX-3bit

## Resumen
SenseNova-Loop-9B-Fleet-SFT-MLX-3bit es una build cuantizada en formato MLX de 3 bits del modelo SenseNova-Loop-9B-Fleet-SFT, publicada por el usuario scrimWiggins. Emplea cuantizacion mixta LayerFit (3 bits), mantiene routers y normalizaciones en FP32 e incluye la cabeza MTP (multi-token prediction). El LoRA de la fine-tune Fleet-SFT ya esta fusionado dentro del checkpoint cuantizado, por lo que no requiere aplicar adaptadores adicionales. Es una build exclusivamente de texto: la torre de vision se ha omitido.

El objetivo es proporcionar una implementacion optimizada para Apple Silicon (Memoria Unificada), con un servidor compatible OpenAI incluido que aprovecha kernels fusionados (mlx-kda GDN), MTP de 4 bits y cache de prefijos de doble slot. Segun las mediciones del autor en un M4 con 16 GB, el despliegue alcanza 14,61 tok/s en decodificacion (frente a 7,21 tok/s de una base llama.cpp con mmproj) y 16,71 tok/s en un flujo multi-turno de uso de herramientas, sin incremento de swap.

Su relevancia actual radica en mostrar una via practica para ejecutar un modelo de 9B con soporte de tool calling y agentes en hardware consumer de Apple, aunque los benchmarks completos se midieron sobre el GGUF Q4_K_M padre, no sobre esta build 3-bit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SenseNova-Loop (transformador con implementacion personalizada `sensenova_loop.py`, segun la model card) |
| Parametros totales | 9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de la model card menciona 4.303 tokens en cache de prefijos, pero no especifica la ventana maxima) |
| Tipos de cuantizacion | 3 bits en precisión mixta (LayerFit), routers y normas en FP32, MTP en 4 bits |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | MLX-safetensors (`model-00001-of-00001.safetensors`, `mtp.safetensors`, `model.fp32norms.safetensors`) |

## Arquitectura y entrenamiento
La model card describe esta build como una cuantizacion LayerFit de precision mixta en 3 bits del modelo SenseNova-Loop-9B-Fleet-SFT, con el adaptador LoRA de Fleet-SFT ya fusionado en el checkpoint. Se preservan en FP32 los routers y las capas de normalizacion, y se incluye la cabeza MTP (multi-token prediction). La implementacion del modelo se distribuye como codigo personalizado (`sensenova_loop.py`), lo que exige activar `trust_remote_code` tras revisarlo. Esta build es solo de texto: la torre de vision no se incluye, y para uso multimodal debe emplearse el repositorio GGUF padre con su archivo `mmproj`.

No se proporcionan datos sobre el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni el procedimiento de alineamiento (RLHF/DPO) del modelo base o de la fine-tune Fleet-SFT. Las mejoras de rendimiento reportadas (7,21 a 14,61 tok/s decodificacion en un M4 de 16 GB) se atribuyen explicitamente a la pila de cuantizacion y servicio para Apple Silicon (LayerFit 3-bit, kernels fusionados GDN de `mlx-kda`, MTP en 4 bits y cache de prefijos de doble slot), no a los pesos de la fine-tune, que segun el autor igualan la velocidad base dentro de la variacion de medida.

## Capacidades
- Generacion de texto conversacional (`pipeline_tag: text-generation`).
- Tool calling / function calling, con soporte explicitado en las etiquetas y en el servidor incluido.
- Uso como agente en bucles multi-turno con herramientas (evaluado en el flujo de 16,71 tok/s).
- Prediccion multi-token (cabeza MTP) para acelerar la decodificacion.
- Modo de razonamiento controlable: la card menciona las etiquetas think y la opcion `enable_thinking` (las pruebas locales se ejecutaron con thinking desactivado).
- Cache de prefijos de doble slot en el servidor OpenAI-compatible, que reduce el TTFT en contextos repetidos.
- No incluye capacidades de vision en esta build (torre omitida).
- Capacidades multilingues: no disponibles (idiomas no especificados).

## Casos de uso
- Asistentes locales en Mac con Apple Silicon: el checkpoint esta cuantizado para MLX y cabe en 16 GB de memoria unificada con un pico medido de 8,30 GiB y 0 MB de swap, lo que permite ejecutar un modelo de 9B en un portatil M4 sin echar mano de la nube.
- Agentes que invocan herramientas en bucles multi-turno: el servidor OpenAI-compatible incluido (`sn9b_mlx_server.py`) gestiona tool calling con cache de prefijos, lo que lo hace adecuado para flujos de automatizacion de tareas locales (calendario, shell, APIs).
- Prototipado de agentes con privacidad de datos: al correr completamente en local en memoria unificada, permite elaborar pipelines de anonimizacion o enrutamiento de herramientas sobre informacion sensible sin enviarla a servicios externos.
- Integracion con clientes OpenAI-compatible: el servidor expuesto en `--host 127.0.0.1 --port 8045` con `--served-model-name` permite conectar SDKs y tools existentes (Python OpenAI SDK, LangChain, etc.) sin cambios de codigo.
- Evaluacion de tecnicas de aceleracion en Apple Silicon: sirve como banco de pruebas reproducible para medir el efecto de kernels fusionados, MTP y cache de prefijos frente a llama.cpp, dado que el autor publica cifras comparativas y scripts.
- Generacion de codigo asistida fuera de linea en entornos restringidos: el modelo base apunta a una familia orientada a tool calling y agentes, y el despliegue local evita dependencias de red, util para entornos de desarrollo aislados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, BFCL) en la informacion disponible sobre esta build MLX 3-bit. La card indica que la suite completa en A100 (BFCL, GSM8K, HumanEval, IFEval) se midio sobre el GGUF Q4_K_M padre y que, en esa suite pareada, IFEval prompt-strict cayo 12,20 puntos porcentuales y BFCL irrelevance 10,00 puntos frente a Base.

En la evaluacion local Eval-36 del propio autor sobre esta build (un worker, temperatura 0,0, maximo 2.048 tokens, thinking desactivado):

| Metrica | Resultado |
|---|---:|
| Tareas totales / tareas con herramientas observadas | 36 / 32 |
| Tasa de acierto de herramienta observada (subconjunto) | 87,50% |
| Tasa de emision de llamada a herramienta (subconjunto) | 93,75% |
| Tasa de respuesta no vacia (todas) | 100% |
| Tasa de JSON valido (todas) | 100% |
| Tiempo total | 1.531,2 s |

El autor advierte de que estas cifras no estan estrictamente emparejadas con la evaluacion A100 (el GGUF uso thinking activado y `--reasoning-format deepseek`), y que solo publica estadisticas agregadas sin prompts ni IDs de tarea.

Rendimiento observado en M4 de 16 GB (memoria unificada):

| Configuracion | Decodificacion | Relativa a base |
|---|---:|---:|
| Baseline llama.cpp con mmproj | 7,21 tok/s | 1,00x |
| llama.cpp MTP nativo n=3, solo texto | 9,84 tok/s | 1,36x |
| MLX LayerFit 3-bit estandar | 10,65 tok/s | 1,48x |
| MLX + kernels fusionados mlx-kda | 10,93 tok/s | 1,52x |
| MLX + MTP 4-bit k=3 + cache prefijos doble slot | 14,61 tok/s | 2,03x |
| Bucle multi-turno con herramientas en vivo | 16,71 tok/s | 2,32x |

En la configuracion de 14,61 tok/s se midio TTFT caliente en 4,3K de 1,01 s con 4.303 tokens en cache, prefill en frio de 84,5 tok/s y 8,30 GiB de memoria wired con 0 MB de aumento de swap. Las cargas de trabajo difieren entre filas y las ratios son ilustrativas.

## Requisitos de hardware
- Pico de memoria: 8,30 GiB de memoria wired en un M4 de 16 GB con la configuracion de maxima velocidad (datos del autor). Tamano del repositorio: 4,4 GB.
- Plataforma: exclusivamente Apple Silicon con MLX; requiere Python 3.11 o superior.
- GPU recomendadas: Apple M4 con 16 GB de memoria unificada es la referencia medida. Otras variantes de Apple Silicon (M1/M2/M3/M4 con >= 16 GB) son el objetivo declarado, aunque no se publican mediciones para ellas.
- No cabe en GPU consumer NVIDIA en este formato: los pesos son MLX (no GGUF ni safetensors estandar con implementacion mainstream), aunque la variante cuantizada de 3 bits sugiere un uso de memoria aproximado de 4-5 GB de pesos mas overhead.
- Opciones de despliegue: `mlx_lm` (>= 0.32) para inferencia directa; servidor OpenAI-compatible incluido (`scripts/sn9b_mlx_server.py`) con opciones `--mlx-kda`, `--mtp --mtp-bits 4 --mtp-k 3`, `--prefix-cache`. Para llama.cpp/vLLM/TGI/Ollama habria que acudir al repositorio padre en GGUF; no disponible para este checkpoint MLX.
- Latencia y throughput: 14,61 tok/s de decodificacion y TTFT de 1,01 s con 4,3K en cache (M4 16 GB); prefill en frio 84,5 tok/s; 16,71 tok/s en flujo multi-turno de herramientas.
- Dependencias extra: `mlx-lm>=0.32`, `huggingface_hub`, y los repositorios `sensenova-loop-mlx` y `mlx-kda` clonados en `SN9B_REPOS_DIR` para el servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SenseNova-Loop-9B-Fleet-SFT-MLX-3bit (este) | 9B (sin verificar) | no disponible | MLX, 3-bit mixto, solo texto | apache-2.0 | 0 descargas, 0 likes en HF |
| SenseNova-Loop-9B-Fleet-SFT (padre) | 9B (sin verificar) | no disponible | GGUF Q4_K_M con mmproj, multimodal | apache-2.0 | bajo el mismo autor |
| Baseline llama.cpp con mmproj (referencia de la card) | no disponible | no disponible | GGUF | no disponible | 7,21 tok/s decodificacion en M4 |

No se dispone de datos sobre alternativas de terceros comparables en la informacion proporcionada; las unicas referencias son el modelo padre y la linea base llama.cpp descritos por el autor.

## Limitaciones y advertencias
- Recuento de parametros sin verificar: el autor indica explicitamente que el alcance del recuento no esta verificado y no debe inferirse tamano ni VRAM a partir de el.
- Esta build es solo texto: no incluye la torre de vision. Para capacidades multimodales hay que usar el repositorio GGUF padre con `mmproj`.
- Requiere `trust_remote_code` por el codigo personalizado `sensenova_loop.py`: debe revisarse antes de habilitarlo.
- Riesgo de alucinacion: no se publica un estudio especifico; en la suite pareada del padre, BFCL irrelevance empeoro 10,00 puntos porcentuales frente a Base, lo que indica mayor tendencia a responder cuando la herramienta no es relevante.
- Caida de IFEval prompt-strict de 12,20 puntos porcentuales frente a Base en la suite pareada del GGUF padre.
- Los benchmarks A100 no se midieron sobre esta build 3-bit: la evaluacion local Eval-36 solo esta emparejada parcialmente (thinking desactivado) y publica unicamente agregados, sin prompts ni IDs de tarea.
- Las cifras de rendimiento son mediciones en un unico M4 de 16 GB con cargas no controladas entre filas; no son garantias.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base y de las dependencias (no se detallan en la card).
- No debe fusionarse de nuevo el adaptador LoRA en este checkpoint, que ya esta fusionado.
- Idiomas soportados no disponibles: no hay garantia de cobertura multilingue.
- Adopcion minima (0 descargas, 0 likes): es un artefacto reciente (creado el 2026-12-29) sin validacion externa de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/scrimWiggins/SenseNova-Loop-9B-Fleet-SFT-MLX-3bit
- Modelo base: https://huggingface.co/scrimWiggins/SenseNova-Loop-9B-Fleet-SFT
- Repositorio `sensenova-loop-mlx`: https://github.com/internet-projects/sensenova-loop-mlx
- Repositorio `mlx-kda`: https://github.com/rachittshah/mlx-kda
