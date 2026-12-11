# posterior-learning/grpo-qwen3.5-4b

## Resumen

posterior-learning/grpo-qwen3.5-4b es un ajuste fino del modelo multimodal Qwen/Qwen3.5-4B, publicado por el usuario posterior-learning en Hugging Face. Se trata de un modelo "merged": el adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) se ha fusionado en los pesos completos del modelo base, dando como resultado un checkpoint autónomo de 4.659.865.088 parámetros (aproximadamente 4,66 mil millones) que no requiere cargar el adaptador por separado. El pipeline declarado es image-text-to-text, lo que confirma su naturaleza multimodal (entrada de imagen y texto, salida de texto).

El nombre interno del checkpoint, "Qwen3.5-4B-GRPO-Action-Only", sugiere que el ajuste con GRPO se ha centrado en el aprendizaje por refuerzo de acciones, un enfoque típico para entrenar agentes que deben emitir llamadas a herramientas o acciones estructuradas. El adaptador LoRA empleado tenía rango 16, alpha 32 y 200 módulos, fusionado en fp32 y almacenado en bf16. El repositorio ocupa 9,3 GB y acumula 106 descargas y 2 likes en el momento de la consulta.

La relevancia de este modelo radica en que combina un modelo base multimodal reciente con un ajuste por refuerzo orientado a acciones, lo que lo hace interesante para experimentar con agentes multimodales. No obstante, la información publicada es muy escasa: la model card no detalla datos de entrenamiento, licencia, idiomas ni benchmarks, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen/Qwen3.5-4B; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; el modelo base admite cuantizaciones habituales, pero no se documentan) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de aproximadamente 4,66 mil millones de parámetros que procesa entradas de imagen y texto y genera texto. Sobre este base se entrenó un adaptador LoRA con GRPO, un algoritmo de optimización por política relativa de grupo que se usa habitualmente para ajuste por refuerzo sin necesidad de un modelo de recompensa separado, comparando respuestas dentro de un grupo de muestras. El nombre "Action-Only" indica que la señal de recompensa se aplicó únicamente sobre las acciones generadas por el modelo, un patrón típico en el entrenamiento de agentes que emiten llamadas a herramientas.

El adaptador tenía rango 16, alpha 32 y 200 módulos LoRA. La fusión se realizó con la regla W <- W + (lora_alpha / r) * B @ A, es decir, con un factor de escala de 2, calculada en fp32 y almacenada en bf16. El SHA-256 del adaptador original es dce5e398351d3f3231497d29eb50fa94947fa154dd03fe00b6b8c7265b615f18. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: al heredar el pipeline image-text-to-text del modelo base, puede recibir imágenes junto con instrucciones de texto y producir respuestas textuales.
- Aprendizaje por refuerzo orientado a acciones: el ajuste GRPO "action-only" está pensado para mejorar la emisión de acciones estructuradas, lo que encaja con flujos de agente y tool calling.
- Soporte de tool calling / function calling: probable por el enfoque del ajuste, aunque no se documenta explícitamente en la model card.
- Razonamiento multi-paso y uso como agente: el entrenamiento con GRPO sobre acciones sugiere capacidad para tareas de varios pasos, si bien no hay evaluación publicada.
- Capacidades multilingües: no disponibles; no se especifican idiomas.
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Agentes multimodales con herramientas: el ajuste GRPO sobre acciones permite usar el modelo como planificador que, a partir de una imagen y una instrucción, emite llamadas a funciones (por ejemplo, APIs de reservas o consultas a bases de datos) en un bucle de agente.
- Automatización de flujos con capturas de pantalla: al aceptar imagen y texto, puede interpretar capturas de interfaz y decidir la siguiente acción en un pipeline de automatización de tareas de escritorio o web.
- Extracción estructurada de información desde documentos escaneados: combinar la entrada visual con instrucciones para devolver JSON con campos concretos, integrándolo en procesos de digitalización.
- Prototipado de asistentes de atención al cliente con soporte visual: el usuario envía una foto de un producto o error y el modelo responde y, si procede, invoca una herramienta de consulta de pedidos.
- Investigación en aprendizaje por refuerzo: sirve como checkpoint de referencia para estudiar el efecto de GRPO action-only sobre un modelo base multimodal, comparando con el Qwen3.5-4B original.
- Evaluación de agentes en entornos simulados: al estar entrenado para emitir acciones, puede integrarse en benchmarks de agentes que requieran observaciones visuales y acciones discretas.
- Generación de descripciones e instrucciones a partir de imágenes en pipelines internos: uso directo de image-text-to-text para anotación asistida o generación de alt-text.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 9,3 GB solo para pesos, más overhead de activaciones y cache KV; se recomienda un mínimo de 12-16 GB de VRAM para contexto corto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 5 GB de pesos; en 4 bits, alrededor de 2,5-3 GB, más overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con margen; RTX 3090/4080 (16-24 GB) y GPUs de 12 GB para cuantizaciones.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en bf16 y en GPUs de 8-12 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para serving; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, que no se publican en el repo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| posterior-learning/grpo-qwen3.5-4b | ~4,66 B | no disponible | imagen-texto | no disponible | Ajuste GRPO action-only fusionado |
| Qwen/Qwen3.5-4B (base) | ~4,66 B | no disponible | imagen-texto | la del modelo base (no verificada aqui) | Modelo original sin ajuste de refuerzo |
| Alternativas multimodales de tamano similar | no disponible | no disponible | imagen-texto | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- La model card no documenta la licencia, lo que impide confirmar si el uso comercial está permitido; hay que remitirse a la licencia del modelo base Qwen/Qwen3.5-4B y verificar los términos.
- No se especifican idiomas soportados ni cobertura multilingüe.
- No hay benchmarks ni evaluaciones publicadas, por lo que el rendimiento real del ajuste GRPO frente al base es desconocido.
- El ajuste "action-only" puede degradar capacidades generales de conversación o generación libre si el entrenamiento se centró exclusivamente en acciones; conviene evaluarlo antes de usarlo en producción.
- Riesgo de alucinación inherente a los modelos generativos, sin mitigaciones documentadas.
- No se detallan sesgos conocidos ni datos de entrenamiento, lo que dificulta evaluar riesgos éticos.
- El repositorio tiene muy poca tracción (106 descargas, 2 likes) y no procede de un laboratorio consolidado; tratar como experimental.
- Al ser un merge de LoRA, no se publica el adaptador por separado en este repo, lo que limita la reproducibilidad del proceso de fusión más allá del SHA-256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/grpo-qwen3.5-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
