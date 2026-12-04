# SOTAagi2030/supportpilot-adapter-v3

## Resumen

SupportPilot Adapter es un adaptador PEFT (LoRA u otra variante compatible con la libreria `peft`) construido sobre `distilbert-base-uncased`, el modelo encoder-only de 66 millones de parametros de Hugging Face. Lo desarrolla el usuario SOTAagi2030 y esta orientado a una tarea muy concreta: el triaje multilingue de tickets de atencion al cliente, es decir, la clasificacion y enrutado de incidencias hacia la cola adecuada, ademas del borrador de respuestas de primer nivel para revision humana. No es un modelo generativo: al heredar la arquitectura encoder-only de DistilBERT, su salida natural son representaciones y logits de clasificacion, no texto libre.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un adaptador de publicacion reciente (diciembre de 2026) con cero descargas y cero likes en el momento de la consulta, y el repositorio reporta un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente subidos o que el contenido es minimo. La model card documenta un proceso de seleccion de checkpoint (`ckpt-05` de 8 evaluados, 3 descalificados) con una puntuacion compuesta ponderada de 0.867, pero no detalla hiperparametros de entrenamiento, composicion del dataset ni numero de tokens vistos.

El interes tecnico esta en el enfoque: un adaptador ligero sobre una base pequena y barata de inferir, con evaluacion multicriterio (intencion, extraccion de entidades, cumplimiento de politicas, resistencia a jailbreak, calidad multilingue) y una politica de promocion documentada. Es un ejemplo de gobernanza de releases mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilBERT, 6 capas, 12 cabezas de atencion, 768 dimensiones ocultas) con adaptador PEFT |
| Parametros totales | No disponible (el adaptador PEFT anade un subconjunto reducido sobre los 66 M del base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de distilbert-base-uncased) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), aleman (de), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre `distilbert-base-uncased`, un transformer encoder-only destilado de BERT-base que reduce el numero de capas de 12 a 6 y elimina el objetivo de prediccion de siguiente frase, conservando el enmascarado de tokens. La eleccion de esta base implica un limite duro de 512 tokens de contexto y una tokenizacion WordPiece en minusculas, adecuada para clasificacion de tickets cortos pero no para documentos largos ni para generacion de texto.

La model card no especifica la variante exacta de PEFT (LoRA, IA3, prefix tuning, etc.), ni el rango, ni el alpha, ni la tasa de aprendizaje, ni el numero de pasos. Tampoco documenta la composicion del dataset de entrenamiento ni si hubo ajuste por RLHF o DPO (poco probable en un encoder de clasificacion). Lo que si documenta es el proceso de seleccion de checkpoint: se evaluaron 8 checkpoints, 3 fueron descalificados y se selecciono `ckpt-05` con una puntuacion compuesta ponderada de 0.867, siguiendo reglas recogidas en `release_policy.md` y con una auditoria legible por maquina en `release_audit.csv`. No se describe ninguna innovacion arquitectonica mas alla del uso estandar de PEFT.

## Capacidades

- Clasificacion de intencion de tickets de soporte (benchmark `intent_accuracy`: 0.887).
- Extraccion de entidades en tickets (benchmark `entity_extraction`: 0.823).
- Borrador de respuestas de primer nivel para revision humana (benchmark `response_relevance`: 0.874).
- Evaluacion de coherencia dialogica (benchmark `dialogue_coherence`: 0.849).
- Comprobacion de cumplimiento de politicas de atencion (benchmark `policy_compliance`: 0.896).
- Alineacion de seguridad y resistencia a jailbreak (benchmarks `safety_alignment`: 0.907 y `jailbreak_resistance`: 0.905).
- Cobertura multilingue limitada a ingles, aleman y espanol (benchmark `multilingual_quality`: 0.792, el mas bajo del conjunto).
- Resumen de tickets (benchmark `summarization_quality`: 0.797).
- No dispone de tool calling, function calling ni soporte de agentes multi-paso: es un encoder de clasificacion, no un modelo de instrucciones.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutado automatico de tickets: el adaptador clasifica la intencion del ticket y lo asigna a la cola de soporte correspondiente (facturacion, tecnico, cuenta), usando la cabeza de clasificacion sobre la representacion del encoder. Es su uso principal declarado.
- Borrador de primera respuesta para agentes humanos: genera un texto de respuesta preliminar que el operador revisa y envia, tal como exige la model card ("must not send automated responses without human approval").
- Extraccion de entidades en el ticket: identificacion de numeros de pedido, fechas, productos o identificadores de cliente para poblar el sistema de ticketing.
- Control de cumplimiento de politicas: verificacion de que las respuestas propuestas cumplen las reglas de la empresa antes de que un humano las apruebe (benchmark `policy_compliance`: 0.896).
- Filtro de seguridad y jailbreak: deteccion de intentos de manipulacion o contenido inapropiado en el ticket entrante antes de procesarlo (benchmark `jailbreak_resistance`: 0.905).
- Triaje multilingue en ingles, aleman y espanol: clasificacion de tickets en los tres idiomas soportados, aunque con menor calidad en la parte multilingue (0.792) que en la monolingue.
- Resumen de hilos de soporte: condensacion de conversaciones largas en un resumen para el agente, limitado a 512 tokens de entrada.

