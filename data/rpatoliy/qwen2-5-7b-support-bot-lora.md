# rpatoliy/qwen2.5-7b-support-bot-lora

## Resumen

El modelo `rpatoliy/qwen2.5-7b-support-bot-lora` es un adaptador LoRA (entrenado con QLoRA) sobre Qwen2.5-7B-Instruct, publicado por el usuario rpatoliy como demostración de portfolio. Su objetivo es convertir el modelo base en un asistente de atención al cliente para comercio electrónico, con un tono empático, pasos numerados y marcadores de plantilla tipo `{{placeholder}}` (número de pedido, horario de soporte, URL) que cada empresa rellena con sus propios datos. No es un modelo nuevo: es un ajuste fino ligero que modifica el comportamiento conversacional del base sin alterar su arquitectura.

El adaptador se entrenó sobre 3.000 ejemplos del dataset Bitext de atención al cliente (26.872 pares Q/A en 27 intenciones), durante una sola época y en una única GPU Tesla T4 de 16 GB en aproximadamente 41 minutos. El resultado es un artefacto de 0,2 GB que se carga junto al modelo base cuantizado en 4 bits. Por su naturaleza, es relevante como ejemplo reproducible de fine-tuning barato y como punto de partida para quien quiera adaptar un modelo de 7B a un dominio vertical concreto sin infraestructura dedicada.

