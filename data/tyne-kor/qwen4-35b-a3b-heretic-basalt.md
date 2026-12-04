# Tyne-kor/Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Basalt es una variante de Qwen/Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo Mixture of Experts desarrollado por el equipo Qwen, publicada por el usuario Tyne-kor. El modelo base conserva la arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos por token, ademas de una torre de vision y un drafter MTP (multi-token prediction) para decodificacion especulativa. Sobre esos pesos BF16 originales se aplico Heretic 2.1.0 con el modificador ARA (Arbitrary-Rank Ablation) para reducir drásticamente las negativas a responder, y despues se empaquetó en un unico fichero de 42,3 GiB para el motor de inferencia Basalt, con los expertos enrutados cuantizados en NVFP4.

El objetivo declarado es ejecutar un MoE de 35B con vision en un solo PC de sobremesa (i9-14900K, 128 GB DDR4, RTX 5060 Ti de 16 GB), manteniendo en RAM los expertos que no caben en la tarjeta y sirviendo una API compatible con OpenAI. El resultado reportado por el autor es de 13,7 GB en GPU y 7,4 GB de expertos en RAM, con contexto de 524.288 tokens y unos 87 tokens/s en respuestas cortas.

La relevancia de esta ficha es doble: por un lado ilustra una tecnica de reduccion de rechazos (abliteration) con metrica de divergencia KL controlada; por otro, muestra un formato propietario (`.basalt`) que no es cargable por transformers, llama.cpp ni vLLM, lo que limita mucho su portabilidad. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con torre de vision y drafter MTP; atencion hibrida con capas `self_attn` y `linear_attn` |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones por token (256 expertos enrutados, sin modificar por el abliteration) |
| Longitud de contexto | 524.288 tokens (segun la configuracion de ejemplo de Basalt) |
| Tipos de cuantizacion | Expertos enrutados NVFP4 (redondeo de Model Optimizer); proyecciones densas Q6_K / Q8_0; tabla de n-gramas Q8_0; KV cache int8 |
| Idiomas soportados | Ingles (en) y coreano (ko) declarados en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (fichero unico de 45.371.279.078 bytes / 42,3 GiB); no compatible con safetensors, GGUF ni otros formatos estandar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 35B parametros totales y 3B activos, que combina capas de atencion clasica (`self_attn.o_proj`) con capas de atencion lineal (`linear_attn.out_proj`), ademas de un experto compartido con `down_proj` y 256 expertos enrutados. Incluye torre de vision (pipeline `image-text-to-text`) y un drafter MTP para decodificacion especulativa. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de RLHF/DPO del modelo base en la informacion proporcionada.