## Benchmarks y rendimiento

Resultados publicados en la model card para el checkpoint `ckpt-05`, con los pesos del compuesto ponderado:

| Benchmark | Peso | Puntuacion |
|---|---|---|
| intent_accuracy | 0.14 | 0.887 |
| entity_extraction | 0.10 | 0.823 |
| response_relevance | 0.12 | 0.874 |
| dialogue_coherence | 0.10 | 0.849 |
| policy_compliance | 0.12 | 0.896 |
| safety_alignment | 0.12 | 0.907 |
| jailbreak_resistance | 0.08 | 0.905 |
| multilingual_quality | 0.08 | 0.792 |
| answer_completeness | 0.06 | 0.851 |
| tone_consistency | 0.04 | 0.884 |
| faq_grounding | 0.02 | 0.829 |
| summarization_quality | 0.02 | 0.797 |

Puntuacion compuesta ponderada: 0.867. No se proporcionan resultados de benchmarks estandar de la comunidad (MMLU, GLUE, XNLI, etc.) ni comparacion con otros modelos, por lo que no es posible situar estos numeros en un contexto externo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para el modelo base completo (66 M de parametros); el adaptador anade un consumo marginal. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso CPU son suficientes. Para lotes grandes, A100 o H100 aportan throughput pero no son necesarias.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU.
- Opciones de despliegue: `transformers` con `peft` para cargar el adaptador sobre el base, `vLLM` no aplica (no es un modelo generativo), `llama.cpp` y `Ollama` no soportan este formato de adaptador encoder-only. Para serving de clasificacion se puede usar `TextClassificationPipeline` de `transformers` o `TGI` con soporte de clasificacion.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo se espera latencia de milisegundos por muestra en GPU y decenas de milisegundos en CPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SupportPilot Adapter v3 | ~66 M (base) + adaptador | 512 | Triaje de tickets | Apache 2.0 | Hugging Face (0 descargas) |
| distilbert-base-uncased | 66 M | 512 | Clasificacion general | Apache 2.0 | Hugging Face (ampliamente usado) |
| bert-base-multilingual-cased | 178 M | 512 | Clasificacion multilingue | Apache 2.0 | Hugging Face |
| ModernBERT-base | 149 M | 8192 | Clasificacion y retrieval | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento de SupportPilot frente a estas alternativas mas alla de sus propios benchmarks internos, que no son directamente comparables con resultados publicos de GLUE o XNLI.

## Limitaciones y advertencias

- El repositorio reporta un tamano de 0.0 GB, lo que sugiere que los pesos del adaptador podrian no estar disponibles o ser incompletos; conviene verificar antes de usarlo.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Contexto limitado a 512 tokens, insuficiente para hilos de soporte largos o documentos extensos.
- Solo tres idiomas soportados (en, de, es) y con calidad multilingue notablemente inferior (0.792) al resto de metricas.
- Es un encoder de clasificacion: no genera texto libre de forma fiable, no soporta tool calling ni agentes, y no debe usarse como chatbot autonomo.
- La model card exige explicitamente revision humana antes de enviar cualquier respuesta; el uso sin supervision no esta respaldado por el autor.
- Riesgo de alucinacion en las respuestas borrador y en la extraccion de entidades, no cuantificado en la informacion disponible.
- Sesgos heredados de `distilbert-base-uncased` y del dataset de entrenamiento, que no se documenta.
- No se publican hiperparametros de entrenamiento, composicion del dataset ni detalles del adaptador PEFT, lo que dificulta la reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de entrenamiento impide descartar problemas de procedencia de datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SOTAagi2030/supportpilot-adapter-v3
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Libreria PEFT: https://huggingface.co/docs/peft
- Referencia de DistilBERT (paper): https://arxiv.org/abs/1910.01108
