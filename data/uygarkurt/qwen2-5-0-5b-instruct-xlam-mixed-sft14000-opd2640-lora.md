# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd2640-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. El adaptador especializa un modelo pequeno de 0,5 mil millones de parametros en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se entrena en dos fases: un ajuste supervisado (SFT) de 14.000 actualizaciones seguido de una destilacion on-policy (OPD) de 2.640 actualizaciones, usando un profesor congelado Qwen2.5-3B-Instruct.

El modelo aborda un problema concreto en el despliegue de agentes: los modelos pequenos tienden a invocar herramientas incluso cuando ninguna es aplicable, generando llamadas erroneas. La fase OPD busca corregir ese comportamiento, aunque los datos publicados muestran un compromiso: la precision en llamadas correctas (xLAM ETC) baja del 82,95% al 72,35% mientras la tasa de irrelevancia detectada correctamente se desploma del 66,40% al 8,64%, lo que sugiere un sobreajuste hacia la invocacion de herramientas.

Es relevante como ejemplo reproducible de post-entrenamiento de bajo coste (3,1 horas en una GPU de consumo) y como caso de estudio de los efectos secundarios de la destilacion on-policy en tareas de function calling. El repositorio contiene unicamente los pesos del adaptador, no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 640 tokens en evaluacion; contexto nativo del base Qwen2.5-0.5B no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; cuantizacion aplicable al base) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA sobre PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only con atencion causal estandar. El entrenamiento se realizo con la herramienta Post-Training Lab del mismo autor y sigue dos etapas secuenciales sobre el dataset uygarkurt/xlam-tool-calling-mixed. Primero, 14.000 actualizaciones de SFT (2,2 horas) que producen un adaptador especializado en tool calling. Despues, 2.640 actualizaciones de destilacion on-policy (0,9 horas) donde el estudiante genera sus propias respuestas y aprende de las probabilidades por token de un profesor congelado Qwen2.5-3B-Instruct. El tiempo total de entrenamiento reportado es de 3,1 horas, sin contar carga de modelo, preparacion de datos ni evaluacion externa.

La innovacion tecnica destacable es el uso de OPD sobre un modelo de 0,5B con un profesor de 3B en una GPU de consumo, documentado en el paper "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU". No se especifica el numero total de tokens de entrenamiento ni la composicion detallada del dataset mas alla de que es mixto y orientado a tool calling.

## Capacidades

- Generacion de texto conversacional en ingles.
- Tool calling estructurado: emision de llamadas a funciones en formato estructurado, evaluado con xLAM ETC y FNA.
- Deteccion de irrelevancia: capacidad entrenada para abstenerse cuando las herramientas ofrecidas no aplican (aunque el rendimiento medido en esta metrica es bajo, 8,64%).
- Razonamiento basico y matematicas: evaluado en MMLU (38,53%) y MATH-500 (18,00%).
- Seguimiento de instrucciones: evaluado en IFEval con precision estricta a nivel de prompt (28,28%).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Prototipado de agentes con tool calling en entornos de bajo recursos: el adaptador permite experimentar con function calling estructurado en una GPU de consumo, util para validar pipelines antes de escalar a modelos mayores.
- Investigacion sobre destilacion on-policy: sirve como caso reproducible para estudiar como la OPD afecta a la precision de llamadas y a la calibracion de la abtencion en modelos pequenos.
- Clasificacion de intencion con herramientas: en escenarios donde la consulta puede o no requerir una herramienta, el modelo puede usarse como primer filtro, aunque su baja tasa de deteccion de irrelevancia (8,64%) obliga a supervision adicional.
- Educacion y demos de post-entrenamiento: ejemplo didactico de SFT + OPD con profesor congelado y bajo presupuesto computacional.
- Generacion de llamadas en pipelines de automatizacion simples: para tareas acotadas con un conjunto fijo de funciones y consultas claramente dentro de dominio, donde la precision de nombre de funcion (88,26%) es aceptable.
- Evaluacion comparativa de adaptadores: referencia para medir el impacto de la OPD frente al SFT puro en tareas de function calling.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT inicial | SFT 14.000 | 38,04% | 18,40% | 29,02% | 82,95% | 97,76% | 56,19% | 83,33% | 66,40% | 2,2 |
| SFT + OPD (este adaptador) | OPD 2.640 | 38,53% | 18,00% | 28,28% | 72,35% | 88,26% | 59,89% | 100,00% | 8,64% | 3,1 |

Notas: xLAM ETC es precision exacta de llamada a herramienta; xLAM FNA es precision del nombre de funcion. Las evaluaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. No se dispone de comparacion con otros modelos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB; en cuantizacion de 4 bits, menos de 0,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente (RTX 3060, RTX 4060, GTX 1660, etc.). Para entrenamiento, el autor reporta 3,1 horas en una GPU de consumo no especificada.
- Cabe holgadamente en GPU consumer, incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, vLLM y TGI tras fusionar el adaptador con el base, llama.cpp y Ollama tras conversion a GGUF del modelo fusionado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera alta velocidad en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,5B | 640 tokens en evaluacion | Si (especializado) | no disponible | Hugging Face (55 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | contexto nativo Qwen2.5 | Parcial, no especializado | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | contexto nativo Qwen2.5 | Si, generalista | Apache 2.0 (segun Qwen) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada para establecer una comparacion cuantitativa directa. La comparacion se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- La tasa de deteccion de irrelevancia cae del 66,40% al 8,64% tras la OPD: el modelo tiende a invocar herramientas aunque no sean aplicables, lo que es un riesgo serio en produccion.
- La precision exacta de llamada (xLAM ETC) baja del 82,95% al 72,35% respecto al adaptador SFT previo, indicando un posible sobreajuste de la fase OPD.
- Solo soporta ingles; no se documentan capacidades multilingues.
- El limite de 640 tokens de prompt en evaluacion provoco que se omitieran 743 de los 3.289 ejemplos del test, lo que puede sesgar los resultados.
- Licencia no disponible: no se puede confirmar el uso comercial del adaptador; debe verificarse con el autor y con la licencia del base Qwen2.5-0.5B-Instruct.
- Riesgo de alucinacion inherente a un modelo de 0,5B, con MMLU de 38,53% y MATH-500 de 18,00%.
- Los benchmarks son agregados especificos del estudio, no directamente comparables con resultados publicos de otros modelos.
- El repositorio contiene solo el adaptador; requiere cargar el base Qwen2.5-0.5B-Instruct por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-opd2640-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft14000-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper: https://doi.org/10.21203/rs.3.rs-11540864/v1
