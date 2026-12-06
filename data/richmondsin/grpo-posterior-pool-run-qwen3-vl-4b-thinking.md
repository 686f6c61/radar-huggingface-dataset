# richmondsin/grpo-posterior-pool-run-qwen3-vl-4b-thinking

## Resumen

grpo-posterior-pool-run-qwen3-vl-4b-thinking es un ajuste fino del modelo multimodal Qwen/Qwen3-VL-4B-Thinking, publicado por richmondsin (Richmond Sin Jing Xuan) en colaboración con investigadores de DeCLaRe Lab (Soujanya Poria y otros). Se trata de un modelo de imagen-a-texto orientado a conversación que incorpora un adaptador LoRA fusionado sobre los pesos base, entrenado mediante GRPO (Group Relative Policy Optimization) dentro de un esquema de aprendizaje por refuerzo con creencias verificables (RLVB).

El modelo resuelve un problema concreto identificado en agentes de razonamiento: los agentes "perezosos" tienden a responder en contra de sus propias creencias internas cuando se les somete a bucles de reflexión. El entrenamiento con RLVB busca que el modelo actúe sobre lo que cree, alineando la respuesta final con el estado de creencia derivado del razonamiento intermedio. Es relevante porque acompaña a un paper (arXiv:2611.32884) y demuestra un pipeline de RL verificable aplicado a un modelo visual pequeño (4B) con capacidad de razonamiento explícito.

El modelo tiene 4.437.815.808 parámetros totales (unos 4,4B), hereda la arquitectura Qwen3-VL del modelo base y conserva intactos todos los ficheros de configuración, tokenizer, plantilla de chat y processor del original. El repositorio ocupa 8,9 GB y los pesos se distribuyen en safetensors en bf16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (base Qwen/Qwen3-VL-4B-Thinking) con LoRA fusionado |
| Parametros totales | 4.437.815.808 (4,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-4B-Thinking) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-4B-Thinking, un transformer multimodal que procesa entradas de imagen y texto y genera respuestas de texto con modo de razonamiento (thinking). Sobre esa base se aplicó un adaptador LoRA con rango r=16 y lora_alpha=32, es decir, un factor de escala de 2,0. La fusión se realizó con la regla W <- W + (lora_alpha / r) * B @ A, calculada en fp32 y almacenada en bf16, afectando a 252 módulos LoRA; el resto de tensores son idénticos byte a byte al modelo base (verificado en MERGE-REPORT.json: 461 tensores idénticos y 3 módulos aleatorios comprobados dentro del redondeo bf16).

El entrenamiento se realizó con GRPO (RLVB, Reinforcement Learning with Verifiable Beliefs) en una configuración de "pool run" sin belief score, con phase_set 1200 / set_keep 800 y update 50. El objetivo es que el agente actúe conforme a sus creencias verificables en lugar de contradecirlas en la respuesta final. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Generación de texto e imagen-a-texto (pipeline image-text-to-text): acepta imágenes y texto y produce respuestas en lenguaje natural.
- Razonamiento explícito en modo thinking, heredado de Qwen3-VL-4B-Thinking (el modelo base emplea etiquetas think para delimitar el razonamiento).
- Razonamiento visual: descripción de imágenes, respuesta a preguntas sobre contenido visual y tareas que combinan percepción y razonamiento.
- Alineación de creencias: el ajuste RLVB está diseñado para que la respuesta final sea coherente con el razonamiento interno del agente.
- Conversación multi-turno (tag conversational en el repo).
- Compatibilidad con endpoints (tag endpoints_compatible) para despliegue como servicio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada (no se documenta explícitamente).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistentes visuales conversacionales: el modelo puede mantener diálogos multi-turno sobre imágenes, por ejemplo en atención al cliente donde el usuario envía capturas de producto o errores y el modelo razona sobre ellas antes de responder.
- Verificación de coherencia en agentes: al estar entrenado con RLVB, es adecuado para prototipos de agentes donde se mide si la respuesta final contradice el razonamiento previo, útil en investigación sobre fiabilidad de agentes.
- Extracción de información de documentos escaneados: con entrada imagen-texto puede responder preguntas sobre facturas, formularios o tickets, combinando OCR implícito y razonamiento.
- Evaluación de pipelines de RL: sirve como checkpoint de referencia para reproducir experimentos de GRPO con creencias verificables sobre un modelo visual pequeño.
- Moderación asistida por imagen: puede analizar capturas y describir o clasificar contenido visual con justificación razonada.
- Docencia e investigación en alineación: modelo ligero (4,4B) para experimentar con RLHF/GRPO en entornos con recursos limitados, comparando contra el base sin fusionar.
- Prototipos de accesibilidad: descripción razonada de imágenes para usuarios con discapacidad visual, con explicación del proceso de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8,9 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda 12-16 GB para contexto moderado.
- En cuantización de 8 bits: en torno a 5 GB de pesos; en 4 bits, en torno a 2,5-3 GB (estimación, no confirmada por el autor).
- GPU recomendadas: A100 40/80 GB, H100 para despliegue de producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 con holgura.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16; en RTX 4070 Ti (12 GB) o RTX 3060 (12 GB) probablemente requiera cuantización.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI para serving; llama.cpp/Ollama solo si se generan GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| grpo-posterior-pool-run-qwen3-vl-4b-thinking | 4,4B | no disponible | imagen-texto | no disponible | Ajuste RLVB/GRPO sobre Qwen3-VL-4B-Thinking |
| Qwen/Qwen3-VL-4B-Thinking (base) | ~4B | no disponible | imagen-texto | no disponible | Modelo original sin ajuste; referencia directa |
| Qwen2.5-VL-3B / 7B | 3B / 7B | no disponible | imagen-texto | Apache 2.0 (versiones previas) | Alternativas de la familia Qwen VL de tamaño similar |
| SmolVLM2 | 2,2B | no disponible | imagen-texto | Apache 2.0 | Alternativa ligera para despliegue en consumo |

La comparación cuantitativa de rendimiento no está disponible porque el autor no publica benchmarks en la información proporcionada.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar el uso comercial; hay que consultar la licencia del modelo base Qwen3-VL-4B-Thinking y del adaptador antes de desplegar.
- Al ser un merge en bf16, las salidas pueden diferir ligeramente de las del base más el adaptador en tiempo de ejecución (advertencia del propio autor).
- Riesgo de alucinación inherente a los modelos de razonamiento visual; el ajuste RLVB reduce la incoherencia creencia-respuesta, pero no la elimina.
- Idiomas soportados no documentados; el comportamiento multilingüe depende del base y no está verificado.
- Contexto máximo no documentado en el repo; conviene consultar la configuración del modelo base.
- Modelo de investigación con 83 descargas y 2 likes: poca validación comunitaria; no recomendado como dependencia crítica de producción sin evaluación propia.
- No se documentan sesgos específicos; al heredar el base, arrastra los sesgos de sus datos de entrenamiento.
- El tag "posterior-learning" y el pipeline RLVB son específicos del paper; su reproducibilidad fuera del entorno del autor no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/grpo-posterior-pool-run-qwen3-vl-4b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Thinking
- Paper (arXiv:2611.32884): https://arxiv.org/abs/2611.32884
- Página del proyecto RLVB: https://declare-lab.github.io/RLVB/
