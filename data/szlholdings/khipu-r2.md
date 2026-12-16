# SZLHOLDINGS/KHIPU-R2

## Resumen

KHIPU-R2 es un adaptador LoRA (entrenado con QLoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Se presenta como un experimento de "abstention-retraining" (reentrenamiento para la abstención), es decir, un ajuste orientado a que el modelo reconozca cuándo debe abstenerse de responder en lugar de generar una respuesta. El repositorio declara explícitamente su carácter de investigación ("research-only") y sus puertas de publicación y autonomía cerradas.

El artefacto de registro es el adaptador PEFT; el repositorio incluye además un checkpoint fusionado de precisión completa (`model.safetensors` + `config.json`) generado mediante una fusión en CPU documentada en `merge_receipt.json`. La model card indica que la tasa de abstención registrada es de 3/6, lo que el propio autor describe como "no un pase", y que el checkpoint fusionado no tiene una cualificación independiente en held-out.

Su relevancia es limitada y acotada: no es un modelo de propósito general ni un reemplazo de Khipu 1.5B, sino un SKU separado con evidencia documental trazable (recibos de entrenamiento, evaluación y fusión con hashes SHA-256). Resulta útil únicamente como referencia metodológica sobre evaluación de abstención y trazabilidad de artefactos, no como modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct); adaptador LoRA/QLoRA |
| Parámetros totales | No disponible (el recuento de parámetros del Hub está sin verificar; no se infiere del tamaño de pesos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no declarada en la información proporcionada; el modelo base Qwen2.5-1.5B-Instruct soporta hasta 32.768 tokens, pero este dato no se confirma en la ficha del adaptador) |
| Tipos de cuantización | QLoRA para entrenamiento; no se documentan cuantizaciones de inferencia publicadas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT y checkpoint fusionado `model.safetensors`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado con QLoRA sobre Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.500 millones de parámetros. El repositorio incluye dos formas de distribución: el adaptador PEFT (artefacto de registro para todas las cifras de la model card) y un checkpoint fusionado de precisión completa producido por una fusión en CPU documentada en `merge_receipt.json`. La model card advierte que la referencia al modelo base en el momento de la fusión no constituye una identidad inmutable y que el checkpoint fusionado no cuenta con una cualificación independiente en held-out.

El entrenamiento se enmarca en un experimento de "abstention-retraining" con registros de evaluación históricos acotados al adaptador. No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card incluye un "evidence passport" con recibos verificables por hash (`training_receipt.json`, `eval_measured.json`, `eval_verified_2026-09-13.json`, `merge_receipt.json`) y subraya que la pérdida de entrenamiento no equivale a rendimiento en held-out y que la evidencia ausente no es una puntuación cero.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Comportamiento de abstención: el ajuste está orientado a que el modelo se abstenga de responder en determinados casos; la tasa registrada es de 3/6, explícitamente no considerada un pase.
- Soporte de tool calling / function calling: no disponible como capacidad declarada del adaptador (el modelo base lo soporta, pero la ficha no lo confirma para este artefacto).
- Soporte de agentes y razonamiento multi-paso: la etiqueta "governed-agent" aparece en los tags, pero la model card declara `autonomy_eligible: false` y `publication_eligible: false`.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no se declaran modos de razonamiento, visión ni audio.

## Casos de uso

- Investigación sobre abstención en LLM: el adaptador sirve como caso de estudio reproducible para medir cuándo un modelo ajustado decide no responder, con recibos de evaluación trazables por hash.
- Auditoría de trazabilidad de artefactos: el repositorio documenta un flujo completo de recibos (entrenamiento, evaluación, fusión) que puede usarse como plantilla para verificar la procedencia de pesos en proyectos de investigación.
- Experimentos académicos de QLoRA sobre modelos de 1,5B: el adaptador y el checkpoint fusionado permiten reproducir el pipeline de ajuste y fusión en CPU con recursos modestos.
- Evaluación comparativa de metodologías de "abstain-retrain": útil para investigadores que comparen estrategias de reentrenamiento orientadas a la abstención frente a otros enfoques.
- Docencia sobre licencias y gobernanza de modelos: la model card ilustra cómo declarar restricciones de publicación y autonomía en artefactos de investigación.
- No se recomienda su uso en atención al cliente, generación de código en producción, agentes autónomos ni ningún escenario comercial: la model card declara explícitamente "research-only" y puertas de publicación y autonomía cerradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica declarada es la tasa de abstención registrada de 3/6, que el autor describe como no superadora de la puerta de evaluación. La model card indica que las evaluaciones están "MEASURED" pero no incluye cifras de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El recuento de parámetros del Hub está sin verificar y la ficha advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible. La model card indica `gpu: UNAVAILABLE` en los metadatos del artefacto.
- Cabe en GPU de consumo: no confirmado; el modelo base es de 1,5B parámetros, pero la ficha no aporta datos de VRAM para este adaptador.
- Opciones de despliegue: el checkpoint fusionado es cargable con `transformers`; el adaptador requiere PEFT. No se documentan opciones de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KHIPU-R2 | No disponible (adaptador sobre base de 1,5B) | No disponible | Abstención 3/6; sin benchmarks publicados | Apache 2.0 | Hugging Face, research-only |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens (según el modelo base) | Benchmarks públicos del modelo base | Apache 2.0 | Hugging Face |
| SZL-Khipu-1.5B | No disponible | No disponible | No disponible | No disponible | Hugging Face; la model card indica que KHIPU-R2 no lo reemplaza |

## Limitaciones y advertencias

- Carácter research-only: la model card declara `publication_eligible: false` y `autonomy_eligible: false`; no está cualificado para publicación ni para uso autónomo.
- Tasa de abstención de 3/6: el propio autor la describe como no superadora de la puerta de evaluación.
- Sin cualificación en held-out del checkpoint fusionado: el adaptador es el artefacto de registro; los bytes fusionados no añaden ninguna garantía.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste de abstención no garantiza la ausencia de respuestas incorrectas.
- Idioma: solo inglés declarado; no hay soporte multilingüe confirmado.
- Licencia: Apache 2.0, pero las restricciones de la model card ("research-only", puertas cerradas) prevalecen como advertencia de uso.
- Trazabilidad: la model card advierte que la referencia al modelo base en el momento de la fusión no es una identidad inmutable y que la evidencia ausente no equivale a una puntuación cero.
- Recuento de parámetros sin verificar: no debe inferirse tamaño de pesos ni requisitos de VRAM a partir del recuento del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/KHIPU-R2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Command Lab (Space): https://huggingface.co/spaces/SZLHOLDINGS/szl-command-lab
- Fuente canónica (GitHub): https://github.com/szl-holdings/szl-forge/tree/main/khipu-r2
- Evidencia revisada (README): https://github.com/szl-holdings/szl-forge/blob/2b4d7a0f69e68d60cb0f35f09c9bac837d66acdc/khipu-r2/card/README.md
- Solicitud de soporte de proveedor (discusión): https://huggingface.co/spaces/huggingface/InferenceSupport/discussions/12786
- Snapshot inmutable del repositorio: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/tree/3a698a0f9a96eb80c38b11a77e114f318f6e4820
- Snapshot de revisión de la model card: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/tree/9fc2f7bebeaf4b3d6d26f7a2a1788a27f8c9ed52
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/training_receipt.json
- Evaluación medida: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/eval_measured.json
- Evaluación verificada (2026-09-13): https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/eval_verified_2026-09-13.json
- Recibo de fusión: https://huggingface.co/SZLHOLDINGS/KHIPU-R2/raw/3a698a0f9a96eb80c38b11a77e114f318f6e4820/merge_receipt.json
