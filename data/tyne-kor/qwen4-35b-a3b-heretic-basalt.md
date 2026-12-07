# Tyne-kor/Qwen4-35B-A3B-Heretic-Basalt

## Resumen

Qwen4-35B-A3B-Heretic-Basalt es una variante del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario Tyne-kor, en la que se han reducido drásticamente los rechazos (refusals) mediante la herramienta Heretic 2.1.0 con la técnica ARA (Arbitrary-Rank Ablation). El resultado se ha empaquetado en un único archivo para el motor de inferencia Basalt, con los expertos enrutados en formato NVFP4 y las proyecciones densas en Q6_K/Q8_0. Mantiene la torre de visión y el drafter MTP del modelo original.

El modelo parte de una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del nombre. Es un modelo vision-language (image-text-to-text) que acepta texto e imágenes como entrada. La ventana de contexto configurada en el ejemplo del autor alcanza los 524.288 tokens con KV cache en int8.

Su relevancia práctica radica en dos factores: por un lado, la reducción de rechazos de 88/100 a 5/100 en el conjunto de prompts dañinos de Heretic, con una divergencia KL de solo 0,0619 sobre prompts inofensivos; por otro, el empaquetado NVFP4 permite ejecutarlo en una sola máquina de escritorio con una GPU de 16 GB, manteniendo en RAM los expertos que no caben en VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con vision tower y drafter MTP; modelo base Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (según nomenclatura del nombre; no confirmado en la model card) |
| Parametros activos | ~3.000 millones por token (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | 524.288 tokens (configuración de ejemplo del autor, `max-context`) |
| Tipos de cuantizacion | Expertos enrutados en NVFP4; proyecciones densas en Q6_K / Q8_0; tabla n-gram en Q8_0; KV cache int8 |
| Idiomas soportados | Inglés (en) y coreano (ko), según metadatos |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt); no hay safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos: 256 expertos enrutados por capa más un experto compartido, con atención estándar y capas de atención lineal (`linear_attn.out_proj`), además de un drafter MTP (multi-token prediction) para decodificación especulativa y una torre de visión para entrada multimodal. La variante Heretic modifica únicamente la proyección de salida de atención (`self_attn.o_proj` y `linear_attn.out_proj`) y el `down_proj` del experto compartido en las capas 17 a 40; los 256 expertos enrutados permanecen sin cambios.

