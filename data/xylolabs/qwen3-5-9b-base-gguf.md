# Xylolabs/Qwen3.5-9B-Base-GGUF

## Resumen

Qwen3.5-9B-Base-GGUF es la versión cuantizada en formato GGUF del modelo base Qwen3.5-9B-Base, desarrollado originalmente por el equipo Qwen de Alibaba y convertido a llama.cpp por Xylolabs. Se trata de un modelo de lenguaje de 9.197 millones de parámetros (9,2B) orientado a generación de texto, pensado como base para fine-tuning, experimentación con aprendizaje en contexto y desarrollo de prototipos, no para interacción directa en producción sin ajuste previo. La versión GGUF incluye además los proyectores multimodales (mmproj) en BF16 y Q8_0, lo que permite entrada de visión a través de `llama-mtmd-cli`.

La relevancia de esta ficha radica en que ofrece pesos ejecutables en hardware de consumo (5,78 GB en Q4_K_M) manteniendo una fidelidad alta respecto a BF16: 92,3 % de acuerdo top-1 y una divergencia KL de 0,0245 sobre WikiText-2. El modelo base Qwen3.5 introduce una arquitectura híbrida con Gated Delta Networks, entrenamiento multimodal de fusión temprana y una ventana de contexto de 32K tokens según las tablas de hardware del autor de la cuantización.

