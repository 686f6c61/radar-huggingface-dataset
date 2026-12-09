# nguyenldavid/medevi-1-robson

## Resumen

Medevi-1-Robson es un modelo de clasificación de texto especializado en el cribado (screening) de título y resumen para revisiones sistemáticas biomédicas. Lo desarrolla nguyenldavid y se presenta como el miembro de gama "single-GPU" de la familia Medevi-1, construida sobre un backbone Qwen3.5 de atención híbrida con 4.500 millones de parámetros. El modelo parte de `perplexity-ai/pplx-decider-flash-v1.3` y se afina mediante minería de negativos duros en bucle cerrado (TRUST) y ranking centrado en la cola, con una longitud máxima de secuencia de 1024 tokens.

El problema que aborda es concreto y costoso: en una revisión sistemática hay que descartar miles de citas para quedarse con las relevantes, y hacerlo con modelos frontera de razonamiento cuesta entre 80 y 227 dólares por cada 10.000 citas. Robson busca igualar ese rendimiento en una sola GPU de 16 a 24 GB, sin coste por token. Según la model card, supera de forma clara al modelo base sin afinar de 26.100 millones de parámetros (1,67 veces mejor Global Spec@99) y procesa 10.000 citas en 12,5 minutos sobre una L40S.

La relevancia actual está en la combinación de tres factores: un tamaño que cabe en hardware asequible, una curva de operación ajustable que permite fijar sensibilidad o especificidad sin re-inferencia, y probabilidades de inclusión calibradas (reducción del ECE de 12,8 veces). Es, por tanto, una herramienta de evidencia sintética orientada a producción más que un modelo conversacional de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3.5 con atención híbrida (backbone de 4,5B), adaptador LoRA r=64, alpha=128 fusionado en PyTorch puro |
| Parámetros totales | 4.500 millones (4,5B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens (título 96, objetivo 128, criterios 320, hasta 16 criterios) |
| Tipos de cuantización | BF16 (pesos principales); adaptador de 465 MB; no se detallan otras cuantizaciones |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

El modelo se apoya en un backbone Qwen3.5 de 4.500 millones de parámetros con atención híbrida, sobre el que se aplica un ajuste fino mediante LoRA con rango 64 y alpha 128. El adaptador se fusiona automáticamente en PyTorch puro, de modo que no es necesario cargar la librería `peft` para la inferencia. La entrada se estructura en campos fijos (título, objetivo y criterios de inclusión/exclusión) y se trunca a 1024 tokens, lo que acota el coste computacional por cita.

El entrenamiento se describe como un proceso de minería de negativos duros en bucle cerrado (denominado TRUST) combinado con un ranking centrado en la cola, es decir, optimizando el comportamiento en la zona de baja prevalencia donde se concentran los falsos negativos. La model card menciona además una calibración isotónica ajustada sobre validación para producir probabilidades de inclusión calibradas, y presets de umbral bloqueados (`val_lcb_tau95`, `val_lcb_tau98`, `val_lcb_tau99`, `val_lcb_tau995`, `val_tauJ`). No se detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Clasificación binaria de inclusión/exclusión de citas biomédicas a partir de título, resumen, objetivo y criterios.
- Cribado con sensibilidad o especificidad objetivo ajustable en el momento de la llamada (`target_sensitivity` de 0,50 a 0,999; `target_specificity` de 0,05 a 0,95).
- Re-umbralizado sin re-inferencia: permite recalcular decisiones sobre las puntuaciones en bruto ya calculadas.
- Probabilidades de inclusión calibradas (`calibrated_prob`) separadas de la puntuación de ranking (`raw_score`).
- Ajuste opcional por prevalencia previa mediante un prior bayesiano.
- Manejo de hasta 16 criterios de elegibilidad por revisión.
- Cobertura de los 9 diseños de estudio clínico en el benchmark de evaluación.
- No se documentan capacidades de generación de texto libre, tool calling, agentes, visión ni audio; es un modelo de extracción de características y clasificación.

## Casos de uso

- Cribado inicial de revisiones sistemáticas: el modelo procesa lotes de citas y devuelve una puntuación por registro, permitiendo descartar la mayoría de referencias irrelevantes antes de la revisión manual. Su ventana de 1024 tokens está dimensionada exactamente para título más resumen más criterios.
- Revisiones rápidas con sensibilidad del 95 %: usando `target_sensitivity=0.95` se obtiene un punto de operación más agresivo que el Cochrane-grade, adecuado cuando prima la velocidad sobre la exhaustividad.
- Flujos Cochrane-grade con sensibilidad del 99 %: los presets `val_lcb_tau99` permiten fijar un umbral conservador que minimiza falsos negativos, crítico en síntesis de evidencia clínica.
- Actualizaciones periódicas de revisiones vivas: al poder re-umbralizar sin re-inferencia, un equipo puede recalibrar la agresividad del filtro según el volumen de nuevas citas sin volver a pasar el modelo.
- Despliegue en infraestructura de laboratorio: con 12,5 minutos por 10.000 citas en una L40S, encaja en servidores con una sola GPU de 16 a 24 GB, sin depender de APIs externas ni asumir coste por token.
- Investigación metodológica en síntesis de evidencia: la separación entre `raw_score` y `calibrated_prob` facilita analizar curvas ROC y calibrar umbrales en estudios propios.
- Pre-filtrado en pipelines de revisión asistida por LLM: Robson reduce el corpus y los modelos de razonamiento más caros solo se aplican a las citas que superan el umbral.

## Benchmarks y rendimiento

Resultados sobre `Medevi-LLM-100` (100 revisiones sistemáticas no vistas, 9 diseños clínicos, 3.208 citas), comparados con modelos frontera y con los modelos base sin afinar:

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | Youden J (%) | Revisiones <99% | Global Sp@99 (%) |
|---|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5,28 $ | 76,6 | 79,5 | 56,2 | 61/100 | — |
| Kimi K3.1 Pro (NIM) | 0 $ | 80,8 | 79,4 | 60,2 | 51/100 | — |
| GPT-6.2-Sol (xhigh) | 79,58 $ | 82,4 | 78,4 | 60,8 | 50/100 | — |
| GPT-6.2-Astra (xhigh) | 227,44 $ | 83,7 | 77,2 | 60,8 | 46/100 | — |
| pplx-decider-flash-v1.3 (4,5B sin afinar) | 0 $ | 84,0 | 70,1 | 54,1 | 49/100 | 21,0 |
| pplx-decider-v1.3 (26,1B sin afinar) | 0 $ | 84,8 | 75,2 | 60,0 | 42/100 | 21,9 |
| Medevi-1-Robson (4,5B GPU, tau_J / tau_lcb99) | 0 $ | 60,0 (J) / 99,4 (lcb99) | 24,1 (J) / 99,4 | 60,0 | 2/100 | 24,1 |

La model card reporta además una reducción del error de calibración (ECE) de 12,8 veces (de 0,2207 a 0,0172) gracias a la calibración isotónica. Los datos de la tabla de familia indican que Robson alcanza un Youden J del 60,0 % y una sensibilidad del 99,4 % con especificidad del 24,1 % en el punto de operación lcb99. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: cualquier GPU única con al menos 16 GB; el modelo se carga en BF16 con `device_map="cuda:0"`.
- GPU recomendadas: L40S (referencia de velocidad de la model card), A100, H100; cabe en consumer GPU de gama alta con 16-24 GB.
- Despliegue: `transformers>=5.0`, `torch>=2.6`, `safetensors`, `huggingface_hub` y `accelerate`, con `trust_remote_code=True`; no requiere `peft`.
- Throughput: 12,5 minutos por 10.000 citas en 1x L40S.
- Latencia por cita: no disponible de forma explícita, aunque puede derivarse del throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Hardware |
|---|---|---|---|---|---|
| Medevi-1-Robson | 4,5B | 1024 | Cribado biomédico afinado | Apache 2.0 | 1 GPU ≥16 GB |
| Medevi-1-Louise | 117 MB INT8 ONNX | no disponible | Cribado biomédico en CPU | Apache 2.0 | CPU |
| Medevi-1-Logan | 26,1B | no disponible | Cribado biomédico flagship | Apache 2.0 | 2x L40S |
| pplx-decider-flash-v1.3 | 4,5B | no disponible | Base sin afinar | no disponible | 1 GPU |
| GPT-6.2-Astra (xhigh) | no disponible | no disponible | LLM de razonamiento frontera | propietaria | API |

Frente a Louise (CPU) gana en Youden J (60,0 % frente a 57,0 %) a costa de necesitar GPU; frente a Logan (26,1B) pierde ligeramente en J (60,0 % frente a 61,5 %) pero requiere la mitad de GPUs y procesa 10.000 citas en 12,5 minutos frente a 50,2. Frente a los modelos frontera de API iguala o supera el Youden J con coste cero por token.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta rendimiento multilingüe.
- La ventana de contexto es de 1024 tokens, insuficiente para textos completos; está pensada para título y resumen.
- Es un modelo de clasificación, no genera texto ni razona de forma abierta; no sirve para otras tareas.
- El punto de operación tau_J tiene una especificidad baja (24,1 %), por lo que requiere revisión humana posterior o combinación con otro filtro.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos negativos en la cola; la sensibilidad del 99,4 % no es del 100 %.
- La calibración depende del prior de prevalencia; sin ajuste puede desviarse en revisiones con tasas de inclusión muy distintas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar antes en producción.
- Licencia Apache 2.0 permite uso comercial, pero la model card no detalla restricciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Repositorio principal: https://huggingface.co/nguyenldavid/medevi-1-robson
- Modelo CPU edge (Rideau): https://huggingface.co/nguyenldavid/medevi-1-rideau
- Modelo CPU flagship (Louise): https://huggingface.co/nguyenldavid/medevi-1-louise
- Modelo GPU flagship (Logan): https://huggingface.co/nguyenldavid/medevi-1-logan
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
