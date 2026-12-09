# nguyenldavid/medevi-robson-1.0

## Resumen

Medevi-Robson-1.0 es un modelo especializado en el cribado (screening) de títulos y resúmenes para revisiones sistemáticas biomédicas, desarrollado por el autor nguyenldavid dentro de la familia Medevi 1.0. Se trata de un fine-tune del modelo base perplexity-ai/pplx-decider-flash-v1.3, un backbone de 4,5B parámetros con arquitectura Qwen3.5 de atención híbrida, adaptado mediante LoRA (r=64, alpha=128) y fusionado en PyTorch puro para su uso directo con transformers sin necesidad de peft.

El modelo resuelve un problema concreto y costoso en el flujo de trabajo de las revisiones sistemáticas: la clasificación de miles de citas bibliográficas para decidir su inclusión o exclusión según criterios predefinidos. Frente a los LLM de razonamiento comerciales de gama alta (que cuestan entre 80 y 227 dólares por cada 10.000 citas), Robson ofrece un rendimiento competitivo en una única GPU de 16 a 24 GB, con un tiempo de proceso de 12,5 minutos por cada 10.000 citas en una L40S.

La relevancia actual del modelo radica en su enfoque de umbrales ajustables: permite fijar objetivos de sensibilidad (hasta 0,999) o especificidad, con probabilidades de inclusión calibradas isotónicamente (reducción del ECE de 12,8 veces, de 0,2207 a 0,0172) y re-umbralización sin re-inferencia. Está disponible bajo licencia Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (backbone Qwen3.5), fine-tune LoRA fusionado |
| Parametros totales | 4,5B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1024 tokens (title: 96, objective: 128, criteria_total: 320, hasta 16 criterios) |
| Tipos de cuantizacion | BF16 (pesos completos); adaptador LoRA de 465 MB; no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, sin peft) |

## Arquitectura y entrenamiento

El modelo parte del backbone de 4,5B parámetros pplx-decider-flash-v1.3, basado en una arquitectura Qwen3.5 con atención híbrida. Sobre él se aplicó un fine-tune LoRA con rango 64 y alpha 128, que se fusionó automáticamente en PyTorch puro, de modo que el repositorio se carga directamente con AutoModel sin dependencia de peft. La longitud máxima de secuencia es de 1024 tokens, con un desglose interno orientado a la tarea: 96 tokens para el título, 128 para el objetivo de la revisión, 320 para el conjunto de criterios (hasta 16) y el resto para el resumen de la cita.

El entrenamiento emplea una estrategia de minería de negativos duros en bucle cerrado denominada TRUST, junto con un ranking centrado en la cola (tail-focused ranking). Esta combinación busca mejorar la discriminación en la zona de alta sensibilidad, donde los falsos negativos son críticos en una revisión sistemática. El modelo incorpora además una calibración isotónica ajustada sobre validación para producir probabilidades de inclusión calibradas, separando la puntuación bruta de ranking (raw_score) de la probabilidad calibrada (calibrated_prob), con un ajuste opcional de prevalencia previa mediante un prior bayesiano.

## Capacidades

- Clasificación binaria de citas (incluir/excluir) para cribado de títulos y resúmenes en revisiones sistemáticas biomédicas.
- Puntuación de ranking con umbral ajustable: permite fijar target_sensitivity (0,50–0,999), target_specificity (0,05–0,95) o presets bloqueados (val_lcb_tau95, val_lcb_tau98, val_lcb_tau99, val_lcb_tau995, val_tauJ).
- Re-umbralización sin re-inferencia: a partir de los raw_score se pueden recalcular umbrales para cualquier objetivo de sensibilidad o especificidad.
- Probabilidades de inclusión calibradas isotónicamente, con ajuste opcional de prevalencia previa.
- Procesamiento por lotes de registros con título y resumen, junto con objetivo y criterios de la revisión.
- Soporte de 9 diseños clínicos distintos en el conjunto de evaluación (Medevi-Screen-100).
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio; es un modelo de feature-extraction y clasificación.

## Casos de uso

- Cribado inicial de revisiones sistemáticas Cochrane: el modelo clasifica miles de citas con un objetivo de sensibilidad del 0,99, reduciendo el volumen que los revisores humanos deben examinar manualmente y garantizando que se retengan casi todos los estudios relevantes.
- Revisiones rápidas con sensibilidad del 0,95: en contextos donde prima la velocidad sobre la exhaustividad, se ajusta el umbral a 0,95 y se procesan 10.000 citas en 12,5 minutos en una L40S, liberando al equipo de revisión para la fase de texto completo.
- Priorización de citas para lectura de texto completo: usando los raw_score como ranking, el equipo puede ordenar las citas por probabilidad de inclusión y asignar el esfuerzo de lectura completa a las de mayor puntuación primero.
- Validación de criterios de elegibilidad: al permitir ajustar objetivo y criterios (hasta 16), el modelo sirve para probar distintas formulaciones de los criterios PICOS antes de lanzar el cribado definitivo.
- Despliegue en infraestructura institucional con una sola GPU: hospitales y universidades con una GPU de 16–24 GB pueden ejecutar el modelo localmente sin depender de APIs comerciales, con coste marginal cero por cita.
- Auditoría de cribados previos: la re-umbralización sin re-inferencia permite recalcular la sensibilidad de un cribado ya realizado y detectar posibles falsos negativos con un umbral más conservador.
- Integración en pipelines de revisión automatizada: al cargarse con transformers y exponer métodos screen y rethreshold, se puede integrar en flujos de procesamiento por lotes que reciben citas de bases de datos bibliográficas.

