# wesjos/Mimo-Qwen3.5-9B-Cold

## Resumen

Mimo-Qwen3.5-9B-Cold es un ajuste fino del modelo XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B, desarrollado por el usuario wesjos. Se trata de un modelo de 9.409.813.744 parametros (9,4B) con arquitectura Qwen3.5 y una ventana de contexto nativa de 262.144 tokens, orientado a tareas de imagen-texto-a-texto y conversacion. El ajuste aplica DPO (Direct Preference Optimization) directamente sobre el modelo base, sin pasar por una fase de SFT previa, usando 1.027 pares de preferencia de estilo LIMA para alinear el estilo de respuesta hacia salidas concisas, directas y decididas.

La relevancia de este modelo radica en su enfoque metodologico: demuestra como un ajuste ligero de preferencias (una sola epoca sobre 1.027 pares) puede modificar el estilo de respuesta sin degradar el conocimiento general del modelo base. El modelo se distribuye en formato safetensors (merged_16bit, 18 GB), adaptador LoRA y GGUF Q8_0 (8,87 GB), y soporta tanto ingles como chino. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer, destilado del modelo base MiMo-V2.6-Distill-Qwen-9B) |
| Parametros totales | 9.409.813.744 (9,4B) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | QLoRA 4bit durante entrenamiento; GGUF Q8_0 (8,87 GB) para inferencia; merged_16bit en bfloat16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged_16bit), LoRA adapter, GGUF Q8_0 |

## Arquitectura y entrenamiento

El modelo parte de MiMo-V2.6-Distill-Qwen-9B, un destilado de la familia Qwen3.5 con 9,4B de parametros. Sobre ese modelo base se aplico DPO (Direct Preference Optimization) directamente, sin fase de SFT intermedia, utilizando 1.027 pares de preferencia de estilo LIMA (Less Is More for Alignment) durante una sola epoca. El entrenamiento se realizo con el framework Unsloth y el DPOTrainer de TRL en configuracion QLoRA de 4 bits.

El objetivo del ajuste es exclusivamente de estilo: hacer las respuestas mas concisas, decididas y directas, sin buscar mejoras de capacidad. La model card indica explicitamente que el conocimiento y las capacidades heredadas del modelo base no se ven incrementados por este entrenamiento. El modelo conserva la alineacion de seguridad del modelo base, rechazando solicitudes ilegales con alternativas legales. La plantilla de chat soporta un interruptor `enable_thinking` para activar o desactivar el modo de razonamiento extendido.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Procesamiento de imagen y texto (pipeline image-text-to-text), segun los metadatos del Hub.
- Razonamiento y conocimiento general heredados del modelo base Qwen3.5.
- Generacion de codigo y matematicas (capacidades heredadas del modelo base, sin datos especificos de benchmark en la informacion disponible).
- Soporte de tool calling / function calling, aunque con una tasa de alucinacion de herramientas ligeramente superior segun la model card.
- Modo de razonamiento activable mediante el parametro `enable_thinking` de la plantilla de chat.
- Capacidad de seguir instrucciones con estilo conciso y directo gracias al ajuste DPO.
- Compatibilidad con endpoints y despliegue en llama.cpp mediante plantilla Jinja.

## Casos de uso

- Asistentes conversacionales concisos: el ajuste DPO reduce la verbosidad, por lo que el modelo es adecuado para interfaces donde se prioriza respuestas breves y directas, como chatbots de soporte tecnico o asistentes de linea de comandos.
- Procesamiento de documentos largos: con 262.144 tokens de contexto nativo, el modelo puede analizar contratos, informes o bases de codigo extensas en una sola pasada sin fragmentacion.
- Generacion de codigo en pipelines: el soporte de tool calling y la compatibilidad con llama.cpp permiten integrarlo en flujos de CI/CD o herramientas de desarrollo, aunque requiere validacion de esquemas de parametros en la capa de aplicacion por su tasa de alucinacion de herramientas.
- Analisis de imagenes con texto: el pipeline image-text-to-text permite tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados, y respuesta a preguntas sobre contenido visual.
- Atencion al cliente multilingue (ingles/chino): el soporte nativo de ambos idiomas lo hace util para mercados que requieren atencion en ingles y chino sin modelos separados.
- Agentes de multiples pasos: el modo de razonamiento activable y el contexto largo facilitan tareas de planificacion y ejecucion encadenada, siempre con validacion externa de las llamadas a herramientas.
- Despliegue en entornos con recursos limitados: la version GGUF Q8_0 (8,87 GB) permite ejecutar el modelo en GPUs de consumo o servidores con VRAM moderada mediante llama.cpp.

## Benchmarks y rendimiento

La model card menciona una caida de -2,78 puntos porcentuales en BBH (Big-Bench Hard) respecto al modelo base, pero senala que con un limite de 200 por subconjunto cada uno contiene solo unas 4 preguntas, por lo que la diferencia no es estadisticamente significativa.

No se han publicado resultados de benchmarks completos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-19 GB en bfloat16 (merged_16bit); aproximadamente 9-10 GB en GGUF Q8_0; no se dispone de datos para cuantizaciones menores.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para la version bfloat16 completa; GPUs de 12 GB o superiores para GGUF Q8_0.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con la version bfloat16 y en GPUs de 12 GB o mas con GGUF Q8_0.
- Opciones de despliegue: llama.cpp (llama-server con soporte Jinja), Transformers con `device_map="auto"`, y cualquier runtime compatible con GGUF. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| wesjos/Mimo-Qwen3.5-9B-Cold | 9,4B | 262.144 | Apache 2.0 | Ajuste DPO de estilo sobre MiMo-V2.6-Distill-Qwen-9B |
| XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B | 9,4B | no disponible | no disponible | Modelo base sin ajuste de estilo DPO |
| Qwen3.5-9B (familia) | ~9B | no disponible | no disponible | Arquitectura de referencia de la que deriva el destilado |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Escala de entrenamiento pequena: solo 1 epoca sobre 1.027 pares; el ajuste es de estilo ligero y no debe esperarse mejora de capacidades, solo transferencia de estilo.
- Tasa de alucinacion de herramientas ligeramente superior: para function calling es necesario anadir validacion de esquemas de parametros en la capa de aplicacion.
- Corte de conocimiento: heredado del modelo base (familia Qwen3.5); los datos de entrenamiento no aportan conocimiento nuevo.
- Alineacion de seguridad: conserva los valores de seguridad del modelo base, rechazando solicitudes ilegales con alternativas legales.
- Varianza de muestreo en BBH: la caida de -2,78 pp no es estadisticamente significativa por el tamano reducido de las submuestras.
- Idiomas limitados a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El modelo esta orientado a imagen-texto-a-texto segun el pipeline, pero la model card no detalla las capacidades visuales especificas ni su calidad.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos LIMA utilizados.

## Enlaces

- Hugging Face: https://huggingface.co/wesjos/Mimo-Qwen3.5-9B-Cold
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B
- Paper LIMA (Less Is More for Alignment): no disponible en la informacion proporcionada
- Paper DPO (Rafailov et al.): no disponible en la informacion proporcionada
- Repositorio Unsloth: no disponible en la informacion proporcionada
- Repositorio TRL: no disponible en la informacion proporcionada
- Repositorio llama.cpp: no disponible en la informacion proporcionada
