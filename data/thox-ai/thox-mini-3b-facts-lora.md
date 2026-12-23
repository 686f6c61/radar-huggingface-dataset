# Thox-ai/thox-mini-3b-facts-lora

## Resumen

`Thox-ai/thox-mini-3b-facts-lora` es un adaptador LoRA (PEFT) de rango 16 y alpha 32 desarrollado por Thox-ai, entrenado mediante ajuste supervisado (SFT) sobre datos de hechos corporativos de la empresa THOX. Se monta sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.2 mil millones de parámetros con ventana de contexto de 128 000 tokens, y sirve para especializar al modelo base en la recuperación y generación de información factual sobre la compañía.

El adaptador no es un modelo generalista: su comportamiento fuera del dominio de los hechos de THOX sigue el del modelo base. La model card lo describe como un artefacto de uso interno y no como una versión de publicación; la build de release es `Thox-ai/ThoxMini-3B`. A fecha de la última actualización (2026-12-23) el repositorio es público en Hugging Face Hub, con 5 descargas y 0 likes, y ocupa 1.3 GB.

Su relevancia es acotada: se trata de un adaptador pequeño y de nicho, útil como ejemplo de especialización factual mediante LoRA sobre Llama 3.2 3B, pero sin resultados de evaluación publicados que permitan validar su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Llama 3.2 3B Instruct; rango 16, alpha 32 |
| Parametros totales | No disponible (adaptador; el base tiene 3.2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha del adaptador; el base Llama 3.2 3B Instruct soporta 128 000 tokens |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (en) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 aplicado sobre `meta-llama/Llama-3.2-3B-Instruct`. El modelo base es un transformer decoder-only con atención agrupada (GQA), RoPE y una ventana de contexto de 128 000 tokens. El adaptador se entrenó con ajuste supervisado (SFT) sobre un conjunto de datos de hechos de la empresa THOX, con el objetivo de inyectar conocimiento factual específico sin modificar los pesos del modelo base.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. Tampoco se publica ningún resultado de evaluación del sistema interno de la empresa (THOX GATE49) para este adaptador.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Llama 3.2 3B Instruct.
- Recuperación y generación de hechos específicos sobre la empresa THOX dentro del alcance del dataset de entrenamiento.
- Razonamiento y código básicos, limitados por el tamaño del modelo base (3.2B).
- Soporte de tool calling / function calling: heredado del modelo base Instruct, no verificado en el adaptador.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente interno de preguntas frecuentes sobre THOX: el adaptador responde consultas factuales sobre la empresa (políticas, productos, datos corporativos) apoyándose en los hechos inyectados durante el SFT, con la ventana de 128 000 tokens del base para incluir documentación extensa en el prompt.
- Chatbot de soporte para empleados: integrado sobre Llama 3.2 3B Instruct, gestiona conversaciones multi-turno en inglés sobre procedimientos internos, con latencia baja gracias al tamaño reducido del base.
- Generación aumentada por recuperación (RAG) sobre documentación corporativa: el adaptador actúa como capa de especialización factual cuando el contexto recuperado contiene información de THOX, reduciendo la necesidad de prompts largos con ejemplos.
- Prototipado rápido de asistentes de dominio: al ser un adaptador LoRA de 1.3 GB, permite iterar sobre el modelo base sin duplicar los pesos completos, útil en entornos de desarrollo con recursos limitados.
- Evaluación de técnicas de especialización factual: sirve como caso de estudio para medir el efecto de un LoRA r16 sobre el conocimiento factual de un modelo de 3B, comparando respuestas con y sin adaptador.
- Despliegue en entornos con GPU consumer: el base de 3B en cuantización de 4 bits cabe en GPUs de 8-12 GB, permitiendo servir el adaptador en estaciones de trabajo o servidores pequeños para uso interno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no hay resultado THOX GATE49 publicado para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa 1.3 GB en disco; el modelo base Llama 3.2 3B requiere aproximadamente 6-7 GB en FP16/BF16, 3-4 GB en cuantización de 8 bits y 2-3 GB en 4 bits.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU consumer: sí, en GPUs con 8 GB o más en cuantización de 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, etc.).
- Opciones de despliegue: `transformers` + `peft` (según el ejemplo de la model card), vLLM con soporte de adaptadores LoRA, TGI, llama.cpp/Ollama tras fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox-ai/thox-mini-3b-facts-lora | LoRA r16 sobre Llama 3.2 3B (3.2B base) | 128 000 tokens (base) | Sin benchmarks publicados | Llama 3.2 Community License | Público en HF Hub |
| meta-llama/Llama-3.2-3B-Instruct | 3.2B | 128 000 tokens | Benchmarks publicados por Meta | Llama 3.2 Community License | Público en HF Hub |
| Thox-ai/ThoxMini-3B | No disponible | No disponible | No disponible | No disponible | Referenciado como build de release |
| Qwen2.5-3B-Instruct | 3.1B | 32 768 tokens | Benchmarks publicados por Alibaba | Apache 2.0 | Público en HF Hub |

La comparativa con Qwen2.5-3B-Instruct se incluye como alternativa de tamaño similar con licencia permisiva; no hay datos que permitan comparar rendimiento con el adaptador de THOX.

## Limitaciones y advertencias

- Es un adaptador de hechos, no un modelo general: fuera del alcance de los hechos de THOX, el comportamiento es el del modelo base y puede degradarse respecto a él.
- La model card lo describe como artefacto de uso interno y no de publicación; aunque el repositorio es público, no hay garantía de soporte ni mantenimiento.
- Sin resultados de evaluación publicados: no hay evidencia cuantitativa de la calidad de los hechos inyectados ni de posibles regresiones.
- Riesgo de alucinación: como todo modelo de 3B sin verificación factual, puede generar afirmaciones incorrectas sobre THOX, especialmente fuera del dominio de entrenamiento.
- Idioma: solo inglés; el rendimiento en castellano no está garantizado ni documentado.
- Licencia: Llama 3.2 Community License, con restricciones de uso comercial y obligaciones de atribución ("Built with Llama") que deben revisarse antes de producción.
- La ventana de contexto de 128 000 tokens corresponde al modelo base; el adaptador no amplía ni modifica esa capacidad.
- Tamaño reducido del base (3.2B): capacidad limitada de razonamiento complejo, matemáticas avanzadas y código en comparación con modelos de mayor escala.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-mini-3b-facts-lora
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Build de release referenciada: https://huggingface.co/Thox-ai/ThoxMini-3B
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Librería PEFT: https://huggingface.co/docs/peft
