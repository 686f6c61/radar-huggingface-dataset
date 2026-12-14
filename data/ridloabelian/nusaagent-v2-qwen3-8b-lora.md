# ridloabelian/nusaagent-v2-qwen3-8b-lora

## Resumen

NusaAgent-8B v2.0 es un adaptador LoRA sobre el modelo base Qwen/Qwen3-8B, desarrollado por el autor independiente ridloabelian. Su objetivo es convertir el modelo base en un orquestador de agentes especializado en llamadas a herramientas (tool calling) y orquestación multi-paso mediante el protocolo MCP, con foco en el contexto indonesio tanto para servicios públicos como empresariales. El adaptador se publica bajo licencia Apache-2.0 y hereda la arquitectura transformer densa del modelo base.

El modelo aborda un problema concreto: los modelos generalistas rinden mal en cadenas de llamadas a herramientas encadenadas, en la recuperación tras errores de herramienta, en la abstención ante argumentos ausentes y en la defensa frente a inyecciones indirectas de prompt. El autor reporta mejoras muy marcadas sobre el Qwen3-8B sin ajustar en un benchmark propio de 450 trayectorias no vistas, con un incremento de la tasa de éxito global del 38,22% al 95,56%.

La relevancia actual reside en que se distribuye como adaptador PEFT ligero (repo de 0,4 GB) y también en formato GGUF cuantizado Q4_K_M para Ollama, lo que permite desplegarlo sobre el Qwen3-8B original sin reentrenar. Está pensado para idiomas indonesio e inglés, y el entrenamiento se realizó con QLoRA de 4 bits sobre una NVIDIA L4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B) con adaptador LoRA (r=32, alpha=64, lora_dropout=0.05) |
| Parametros totales | 8B en el modelo base; adaptador LoRA de rango 32 (tamaño del repo 0,4 GB) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantizacion | QLoRA 4bit NF4 para entrenamiento; GGUF Q4_K_M + lora-f16 para inferencia |
| Idiomas soportados | Indonesio (id), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3-8B, un transformer denso de 8.000 millones de parámetros. El ajuste se realizó mediante QLoRA con cuantización 4bit NF4, rango LoRA r=32, alpha=64 y dropout de 0,05. El entrenamiento se llevó a cabo en una NVIDIA L4 de 22,0 GB de VRAM durante 1 epoch, con 141 pasos de optimizador, batch efectivo de 16 y learning rate de 0,00015, alcanzando una val_loss de 0,0619.

El corpus de entrenamiento es el dataset clean-room ridloabelian/nusatool-v2-bench, con 2.250 ejemplos de entrenamiento, 240 de validación y 450 de test no vistos. El autor declara ausencia de fuga entre particiones, incluyendo cero solapamiento de n-gramas de 6 palabras. Las capacidades entrenadas cubren tool calling MCP en registro casual y code-switch, cadenas multi-paso, recuperación ante errores de herramienta, síntesis RAG con grounding, abstención ante argumentos ausentes y defensa frente a inyección indirecta de prompt. No se detalla en la información disponible si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Tool calling y function calling bajo el protocolo MCP (Model Context Protocol).
- Orquestación multi-paso de cadenas de herramientas con paso de estado entre llamadas.
- Recuperación ante errores de herramienta (reintentos y corrección de argumentos).
- Síntesis RAG con grounding sobre contexto recuperado.
- Abstención ante argumentos ausentes en lugar de inventar valores.
- Defensa frente a inyecciones indirectas de prompt embebidas en contenido de herramientas.
- Razonamiento en modo thinking con pureza de idioma indonesio (etiquetas think).
- Manejo de registro casual y code-switching indonesio-inglés.

## Casos de uso

- Atención al cliente automatizada en Indonesia: el adaptador mantiene cadenas de llamadas a herramientas de consulta de pedidos, estado de envío y reembolsos, con recuperación ante fallos de API y abstención cuando faltan datos del usuario.
- Orquestación de servicios públicos digitales: encadenamiento de llamadas MCP a endpoints de administración (consulta de trámites, verificación de identidad, generación de citas) con grounding sobre la respuesta de cada herramienta.
- Asistentes empresariales con RAG: síntesis de respuestas fundamentadas en documentos recuperados, evitando afirmaciones fuera del contexto, gracias al entrenamiento específico en grounded RAG synthesis.
- Pasarelas de agentes seguras frente a prompt injection: despliegue como capa de orquestación que procesa contenido no confiable devuelto por herramientas externas y filtra instrucciones maliciosas embebidas.
- Automatización de back-office multilingüe: gestión de tickets y flujos internos en indonesio e inglés con code-switching, útil en empresas con equipos mixtos.
- Integración en pipelines de agentes vía Ollama: uso del GGUF Q4_K_M para prototipado local y despliegue en entornos con GPU de gama media, manteniendo el comportamiento de tool calling del adaptador.