La licencia Apache 2.0 facilita su uso comercial y su integración en pipelines propios, siempre que se respeten las condiciones de atribución. El modelo está etiquetado para inglés y coreano, aunque el modelo base Qwen3.5 tiene un soporte multilingüe más amplio que la model card de esta conversión no detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated Delta Networks (según model card upstream); conversión GGUF para llama.cpp |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (según tabla de hardware del autor de la cuantización) |
| Tipos de cuantizacion | Q4_K_M para pesos principales; mmproj en BF16 y Q8_0 |
| Idiomas soportados | en, ko (etiquetados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (5,780 GB el archivo Q4_K_M; mmproj BF16 0,922 GB; mmproj Q8_0 0,624 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B-Base emplea una arquitectura transformer híbrida que combina Gated Delta Networks con mecanismos de atención, según la model card upstream. El entrenamiento incluye fusión temprana sobre tokens multimodales, lo que otorga al modelo capacidades de visión integradas en el mismo backbone de lenguaje. La model card upstream menciona paridad cross-generacional con Qwen3 y mejoras frente a Qwen3-VL en razonamiento, código, agentes y comprensión visual. No se especifican en la información proporcionada el número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO sobre esta variante base.

La conversión de Xylolabs se limita a transformar los pesos a GGUF y cuantizarlos a Q4_K_M, omitiendo el codificador de visión del archivo principal pero proporcionando los proyectores mmproj por separado para uso multimodal. Los tokens de control `<|im_start|>` y `<|im_end|>` fueron entrenados en el modelo original para permitir PEFT tipo LoRA con la plantilla de chat oficial, lo que reduce la necesidad de reentrenar embeddings y es especialmente relevante dada la amplia vocabularia de Qwen3.5. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Generación de texto autoregresiva en modo continuación de prompt (modelo base, no instruido).
- Capacidades multimodales de visión a través de los proyectores mmproj (BF16 o Q8_0) con `llama-mtmd-cli`.
- Razonamiento, código, matemáticas y comprensión visual heredados del modelo base Qwen3.5, según la model card upstream.
- Soporte de tool calling y function calling: no confirmado explícitamente para esta variante base en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente para esta variante base.
- Capacidades multilingües limitadas según etiquetas a inglés y coreano; el modelo base podría soportar más idiomas, pero no se detalla.
- Modo thinking: no disponible en la información proporcionada.
- Fine-tuning y PEFT: los tokens de control permiten LoRA con la plantilla oficial de chat.

## Casos de uso

- Fine-tuning específico de dominio: al ser un modelo base de 9,2B con licencia Apache 2.0, se puede ajustar con LoRA sobre datos propios (legal, médico, atención al cliente) usando los tokens de control oficiales y la plantilla de chat, sin reentrenar embeddings.
- Experimentación con aprendizaje en contexto: la ventana de 32K permite incluir ejemplos y documentación extensa en el prompt para tareas de clasificación, extracción o resumen sin ajuste de pesos.
- Prototipado de pipelines multimodales: con los mmproj BF16 o Q8_0 se puede construir un prototipo de descripción de imágenes o respuesta a preguntas visuales usando `llama-mtmd-cli`, útil para validar ideas antes de pasar a un modelo mayor.
- Generación de texto en local para investigación: el archivo Q4_K_M de 5,78 GB cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) con contexto de 32K, lo que permite experimentar sin infraestructura en la nube.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de fidelidad (KL 0,0245, top-1 92,3 % sobre WikiText-2), lo que permite usar este GGUF como referencia en estudios de degradación por cuantización.
- Desarrollo de asistentes de código en local: el modelo base hereda capacidades de código de Qwen3.5, por lo que puede usarse como punto de partida para un asistente de autocompletado o revisión de código ajustado posteriormente con datos del repositorio.
- Despliegue en hardware unificado: la tabla del autor contempla DGX Spark, Mac Studio M5 Max/Ultra y GPUs H100/H200/B200/B300, lo que facilita probar el modelo en estaciones de trabajo sin GPU dedicada.

## Benchmarks y rendimiento

El autor de la cuantización publica métricas de fidelidad frente a BF16 sobre WikiText-2, no benchmarks de capacidad (MMLU, HumanEval, GSM8K). No se han publicado resultados de benchmarks de capacidad en la información disponible.

| Metrica | Q4_K_M |
|---|---|
| Tamano | 5,780 GB |
| WikiText-2 KL | 0,024531 |
| WikiText-2 top-1 | 92,309 % |
| Held-out KL | 0,027924 |
| Held-out top-1 | 92,255 % |

## Requisitos de hardware

- VRAM estimada: 5,8 GB para el archivo Q4_K_M; añadir 0,6-0,9 GB si se usa el proyector multimodal mmproj.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada (48 GB), H100 (80 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y RTX 5090 con contexto de 32K según la tabla del autor.
- Opciones de despliegue: llama.cpp (build concreto enlazado por el autor), `llama-completion` para texto y `llama-mtmd-cli` para multimodal. No se confirma compatibilidad con vLLM, Ollama o TGI para este GGUF concreto, aunque el modelo base es compatible con Transformers, vLLM y SGLang.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-GGUF | 9,2B | 32K | Apache 2.0 | GGUF Q4_K_M | Cuantización de Qwen3.5-9B-Base con mmproj |
| Qwen/Qwen3.5-9B-Base | 9,2B | no disponible en la información | Apache 2.0 | safetensors | Modelo original, compatible con Transformers, vLLM y SGLang |
| Alternativas de ~9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la información proporcionada |

## Limitaciones y advertencias

- Es un modelo base, no instruido: no está pensado para interacción directa; requiere fine-tuning o prompts de continuación cuidadosamente diseñados.
- Riesgo de alucinación inherente a modelos base; no se documentan mitigaciones específicas.
- Idiomas etiquetados solo en inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- La cuantización Q4_K_M introduce una degradación medible (KL 0,0245, top-1 92,3 %), aceptable para muchos usos pero relevante en tareas sensibles a la fidelidad.
- El codificador de visión se omite del archivo principal; para multimodal hay que cargar los mmproj por separado.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo LICENSE y atribuir al modelo original Qwen3.5-9B-Base.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información proporcionada.
- Compatibilidad con Ollama, vLLM o TGI no confirmada para este GGUF; el autor enlaza un build concreto de llama.cpp.

## Enlaces

- Hugging Face (este GGUF): https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Model card upstream (commit): https://huggingface.co/Qwen/Qwen3.5-9B-Base/blob/68c46c4b3498877f3ef123c856ecfde50c39f404/README.md
- Build de llama.cpp recomendado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Qwen Chat: https://chat.qwen.ai