## Benchmarks y rendimiento

Resultados en Medevi-Screen-100 (100 revisiones sistemáticas no vistas, 9 diseños clínicos, 3.208 citas):

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | Youden J (%) | Revisiones <99% | Global Sp@99 (%) |
|---|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5,28 $ | 76,6 | 79,5 | 56,2 | 61/100 | — |
| Kimi K3.1 Pro (NIM) | 0 $ | 80,8 | 79,4 | 60,2 | 51/100 | — |
| GPT-6.2-Sol (xhigh) | 79,58 $ | 82,4 | 78,4 | 60,8 | 50/100 | — |
| GPT-6.2-Astra (xhigh) | 227,44 $ | 83,7 | 77,2 | 60,8 | 46/100 | — |
| pplx-decider-flash-v1.3 (4,5B sin ajuste) | 0 $ | 84,0 | 70,1 | 54,1 | 49/100 | 21,0 |
| pplx-decider-v1.3 (26,1B sin ajuste) | 0 $ | 84,8 | 75,2 | 60,0 | 42/100 | 21,9 |
| Medevi-Rideau-1.0 (14 MB CPU) | 0 $ | 83,7 / 99,0 | 64,4 / 19,4 | 48,1 | 53/4 | 20,0 |
| Medevi-Louise-1.0 (117 MB CPU) | 0 $ | 84,4 / 99,8 | 72,7 / 22,5 | 57,0 | 45/2 | 26,8 |

Los datos de Robson-1.0 en la tabla de la model card aparecen truncados en la información disponible; la model card indica que alcanza un Youden J del 60,0%, una sensibilidad del 99,4% y una especificidad del 24,1% en el corte ciego del 99% (2/100 revisiones por debajo del 99%), y que supera en 1,67 veces el Global Spec@99 del pplx-decider-v1.3 de 26,1B sin ajuste. No se dispone del resto de cifras desglosadas de Robson en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el modelo en BF16 ocupa aproximadamente 9 GB de pesos (4,5B parámetros), por lo que requiere una GPU de al menos 16 GB para inferencia con margen para activaciones y lote.
- GPU recomendadas: cualquier GPU única de 16 GB o más; la model card cita una L40S como referencia (12,5 minutos por 10.000 citas).
- Cabe en GPU de consumo: sí, en tarjetas de 16–24 GB como RTX 4090 (24 GB) o RTX 4080 (16 GB).
- Opciones de despliegue: transformers (>=5.0), torch (>=2.6), safetensors, huggingface_hub y accelerate; no requiere peft. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 12,5 minutos por cada 10.000 citas en 1× L40S; el adaptador LoRA ocupa 465 MB y el repositorio completo 0,5 GB.

## Comparativa con modelos similares

| Modelo | Tier | Parámetros | Contexto | Sens/Spec (corte 99%) | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Medevi-Robson-1.0 | GPU única | 4,5B | 1024 | 99,4 / 24,1 | Apache 2.0 | 1× GPU ≥16 GB |
| Medevi-Louise-1.0 | CPU flagship | 117 MB INT8 ONNX | no disponible | 99,8 / 22,5 | no disponible | CPU |
| Medevi-Logan-1.0 | GPU flagship | 26,1B | no disponible | 99,8 / 23,1 | no disponible | 2× L40S |
| pplx-decider-flash-v1.3 | Base sin ajuste | 4,5B | no disponible | 84,0 / 70,1 (sin corte) | no disponible | GPU |
| pplx-decider-v1.3 | Base sin ajuste | 26,1B | no disponible | 84,8 / 75,2 (sin corte) | no disponible | GPU |

Robson se sitúa entre las variantes CPU y el flagship GPU de la familia: ofrece mayor sensibilidad en el corte del 99% que Louise (99,4 frente a 99,8, ligeramente inferior) y que Rideau, con un coste de hardware intermedio. Frente a los LLM de razonamiento comerciales, iguala o supera la sensibilidad a coste cero por cita.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha validado para cribados en otros idiomas.
- La longitud de contexto es de solo 1024 tokens, con límites internos por campo (título 96, objetivo 128, criterios 320); resúmenes largos o criterios muy extensos pueden truncarse.
- Es un modelo de clasificación especializado, no un generador: no debe usarse para redactar texto, responder preguntas ni tareas generales.
- Riesgo de falsos negativos en la cola: aunque la sensibilidad en el corte del 99% es alta (99,4%), un 2% de las revisiones queda por debajo del 99%, por lo que se recomienda validación humana en la fase de texto completo.
- La calibración isotónica se ajustó sobre un conjunto de validación concreto; su transferencia a otras poblaciones de citas o dominios clínicos no está garantizada.
- No se documentan sesgos específicos ni evaluación de sesgo demográfico o geográfico en la información disponible.
- Requiere trust_remote_code=True y transformers>=5.0, lo que implica revisar el código remoto antes de desplegarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte del autor.
- No se han publicado resultados de benchmarks fuera de Medevi-Screen-100 en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-robson-1.0
- Medevi-Rideau-1.0 (CPU edge): https://huggingface.co/nguyenldavid/medevi-rideau-1.0
- Medevi-Louise-1.0 (CPU flagship): https://huggingface.co/nguyenldavid/medevi-louise-1.0
- Medevi-Logan-1.0 (GPU flagship): https://huggingface.co/nguyenldavid/medevi-logan-1.0
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