La relevancia práctica es limitada: se trata de una demo, no de un modelo de producción. No se han publicado métricas de evaluación formales, el idioma es únicamente inglés y el autor no reporta comparaciones con alternativas. Aun así, ilustra bien el flujo Unsloth + TRL + PEFT y el patrón de "antes/después" para validar un ajuste fino de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre modelo base cuantizado en 4 bits |
| Parametros totales | 7B en el modelo base; el adaptador LoRA es un subconjunto (r=16, alpha=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens en entrenamiento; el contexto nativo de Qwen2.5-7B-Instruct es 32.768 tokens (no confirmado en la model card) |
| Tipos de cuantizacion | Base cargado en 4-bit (bnb-4bit); adaptador en safetensors (fp16/bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el base se obtiene aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parámetros. El entrenamiento usa QLoRA: el modelo base se carga en 4 bits mediante `unsloth/qwen2.5-7b-instruct-bnb-4bit` y se entrenan adaptadores de bajo rango con r=16, alpha=16, dropout 0, sobre las proyecciones q/k/v/o/gate/up/down. La longitud máxima de secuencia es 1024 tokens, batch efectivo de 16 (4 × 4 de acumulación), una época y 188 pasos, con learning rate 2e-4, scheduler lineal, 10 pasos de warmup, `adamw_8bit` y precisión fp16. Todo el entrenamiento se ejecutó en una Tesla T4 de 16 GB (Kaggle) en 41,4 minutos.

Los datos provienen de `bitext/Bitext-customer-support-llm-chatbot-training-dataset` (licencia CDLA-Sharing-1.0), un conjunto híbrido sintético de 26.872 pares Q/A en 27 intenciones. Se barajó con semilla 42: 12 filas reservadas para la prueba antes/después y las siguientes 3.000 para entrenamiento. El prompt de sistema es fijo: "You are the customer support assistant for an online store. Be concise, friendly and give clear next steps." La pérdida de entrenamiento bajó de 2,63 en el paso 10 a 0,61 en el 180, con una media de 0,841. No se calculó ninguna métrica de evaluación separada; el autor remite a los ejemplos retenidos y al archivo `before_after.json`.

## Capacidades

- Generación de texto conversacional en inglés orientada a atención al cliente de comercio electrónico.
- Apertura empática: reconoce la situación del cliente (incluidos mensajes malsonantes o con faltas de ortografía) antes de dar instrucciones.
- Respuestas estructuradas con pasos numerados y consistentes ("house style").
- Uso de marcadores de plantilla `{{placeholder}}` para número de pedido, URL de login, horario de soporte y similares, que la empresa sustituye.
- Manejo de intenciones típicas: cancelaciones, devoluciones, cambios de dirección, restablecimiento de credenciales, seguimiento de pedidos.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito (etiquetas think) en la model card.
- Capacidad multilingüe: no disponible; solo inglés declarado.

## Casos de uso

- Atención al cliente de primera línea en tiendas online: el adaptador responde a consultas frecuentes (devoluciones, cancelaciones, cambios de dirección) con un tono empático y pasos numerados, adecuado para un chatbot de soporte en inglés.
- Base para un asistente de soporte personalizado por marca: los `{{placeholder}}` permiten inyectar número de pedido, URL de login y horarios sin reentrenar, de modo que cada empresa adapte el texto a su web y políticas.
- Prototipado rápido de un vertical de soporte: sirve como punto de partida para equipos que quieran validar un flujo de fine-tuning de dominio con un coste de una sola T4 y menos de una hora.
- Generación de respuestas de borrador para agentes humanos: el modelo produce respuestas estructuradas que un operador revisa y envía, reduciendo el tiempo de redacción en colas de tickets.
- Clasificación y enrutado implícito por intención: al estar entrenado sobre 27 intenciones de Bitext, puede generar la respuesta adecuada según el tipo de consulta, útil en un primer nivel de triaje.
- Demo educativa y de portfolio: ejemplo reproducible de QLoRA con Unsloth + TRL + PEFT para formación o documentación técnica interna.
- Pruebas de regresión de tono: comparar el antes/después del modelo base frente al ajustado para validar guías de estilo de atención al cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no reporta MMLU, HumanEval, GSM8K ni métricas de evaluación separadas; solo la pérdida de entrenamiento (media 0,841) y una comparación cualitativa antes/después sobre 12 preguntas retenidas con decodificación greedy.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador es de 0,2 GB, pero requiere cargar el modelo base. Con cuantización 4-bit (bnb-4bit) el conjunto cabe en aproximadamente 5-6 GB de VRAM; en fp16 el base de 7B necesita unos 14-16 GB.
- GPU recomendadas: Tesla T4 de 16 GB (la usada en entrenamiento), RTX 4090, A100 o H100 para mayor throughput; cualquier GPU con al menos 8 GB para el base en 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y similares con el base cuantizado en 4 bits.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador, vLLM o TGI para servir el base con el adaptador fusionado, llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles; no se reportan mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rpatoliy/qwen2.5-7b-support-bot-lora | 7B (base) + LoRA r=16 | 1024 en entrenamiento | Atención al cliente e-commerce, inglés | apache-2.0 | Hugging Face (20 descargas) |
| Qwen/Qwen2.5-7B-Instruct | 7B | 32.768 tokens | Instrucción general, multilingüe | apache-2.0 | Hugging Face (ampliamente usado) |
| Adaptadores LoRA de dominio público para soporte | variable | variable | Soporte/atención al cliente | variable | Hugging Face |
| Modelos de 7B ajustados para soporte (p. ej. variantes de Mistral/Llama) | 7B | variable | Soporte | variable | Hugging Face |

La comparación cuantitativa de rendimiento no está disponible: el autor no publica métricas frente a alternativas. Frente al base Qwen2.5-7B-Instruct, la diferencia documentada es cualitativa (tono empático, pasos numerados, marcadores de plantilla) y el coste de contexto: el ajuste se entrenó con 1024 tokens, muy por debajo del contexto nativo del base.

## Limitaciones y advertencias

- Es una demo de portfolio, no un modelo listo para producción; el autor no reporta evaluación formal ni métricas de calidad.
- Solo inglés: no soporta castellano ni otros idiomas de forma declarada.
- Contexto de entrenamiento de 1024 tokens: las conversaciones multi-turno largas pueden degradarse aunque el base soporte ventanas mayores.
- Riesgo de alucinación inherente al base de 7B; las respuestas sobre políticas, plazos o importes deben validarse contra la fuente de verdad de la empresa.
- Sesgos: no documentados; el dataset Bitext es sintético y puede no reflejar la distribución real de consultas de una tienda concreta.
- Licencia del dataset CDLA-Sharing-1.0: conviene revisar las condiciones de compartición si se redistribuye el modelo o datos derivados.
- Licencia del adaptador apache-2.0, pero el uso comercial debe verificar también la licencia del modelo base y del dataset.
- Los marcadores `{{placeholder}}` exigen un paso de sustitución en el pipeline; sin él, las respuestas quedan incompletas.
- No se documenta soporte de tool calling ni de agentes; integrarlo en un flujo con funciones requeriría trabajo adicional.
- Descargas muy bajas (20) y sin likes: poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/rpatoliy/qwen2.5-7b-support-bot-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Base cuantizada usada: https://huggingface.co/unsloth/qwen2.5-7b-instruct-bnb-4bit
- Dataset: https://huggingface.co/datasets/bitext/Bitext-customer-support-llm-chatbot-training-dataset
- Repositorio con `before_after.json`: https://github.com/RaviPatoliya008/qwen2.5-7b-support-bot/blob/main/before_after.json
