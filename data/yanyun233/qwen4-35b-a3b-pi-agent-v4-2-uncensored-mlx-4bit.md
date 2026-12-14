# Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit

## Resumen

Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit es una exportación cuantizada en 4 bits con precisión mixta para Apple Silicon (formato MLX) del modelo Qwen4-35B-A3B, publicado por el usuario Yanyun233. Se construye encadenando el modelo base Qwen/Qwen4-35B-A3B con el LoRA 0xSero/Qwen4-35B-A3B-Pi-Agent-LoRA (revisión 08c9142) y una serie de ediciones híbridas "uncensored" de la versión v4.2, que combinan fuentes como Qwen4-35B-A3B-Heretic y Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF.

El modelo es un Mixture of Experts (MoE) de arquitectura Qwen4 con 35B parámetros totales y 3B activos (A3B), orientado a cargas de trabajo de agente (Pi-Agent), con soporte de visión, decodificación especulativa mediante cabeza MTP y shards PLE de n-gramas. La cuantización está diseñada para caber en Macs de 48 GB o 64 GB de memoria unificada, manteniendo en 8 bits las capas densas tocadas por el LoRA y las ediciones v4.2, y en 4 bits los expertos enrutados.

Su relevancia radica en ofrecer una variante local, sin censura y optimizada para Apple Silicon de un modelo MoE grande con capacidades multimodales y de agente, pensada para ejecutarse en hardware de consumo de gama alta mediante el runtime OXIL o mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4) con cabeza MTP, shards PLE y torre de visión |
| Parametros totales | 35B (según nomenclatura del modelo; recuento sin verificar) |
| Parametros activos | 3B (A3B, según nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine (expertos enrutados y PLE), 8-bit affine (capas densas), 6-bit affine (lm_head), BF16 (visión, routers, norms, conv1d) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 shards, 3.259 tensores) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35B parámetros totales y 3B activos. Sobre esa base se aplica el LoRA Pi-Agent de 0xSero, que ajusta 310 proyecciones objetivo, y posteriormente se aplican ediciones "híbridas uncensored" v4.2 que afectan a 44 sitios densos y a expertos enrutados. La exportación MLX conserva intacta la torre de visión y mantiene en BF16 las capas críticas para multimodalidad (visión, routers, normas y convoluciones).

La cuantización sigue el esquema de referencia OXIL `oQ4e-mtp` con precisión mixta: los expertos enrutados (`switch_mlp`, 40 capas más la MTP) y los shards PLE se cuantizan a 4 bits con grupo 64 y 32 respectivamente; las proyecciones densas (GDN, QSA, experto compartido, hyper-connections, embeddings, PLE key/val y MTP denso) se mantienen a 8 bits con grupo 64 (128 en el experto compartido); la cabeza de salida (`lm_head`) se cuantiza a 6 bits; y la torre de visión, routers, normas y conv1d permanecen en BF16. El resultado ocupa aproximadamente 35,2 GB en 8 shards y 3.259 tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base o en el LoRA.

## Capacidades

- Generación de texto en inglés y chino.
- Razonamiento y ejecución de tareas de agente (Pi-Agent), con soporte de multi-step reasoning.
- Capacidades multimodales mediante torre de visión intacta (procesamiento de imágenes).
- Decodificación especulativa nativa mediante cabeza MTP (multi-token prediction).
- Soporte de shards PLE de n-gramas para codificación eficiente de contexto.
- Comportamiento "uncensored" (eliminación de rechazos) mediante ediciones híbridas.
- Compatible con el runtime OXIL y con mlx-lm en Apple Silicon.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada, aunque la orientación a agente del LoRA sugiere capacidad de uso de herramientas.

## Casos de uso

