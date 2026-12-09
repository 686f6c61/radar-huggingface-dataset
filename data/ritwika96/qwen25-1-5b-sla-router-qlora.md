# ritwika96/qwen25-1.5b-sla-router-qlora

## Resumen

El modelo `ritwika96/qwen25-1.5b-sla-router-qlora` es un adaptador QLoRA de 4 bits (NF4) entrenado sobre el modelo base Qwen2.5-1.5B-Instruct. Lo desarrolla la usuaria de Hugging Face ritwika96 y su propósito es muy concreto: convertir las peticiones de tickets de soporte en un enrutador empresarial que devuelva JSON estricto con la cola y la política de servicio (SLA) asignadas. El adaptador se publica bajo licencia MIT y ocupa 0,2 GB en el repositorio, lo que refleja que solo contiene los pesos delta de LoRA, no el modelo completo.

La relevancia de esta ficha no está en el tamaño del modelo, sino en el planteamiento: demostrar que un adaptador pequeño y barato puede superar a modelos frontera en una tarea de clasificación estructurada y coste por ticket. Según la model card, el adaptador logra un 88,0% de exactitud en el conjunto de evaluación interno (100 tickets) frente al 43,0% del modelo base con 3 ejemplos, y reduce el coste estimado por cada 10 000 tickets de 1,122 USD a 0,562 USD. La contrapartida es una caída notable en el conjunto fuera de dominio (OOD): 55,0% frente al 100,0% del base y de los modelos frontera.

El entrenamiento se realizó con QLoRA de 4 bits, rango 32 y alpha 64, con pérdida calculada solo sobre la completion, durante 6 épocas y 450 pasos, en una GPU A10G de NVIDIA a través de Hugging Face Jobs. El adaptador está pensado para integrarse en un enrutador híbrido con guardas de PII y OOD, cuyo código y panel interactivo se publican en un repositorio de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA/QLoRA |
| Parametros totales | 1,5 mil millones en el modelo base; el adaptador publica solo los pesos delta (r=32, alpha=64) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Entrenamiento en 4 bits NF4 (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador PEFT) |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Libreria | peft |
| Tamano del repositorio | 0,2 GB |
| Dataset de entrenamiento | ritwika96/sla-router-qlora-bench |
| Hiperparametros | r=32, alpha=64, completion-only loss, 6 epocas, 450 pasos |
| Entorno de entrenamiento | NVIDIA A10G, Hugging Face Jobs, 742,3 s, 0,2062 USD, VRAM pico 5,16 GB |
| Perdida final de completion | 0,0570 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1,5 mil millones de parámetros. La técnica empleada es QLoRA: el modelo base se cuantiza a 4 bits NF4 y se entrenan únicamente las matrices de bajo rango de LoRA con rango 32 y alpha 64. La pérdida se calcula exclusivamente sobre los tokens de la completion, no sobre el prompt, lo que es coherente con una tarea de generación estructurada donde la instrucción y el esquema JSON de salida deben permanecer fijos y solo se optimiza la respuesta.

El entrenamiento se ejecutó durante 6 épocas y 450 pasos en una A10G con un pico de VRAM de 5,16 GB, un tiempo de 742,3 segundos y un coste de 0,2062 USD, lo que da una idea de la accesibilidad económica del procedimiento. El dataset asociado es `ritwika96/sla-router-qlora-bench`, que contiene tickets de soporte con etiquetas de cola y política. No se detalla en la información disponible la composición exacta del dataset, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO; la model card solo menciona SFT. El resultado es un adaptador especializado en forzar una salida JSON estricta con los campos de enrutamiento.

## Capacidades

- Generación de JSON estricto para enrutamiento de tickets: devuelve la cola asignada y la política SLA en un esquema fijo.
- Clasificación de tickets de soporte en categorías de cola y política de servicio.
- Salida estructurada orientada a integración con sistemas empresariales (structured output).
- Reducción del número de tokens de prompt necesarios: 274 tokens de prompt frente a 1 809 del modelo base con 3 ejemplos.
- Soporte de inferencia sobre el modelo base Qwen2.5-1.5B-Instruct, que aporta generación de texto general, pero el adaptador está especializado en la tarea de enrutamiento.
- Uso en un enrutador híbrido con guardas de OOD y PII, según el repositorio asociado.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, agentes y modo thinking: no documentados para este adaptador.

## Casos de uso

