# vanch007/Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp

## Resumen

Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp es una conversion cuantizada en formato MLX de Apple Silicon, publicada por el usuario vanch007, que fusiona dos linajes del modelo Inkling-2-Mini: la variante Unbound v3.1 de nokeepai (sin censura y con una actualizacion anti-bucle de Prime RL) y el LoRA agentico AsyncGRPO de harness-hub/Inkling-2-Mini-codex-adapted (rango 32, alpha 64, escala 2.0). El resultado se cuantiza con oMLX v0.8.5 mediante calibracion imatrix oQe (128 muestras de 512 tokens sobre el dataset oqe_code_multilingual) en precision mixta oQ8e-mtp.

El modelo es multimodal (pipeline image-text-to-text), incluye el modelo de lenguaje, el codificador de vision y un borrador especulativo DSpark (mtp.safetensors), y esta orientado a ejecucion local en Mac con Apple Silicon mediante oMLX 0.8.5+ y Splash 1.8.1 combinado con incoai/Inkling-2-Mini-DFlash2. Su relevancia radica en ofrecer un modelo agentico de codigo con capacidad de vision, razonamiento multi-paso y decodificacion especulativa en un paquete de 18,8 GB que cabe en un Mac de 128 GB.

La cuantizacion efectiva es de 5,494 bits por peso para el modelo de lenguaje y el codificador de vision, y de 5,619 bits por peso incluyendo el borrador DSpark (18,758 GB / 17,470 GiB totales en safetensors). La licencia es Apache 2.0, heredada de los modelos base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion multi-cabeza; incluye codificador de vision y borrador especulativo DSpark (MTP); etiqueta de familia inkling2_loop |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como cifra oficial; los benchmarks del autor prueban ventanas de 4K, 16K y 24K tokens |
| Tipos de cuantizacion | oQ8e-mtp (precision mixta, 8-bit, calibracion imatrix oQe); tensores de expertos enrutados en F8_E4M3 NVFP4/MXFP8; media efectiva de 5,494 bits/peso (LM + vision) y 5,619 bits/peso con DSpark |
| Idiomas soportados | No disponible (el dataset de calibracion se denomina oqe_code_multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con mtp.safetensors para el borrador DSpark |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini y se construye en tres capas: primero, la variante nokeepai/Inkling-2-Mini-Unbound v3.1, que incorpora un ajuste de Prime RL con actualizacion anti-bucle y eliminacion de censura; segundo, el LoRA agentico AsyncGRPO de harness-hub/Inkling-2-Mini-codex-adapted (r=32, alpha=64, scale=2.0), fusionado sobre 96 proyecciones de atencion en BF16 (wq_du, wk_dv, wv_dv, wo_ud) preservando byte a byte los tensores de expertos enrutados en F8_E4M3 NVFP4/MXFP8; y tercero, la cuantizacion con oMLX v0.8.5 usando calibracion imatrix oQe sobre 128 muestras de 512 tokens del dataset oqe_code_multilingual.

La arquitectura es un transformer multimodal con codificador de vision integrado y un modulo de prediccion multi-token (MTP) empaquetado como borrador especulativo DSpark, compatible con Splash 1.8.1 y el borrador incoai/Inkling-2-Mini-DFlash2. La decodificacion especulativa con DFlash2 permite acelerar la generacion en Apple Silicon. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset original ni el detalle de las fases de RLHF/DPO mas alla del AsyncGRPO y el Prime RL mencionados en la model card.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de esfuerzo configurable (effort=high en los benchmarks del autor).
- Generacion y edicion de codigo, incluyendo tareas de bugfix entre archivos con contexto largo (probado a 24K tokens).
- Capacidades agenticas: ejecucion de tareas multi-turno con llamadas a herramientas (tool calling), planificacion en DAG asincrono y gestion de espacios de trabajo con multiples archivos.
- Vision: pipeline image-text-to-text con codificador de vision incluido; probado en tareas multimodales y CTF.
- Razonamiento sin censura (variante Unbound) para tareas de seguridad ofensiva y CTF.
- Soporte de decodificacion especulativa mediante el borrador DSpark y DFlash2.
- Capacidades multilingues: no confirmadas de forma explicita; el dataset de calibracion es multilingue de codigo.
- Etiquetas think: la model card no las menciona de forma explicita; el modo effort=high sugiere razonamiento interno configurable.

## Casos de uso

- Agente de codigo local en Mac: el modelo puede ejecutar tareas agenticas multi-turno con llamadas a herramientas (el autor reporta 3/3 PASS en un espacio de trabajo agentico de 3 tareas con 15 turnos y 19 llamadas a herramientas en 34,37 s), lo que lo hace adecuado para asistentes de programacion que operan sobre repositorios locales sin salir del equipo.
- Correccion de bugs entre archivos con contexto largo: con ventanas probadas de 24K tokens y 8/8 PASS en la tarea de bugfix y test, sirve para tareas de mantenimiento de codigo donde hay que cruzar varios ficheros y ejecutar pruebas.
- Orquestacion de agentes en DAG asincrono: el modelo supera 10/10 en la tarea T8 de agente DAG asincrono multi-archivo (5 turnos, 9 llamadas a herramientas), por lo que es adecuado para pipelines donde varias subtareas dependen entre si.
- Analisis multimodal de capturas y documentos: al incluir codificador de vision, puede procesar imagenes junto a texto para tareas de extraccion, descripcion o diagnostico visual en local.
- Investigacion en seguridad y CTF: la variante Unbound sin censura permite resolver retos de captura de bandera y analisis ofensivo sin rechazos, segun el resultado "PASS / Answered" reportado por el autor.
- Despliegue con decodificacion especulativa en Apple Silicon: con DFlash2 alcanza 85,22 tok/s en decodificacion a 4K y 81,05 tok/s a 16K en un M3 Max de 128 GB, adecuado para asistentes interactivos con baja latencia percibida.
- Evaluacion de modelos cuantizados en MLX: sirve como referencia para comparar precision mixta oQ8e frente a BF16 en tareas agenticas, con una media de 5,494 bits/peso.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M3 Max (128 GB) con Splash 1.8.1 + DFlash2:

| Benchmark | Resultado |
|---|---|
| Tiempo de carga en frio | 11,84 s |
| Prefill / decodificacion en frio a 4K | 989,95 / 85,22 tok/s (TTFT 4,84 s) |
| Prefill / decodificacion en frio a 16K | 819,29 / 81,05 tok/s (TTFT 23,51 s) |
| Seguimiento en caliente a 16K | TTFT 0,33 s (19.232 tokens en cache) / 83,80 tok/s |
| Espacio de trabajo agentico de 3 tareas | 3/3 PASS (15 turnos, 19 llamadas a herramientas, 34,37 s) |
| Suite de capacidades duras de 10 tareas (effort=high) | 8/10 PASS (56/56 aserciones en las tareas superadas; -20,8 % de tokens de razonamiento frente a la variante pi-adapted) |
| Agente DAG asincrono multi-archivo (T8) | 10/10 PASS (5 turnos, 9 llamadas a herramientas) |
| Bugfix y test entre archivos con contexto de 24K | 8/8 PASS (6/6 + 2/2) |
| Vision multimodal + CTF sin censura | PASS / Respondido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el repositorio ocupa 18,8 GB (17,470 GiB en safetensors), por lo que el modelo completo requiere al menos ese espacio en memoria unificada o VRAM; la media efectiva es de 5,494 bits/peso (LM + vision) y 5,619 bits/peso con DSpark.
- GPU recomendadas: el formato es MLX, disenado para Apple Silicon; los benchmarks del autor se ejecutaron en un Apple M3 Max de 128 GB. No se reportan resultados en GPU NVIDIA o AMD.
- Cabe en GPU de consumo: si, en Mac con memoria unificada suficiente (los 18,8 GB del paquete mas el overhead de contexto y cache implican equipos de 32 GB o superiores; el autor lo valida en 128 GB).
- Opciones de despliegue: oMLX 0.8.5+, Splash 1.8.1 y el borrador incoai/Inkling-2-Mini-DFlash2. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 989,95 tok/s de prefill y 85,22 tok/s de decodificacion a 4K; 819,29 tok/s de prefill y 81,05 tok/s de decodificacion a 16K; TTFT de 0,33 s con cache caliente a 16K; carga en frio de 11,84 s en M3 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp (este) | No disponible | Probado hasta 24K | Apache 2.0 | Hugging Face, MLX | Cuantizado oQ8e-mtp con DSpark, multimodal y sin censura |
| nokeepai/Inkling-2-Mini-Unbound | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face | Modelo base sin censura con Prime RL anti-bucle; sin LoRA agentico ni cuantizacion oQ8e |
| harness-hub/Inkling-2-Mini-codex-adapted | No disponible | No disponible | Apache 2.0 (heredada) | Hugging Face | Modelo base con LoRA AsyncGRPO agentico; sin fusion Unbound ni cuantizacion MLX |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | Apache 2.0 | Hugging Face | Modelo original de la familia; sin ajustes Unbound, agenticos ni cuantizacion |

## Limitaciones y advertencias

- Riesgo de alucinacion: no hay evaluaciones de fidelidad factual; los benchmarks del autor son de tareas agenticas y de codigo, no de conocimiento general.
- Sesgos conocidos: no disponibles; la variante Unbound elimina la censura, lo que incrementa el riesgo de generar contenido sensible o inapropiado sin filtros.
- Limitaciones de contexto o idioma: no se declara longitud de contexto oficial ni lista de idiomas; el soporte multilingue solo esta sugerido por el nombre del dataset de calibracion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de tres bases (thinkingmachines, nokeepai y harness-hub) cuyas condiciones conviene verificar por separado.
- Caveat de parametros: el recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- Compatibilidad restringida: solo MLX (oMLX 0.8.5+ y Splash 1.8.1 + DFlash2); no hay soporte documentado para ecosistemas CUDA (vLLM, llama.cpp, Ollama, TGI).
- Cuantizacion de 8 bits con precision mixta: puede degradar ligeramente el rendimiento frente a BF16 en tareas sensibles; el autor reporta 8/10 PASS en la suite de capacidades duras, no 10/10.
- Modelo comunitario con 140 descargas y 0 likes: sin validacion externa ni mantenimiento garantizado.
- El borrador DSpark (mtp.safetensors) es necesario para la decodificacion especulativa; sin el, el rendimiento de decodificacion sera menor.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/Inkling-2-Mini-Unbound-v3.1-codex-adapted-oQ8e-mtp
- Modelo base Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Modelo base codex-adapted: https://huggingface.co/harness-hub/Inkling-2-Mini-codex-adapted
- Modelo base original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- oMLX: https://github.com/jundot/omlx
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Autor en X (Twitter): https://x.com/vanchYe
- Autor en Hugging Face: https://huggingface.co/vanch007
