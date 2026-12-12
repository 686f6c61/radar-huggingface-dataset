# nikhilwalia23/qwen3-1.7b-banking77-intent

## Resumen

`nikhilwalia23/qwen3-1.7b-banking77-intent` es un ajuste fino mediante QLoRA del modelo Qwen3-1.7B, especializado en clasificación de intenciones sobre consultas de clientes de banca minorista. Lo desarrolla nikhilwalia23 como proyecto de portafolio y aprendizaje, y resuelve un problema concreto: mapear texto libre de un cliente (por ejemplo, "mi tarjeta no ha llegado") a una de 77 intenciones predefinidas del conjunto de datos banking77, lo que permite enrutar tickets o recuperar respuestas FAQ de forma automática.

El modelo parte de `unsloth/qwen3-1.7b-unsloth-bnb-4bit`, una versión cuantizada a 4 bits del Qwen3-1.7B, y se entrena con Unsloth y el `SFTTrainer` de TRL sobre una GPU T4 gratuita de Google Colab. La tarea se plantea como generación instruccional: la consulta del usuario es el mensaje de usuario y la cadena de intención correcta es la respuesta del asistente. No se le proporciona al modelo la lista de las 77 intenciones válidas en el prompt, sino que aprende el espacio de etiquetas a partir de los ejemplos.

Es relevante como ejemplo reproducible de pipeline de ajuste fino de bajo coste para una tarea de clasificación de nicho, con una precisión reportada del 90 % sobre una muestra de 300 ejemplos del conjunto de test. No obstante, el autor lo declara explícitamente como no validado para producción, entrenado sobre un subconjunto de 4.000 ejemplos y limitado al inglés y al dominio bancario minorista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptadores LoRA sobre base cuantizada a 4 bits |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B); el adaptador LoRA es de rango 16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (longitud de secuencia usada en entrenamiento); contexto nativo del base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Base en 4 bits (bitsandbytes, vía Unsloth); adaptador LoRA en precisión de entrenamiento |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA; requiere cargar el modelo base) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por QLoRA sobre Qwen3-1.7B, un transformer decoder-only. La base se carga cuantizada a 4 bits con bitsandbytes y sobre ella se entrenan adaptadores LoRA con r=16, alpha=16, dropout=0 y módulos objetivo q/k/v/o_proj y gate/up/down_proj. El entrenamiento se realiza con Unsloth y el `SFTTrainer` de TRL, con una sola época, batch size efectivo de 16 (8 con acumulación de gradiente ×2), learning rate de 2e-4 con schedule lineal, optimizador adamw_8bit y longitud de secuencia de 1.024 tokens, todo sobre una única NVIDIA T4.

Los datos provienen de banking77 (13.083 consultas reales de servicio al cliente de una plataforma bancaria online, etiquetadas en 77 intenciones). Se usa un subconjunto de 4.000 ejemplos del split de entrenamiento de 9.993 filas y se evalúa sobre una muestra de 300 ejemplos del split de test de 3.076 filas. Cada ejemplo se formatea con `tokenizer.apply_chat_template`, con la consulta como mensaje de usuario y la intención correcta como respuesta del asistente. No se documenta uso de RLHF ni DPO, ni innovaciones técnicas adicionales más allá del pipeline QLoRA con Unsloth.

## Capacidades

