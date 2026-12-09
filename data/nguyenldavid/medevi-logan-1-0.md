# nguyenldavid/medevi-logan-1.0

## Resumen

Medevi-Logan-1.0 es un modelo especializado en el cribado (screening) de títulos y resúmenes para revisiones sistemáticas biomédicas. Lo desarrolla el autor nguyenldavid y se presenta como el miembro "flagship GPU" de la familia Medevi 1.0, denominada así por picos montañosos canadienses (la altitud indica la escala de cómputo). El modelo resuelve un problema muy concreto y costoso en la práctica de la síntesis de evidencia: decidir, entre miles de citas recuperadas en una búsqueda bibliográfica, cuáles merecen pasar a revisión a texto completo, manteniendo una sensibilidad alta y controlable.

Técnicamente es un fine-tune de perplexity-ai/pplx-decider-v1.3, un backbone híbrido de atención de 26.100 millones de parámetros (etiquetado como Qwen3.5 en la model card), ajustado mediante LoRA (r=64, alpha=128) y fusionado en PyTorch puro, de modo que no requiere la librería `peft` en inferencia. Emplea atención bidireccional completa no causal y un ranking cruzado orientado a la cola, con una longitud máxima de secuencia de 1280 tokens repartida entre título, objetivo y criterios de elegibilidad.