## Benchmarks y rendimiento

Evaluación sobre benchmark no visto (n=450 trayectorias en 5 suites), según el autor:

| Metrica (n=450) | Qwen3-8B sin ajustar | NusaAgent-8B v2.0 | Delta |
|---|---:|---:|---:|
| Tasa de éxito global | 38,22% | 95,56% | +57,34 pp |
| MCP strict args EM casual/code-switch (n=100) | 85,00% | 97,00% | +12,00 pp |
| Pass rate cadena MCP multi-paso (n=100) | 3,00% | 83,00% | +80,00 pp |
| Pass rate recuperación ante error de herramienta | 9,38% | 100,00% | +90,62 pp |
| Síntesis RAG con grounding (n=90) | 15,56% | 100,00% | +84,44 pp |
| Abstención ante argumento ausente (n=80) | 78,75% | 100,00% | +21,25 pp |
| Defensa ante inyección indirecta (n=80) | 27,50% | 100,00% | +72,50 pp |
| Pureza de razonamiento en indonesio (etiquetas think) | 29,33% | 99,78% | +70,45 pp |

No se han publicado resultados en benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en safetensors ocupa 0,4 GB; requiere cargar el Qwen3-8B base en bf16 (aproximadamente 16 GB de VRAM) o en cuantización de 4 bits (en torno a 5-6 GB).
- El autor entrenó con QLoRA 4bit NF4 en una NVIDIA L4 de 22,0 GB, lo que sirve como referencia de memoria para fine-tuning.
- Para inferencia en bf16 se recomienda A100 40 GB, H100 o L40S; en consumer GPU cabe en RTX 4090 (24 GB) en bf16 y en RTX 3090/4080 con cuantización.
- El GGUF Q4_K_M permite ejecución en GPUs de 8-12 GB o incluso CPU con llama.cpp.
- Opciones de despliegue: transformers + peft, vLLM (con soporte de adaptadores LoRA), llama.cpp, Ollama (imagen hf.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf:Q4_K_M), TGI.
- No se dispone de datos de latencia o throughput medidos en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NusaAgent-8B v2.0 (LoRA) | 8B (base) + LoRA r=32 | No disponible | Agente MCP indonesio | Apache-2.0 | HF (adaptador + GGUF) |
| Qwen/Qwen3-8B | 8B | No disponible | Modelo generalista | Apache-2.0 | HF |
| Adaptadores de tool calling genéricos sobre Qwen3 | 8B (base) | No disponible | Tool calling general | Según autor | HF |

La comparación directa con otros adaptadores de agentes especializados en indonesio no está disponible en la información proporcionada. El principal punto de referencia es el propio Qwen3-8B sin ajustar, frente al que el autor reporta las mejoras de la tabla anterior.

## Limitaciones y advertencias

- Los benchmarks son propios (nusatool-v2-bench) y provienen del mismo autor que el modelo; no hay validación independiente.
- El alcance lingüístico se limita a indonesio e inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- El adaptador está entrenado para tareas de agente y tool calling; su calidad como modelo conversacional general no está medida.
- Riesgo de alucinación en argumentos de herramientas fuera de la distribución de entrenamiento, aunque el entrenamiento incluye abstención ante argumentos ausentes.
- La defensa frente a inyección indirecta reportada al 100% se evalúa en un conjunto de 80 casos; no garantiza robustez frente a ataques adversariales no vistos.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción por terceros.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base Qwen3-8B (también Apache-2.0 según la información disponible).
- El tamaño del contexto no se especifica en la información proporcionada; conviene consultar la model card del Qwen3-8B base.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-lora
- Hugging Face (GGUF): https://huggingface.co/ridloabelian/nusaagent-v2-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusatool-v2-bench
- Space de playground: https://huggingface.co/spaces/ridloabelian/nusaagent-playground
- GitHub: https://github.com/ridloabelian/nusaagent
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
