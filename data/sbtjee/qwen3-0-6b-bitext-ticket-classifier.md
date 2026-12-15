# sbtjee/Qwen3-0.6B-bitext-ticket-classifier

## Resumen

`sbtjee/Qwen3-0.6B-bitext-ticket-classifier` es un adaptador LoRA (PEFT) entrenado mediante SFT sobre el modelo base `Qwen/Qwen3-0.6B`. Su propósito es clasificar tickets de soporte al cliente en inglés dentro de 27 intenciones predefinidas (por ejemplo, `track_order` o `get_refund`), a partir del dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`.

El adaptador se publica como pesos `safetensors` compatibles con la librería `peft` y requiere cargar el modelo base Qwen3-0.6B para funcionar. El autor reporta una mejora de 71 puntos porcentuales en exactitud sobre una muestra de 100 tickets (28% sin adaptador frente a 99% con adaptador), aunque la propia model card advierte que la evaluación es sobre una muestra pequeña y del mismo dominio que el conjunto de entrenamiento.

Es relevante como ejemplo de ajuste fino ligero y de bajo coste (entrenado en una RTX 4080 SUPER de 16 GB) para tareas de clasificación de intenciones en atención al cliente, donde un modelo de 0,6B parámetros con LoRA puede superar ampliamente al modelo base en una tarea cerrada y bien definida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer causal (Qwen3-0.6B) |
| Parametros totales | No disponible (modelo base Qwen3-0.6B; el adaptador LoRA tiene rango 16 sobre q_proj y v_proj) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (maximo 512 tokens durante el entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `Qwen/Qwen3-0.6B`, un transformer causal de 0,6B parámetros. La adaptación LoRA se configura con rango 16, alpha 32 y dropout 0,05 sobre las proyecciones `q_proj` y `v_proj`. El entrenamiento se realizó con `SFTTrainer` (TRL), optimizando únicamente los tokens de respuesta, con 800 pasos, tamaño de batch 5, longitud máxima de 512 tokens, learning rate 0,0002 y warmup ratio 0,03.

Los datos provienen del dataset `bitext/Bitext-customer-support-llm-chatbot-training-dataset`. El script de entrenamiento (`05_train.py`) carga solo la pregunta y la intención, aplica un shuffle con semilla 42 y elimina preguntas duplicadas tras normalizar espacios y mayúsculas. Las primeras 100 preguntas únicas se reservan para evaluación y las siguientes 4.000 para entrenamiento. El entrenamiento se ejecutó localmente en una NVIDIA GeForce RTX 4080 SUPER (16 GB), sin usar la GPU T4 remota sugerida. No se menciona uso de RLHF ni DPO.

## Capacidades

- Clasificación de tickets de soporte en inglés en 27 intenciones (etiquetas como `track_order`, `get_refund`, `check_refund_policy`).
- Generación de texto condicionada por un prompt de sistema que define la lista de etiquetas y la tarea.
- Uso mediante `apply_chat_template` con `enable_thinking=False`, lo que desactiva el modo de razonamiento del modelo base.
- Inferencia determinista con `do_sample=False` y `max_new_tokens=20`, adecuada para respuestas cortas de etiqueta.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Enrutamiento automático de tickets en un helpdesk: el adaptador asigna cada ticket entrante a una de las 27 intenciones para dirigirlo al equipo o flujo correspondiente, con una ventana de contexto suficiente para preguntas cortas de cliente.
- Clasificación previa a la respuesta generativa: usar el adaptador como primer paso para etiquetar la intención y después invocar un modelo mayor o una plantilla de respuesta específica por intención.
- Etiquetado masivo de históricos de soporte: procesar lotes de tickets almacenados para construir métricas de distribución de intenciones y detectar picos de consultas (por ejemplo, sobre reembolsos).
- Filtrado y priorización en tiempo real: clasificar consultas en un chat de atención al cliente para decidir si requieren intervención humana o respuesta automática.
- Prototipado de bajo coste en local: ejecutar el adaptador en una GPU de consumo (16 GB o menos) para validar una taxonomía de intenciones antes de invertir en un modelo mayor.
- Generación de datasets etiquetados: usar el adaptador para preetiquetar nuevos tickets y revisar manualmente solo los casos de baja confianza, acelerando la anotación.
- Monitorización de calidad: clasificar periódicamente muestras de conversaciones para medir qué intenciones concentran más volumen y ajustar plantillas de respuesta.

## Benchmarks y rendimiento

El autor reporta una evaluación sobre 100 tickets separados, con coincidencia exacta de etiqueta como criterio de acierto:

| Modelo | Aciertos | Exactitud |
|---|---:|---:|
| Qwen3-0.6B sin adaptador | 28/100 | 28% |
| Qwen3-0.6B con LoRA | 99/100 | 99% |

La mejora es de 71 puntos porcentuales. El único error tras el entrenamiento fue la pregunta "how long till I obtain a refund of money?", clasificada como `check_refund_policy` cuando el dataset esperaba `get_refund`. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 0,6B parámetros y el adaptador LoRA es pequeño, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizó en una NVIDIA GeForce RTX 4080 SUPER (16 GB).
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070, RTX 4080 y similares; no se aportan cifras exactas de VRAM.
- Opciones de despliegue: `transformers` con `peft` (`AutoPeftModelForCausalLM`), según el código de la model card. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia interna, el propio autor compara el adaptador con el modelo base Qwen3-0.6B sin adaptador (28% frente a 99% de exactitud en la muestra de 100 tickets). No hay datos para comparar con otros clasificadores de intenciones o adaptadores LoRA similares.

## Limitaciones y advertencias

- La evaluación se realizó sobre 100 tickets del mismo dominio y con formulaciones similares a las del conjunto de entrenamiento; la model card advierte que el resultado dice poco sobre dominios nuevos.
- El adaptador solo cubre inglés y las 27 intenciones del dataset Bitext; fuera de esa taxonomía o en otros idiomas su comportamiento no está caracterizado.
- Riesgo de alucinación o de etiquetas fuera de la lista: no se documenta ningún mecanismo de validación de etiquetas en la model card.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen3-0.6B y del dataset Bitext antes de producción.
- Requiere cargar el modelo base Qwen3-0.6B además del adaptador; no es un modelo autónomo.
- El entrenamiento usó 4.000 ejemplos y 800 pasos; no se reportan métricas de generalización fuera de la muestra de evaluación.
- El modo de razonamiento del modelo base se desactiva explícitamente (`enable_thinking=False`); no se ha evaluado el comportamiento con razonamiento activado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sbtjee/Qwen3-0.6B-bitext-ticket-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Script de entrenamiento referenciado en la model card: `05_train.py` (incluido en el repositorio del modelo)
- Resultados de evaluación referenciados: `baseline_results.json` y `finetuned_results.json` (incluidos en el repositorio del modelo)