- Enrutamiento automático de tickets de soporte: el adaptador recibe el texto del ticket y devuelve un JSON con la cola y la política SLA, lo que permite derivar cada incidencia al equipo correcto sin intervención humana. Es adecuado porque su entrenamiento se centró exactamente en esa tarea y reduce el prompt a 274 tokens.
- Clasificación por nivel de servicio (SLA): asignar políticas de prioridad y tiempo de respuesta a partir del contenido del ticket, con una exactitud del 100% en cola y política sobre el conjunto interno según la model card.
- Reducción de coste en pipelines de atención al cliente: con un coste estimado de 0,562 USD por 10 000 tickets en lote de 16, es viable procesar volúmenes altos en producción frente a alternativas frontera de 6,854 a 11,243 USD.
- Preprocesamiento en sistemas de ticketing: integrar el adaptador como primer paso de un pipeline que estructure la entrada antes de pasarla a un modelo mayor o a un sistema de reglas.
- Enrutador híbrido con guardas: combinarlo con el enrutador híbrido publicado en el repositorio para detectar entradas fuera de dominio y datos personales antes de confiar en la salida del adaptador.
- Prototipado rápido y bajo coste: al necesitar solo 5,16 GB de VRAM pico durante el entrenamiento y 0,2 GB de repositorio, sirve para experimentar con especialización de modelos pequeños en tareas de clasificación estructurada.
- Evaluación comparativa de QLoRA frente a modelos frontera: el repositorio y el dataset permiten reproducir la comparación de exactitud y coste por ticket.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 100 tickets en dominio y 20 ejemplos OOD:

| Modelo | Tokens de prompt | Exact ID | Cola / Política ID | Exact OOD | USD / 10k tickets (ID) |
|---|---:|---:|---:|---:|---:|
| Base Qwen2.5-1.5B-Instruct (3-shot) | 1 809 | 43,0% | 86% / 75% | 100,0% | 1,122 (b16) |
| QLoRA Qwen2.5-1.5B-Instruct (este adaptador) | 274 | 88,0% | 100% / 100% | 55,0% | 0,562 (b16) |
| Llama-3.3-70B-Instruct con prompt (3-shot) | 1 724 | 83,0% | 94% / 93% | 100,0% | 11,243 |
| Qwen2.5-72B-Instruct con prompt (3-shot) | 1 809 | 88,0% | 97% / 97% | 100,0% | 6,854 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no especificada en la información disponible; el modelo base de 1,5 mil millones de parámetros en 4 bits requiere del orden de 1 a 2 GB, pero no se confirma en la model card.
- VRAM de entrenamiento: pico de 5,16 GB en una NVIDIA A10G, según la model card.
- GPU recomendadas: A10G para entrenamiento según la información disponible; para inferencia, cualquier GPU consumer con suficiente VRAM para el modelo base cuantizado.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo base, aunque no se documenta una configuración concreta.
- Opciones de despliegue: PEFT sobre transformers para cargar el adaptador; vLLM, llama.cpp, Ollama o TGI no están documentados en la información proporcionada.
- Latencia y throughput: no disponibles; solo se documenta el coste estimado por 10 000 tickets en lote de 16 (0,562 USD).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Exact ID | Exact OOD | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (QLoRA sobre Qwen2.5-1.5B) | 1,5 B (adaptador) | No disponible | 88,0% | 55,0% | MIT | Hugging Face |
| Qwen2.5-1.5B-Instruct base (3-shot) | 1,5 B | No disponible | 43,0% | 100,0% | No disponible | Hugging Face |
| Qwen2.5-72B-Instruct (3-shot) | 72 B | No disponible | 88,0% | 100,0% | No disponible | Hugging Face |
| Llama-3.3-70B-Instruct (3-shot) | 70 B | No disponible | 83,0% | 100,0% | No disponible | Hugging Face |

La comparación se limita a la tarea de enrutamiento evaluada en la model card; no hay datos de contexto ni de benchmarks generales para estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Caída acusada en fuera de dominio: 55,0% de exactitud OOD frente al 100,0% del modelo base y de los modelos frontera; requiere guardas OOD en producción.
- Especialización estrecha: el adaptador está entrenado para un esquema JSON concreto de cola y política SLA; no es un modelo generalista.
- Riesgo de alucinación en la salida estructurada si la entrada no se ajusta al dominio de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; el dataset de entrenamiento parece orientado a tickets en un idioma no especificado.
- Restricciones de licencia: MIT para el adaptador, pero conviene verificar la licencia del modelo base Qwen2.5-1.5B-Instruct para uso comercial.
- Contexto máximo: no documentado; no se debe asumir una ventana mayor que la del modelo base sin verificarla.
- Datos de benchmarks limitados a la evaluación propia del autor (100 ejemplos en dominio y 20 OOD), sin validación independiente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ritwika96/qwen25-1.5b-sla-router-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/ritwika96/sla-router-qlora-bench
- Repositorio con código de benchmark, enrutador híbrido y panel Pareto: https://github.com/ritwikareddykancharla/finetune-qlora-vs-frontier
