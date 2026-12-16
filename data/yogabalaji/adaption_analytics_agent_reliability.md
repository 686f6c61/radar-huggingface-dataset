# Yogabalaji/adaption_analytics_agent_reliability

## Resumen

`adaption_analytics_agent_reliability` es un adaptador LoRA publicado por el usuario Yogabalaji sobre el modelo base `openai/gpt-oss-120b` de OpenAI. No es un modelo completo, sino un conjunto de pesos entrenables (adaptador PEFT) que modifica el comportamiento del modelo base para mejorar su fiabilidad como agente en tareas de analítica y visualización de datos.

El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs sobre un conjunto de 804 filas de datos en formato chat, con una distribución de dominios de 67% data-analysis-visualization y 33% tecnología. Los hiperparámetros indican un LoRA de rango 8 (r=8, alpha=8, dropout=0.05) aplicado únicamente a las proyecciones `q_proj` y `v_proj`, con una sola época y learning rate de 1,5e-5.

Su relevancia es limitada pero concreta: sirve como ejemplo de adaptación ligera y de bajo coste de un modelo MoE de 120B para un dominio específico, y permite evaluar si un ajuste LoRA mínimo (r=8, una época, 804 ejemplos) aporta mejoras medibles en fiabilidad de agentes analíticos sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre `openai/gpt-oss-120b` (modelo base MoE, arquitectura del base no detallada en la model card) |
| Parametros totales | No disponible (el adaptador LoRA tiene rango 8 sobre q_proj y v_proj; el modelo base tiene 120B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | Adaptador guardado en FP32 (float32); entrenado en BF16 mixed precision; no se indica cuantización del base |
| Idiomas soportados | Inglés (en) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 8 con alpha 8 y dropout 0.05, aplicado exclusivamente a las capas `q_proj` y `v_proj` del modelo base `openai/gpt-oss-120b`. El entrenamiento se realizó con SFT en formato chat, con `train_on_inputs=false`, una época, batch size máximo, learning rate 1,5e-5, scheduler cosine con 0,5 ciclos, warmup ratio 0,1, weight decay 0 y max_grad_norm 1. Los pesos entrenables se mantuvieron como master weights en FP32 y el adaptador se guardó directamente en FP32 sin cuantización.

Los datos de entrenamiento consisten en 804 filas adaptadas, distribuidas en un 67% de data-analysis-visualization y un 33% de tecnología. No se especifica el número de tokens, la composición detallada del dataset ni si hubo etapas de RLHF o DPO. La innovación técnica es limitada: se trata de un ajuste LoRA estándar sobre un modelo MoE grande, sin técnicas destacables como decodificación especulativa o atención lineal propias del adaptador.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base `openai/gpt-oss-120b`.
- Capacidad de agente para tareas de analítica y visualización de datos, objetivo declarado del adaptador.
- Soporte de conversaciones multi-turno en formato chat (el adaptador se entrenó con `data_format: chat`).
- Capacidades de tool calling y function calling: no disponibles de forma explícita en la información proporcionada; dependen del modelo base.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de razonamiento (thinking): no disponible en la información proporcionada; depende del modelo base.
- Visión y audio: no disponibles en la información proporcionada.

## Casos de uso

- Agentes de análisis de datos: el adaptador está entrenado específicamente para mejorar la fiabilidad de agentes que interpretan consultas analíticas y generan visualizaciones, por lo que se usaría como capa de ajuste sobre el base en pipelines de análisis automatizado.
- Generación de informes analíticos: el modelo puede redactar resúmenes y explicaciones de resultados de datos en inglés, aprovechando el ajuste en el dominio data-analysis-visualization.
- Asistentes de BI (business intelligence): integrado en herramientas que responden preguntas sobre conjuntos de datos y proponen gráficos, con el base aportando el razonamiento y el adaptador la especialización de dominio.
- Evaluación de fiabilidad de agentes: el adaptador sirve como caso de estudio para medir si un LoRA de rango 8 con 804 ejemplos mejora la fiabilidad de un agente analítico frente al modelo base.
- Prototipado de adaptaciones de dominio: como plantilla para equipos que quieran reproducir el flujo de AutoScientist con SFT y LoRA sobre un modelo MoE de 120B.
- Tareas tecnológicas auxiliares: el 33% del dataset cubre tecnología, por lo que el adaptador puede emplearse en consultas técnicas relacionadas con análisis de datos y herramientas.
- Investigación sobre eficiencia de fine-tuning: permite estudiar el coste/beneficio de ajustar solo q_proj y v_proj con rango 8 en modelos de 120B.

## Benchmarks y rendimiento

La model card reporta una evaluación en un conjunto de test held-out in-distribution y en un conjunto más amplio de dominio específico para medir generalización. El único dato numérico publicado es la tasa de victoria frente al modelo base:

| Dominio | Win rate vs. modelo base |
|---|---|
| data-analysis-visualization | 50% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La tasa de victoria del 50% en el dominio principal indica una mejora nula o marginal frente al modelo base en el conjunto evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica para el adaptador; depende del modelo base `openai/gpt-oss-120b`. Un modelo MoE de 120B requiere, en la práctica, múltiples GPU de alta memoria o cuantización agresiva; no se proporcionan cifras concretas.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del base (120B) se requerirían GPUs de clase A100/H100 en configuración multi-GPU, aunque no se confirma en la model card.
- Cabe en GPU consumer: no disponible; el tamaño del modelo base (120B) hace improbable su ejecución en una sola GPU consumer sin cuantización extrema, dato no confirmado.
- Opciones de despliegue: el ejemplo de uso emplea `transformers`, `peft` y `accelerate` con `merge_and_unload()` para fusionar el adaptador en el base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El adaptador es específico de un modelo base concreto (`openai/gpt-oss-120b`) y de un dominio muy acotado, por lo que no hay alternativas directamente comparables descritas en la información disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_analytics_agent_reliability | No disponible (LoRA sobre base 120B) | No disponible | Win rate 50% vs base en data-analysis-visualization | other | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos del adaptador; hereda los del modelo base `openai/gpt-oss-120b`, no analizados en la model card.
- Riesgo de alucinación: no se evalúa explícitamente; el win rate del 50% frente al base sugiere que la mejora en fiabilidad es marginal y no hay garantía de reducción de alucinaciones.
- Limitaciones de contexto o idioma: el adaptador solo declara inglés como idioma; la longitud de contexto no se especifica y depende del base.
- Restricciones de licencia: la licencia es "other", sin detalle de términos en la información proporcionada; es necesario consultar la licencia del modelo base y del adaptador antes de uso comercial.
- Caveats para producción: el adaptador se entrenó con solo 804 filas y una época, con rango LoRA 8 y solo sobre q_proj y v_proj, lo que limita la magnitud del ajuste. La tasa de victoria del 50% indica que no hay evidencia clara de mejora sobre el base en el dominio evaluado. El repositorio tiene 0 descargas y 1 like, sin señales de validación comunitaria. El tamaño del repo es 0.0 GB, lo que puede indicar que los pesos del adaptador no están efectivamente subidos o son de tamaño despreciable; conviene verificarlo antes de usarlo.
- El pipeline no está definido ("no disponible"), lo que puede complicar la integración automática en herramientas que dependen de ese campo.

## Enlaces

- Hugging Face: https://huggingface.co/Yogabalaji/adaption_analytics_agent_reliability
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Adaption Labs: https://adaptionlabs.ai