El proceso de reducción de rechazos se realizó con Heretic 2.1.0, modificador ARA con rango LoRA 50, sobre los pesos BF16 originales, con 100 ensayos de Optuna (30 de arranque) y semilla 20261205, distribuido en dos máquinas con NVIDIA GB10 mediante paralelismo de expertos en transformers. Se eligió el ensayo 78 del frente de Pareto, con `start_layer_index 17`, `end_layer_index 40`, `preserve_good_behavior_weight 0.1930`, `steer_bad_behavior_weight 0.0003`, `overcorrect_relative_weight 0.2563` y `neighbor_count 11`. Posteriormente el LoRA se fusionó en los pesos BF16 y se convirtió con el conversor de Basalt (PR #1263, commit `4dbca9c`). No se documenta un entrenamiento adicional con RLHF o DPO sobre esta variante.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto muy largo (hasta 524.288 tokens en la configuración de ejemplo).
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de visión incluida y modo `vision: dynamic`.
- Tool calling / function calling: el autor verifica que las llamadas a herramientas devuelven el formato correcto a través de la API compatible con OpenAI de Basalt.
- Uso como agente: probado con el cliente de agentes Mixdog contra el servidor Basalt.
- Decodificación especulativa mediante el drafter MTP incluido en el paquete.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos; en una prueba temprana en coreano apareció una palabra en chino.
- Reducción de rechazos: responde a prompts que el modelo original rechazaría en la mayoría de los casos (5/100 frentes a 88/100 en el conjunto de Heretic).

## Casos de uso

- Asistente local sin censura sobre hardware de escritorio: con 13,7 GB en una RTX 5060 Ti de 16 GB y 7,4 GB de expertos en RAM, se puede desplegar un asistente conversacional completo en un solo PC, adecuado para entornos donde no se quiere depender de APIs externas.
- Procesamiento de documentos largos con imagen: la ventana de 524.288 tokens y la torre de visión permiten analizar informes, contratos o expedientes con gráficos y tablas en una sola pasada, sin trocear el contenido.
- Agentes autónomos con tool calling: al devolver llamadas a herramientas en formato correcto a través de la API compatible con OpenAI, se puede integrar en orquestadores de agentes (por ejemplo, Mixdog) para tareas de varios pasos.
- Investigación sobre alineación y rechazos: la variante Heretic permite estudiar el comportamiento de un MoE multimodal cuando se reduce la tasa de rechazo, comparando con el modelo base mediante la divergencia KL reportada.
- Generación de código y texto técnico en inglés: el modelo conserva las capacidades del base Qwen4-35B-A3B, por lo que sirve para tareas de programación y documentación técnica, siempre que el contenido no requiera las salvaguardas del modelo original.
- Evaluación de motores de inferencia: el paquete `.basalt` con expertos NVFP4 es un caso de prueba para medir throughput y latencia de Basalt en GPUs Blackwell (arquitectura CUDA 120), con ~87 tokens/s medidos en el equipo del autor.

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo |
|---|---|---|
| Rechazos en 100 prompts dañinos de Heretic (frases de rechazo, thinking cerrado) | 88 / 100 | 5 / 100 |
| Divergencia KL respecto al original en 100 prompts inofensivos | 0 (por definición) | 0,0619 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor indica explícitamente que el recuento de rechazos es una comprobación de frases en inglés y no un benchmark de calidad.

## Requisitos de hardware

- VRAM estimada: 13,7 GB en la GPU y 7,4 GB de expertos en RAM en la configuración del autor (RTX 5060 Ti 16 GB, 128 GB DDR4, Intel Core i9-14900K).
- GPU recomendadas: RTX 5060 Ti 16 GB (probada por el autor); arquitecturas Blackwell (CUDA arch 120) para el binario compilado con `-DCMAKE_CUDA_ARCHITECTURES=120`. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en una RTX 5060 Ti de 16 GB, con parte de los expertos en RAM del sistema.
- Opciones de despliegue: exclusivamente el motor Basalt (build con soporte Qwen4-35B-A3B, PR #1263 o release que lo incluya). No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: aproximadamente 87 tokens/s en respuesta corta medida con contexto de 262.144 tokens, según el autor.
- Aviso de compatibilidad: en Basalt 0.7.0, los prompts de más de ~2.000 tokens pierden la cola (basalt#1540); se recomienda añadir `"prefill": "512"` o compilar Basalt desde `main` en o después de `97c10413a`. Basalt 0.6.2 no soporta Qwen4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 prompts Heretic) | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic-Basalt (este) | 35B totales / ~3B activos | 524.288 tokens (config. ejemplo) | 5/100 | Apache 2.0 | `.basalt` (NVFP4) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible en la información | 88/100 | Apache 2.0 | safetensors (BF16) |
| Otras variantes Heretic de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad ni de otros modelos comparables en la información proporcionada, por lo que la comparativa se limita al modelo base y a las métricas de rechazo y divergencia KL reportadas por el autor.

## Limitaciones y advertencias

- El recuento de rechazos es una comprobación de frases en inglés sobre 100 prompts, no una evaluación de calidad ni de seguridad.
- La reducción de rechazos implica que el modelo puede generar contenido dañino o inapropiado que el original bloquearía; no es adecuado para aplicaciones que requieran salvaguardas estrictas.
- En una prueba temprana en coreano, una respuesta contuvo una palabra en chino; el multilingüismo está limitado a inglés y coreano según los metadatos.
- El formato `.basalt` solo funciona con el motor Basalt; no hay pesos en safetensors ni GGUF, lo que impide usarlo con vLLM, llama.cpp u Ollama.
- Problema conocido en Basalt 0.7.0: prompts de más de ~2.000 tokens pierden la cola (basalt#1540); requiere configuración de prefill o compilación desde `main`.
- El binario probado se compiló para arquitecturas Blackwell (CUDA arch 120); no se documenta compatibilidad con GPUs anteriores.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo tras la ablación.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones específicas de fidelidad factual en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Heretic (herramienta de reducción de rechazos): https://github.com/p-e-w/heretic
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de soporte Qwen4-35B-A3B en Basalt: https://github.com/jesdga95/basalt/pull/1263
- Commit de referencia del build probado: https://github.com/jesdga95/basalt/commit/4dbca9c
- Issue basalt#1540 (pérdida de cola de prompt en 0.7.0): https://github.com/jesdga95/basalt/issues/1540
- Cliente de agentes Mixdog: https://github.com/tribgames/mixdog