- Clasificación de consultas bancarias en 77 intenciones finas (por ejemplo, `card_arrival`, `transfer_not_received_by_recipient`, `declined_transfer`).
- Generación de la etiqueta de intención como texto, en formato de respuesta de asistente.
- Comprensión de texto libre en inglés dentro del dominio de banca minorista.
- No soporta tool calling ni function calling de forma documentada.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta modo thinking, visión ni audio, aunque el modelo base Qwen3 pueda tener capacidades adicionales.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el modelo clasifica la consulta entrante en una de las 77 intenciones y el sistema la dirige al equipo o cola correspondiente, reduciendo la clasificación manual.
- Recuperación de FAQ basada en intención: la etiqueta predicha se usa como clave para seleccionar la respuesta o artículo de ayuda adecuado en un sistema de autoservicio.
- Etiquetado previo de grandes volúmenes de consultas históricas: permite pre-anotar conversaciones para revisión humana o para construir datasets de entrenamiento adicionales.
- Priorización de incidencias: intenciones como `declined_transfer` o `transfer_not_received_by_recipient` pueden activar flujos de atención prioritaria.
- Prototipado rápido en fintech: al requerir solo una T4 y un adaptador de bajo rango, sirve para validar un clasificador de intenciones antes de invertir en un modelo mayor.
- Filtrado y análisis de voz del cliente: agregar las intenciones detectadas para obtener métricas de motivos de contacto y detectar tendencias.
- Demostración educativa de pipelines QLoRA: ejemplo reproducible de ajuste fino de extremo a extremo con Unsloth y TRL sobre hardware gratuito.

## Benchmarks y rendimiento

Evaluación reportada por el autor sobre una muestra de 300 ejemplos del split de test de banking77, con coincidencia exacta contra la cadena de intención correcta:

| Modelo | Precisión |
|---|---|
| Modelo base (zero-shot) | 0 % |
| Este modelo ajustado | 90 % |

El propio autor advierte que parte de la diferencia se debe a que el modelo base no conoce el formato exacto de las cadenas de intención, además de la precisión en la tarea, y que banking77 contiene intenciones casi duplicadas (por ejemplo, varias categorías relacionadas con tarjetas) que limitan la precisión alcanzable a esta escala. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2-3 GB con la base en 4 bits y el adaptador LoRA, más el overhead del runtime (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: una NVIDIA T4 es suficiente para entrenamiento e inferencia; también cabe en RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4-6 GB de VRAM.
- Opciones de despliegue: la model card usa Unsloth con `FastLanguageModel`; al ser un adaptador LoRA sobre un transformer estándar, es desplegable con transformers, vLLM o TGI, aunque no se documenta una receta específica para ellos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-1.7B + LoRA banking77) | 1.700 M | 1.024 tokens (entrenamiento) | Clasificación de 77 intenciones bancarias | Apache 2.0 | Hugging Face |
| Modelo base Qwen3-1.7B (zero-shot) | 1.700 M | Contexto nativo del base, no disponible | Generación general; 0 % en la tarea sin ajuste | Apache 2.0 | Hugging Face |
| Clasificadores específicos de banking77 (por ejemplo, basados en BERT) | no disponible | no disponible | Clasificación de intenciones | variable | no disponible |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada; la única comparación publicada es con el modelo base zero-shot.

## Limitaciones y advertencias

- Entrenado sobre un subconjunto de 4.000 ejemplos (de 9.993) y una sola época, lo que limita la precisión alcanzable; el autor indica que mejoraría con el conjunto completo y más épocas.
- Solo inglés y solo dominio de banca minorista; fuera de ese ámbito los resultados no son fiables.
- Es un adaptador LoRA: requiere cargar el modelo base `unsloth/qwen3-1.7b-unsloth-bnb-4bit` junto con él.
- No evaluado frente a consultas adversarias ni fuera de distribución.
- Riesgo de alucinación en la etiqueta generada: al ser un modelo generativo, puede producir cadenas de intención no válidas o mal formadas; conviene validar la salida contra la lista de 77 intenciones.
- No validado para producción según el propio autor; es un proyecto de portafolio.
- Posibles sesgos heredados del modelo base y del dataset banking77, no analizados en la model card.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación en producción desaconseja su despliegue directo sin evaluación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikhilwalia23/qwen3-1.7b-banking77-intent
- Modelo base: https://huggingface.co/unsloth/qwen3-1.7b-unsloth-bnb-4bit
- Dataset banking77: https://huggingface.co/datasets/mteb/banking77
- Unsloth (repositorio): https://github.com/unslothai/unsloth
