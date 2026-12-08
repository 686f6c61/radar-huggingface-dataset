# prithivMLmods/molmoweb2_9B-GGUF

## Resumen
MolmoWeb2-9B es un agente visual de navegacion web multimodal de 9.197 millones de parametros desarrollado por el Allen Institute for AI (Ai2) y publicado el 2 de diciembre de 2026. Se obtiene mediante ajuste fino supervisado de extremo a extremo, incluyendo el codificador visual, a partir de Qwen3.5-9B, y esta disenado especificamente para operar navegadores: recibe una instruccion en lenguaje natural, una captura de pantalla del navegador y hasta 30 pasos de accion recientes, y devuelve una traza de razonamiento concisa junto con acciones estructuradas en XML dentro de etiquetas tool_call.

La version aqui descrita es la cuantizacion GGUF publicada por prithivMLmods, que anade soporte de Multi-Token Prediction (MTP) para decodificacion especulativa integrada en los propios pesos, sin necesidad de un modelo borrador separado. El modelo base se distribuye en BF16 (18,8 GB) y requiere aproximadamente 32 GB de VRAM; esta cuantizacion reduce el peso hasta los 4,36 GB del Q3_K_S, lo que permite ejecutarlo en hardware de consumo.

Su relevancia radica en que supera a agentes web open-weight de tamano similar y, segun la model card, a GPT-5.4 en navegacion multi-sitio de horizonte largo, con un 88,5% en WebVoyager. La licencia Apache 2.0 y la disponibilidad de datasets, checkpoints intermedios y un harness de navegador de codigo abierto lo convierten en una base practica para automatizacion de navegador en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda Qwen3.5-9B) con codificador visual ajustado de extremo a extremo; soporte MTP para decodificacion especulativa |
| Parametros totales | 9.197.093.888 (9,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo consume hasta 30 pasos de accion recientes como historial |
| Tipos de cuantizacion | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0; proyeccion multimodal en BF16 y Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors/BF16 |

## Arquitectura y entrenamiento
El modelo parte de Qwen3.5-9B y se ajusta de extremo a extremo, incluido el codificador visual, lo que lo convierte en un modelo image-text-to-text especializado en control de navegador. El entrenamiento consta de dos etapas: primero un ajuste fino supervisado sobre trayectorias de MolmoWebMix2, datos de VQA, grounding y rechazo; despues, un entrenamiento con Group Relative Policy Optimization (GRPO) en linea sobre sitios web reales de Microsoft WebGym. La salida combina una traza de razonamiento breve con acciones XML estructuradas (left_click, type, key, scroll, visit_url, history_back, wait, terminate) expresadas en coordenadas normalizadas en el rango [0, 1000].

La innovacion destacable de esta version GGUF es la integracion de Multi-Token Prediction: los pesos incluyen cabezas adicionales que predicen varios tokens futuros en una sola pasada, lo que habilita decodificacion especulativa sin modelo borrador y acelera la inferencia local. El modelo base se sirve con vLLM y SGLang; la version cuantizada esta pensada para llama.cpp (llama-cli, llama-cpp).

## Capacidades
- Control de navegador mediante instrucciones en lenguaje natural y capturas de pantalla.
- Generacion de acciones estructuradas en XML dentro de etiquetas tool_call con coordenadas normalizadas [0, 1000].
- Razonamiento multi-paso con historial de hasta 30 acciones recientes.
- Comprension de imagenes y texto (image-text-to-text), incluyendo grounding visual sobre elementos de la interfaz.
- VQA sobre capturas de pantalla de paginas web.
- Navegacion multi-sitio de horizonte largo (visitar URLs, retroceder en el historial, esperar carga).
- Comportamiento de rechazo ante peticiones web daninas (88,9% en WebTailBench-Refusals).
- Decodificacion especulativa integrada via MTP (etiquetas think para la traza de razonamiento).
- Capacidades multilingues limitadas al ingles.

## Casos de uso
- Automatizacion de pruebas end-to-end en navegador: el modelo puede ejecutar flujos de usuario sobre una aplicacion web real interpretando capturas y emitiendo clics y tecleo, util para validar regresiones sin scripts fragiles de selectores.
- Extraccion de datos de portales sin API: dada una instruccion y capturas sucesivas, navega, rellena formularios y localiza informacion, aprovechando su grounding visual en coordenadas normalizadas.
- Agente de atencion al cliente sobre back-office web: gestiona tareas como consultar pedidos o modificar datos en paneles internos manteniendo hasta 30 pasos de contexto de acciones.
- Monitorizacion de precios y disponibilidad: recorre varias tiendas en secuencia (visit_url, scroll, history_back) y registra los valores observados en pantalla.
- Rellenado automatizado de formularios administrativos: combina type y key para introducir datos y navegar entre campos, con capacidad de wait para esperar cargas asincronas.
- Evaluacion y benchmarking de agentes web: sirve como referencia open-weight para comparar politicas de navegacion en WebVoyager, Online-Mind2Web o DeepShop dentro de pipelines de investigacion.
- Filtrado de seguridad en automatizacion: su comportamiento de rechazo permite desplegarlo como capa que declina peticiones web daninas antes de ejecutar acciones.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| WebVoyager | 88,5% |
| Online-Mind2Web | 66,8% |
| DeepShop | 65,8% |
| WebTailBench2 | 34,5% |
| Odysseys (tareas completadas perfectamente) | 38,5% |
| WebTailBench-Refusals (rechazo de peticiones daninas) | 88,9% |

Segun la model card, supera a agentes web open-weight de tamano similar y a GPT-5.4 en navegacion multi-sitio de horizonte largo. No se detallan en la informacion disponible los resultados por benchmark de los modelos comparados.

## Requisitos de hardware
- VRAM estimada: ~32 GB para el checkpoint BF16 original; en GGUF, desde ~4,4 GB (Q3_K_S) hasta ~9,8 GB (Q8_0), mas la proyeccion multimodal (624 MB en Q8_0 o 922 MB en BF16).
- GPU recomendadas: A100 o H100 para BF16 con vLLM/SGLang; RTX 4090 (24 GB) para Q6_K, Q8_0 o BF16 con cuantizacion parcial.
- GPU de consumo: si, el modelo cabe en tarjetas de 8-12 GB con cuantizaciones Q3/Q4 (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp) para GGUF; vLLM y SGLang para el modelo base BF16; compatible con text-generation-inference y endpoints.
- Latencia y throughput: no disponible; el soporte MTP de decodificacion especulativa reduce la latencia frente a decodificacion autoregresiva estandar, aunque no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MolmoWeb2-9B (esta ficha) | 9,2 B | no disponible | WebVoyager 88,5%; Online-Mind2Web 66,8% | Apache 2.0 | GGUF y BF16 en HF; hermanos 4B y 27B |
| GPT-5.4 | no disponible | no disponible | superado por MolmoWeb2-9B en navegacion multi-sitio de horizonte largo segun la model card | propietaria | API |
| Agentes web open-weight de tamano similar | no disponible | no disponible | inferiores segun la model card | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos detallados de los modelos alternativos para una comparacion cuantitativa completa.

## Limitaciones y advertencias
- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Es un modelo especializado en navegacion web; su utilidad como LLM generalista puede ser limitada frente a Qwen3.5-9B original.
- Riesgo de alucinacion en la traza de razonamiento y en la identificacion de elementos de la interfaz; las coordenadas normalizadas pueden desviarse en paginas con disenos no vistos.
- Depende de capturas de pantalla: cambios de layout, CAPTCHAs o contenido dinamico pueden degradar la precision.
- El contexto de acciones esta acotado a 30 pasos recientes; tareas muy largas pueden perder informacion previa.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base (Qwen3.5-9B) y de los datasets de Ai2 antes de uso comercial.
- El rechazo de peticiones daninas no es perfecto (88,9%), por lo que se recomienda una capa de validacion adicional en produccion.
- La cuantizacion Q3 puede reducir notablemente la precision en tareas de grounding fino.

## Enlaces
- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/molmoweb2_9B-GGUF
- Modelo base: https://huggingface.co/allenai/molmoweb2_9B
- Dataset MolmoWebMix2: https://huggingface.co/datasets/allenai/MolmoWebMix2
- Dataset MolmoWebMix2-VQA: https://huggingface.co/datasets/allenai/MolmoWebMix2-VQA
- Dataset MolmoWebMix2-Grounding: https://huggingface.co/datasets/allenai/MolmoWebMix2-Grounding
- Harness de navegador: https://github.com/allenai/molmoweb
- llama.cpp: https://github.com/ggml-org/llama.cpp