- Asistente de agente local en Mac: el modelo puede ejecutar flujos de agente multi-paso (planificación, uso de herramientas, razonamiento encadenado) en una máquina Apple Silicon de 48 GB o 64 GB de memoria unificada, aprovechando la cabeza MTP para acelerar la generación especulativa.
- Atención al cliente automatizada en inglés y chino: la ventana de contexto no está documentada, pero el soporte de shards PLE y la orientación a agente permiten gestionar conversaciones multi-turno con memoria de contexto extensa en entornos bilingües.
- Procesamiento de documentos con imágenes: la torre de visión intacta permite extraer información de capturas, formularios o diagramas y combinarla con razonamiento textual en un mismo pipeline local.
- Generación de código y asistencia de desarrollo en local: el modelo base Qwen4 y el ajuste Pi-Agent están orientados a tareas de agente, por lo que puede integrarse en asistentes de programación que ejecutan comandos y editan archivos sin salir del equipo.
- Investigación sobre modelos sin censura: útil para estudiar el efecto de las ediciones "abliterated" y "uncensored" en el comportamiento del modelo, comparando con la variante v4-Standard del mismo autor.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse íntegramente en local con MLX y OXIL, el modelo evita el envío de datos a servicios en la nube, lo que resulta adecuado para datos sensibles en inglés o chino.
- Evaluación de cuantización mixta: el esquema OXIL `oQ4e-mtp` con capas densas en 8 bits y expertos en 4 bits sirve como referencia para medir la pérdida de calidad frente al modelo en BF16 en tareas de agente y visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 35,2 GB en pesos; la model card indica que está diseñado para caber en Macs con 48 GB o 64 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o 64 GB (series M2/M3/M4 Max o Ultra, según la información del autor).
- GPU de consumo: no está pensado para GPUs NVIDIA consumer; el formato MLX es específico de Apple Silicon. El autor publica variantes GGUF para llama.cpp/Ollama y una variante Basalt NVFP4 para NVIDIA Blackwell.
- Opciones de despliegue: OXIL (`oxil serve`), mlx-lm, y descarga mediante `hf download`. Para otras plataformas, el autor enlaza variantes GGUF y NVFP4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 4-bit mixto | Variante uncensored para Apple Silicon |
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit | 35B totales / 3B activos | no disponible | Apache 2.0 | MLX safetensors 4-bit | Misma base sin ediciones uncensored |
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF (IQ3_S, Q4_K_M, Q4_K_L, Q6_K) | Para llama.cpp, Ollama y LM Studio |
| Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt | 35B totales / 3B activos | no disponible | Apache 2.0 | NVFP4 | Para NVIDIA Blackwell, con DFlash2, MTP y visión |

## Limitaciones y advertencias

- El modelo ha sido editado para eliminar mecanismos de rechazo ("uncensored" / "abliterated"), lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es apto para producción sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones que cuantifiquen este riesgo en esta variante.
- Idiomas soportados limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La longitud de contexto no está disponible en la información proporcionada.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de pesos (35,2 GB) no debe usarse para inferir el número de parámetros.
- La licencia Apache 2.0 permite uso comercial, pero las ediciones uncensored pueden entrar en conflicto con políticas de uso responsable o con requisitos regulatorios según el país.
- El formato MLX limita el despliegue a Apple Silicon; para otras plataformas debe usarse una de las variantes GGUF o NVFP4 del mismo autor.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación ni de estabilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4.2-Uncensored-MLX-4bit
- Variante MLX 4-bit v4-Standard: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Standard-MLX-4bit
- Variante GGUF: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Mixed-GGUF
- Variante NVIDIA Blackwell Basalt: https://huggingface.co/Yanyun233/Qwen4-35B-A3B-Pi-Agent-v4-Basalt
- Repositorio GitHub con benchmarks y scripts: https://github.com/YanYunCY/qwen4-ultra-pi-agent
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Pi-Agent: https://huggingface.co/0xSero/Qwen4-35B-A3B-Pi-Agent-LoRA
- Fuente uncensored Heretic: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Fuente uncensored Heretic v3 GGUF: https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Runtime OXIL: https://github.com/oxil-ai/oxil