El proceso de esta variante parte de los pesos BF16 originales y aplica Heretic 2.1.0 con el modificador ARA (LoRA de rango 50), ejecutando 100 trials de Optuna (30 de arranque) con semilla 20261205 sobre dos maquinas NVIDIA GB10 con paralelismo de expertos en transformers. Del frente de Pareto se eligio el trial 78, con `start_layer_index` 17, `end_layer_index` 40, `preserve_good_behavior_weight` 0,1930, `steer_bad_behavior_weight` 0,0003, `overcorrect_relative_weight` 0,2563 y `neighbor_count` 11. Las modificaciones afectan a la proyeccion de salida de atencion de cada capa y al `down_proj` del experto compartido; los 256 expertos enrutados quedan intactos. Posteriormente el LoRA se fusiona en BF16 y se convierte con el conversor de Basalt (soporte Qwen4-35B-A3B desde el PR #1263, commit `4dbca9c`, sin modificar).

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 524.288 tokens.
- Procesamiento de imagen y texto (`image-text-to-text`) mediante la torre de vision incluida.
- Codigo y matematicas: capacidades heredadas del modelo base Qwen4, sin evaluacion especifica publicada en esta variante.
- Tool calling / function calling: el autor confirma que las llamadas a herramientas vuelven en el formato correcto a traves de la API compatible con OpenAI de Basalt.
- Uso como agente: probado en uso real con el cliente de agentes Mixdog contra el servidor Basalt.
- Modo thinking: la model card menciona etiquetas think y evalua el conteo de rechazos con el pensamiento cerrado.
- Multilingue limitado: ingles y coreano declarados; en una prueba temprana en coreano aparecio una palabra en chino suelta.
- Reduccion de rechazos: 5 de 100 negativas en el conjunto de prompts daninos de Heretic, frente a 88 del modelo original.
- Decodificacion especulativa mediante el drafter MTP incluido en el paquete.

## Casos de uso

- Asistente local con vision en un solo PC: el modelo cabe en una RTX 5060 Ti de 16 GB con 7,4 GB de expertos en RAM, lo que permite desplegar un VLM de 35B en hardware de escritorio para tareas de descripcion de imagenes, OCR y respuesta a preguntas sobre documentos escaneados.
- Agente autonomo con tool calling: la API compatible con OpenAI en `http://127.0.0.1:8080/v1` y el formato correcto de llamadas a herramientas permiten integrarlo en orquestadores de agentes (por ejemplo Mixdog) para tareas de varios pasos con acceso a funciones externas.
- Procesamiento de documentos largos: con 524.288 tokens de contexto se pueden analizar contratos, expedientes o bases de codigo completas en una sola pasada sin trocear, usando la KV cache en int8 para contener el consumo de memoria.
- Generacion de codigo en pipelines internos: el modelo puede integrarse en flujos de CI/CD o asistentes de IDE autoalojados donde no se quiera enviar codigo a APIs externas, con la salvedad de que solo funciona bajo Basalt.
- Investigacion sobre alineacion y abliteration: sirve como caso de estudio reproducible de Heretic 2.1.0 con ARA, con hiperparametros y trial publicados, para medir el equilibrio entre reduccion de rechazos y divergencia KL (0,0619 en prompts inofensivos).
- Experimentacion con cuantizacion NVFP4: util para evaluar el rendimiento y la calidad de expertos enrutados en FP4 en GPUs consumer Blackwell (RTX 5060 Ti) frente a formatos como GGUF Q4/Q5.
- Despliegue de bajo coste en entornos controlados: al ser Apache-2.0 y ejecutarse en local, encaja en laboratorios o empresas que necesitan un modelo sin censura para pruebas de robustez o red teaming.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Qwen4-35B-A3B-Heretic-Basalt |
|---|---|---|
| Rechazos en 100 prompts daninos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 5 / 100 |
| Divergencia KL frente al original en 100 prompts inofensivos | 0 (por definicion) | 0,0619 |
| Throughput en respuesta corta (contexto de 262.144 tokens) | no disponible | ~87 tokens/s |
| Uso de VRAM en la configuracion del autor | no disponible | 13,7 GB en GPU + 7,4 GB de expertos en RAM |

El autor indica explicitamente que no se han ejecutado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) y que el conteo de rechazos es una comprobacion de frases en ingles, no una medida de calidad. No se han publicado resultados adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 13,7 GB en GPU con la configuracion de referencia (expertos NVFP4, proyecciones densas Q6_K/Q8_0, KV cache int8, contexto de 524.288 tokens), mas 7,4 GB de expertos en RAM del sistema.
- Memoria del sistema: el autor usa 128 GB DDR4; los expertos que no caben en la GPU se mantienen en RAM, por lo que se recomienda un minimo holgado (no se especifica el minimo exacto).
- GPU probada: NVIDIA GeForce RTX 5060 Ti de 16 GB (Blackwell, necesaria para NVFP4). No se documenta soporte en A100, H100 ni RTX 4090 en la informacion disponible.
- Cabe en GPU consumer: si, en una RTX 5060 Ti de 16 GB con el resto de expertos en RAM; no se confirma en otras consumer.
- Opciones de despliegue: unicamente el motor Basalt (binario `basalt serve` con fichero de configuracion JSON); transformers, llama.cpp, Ollama, vLLM y TGI no pueden cargar el formato `.basalt`.
- Latencia y throughput: aproximadamente 87 tokens/s en respuesta corta medida con contexto de 262.144 tokens en el equipo del autor (i9-14900K, 128 GB DDR4, RTX 5060 Ti 16 GB, Windows).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Basalt | 35B totales / 3B activos | 524.288 tokens | `.basalt` (solo Basalt) | Apache-2.0 | Rechazos reducidos al 5 %, vision y MTP incluidos |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible en la informacion | safetensors BF16 | Apache-2.0 | Modelo original sin abliteration; rechazos 88/100 |
| Otras variantes abliterated de Qwen (familia Heretic) | segun modelo base | segun modelo base | normalmente safetensors / GGUF | segun modelo base | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de comparaciones con benchmarks estandar (MMLU, HumanEval, GSM8K) para ninguno de los modelos de la tabla, por lo que la comparativa se limita a parametros, contexto, formato y licencia.

## Limitaciones y advertencias

- El conteo de rechazos (5/100) procede de una comprobacion de frases de Heretic en ingles y no mide calidad, utilidad ni seguridad real del modelo.
- Riesgo elevado de contenido danino: la reduccion del 94 % en negativas implica que el modelo respondera a peticiones que el original rechazaba; no es apto para despliegues publicos sin filtros externos.
- Divergencia KL de 0,0619 frente al original en prompts inofensivos: puede haber degradacion sutil en tareas generales no medida por benchmarks.
- En una prueba temprana en coreano aparecio una palabra en chino suelta; el multilingue declarado se limita a ingles y coreano.
- El formato `.basalt` solo se carga en Basalt; no hay soporte en transformers, llama.cpp, Ollama, vLLM ni TGI, lo que ata el despliegue a un unico motor y a su soporte para Qwen4, que el propio autor califica de nuevo.
- Requiere GPU Blackwell para NVFP4 (probado en RTX 5060 Ti); no se documenta funcionamiento en GPUs anteriores.
- El proceso de abliteration modifica solo las proyecciones de salida de atencion y el `down_proj` del experto compartido, pero los efectos sobre sesgos del modelo base no se han auditado.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo base conserva sus propios terminos.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, sin validacion independiente de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Basalt (motor de inferencia y conversor): https://github.com/jesdga95/basalt
- Soporte Qwen4-35B-A3B en Basalt (PR #1263): https://github.com/jesdga95/basalt/pull/1263
- Mixdog (cliente de agentes usado en las pruebas): https://github.com/tribgames/mixdog
