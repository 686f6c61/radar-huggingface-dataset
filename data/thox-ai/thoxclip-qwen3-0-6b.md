# Thox-ai/ThoxClip-Qwen3-0.6B

## Resumen

ThoxClip-Qwen3-0.6B es un ajuste fino (fine-tune) del modelo Qwen3-0.6B de Alibaba, desarrollado por Thox-ai (THOX.ai) como asistente on-device para su dispositivo ThoxClip. Se trata de un LoRA de rango 32 entrenado sobre un corpus propio de 205 ejemplos de chat y uso de herramientas, fusionado posteriormente en los pesos base. El resultado es un modelo de aproximadamente 596 millones de parametros, publicado bajo licencia Apache-2.0 en formato safetensors y GGUF (Q4_K_M).

El modelo no pretende competir en capacidades generales: su proposito es servir como asistente local en el dispositivo, con un enfasis explicito en "grounding" mediante un system prompt especifico con hechos del dispositivo. El autor declara que el despliegue sin ese prompt queda "fuera de contrato", lo que convierte a esta ficha en un caso de estudio interesante sobre modelos de nicho con requisitos de servicio estrictos.

Es relevante ahora por dos motivos: por un lado, ejemplifica la tendencia de fine-tunes pequenos y especializados para edge computing; por otro, su publicacion incluye resultados de evaluacion internos (GATE49) presentados con transparencia inusual, incluyendo un resultado global modesto (22/49) que el propio autor califica como baseline y no como logro destacado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-0.6B) |
| Parametros totales | 596.049.920 (~0,6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF incluido en el repo); safetensors en precision original |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors, 1.192.135.096 B) y GGUF (Q4_K_M, 396.704.672 B) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3-0.6B, un transformer decoder-only de la familia Qwen3, con tokenizer propio (tokenizer.json de 11,4 MB) y chat template en formato Jinja. Sobre esa base, THOX aplico un LoRA de rango 32 entrenado con un corpus propio de 205 ejemplos de conversacion y uso de herramientas (dataset Thox-ai/thox-factory-sft-v5), y posteriormente fusiono los adaptadores en los pesos base, generando el safetensors publicado.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo fases de RLHF o DPO. El autor indica que el modelo debe servirse con "thinking-off" (sin modo de razonamiento extendido) y con el system prompt de hechos del dispositivo aplicado en la capa de servicio. El repositorio incluye un archivo training_summary.json con el registro legible por maquina de la ejecucion de entrenamiento, aunque su contenido no se detalla en la model card.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a un asistente de dispositivo.
- Uso de herramientas (tool use / function calling), segun el corpus de entrenamiento declarado.
- Comportamiento de "known-false": el modelo muestra cierta disciplina al rechazar afirmaciones falsas (9/10 en la categoria correspondiente de GATE49).
- Respuestas condicionadas al system prompt de hechos del dispositivo (grounding obligatorio).
- Escalado a MeshStack para preguntas fuera de los hechos entrenados (mecanismo de servicio, no del modelo en si).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente embebido en el dispositivo ThoxClip: el modelo esta disenado para ejecutarse localmente en hardware de borde y responder consultas sobre el dispositivo usando el system prompt de hechos. Su tamano de 0,6B y su GGUF Q4_K_M (unos 397 MB) lo hacen viable en memoria limitada.
- Respuestas de soporte de primer nivel: con el grounding adecuado, puede resolver preguntas frecuentes sobre el dispositivo sin depender de la nube, manteniendo los datos del usuario en local.
- Clasificacion y enrutado de intenciones: su entrenamiento en tool use permite usarlo como componente de un pipeline que decide que herramienta invocar ante una consulta.
- Filtrado de afirmaciones falsas en dominios acotados: el rendimiento en la categoria known-false de GATE49 sugiere utilidad como capa de verificacion en dominios con hechos bien definidos.
- Prototipado de asistentes on-device: sirve como base para experimentar con LoRA y despliegue en Ollama antes de invertir en modelos mayores.
- Despliegue en entornos sin conectividad: al ser local-first, encaja en escenarios de privacidad estricta donde no se permite enviar conversaciones a servidores externos.
- Educacion y demos de fine-tuning: el repositorio incluye pesos, GGUF, tokenizer y training_summary.json, lo que facilita reproducir el flujo de ajuste y fusion.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| GATE49 (global, development set) | 22/49 | Baseline declarado por el autor; no se presenta como resultado fuerte |
| GATE49, categoria known-false | 9/10 | Eje comparativamente fuerte del baseline |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que el resultado GATE49 es un baseline y no debe interpretarse como un rendimiento solido.

## Requisitos de hardware

- VRAM estimada: en torno a 1,2 GB para safetensors en fp16/bf16; aproximadamente 0,4-0,6 GB para el GGUF Q4_K_M con overhead de contexto.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas (RTX 3050, RTX 4060, RTX 4090); tambien cabe en GPUs integradas y en CPU.
- Cabe en GPU consumer: si, con amplio margen; incluso en dispositivos de borde y moviles de gama alta.
- Opciones de despliegue: transformers, llama.cpp, Ollama (imagen oficial Thox-ai/thoxclip-qwen3-0.6b), TGI (el repo incluye tag text-generation-inference).
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano, se espera baja latencia en hardware consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ThoxClip-Qwen3-0.6B | 0,6B | no disponible | Apache-2.0 | Fine-tune on-device para ThoxClip, grounding obligatorio |
| Qwen3-0.6B (base) | 0,6B | no disponible en esta ficha | Apache-2.0 | Modelo generalista multilingue de Alibaba |
| Qwen2.5-0.5B | 0,5B | 32K (segun documentacion publica de Qwen) | Apache-2.0 | Modelo generalista pequeno para edge |
| SmolLM2-360M | 0,36B | 8K (segun documentacion publica) | Apache-2.0 | Modelo pequeno para dispositivos |

La comparativa directa es limitada: ThoxClip es un fine-tune de nicho con requisitos de servicio especificos, mientras que las alternativas son modelos generalistas. Para tareas generales, el Qwen3-0.6B base probablemente ofrece mayor cobertura; ThoxClip aporta el comportamiento entrenado para el dispositivo y la disciplina known-false, a costa de un alcance mucho mas restringido.

## Limitaciones y advertencias

- Requiere el system prompt de hechos del dispositivo (grounding); el despliegue sin el queda "fuera de contrato" segun el autor.
- Resultado global de GATE49 modesto (22/49); no debe usarse como asistente general sin validacion adicional.
- Entrenado unicamente en ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Corpus de entrenamiento muy pequeno (205 ejemplos), lo que limita la generalizacion y aumenta el riesgo de sobreajuste a los hechos del dispositivo.
- Riesgo de alucinacion fuera de los hechos entrenados; el autor recomienda escalado a MeshStack para esas consultas.
- No se documentan sesgos especificos; al heredar de Qwen3-0.6B, puede reproducir sesgos del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el autor impone contractualmente el uso del grounding; conviene revisar los terminos de servicio del ecosistema THOX antes de integrarlo.
- No se publican datos de contexto maximo ni de rendimiento estandar, lo que dificulta la comparacion objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxClip-Qwen3-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Ollama: ollama pull Thox-ai/thoxclip-qwen3-0.6b
- No se han encontrado en la informacion disponible enlaces a papers, blogs, repositorios adicionales ni demos.
