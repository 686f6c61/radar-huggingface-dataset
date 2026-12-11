# ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s123

## Resumen

`rlcl-Qwen2.5-7B-Instruct-igbo-s123` es un ajuste fino (fine-tune) del modelo Qwen2.5-7B-Instruct de Alibaba, publicado por el usuario ronke21 en Hugging Face. El nombre indica que se trata de un experimento de *reinforcement learning with continual learning* (rlcl) orientado al idioma igbo, con la etiqueta `forgetting`, lo que sugiere que el trabajo estudia el olvido catastrófico al especializar un modelo multilingüe en una lengua de bajos recursos. El repositorio tiene un tamaño de 15,2 GB y 7.615.616.512 parámetros en safetensors, coherente con la arquitectura Qwen2 de 7B.

El modelo se distribuye como un merge de LoRA (`lora-merged`) sobre el checkpoint instruct original, por lo que mantiene la arquitectura transformer decoder-only de Qwen2.5-7B-Instruct y su ventana de contexto nativa de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5, aunque no se confirma en esta ficha). Al estar marcado como `endpoints_compatible` y `text-generation-inference`, es desplegable en infraestructura estándar de HF.

La relevancia de esta ficha es doble: por un lado documenta un caso de adaptación lingüística a igbo; por otro, su etiqueta `forgetting` lo convierte en un artefacto útil para estudiar la degradación de capacidades generales tras un ajuste supervisado o por refuerzo sobre una única lengua. El acceso es restringido (gated) y la licencia no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune con LoRA fusionado sobre Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el base admite GPTQ, AWQ, GGUF y bitsandbytes) |
| Idiomas soportados | no disponibles; por el nombre, orientado a igbo, con herencia multilingüe del base |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 15,2 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Descargas / likes | 2 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2: transformer decoder-only con atención de causalidad completa, RoPE, normalización RMSNorm y activación SwiGLU. Qwen2.5-7B-Instruct tiene 28 capas, dimensión oculta de 3.584, 28 cabezas de atención con 4 cabezas KV (GQA) y un vocabulario de 152.064 tokens, datos que se deducen del checkpoint base y no de la model card del fine-tune.

El ajuste se realizó mediante LoRA y posteriormente se fusionó en los pesos (`lora-merged`). El prefijo `rlcl` y el sufijo `s123` apuntan a un pipeline de *reinforcement learning with continual learning* con semilla o step 123, y la etiqueta `forgetting` indica que el objetivo del experimento es medir el olvido de capacidades previas tras especializar en igbo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni hiperparámetros del LoRA en la información proporcionada.

## Capacidades

- Generación de texto conversacional en igbo (objetivo declarado del fine-tune) y, presumiblemente, en los idiomas del base Qwen2.5.
- Razonamiento y matemáticas heredados del checkpoint instruct, aunque potencialmente degradados por el olvido catastrófico.
- Generación de código, si el ajuste no ha erosionado esa capacidad del base.
- Soporte nativo de tool calling y function calling heredado de Qwen2.5-Instruct (no verificado en este checkpoint).
- Capacidad de agentes y razonamiento multi-paso heredada del base (no verificada tras el fine-tune).
- Modo instruct/conversacional con plantilla de chat Qwen (ChatML).
- Sin visión ni audio: el base Qwen2.5-7B-Instruct es solo texto.

## Casos de uso

- Investigación sobre olvido catastrófico: el modelo sirve como artefacto experimental para medir cuánto se degradan MMLU, HumanEval o GSM8K tras especializar en igbo, comparando contra el checkpoint base.
- Procesamiento de lengua igbo: generación y resumen de texto en igbo para proyectos de preservación lingüística, siempre que se valide la calidad con hablantes nativos.
- Traducción asistida igbo-inglés: uso como componente en pipelines de traducción de bajos recursos, con revisión humana obligatoria.
- Chatbot de atención en igbo: despliegue conversacional multi-turno aprovechando la ventana de contexto del base (32.768 tokens), útil para servicios comunitarios o educativos.
- Baseline para experimentos de continual learning: punto de partida para comparar estrategias de regularización (EWC, replay, LoRA) frente al olvido.
- Evaluación de licencias y gating: caso de estudio de modelos restringidos en HF para equipos que diseñan políticas de acceso.
- Fine-tune posterior: al estar en formato safetensors y ser compatible con transformers y TGI, puede servir de base para nuevos ajustes con PEFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM en fp16: aproximadamente 15,2 GB de pesos, más overhead de activaciones; se recomienda GPU con 24 GB o más (RTX 4090, A10G, L4 24 GB).
- VRAM en 8 bits (bitsandbytes): ~8 GB de pesos, cabe en RTX 4080/4090 y GPUs de 12-16 GB con contexto moderado.
- VRAM en 4 bits (GPTQ/AWQ/GGUF Q4): ~4-5 GB, desplegable en RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso GPUs de 8 GB con contexto corto.
- GPU recomendadas para producción: A100 40/80 GB, H100 80 GB, L40S 48 GB para fp16 y throughput alto; A10G o L4 para cargas moderadas.
- Opciones de despliegue: transformers, vLLM, TGI (etiqueta `text-generation-inference`), llama.cpp/Ollama si se generan GGUF a partir del safetensors, y endpoints de HF Inference.
- Latencia y throughput: no disponibles; dependen del backend y de la cuantización elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| rlcl-Qwen2.5-7B-Instruct-igbo-s123 | 7,6B | no disponible (base 32.768) | no disponible | gated | Fine-tune LoRA en igbo, etiqueta forgetting |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 (extensible a 131.072) | Apache 2.0 | abierto | Base del anterior, multilingüe general |
| Meta Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community | abierto con condiciones | Multilingüe, tool calling nativo |
| Mistral 7B Instruct v0.3 | 7,2B | 32.768 | Apache 2.0 | abierto | Referencia europea en 7B, sin igbo específico |

## Limitaciones y advertencias

- El propio nombre y la etiqueta `forgetting` advierten de posible olvido catastrófico: las capacidades generales (código, matemáticas, inglés) pueden estar degradadas respecto al base.
- Riesgo elevado de alucinación en igbo si el dataset de ajuste era pequeño o de baja calidad; validar con hablantes nativos.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el acceso gated añade condiciones adicionales.
- Idiomas soportados no documentados: no se garantiza un comportamiento correcto fuera del igbo y del inglés del base.
- Solo texto: sin capacidades de visión ni audio.
- Con 2 descargas y 0 likes, es un artefacto de investigación sin validación comunitaria; no recomendado para producción sin evaluación propia.
- El autor no ha publicado model card detallada, benchmarks ni dataset; la reproducibilidad es limitada.
- Al ser un merge de LoRA, no se dispone de los adaptadores originales para inspeccionar el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-Instruct-igbo-s123
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- Paper técnico de Qwen2.5: https://arxiv.org/abs/2412.15115
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de TGI: https://huggingface.co/docs/text-generation-inference