Su relevancia radica en que ofrece un punto de operación ajustable (curva sensibilidad/especificidad) con probabilidades calibradas por isotonic regression, a coste de API cero, y supera en Youden's J a varios LLM de razonamiento frontera comerciales según los benchmarks del autor. El repositorio ocupa 1,8 GB y el adaptador reportado es de 1,66 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido de atención Qwen3.5 de 26,1B con atención bidireccional completa no causal; fine-tune LoRA (r=64, alpha=128) fusionado en PyTorch puro |
| Parametros totales | 26,1 mil millones (26.1B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1280 tokens (title: 96, objective: 144, criteria_total: 416, hasta 16 criterios) |
| Tipos de cuantizacion | no disponible (pesos en BF16; el adaptador reportado es de 1,66 GB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de perplexity-ai/pplx-decider-v1.3, un backbone de 26,1B descrito en la model card como Qwen3.5 con atención híbrida. Sobre él se aplica un ajuste LoRA de rango 64 y alpha 128 que se fusiona automáticamente en pesos densos, de forma que la inferencia se realiza con `transformers` estándar sin necesidad de `peft`. Una decisión arquitectónica destacable es el uso de atención bidireccional completa no causal, adecuada para una tarea de clasificación y ranking donde la decisión depende del conjunto título-objetivo-criterios, no de una generación secuencial.

El entrenamiento se orienta al ranking cruzado con foco en la cola de la distribución de puntuaciones, es decir, en discriminar los casos límite próximos al umbral de inclusión. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque el sistema se evalúa sobre 100 revisiones sistemáticas no vistas que cubren los 9 diseños clínicos y 3208 citas. Incluye una etapa de calibración isotónica ajustada sobre validación, que reduce el error de calibración esperado (ECE) de 0,1979 a 0,0118 (factor 16,8×), y expone una curva de operación bloqueada por validación con presets como `val_lcb_tau95`, `val_lcb_tau98`, `val_lcb_tau99`, `val_lcb_tau995` y `val_tauJ`.

## Capacidades

- Clasificación y ranking de citas para cribado de título y resumen en revisiones sistemáticas biomédicas.
- Control continuo de sensibilidad objetivo (rango 0,50-0,999) y de especificidad objetivo (rango 0,05-0,95) en el momento de la inferencia.
- Re-umbralizado sin re-inferencia: a partir de los `raw_score` se pueden recalcular decisiones para cualquier punto de operación.
- Probabilidades de inclusión calibradas (`calibrated_prob`) separadas del logit de ranking (`raw_score`), con ajuste opcional por prevalencia previa mediante `prior`.
- Soporte de hasta 16 criterios de elegibilidad por revisión, con campos estructurados de título, objetivo y criterios.
- Procesamiento por lotes de registros (títulos y resúmenes) mediante el método `screen(...)`.
- Capacidad multilingüe: no disponible (solo inglés declarado).
- Tool calling, agentes, visión o audio: no disponibles; el modelo es un extractor/clasificador, no un generador conversacional.

## Casos de uso

- Cribado inicial en revisiones sistemáticas Cochrane: con `target_sensitivity=0.99` el modelo actúa como filtro de primera pasada sobre miles de citas, derivando a revisión humana solo las que superan el umbral y garantizando que la sensibilidad no caiga por debajo del objetivo.
- Revisiones rápidas (rapid reviews): usando `target_sensitivity=0.95` se reduce el volumen de citas a texto completo con un coste de sensibilidad asumible, adecuado para plazos cortos.
- Priorización de cribado con presupuesto limitado: el re-umbralizado sin re-inferencia permite ajustar el punto de corte según la capacidad del equipo revisor sin volver a ejecutar el modelo.
- Metarreseñas y actualizaciones de revisiones existentes: el modelo puede re-cribar un corpus ya publicado para detectar estudios elegibles incorporados después de la búsqueda original.
- Evaluación de sensibilidad de una revisión: comparando resultados en distintos puntos de operación (`val_lcb_tau95` frente a `val_lcb_tau99`) se puede documentar el impacto del umbral en las decisiones de inclusión.
- Investigación metodológica en síntesis de evidencia: el par `raw_score`/`calibrated_prob` y el ajuste por prevalencia previa permiten estudiar el comportamiento del cribado automático frente al humano en distintos diseños clínicos.
- Despliegue en infraestructura propia sin coste de API: al ejecutarse en una o dos GPU de 80/48 GB, encaja en entornos con requisitos de confidencialidad de datos clínicos no publicados.

## Benchmarks y rendimiento

Resultados reportados por el autor en `Medevi-Screen-100` (100 revisiones sistemáticas no vistas, 9 diseños clínicos, 3208 citas). La comparación incluye LLM de razonamiento frontera con el mismo prompt de cribado y los modelos base sin ajustar:

| Sistema | Coste API / 10k | Sens (%) | Spec (%) | Youden's J (%) | Revisiones <99% | Sp@99 global (%) |
|---|---|---|---|---|---|---|
| GPT-6-Luna (xhigh) | 5,28 $ | 76,6 | 79,5 | 56,2 | 61/100 | — |
| Kimi K3.1 Pro (open-weight, NIM) | 0 $ (NIM gratuito) | 80,8 | 79,4 | 60,2 | 51/100 | — |
| GPT-6.2-Sol (xhigh) | 79,58 $ | 82,4 | 78,4 | 60,8 | 50/100 | — |
| GPT-6.2-Astra (xhigh) | 227,44 $ | 83,7 | 77,2 | 60,8 | 46/100 | — |
| pplx-decider-flash-v1.3 (4,5B sin ajustar) | 0 $ | 84,0 | 70,1 | 54,1 | 49/100 | 21,0 |
| pplx-decider-v1.3 (26,1B sin ajustar) | 0 $ | 84,8 | 75,2 | 60,0 | 42/100 | 21,9 |
| Medevi-Rideau-1.0 (14 MB CPU, τ_J / τ_lcb99) | 0 $ | 83,7 / 99,0 | 64,4 / 19,4 | 48,1 | 53/4 | 20,0 |
| Medevi-Louise-1.0 (117 MB CPU, τ_J / τ_lcb99) | 0 $ | 84,4 / 99,8 | 72,7 / 22,5 | 57,0 | 45/2 | 26,8 |
| Medevi-Robson-1.0 (4,5B GPU) | 0 $ | no disponible | no disponible | 60,0 | no disponible | no disponible |
| Medevi-Logan-1.0 (26,1B GPU, τ_J / τ_lcb99) | 0 $ | no disponible / 99,8 | no disponible / 23,1 | 61,5 | no disponible / 1 | no disponible |

Notas: la tabla de la model card aparece truncada en la información disponible, por lo que varias celdas de Medevi-Logan y Robson no se pueden transcribir con certeza y se marcan como no disponibles. El valor J de 61,5 % y la sensibilidad del 99,8 % con solo 1 de 100 revisiones por debajo del 99 % son los datos clave atribuidos a Logan. Tiempos reportados: 50,2 minutos para 10.000 citas en 2× L40S.

## Requisitos de hardware

- Inferencia en BF16 recomendada; el modelo completo requiere del orden de 52 GB de pesos más memoria de activaciones y KV cache, por lo que se aconseja GPU de 80 GB.
- GPU indicadas por el autor: 1× H100, H200 o A100 de 80 GB, o 2× L40S o 2× A100 de 48 GB mediante `device_map="auto"`.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) en BF16; no se documentan cuantizaciones GGUF/INT8 para esta variante.
- Opciones de despliegue: `transformers>=5.0` con `torch>=2.6`, `safetensors`, `huggingface_hub` y `accelerate`, usando `AutoModel.from_pretrained(..., trust_remote_code=True, dtype=torch.bfloat16)`. No requiere `peft`.
- No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama para este modelo.
- Throughput reportado: 10.000 citas en 50,2 minutos sobre 2× L40S (aproximadamente 3,3 citas por segundo en esa configuración).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Youden's J (%) | Sens a τ_lcb99 (%) | Licencia | Despliegue |
|---|---|---|---|---|---|---|
| Medevi-Logan-1.0 | 26,1B | 1280 | 61,5 | 99,8 | Apache 2.0 | 1× GPU 80 GB o 2× 48 GB |
| Medevi-Robson-1.0 | 4,5B | no disponible | 60,0 | 99,4 | no disponible | 1× L40S |
| Medevi-Louise-1.0 | 117 MB (INT8 ONNX) | no disponible | 57,0 | 99,8 | no disponible | CPU |
| pplx-decider-v1.3 (base) | 26,1B | no disponible | 60,0 | 21,9 (Sp@99) | no disponible | GPU |
| GPT-6.2-Astra (xhigh) | no disponible | no disponible | 60,8 | — | propietaria | API (227,44 $/10k) |

Logan ofrece el mayor Youden's J de la familia y la mejor especificidad a sensibilidad del 99 % entre los Medevi, a cambio de un requisito de hardware muy superior al de Robson (4,5B) y Louise (CPU). Frente a los LLM frontera comerciales, iguala o supera su J a coste cero de API, aunque con una ventana de contexto mucho más corta y restringida a la tarea de cribado.

## Limitaciones y advertencias

- Modelo de dominio muy estrecho: solo cribado de título y resumen en biomedicina; no es un generador de texto ni un asistente general.
- Solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Ventana de contexto de 1280 tokens con partición fija (título 96, objetivo 144, criterios 416, hasta 16 criterios); resúmenes o criterios más largos pueden truncarse.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos negativos; por eso el autor expone puntos de operación bloqueados por validación con sensibilidad objetivo alta.
- La calibración isotónica y los presets de umbral se ajustaron sobre un conjunto de validación concreto; su transferencia a otras poblaciones o prevalencias de inclusión debe verificarse con el parámetro `prior`.
- Los benchmarks proceden únicamente de la model card del autor y de un conjunto de evaluación propio (`Medevi-Screen-100`); no hay validación independiente publicada en la información disponible.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero la licencia del modelo base (perplexity-ai/pplx-decider-v1.3) no se detalla en la información disponible y debe comprobarse.
- El repositorio tiene 42 descargas y 0 likes en el momento de la consulta; es un modelo reciente y poco contrastado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nguyenldavid/medevi-logan-1.0
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-v1.3
- Medevi-Rideau-1.0 (CPU Edge): https://huggingface.co/nguyenldavid/medevi-rideau-1.0
- Medevi-Louise-1.0 (CPU Flagship): https://huggingface.co/nguyenldavid/medevi-louise-1.0
- Medevi-Robson-1.0 (Single-GPU): https://huggingface.co/nguyenldavid/medevi-robson-1.0
