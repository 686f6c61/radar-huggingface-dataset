# qimmm/legal-assistant-sft

## Resumen

Legal-assistant-sft es un modelo de lenguaje afinado por el usuario qimmm (Aqim Try Kurnia) a partir de Qwen/Qwen2.5-0.5B, el modelo denso de 494 millones de parámetros de la familia Qwen2.5. El ajuste se realizó mediante un proceso de supervised fine-tuning (run `sft_a`) con LoRA, cuyos pesos se fusionaron en el modelo base en precisión FP16, a lo largo de 800 pasos de optimización. El dataset utilizado es Ichsan2895/alpaca-gpt4-indonesian, lo que orienta el modelo hacia instrucciones en indonesio.

El modelo está pensado como asistente legal en indonesio, según el título de la model card ("Asisten Bahasa Indonesia PGABL"). Resuelve el problema de disponer de un asistente ligero de dominio legal que pueda ejecutarse en hardware modesto gracias a su tamaño reducido. Su relevancia actual es limitada: se trata de un experimento de fine-tuning con 0 descargas y 0 likes en el Hub, creado el 30 de diciembre de 2026, sin benchmarks publicados ni pipeline declarado.

La ventaja práctica es su huella mínima: 494 millones de parámetros permiten inferencia en GPU de consumo y cuantización a 4 bits en menos de 1 GB. La advertencia de la model card es explícita: usar contexto documental y verificar citas antes de confiar en respuestas legales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2, segun el tag `qwen2`) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; el autor indica pesos en FP16 tras fusionar el LoRA |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,0 GB |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Dataset de entrenamiento | Ichsan2895/alpaca-gpt4-indonesian |
| Pasos de optimizacion | 800 (run `sft_a`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer denso de 494 millones de parámetros con la arquitectura Qwen2 (atención con RoPE, query y key biases, y capas de normalización RMSNorm). El ajuste se realizó con LoRA, metodología que entrena adaptadores de bajo rango sobre las matrices de proyección del modelo base, y posteriormente los pesos LoRA se fusionaron en el modelo base para producir un checkpoint único en FP16. El proceso consumió 800 pasos de optimizador (`sft_a`) sobre el dataset Ichsan2895/alpaca-gpt4-indonesian, un corpus de instrucciones en formato Alpaca generadas con GPT-4 y traducidas al indonesio.

No se dispone de información sobre el tamaño del dataset en número de tokens, la composición exacta de las muestras, la longitud máxima de secuencia durante el entrenamiento, la tasa de aprendizaje, el rango del LoRA ni si hubo etapas posteriores de RLHF o DPO. Tampoco se indica decodificación especulativa ni innovaciones técnicas adicionales más allá del fine-tuning supervisado con LoRA. El nombre "legal-assistant" sugiere que, pese a entrenar sobre un dataset de instrucciones generales en indonesio, el autor pretende orientarlo a consultas legales; sin embargo, no se detalla qué datos específicos de dominio legal se incorporaron, si los hubo.

## Capacidades

- Generación de texto en indonesio a partir de instrucciones.
- Ajuste de instrucciones en formato Alpaca (respuestas a prompts del tipo instrucción-entrada-salida).
- Razonamiento básico y respuesta a preguntas generales, heredado del modelo base Qwen2.5-0.5B.
- Capacidad potencial de asistencia legal en indonesio, si bien la model card recomienda usar contexto documental y verificar citas.
- Multilingüismo limitado: el modelo declara únicamente el indonesio como idioma, aunque el modelo base Qwen2.5 soporta múltiples idiomas de forma nativa.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, visión, audio ni capacidades multimodales.

## Casos de uso

- Asistente legal en indonesio para consultas de primer nivel: el modelo puede responder preguntas frecuentes sobre trámites, contratos o normativa administrativa en indonesio, siempre que se le aporte el contexto documental pertinente y se verifiquen las citas, tal como advierte la model card.
- Clasificación y resumen de documentos legales en indonesio: al estar afinado sobre instrucciones en ese idioma, puede resumir cláusulas o extraer datos de contratos en una fase de preprocesamiento.
- Prototipado en entornos con recursos limitados: con 494 millones de parámetros y licencia Apache 2.0, sirve para experimentar con pipelines de fine-tuning y despliegue sin costes de GPU elevados.
- Educación y demos interactivas: puede desplegarse en portátiles o GPU de gama media para mostrar las capacidades de un asistente legal en indonesio a estudiantes o clientes.
- Base para fine-tuning posterior en otros dominios: su formato safetensors y su licencia permisiva permiten continuar el ajuste con datos propios, por ejemplo, jurisprudencia o normativa específica.
- Integración en chatbots de bajo coste: aunque no se documenta tool calling, puede incrustarse como componente generativo de texto en un pipeline donde el recuperador de documentos aporte el contexto legal.
- Generación de borradores y plantillas: puede ayudar a redactar plantillas de cartas o reclamaciones administrativas en indonesio, que luego revisa un profesional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para los pesos (494 millones de parámetros × 2 bytes) más la memoria del contexto y de activaciones, orientativamente 1,5-2,5 GB según la longitud de secuencia.
- VRAM estimada en cuantización de 4 bits: alrededor de 0,3-0,5 GB para los pesos, lo que permite ejecutarlo en CPU y en GPU integradas.
- GPU recomendadas: funciona en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090); para producción de alto rendimiento se puede usar A100 o H100, aunque el tamaño del modelo no las requiere.
- Cabe en GPU de consumo: sí, en todas las GPU con al menos 4 GB de VRAM en FP16, y en GPU integradas o CPU con cuantización.
- Opciones de despliegue: compatible con llama.cpp, Ollama, vLLM y TGI, al tratarse de un modelo Qwen2 estándar en safetensors; también se puede servir con Transformers.
- Latencia y throughput estimados: no se dispone de mediciones publicadas; por el tamaño del modelo, caben esperar decenas de tokens por segundo en GPU de consumo, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qimmm/legal-assistant-sft | 494 millones | No disponible | Apache 2.0 | Fine-tuning LoRA de Qwen2.5-0.5B, idioma indonesio, sin benchmarks publicados |
| Qwen/Qwen2.5-0.5B | 494 millones | No disponible | Apache 2.0 | Modelo base; multilingüe, con soporte oficial y ecosistema amplio |
| Qwen/Qwen2.5-1.5B | 1.500 millones | No disponible | Apache 2.0 | Alternativa de mayor tamaño con más capacidad de razonamiento |
| Modelos legales en indonesio de la comunidad | No disponible | No disponible | Variable | No se han identificado comparables concretos en la información disponible |

## Limitaciones y advertencias

- Riesgo de alucinación elevado en el dominio legal: un modelo de 494 millones de parámetros tiene capacidad limitada para razonar sobre normativa y citar correctamente disposiciones; la propia model card exige verificar citas y usar contexto documental.
- Idioma limitado: solo declara indonesio; el rendimiento en castellano u otros idiomas no está garantizado aunque el modelo base sea multilingüe.
- Sesgos del dataset: al provenir de instrucciones generadas con GPT-4 y traducidas al indonesio, puede heredar sesgos y errores de traducción.
- Sin benchmarks ni evaluaciones publicadas: no hay datos que confirmen su calidad frente al modelo base.
- Licencia Apache 2.0: permite uso comercial, modificación y redistribución, siempre que se conserve el aviso de licencia y atribución.
- No apto para producción como asistente legal sin supervisión humana ni validación por un profesional.
- Ventana de contexto no documentada: no se puede garantizar el manejo fiable de documentos legales largos.
- Proyecto reciente y sin tracción (0 descargas, 0 likes): no hay evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/qimmm/legal-assistant-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/Ichsan2895/alpaca-gpt4-indonesian
