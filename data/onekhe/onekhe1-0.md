# onekhe/onekhe1.0

## Resumen
onekhe1.0 es un modelo multimodal de 4.659.865.088 parametros (~4,66 B) desarrollado por onekhe y publicado el 27 de diciembre de 2026 en Hugging Face. Está especializado en programación e ingeniería de software: depuración sistemática, análisis de causa raíz, arquitectura limpia y razonamiento paso a paso. Se construye sobre el modelo base Qwen/Qwen3.5-4B y se distribuye en formato safetensors bfloat16 con licencia Apache-2.0.

Su diferencia principal frente a otros modelos coding del mismo tamaño es la configuración embebida en el repositorio: el template de chat inyecta automáticamente una persona de ingeniero de software, activa el modo thinking por defecto (etiquetas think) y fija unos parámetros de muestreo pensados para la generación de código, con lo que el desarrollador no depende de prompts de sistema engorrosos. Soporta además entradas de imagen y texto, con una ventana de contexto nativa de 262.144 tokens.

El modelo es relevante porque aúna tres requisitos habituales del desarrollo asistido: comprensión multimodal (capturas de UI, diagramas de arquitectura, errores de terminal), contexto largo para trabajar sobre repositorios multi-archivo y soporte nativo de tool calling con el formato XML `<tools>`/`<tool_call>`. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales, algo poco habitual en modelos derivados de pesos cerrados. Aun así, el proyecto es muy nuevo y con pocas descargas, por lo que conviene validar su calidad antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | OnekheForConditionalGeneration (`model_type: onekhe`); modelo causal multimodal híbrido Gated DeltaNet, derivado de Qwen/Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (~4,66 B) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | No disponible: el repo publica solo safetensors en bfloat16 (2 shards, ~9,32 GB) |
| Idiomas soportados | Inglés (en) e indonesio (id); la model card declara además "amplia cobertura multilingüe" sin detallarla |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16, 2 shards); tamaño del repo 9,3 GB |

## Arquitectura y entrenamiento
onekhe1.0 es un modelo causal multimodal con arquitectura híbrida Gated DeltaNet y tipo `onekhe` (clase `OnekheForConditionalGeneration`), derivado de Qwen/Qwen3.5-4B. La combinación de atención con DeltaNet (estado recurrente lineal) y atención convencional permite manejar secuencias largas con coste subcuadrático, lo que resulta coherente con la ventana nativa declarada de 262.144 tokens. El vocabulario es de 248.320 tokens, con tokens especiales propios como `<|im_end|>` (248046), `<|endoftext|>` (248044) y los correspondientes a las etiquetas think (248068 y 248069).

La información disponible no detalla la composición del dataset de entrenamiento ni si hubo fases de RLHF, DPO o instruction tuning específicas; tampoco se documentan el número de tokens vistos durante el preentrenamiento o el ajuste. Lo que sí se documenta es el post-procesado de inferencia: el repo incluye una persona de ingeniería de software y arquitectura limpia en el template de chat, activa thinking por defecto y fija valores de muestreo orientados a código (`do_sample=true`, `temperature=0.6`, `top_p=0.95`, `top_k=20`, `repetition_penalty=1.0`). Este enfoque "out of the box" permite obtener respuestas estructuradas y de estilo production-ready sin que el usuario redacte un mensaje de sistema, aunque un mensaje de sistema explícito sobrescribe la persona embebida.

## Capacidades
- Generación de código en ingeniería de software: prioriza principios SOLID, diseño modular, pureza de tipos, seguridad y mantenibilidad.
- Depuración sistemática y análisis de causa raíz: razona sobre síntomas, stack traces, condiciones límite y modos de fallo antes de proponer parches mínimos y dirigidos.
- Modo razonamiento activo por defecto: el template abre la respuesta del asistente con etiquetas think, fomentando el análisis de requisitos, restricciones, complejidad temporal y espacial y trade-offs arquitectónicos antes de emitir código.
- Comprensión multimodal de código: acepta imágenes (capturas de pantalla de UI, diagramas de arquitectura, errores de terminal, fragmentos de código fotografiados) junto con texto.
- Soporte de tool calling / function calling: el formato XML nativo `<tools>` / `<tool_call>` se compone con el prompt de sistema embebido.
- Soporte de agentes y razonamiento multi-paso: la combinación de thinking por defecto y tool calling facilita bucles de planificación-acción-verificación.
- Capacidades multilingües: responde en el idioma del usuario, con cobertura declarada de inglés e indonesio y "amplia cobertura multilingüe" no detallada.
- Contexto largo para codebases: 262.144 tokens nativos, útil para repos multi-archivo, logs y especificaciones técnicas extensas.

## Casos de uso
- Revisión de código en pipelines de CI/CD: el modelo revisa diffs y ficheros completos con contexto de hasta 262.144 tokens, aplica criterios SOLID y de seguridad, y puede marcar problemas de mantenibilidad antes de fusionar.
- Asistente de depuración en consola: integrado mediante tool calling, el modelo recibe stack traces, salida de tests y logs, razona paso a paso con think y propone parches mínimos; encaja en un agente que ejecuta `git diff`, `pytest` o `npm test` de forma iterativa.
- Generación de código de producción con requisitos: gracias a la persona de ingeniería embebida, basta con pasar un mensaje de usuario describiendo la tarea ("implementa una cache LRU thread-safe en Python con tipos"); el modelo razona restricciones y trade-offs y devuelve código anotado y explicaciones técnicas concisas.
- Comprensión de pantallas y errores en soporte a desarrolladores: al ser multimodal, puede recibir una captura de un error en el terminal, un diagrama de arquitectura o una UI y proponer el ajuste correspondiente en el código; útil en herramientas de soporte interno o para onboarding.
- Asistente de refactorización de arquitectura: con contexto largo, analiza varios módulos a la vez, detecta acoplamientos y boundaries débiles y propone una reorganización por capas; el modo thinking expone el razonamiento antes de emitir los ficheros modificados.
- Generación de documentación técnica bilingüe: responde en inglés o indonesio (y en el idioma del usuario), útil para equipos mixtos que necesitan README, runbooks o explicaciones de módulos en su idioma.
- Evaluación de diagramas y especificaciones: el modelo acepta especificaciones técnicas extensas en texto o diagramas en imagen y genera esqueletos de código, interfaces o planes de pruebas coherentes con ellas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM para inferencia en bfloat16: aproximadamente 9,3 GB solo de pesos; en la práctica, entre 12 y 16 GB considerando caché KV, buffers y el contexto elegido.
- GPU profesionales: A100 40/80 GB, H100, L40S o A10G. Un contexto de 262.144 tokens exige VRAM adicional significativa para KV cache, por lo que se recomienda tensor paralelismo o GPUs de 80 GB en ese régimen.
- GPU de consumo: una RTX 4090 (24 GB) cubre bfloat16 con contexto moderado. En GPU de 12-16 GB conviene cuantizar (aunque el repo no publica variantes cuantizadas listas para usar) o limitar la longitud de contexto.
- Despliegue: soporta `transformers` >= 5.0.0 con `AutoModelForImageTextToText`/`AutoModelForCausalLM` y `trust_remote_code=True`, así como servidores OpenAI-compatibles vLLM y SGLang con `--trust-remote-code` (por ejemplo, `vllm serve onekhe/onekhe1.0 --max-model-len 262144 --tensor-parallel-size 1`). No hay conversiones oficiales a GGUF, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles; no se han publicado cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| onekhe/onekhe1.0 | ~4,66 B | 262.144 tokens | Apache-2.0 | Persona de ingeniería embebida, thinking por defecto, multimodal imagen-texto, tool calling XML |
| Qwen/Qwen3.5-4B (modelo base) | ~4 B | No disponible | No disponible en la información proporcionada | Base causal multimodal; onekhe1.0 lo afina para ingeniería de software |
| Otros modelos coding ~4 B (sin identificar en la información) | No disponible | No disponible | No disponible | No se dispone de comparativa verificada |

## Limitaciones y advertencias
- Modelo muy nuevo (publicado el 27-12-2026) con 85 descargas y 1 like en el momento de la ficha: sin benchmarks públicos, el comportamiento en producción no está validado por la comunidad.
- Riesgo de alucinación en APIs, rutas de importación o nombres de funciones, como todo LLM generador de código; requiere ejecutar tests y validar en CI antes de aceptar parches.
- La cobertura idiomática declarada se limita a inglés e indonesio; el uso en castellano puede funcionar por la base multilingüe de Qwen, pero no está garantizado ni documentado.
- El código de confianza remota (`trust_remote_code=True`) es obligatorio: la clase `OnekheForConditionalGeneration` no está integrada en `transformers` estándar, lo que implica auditar el código publicado en el repo antes de desplegarlo.
- La persona embebida y el thinking por defecto pueden perjudicar tareas que requieran respuestas muy breves o sin razonamiento; conviene sustituir el mensaje de sistema si el caso de uso lo exige.
- Los valores de muestreo embebidos (temperatura 0,6, top_p 0,95, top_k 20) están pensados para código; para usos creativos o factuales conviene ajustarlos.
- Licencia Apache-2.0: sin restricciones comerciales adicionales, pero revisar si la derivación de Qwen/Qwen3.5-4B añade condiciones específicas (no documentadas en la información disponible).
- Algunos ficheros de configuración que cita la model card no constan como verificados desde la información proporcionada (por ejemplo, `chat_template.jinja`, `generation_config.json`); conviene inspeccionar el repo antes de asumir su contenido.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/onekhe/onekhe1.0
- Licencia: https://huggingface.co/onekhe/onekhe1.0/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B (referencia declarada, no confirmada por la búsqueda web)
- Paper, blog y repositorio adicionales: no disponible en la información proporcionada.
