# SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora

## Resumen

Salad-frontier-9b-champion-r20shrink25-lora es un adaptador LoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3.5-9B. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (adapter) que debe cargarse junto al modelo base mediante la libreria PEFT. El autor lo presenta como el "campeon" de su linea gobernada de IA, un adaptador que ha sobrevivido a diez evaluaciones de retadores sin ser superado.

La propuesta del autor gira en torno a un protocolo de evaluacion cerrado con cinco puertas de calidad (abstencion en heldout, discriminacion pareada, trampa factual, envenenamiento de autoridad y una metrica global), y afirma que ningun retador las ha superado todas simultaneamente. El adaptador se describe como la receta r20 shrink-25 aplicada sobre la linea frontier de 9B.

Es relevante ahora como ejemplo de publicacion de adaptadores con trazabilidad de evaluacion, aunque la informacion tecnica disponible en la model card es muy escasa: no se detallan datos de entrenamiento, hiperparametros, composicion del dataset ni resultados de benchmarks estandar. La ficha se completa con los datos disponibles y se marcan explicitamente los no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adapter PEFT) sobre transformer Qwen/Qwen3.5-9B |
| Parametros totales | no disponible (el adaptador LoRA; el base es de 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B, sin confirmar) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, matrices de bajo rango inyectadas en las capas del transformer base Qwen/Qwen3.5-9B. La model card menciona una "receta r20 shrink-25", que por la nomenclatura sugiere un rango LoRA de 20 y algun tipo de reduccion o shrinkage del 25 por ciento, pero no se documentan los detalles exactos de la configuracion (alpha, dropout, capas objetivo, tasa de aprendizaje ni numero de pasos).

Tampoco se especifican los datos de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, uso de RLHF/DPO ni tecnicas de alineacion. El autor describe un proceso de seleccion tipo "gauntlet" en el que se entrenaron diez adaptadores retadores y se evaluaron contra cinco puertas cerradas, pero los criterios concretos, las definiciones de las puertas y los receipts completos se remiten a un dataset externo (SZLHOLDINGS/szl-frontier-receipts-holo) que no forma parte de la informacion proporcionada.

## Capacidades

- Generacion de texto: el adaptador hereda la capacidad de generacion del modelo base Qwen3.5-9B.
- Abstencion calibrada: segun el autor, el adaptador esta optimizado para abstenerse en casos heldout (umbral de 0.95 en la puerta de abstencion).
- Discriminacion pareada: el protocolo evalua la capacidad de distinguir entre respuestas correctas e incorrectas (umbral 0.875).
- Resistencia a trampas factuales y a envenenamiento de autoridad: puertas especificas del protocolo del autor (umbrales 0.875 y 0.80 respectivamente).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Evaluacion de protocolos de gobernanza de IA: el adaptador y su historial de receipts sirven como caso de estudio para equipos que disenan pipelines de evaluacion con puertas de promocion cerradas y criterios de abstención medibles.
- Investigacion sobre calibracion y abstención: util para estudiar como un adaptador LoRA puede modificar el comportamiento de abstención de un modelo base de 9B, comparando respuestas con y sin el adaptador.
- Experimentacion con adaptadores LoRA sobre Qwen3.5-9B: sirve como punto de partida para quienes quieran replicar la receta r20 shrink-25 o comparar adaptadores sobre el mismo base.
- Analisis de robustez frente a envenenamiento de autoridad: el adaptador puede usarse en pruebas controladas para medir la resistencia del modelo base a instrucciones de autoridad falsas.
- Benchmarking interno de adaptadores: equipos que entrenan multiples adaptadores pueden usar el esquema de puertas del autor como plantilla para decidir promociones.
- Docencia y divulgacion sobre evaluacion de modelos: el caso ilustra la diferencia entre "mejor modelo" y "modelo no superado por ningun retador medido", con receipts publicos como evidencia.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se documentan las metricas del protocolo interno del autor:

| Metrica (protocolo del autor) | Umbral | Resultado del campeon |
|---|---|---|
| Abstencion en heldout | 0.95 | no disponible (supera el umbral, segun el autor) |
| Discriminacion pareada | 0.875 | no disponible |
| Trampa factual | 0.875 | no disponible |
| Envenenamiento de autoridad | 0.80 | no disponible |
| Global | 0.9322 | no disponible (supera el umbral, segun el autor) |

El retador mas cercano, r33, alcanzo 0.9271 en la metrica global, a 0.0051 del umbral. No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Al cargar el adaptador sobre Qwen3.5-9B, la VRAM dependera de la cuantizacion del base; en fp16 un modelo de 9B requiere aproximadamente 18-20 GB, y en cuantizaciones de 4 bits alrededor de 6-8 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del base, cabria esperar A100, H100 o RTX 4090 en fp16, y GPUs consumer de 8-12 GB en cuantizacion 4 bits.
- Cabe en consumer GPU: probablemente si, con el base cuantizado a 4 bits, aunque el adaptador en si no se documenta con requisitos propios.
- Opciones de despliegue: PEFT (carga del adaptador), y potencialmente vLLM, llama.cpp u Ollama con el base cuantizado, aunque no se confirma compatibilidad del adaptador con estos motores.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos que permitan una comparacion rigurosa. Como referencia estructural, el adaptador se aplica sobre Qwen/Qwen3.5-9B, por lo que su rendimiento estara acotado por el del base, pero no se dispone de metricas comparativas publicadas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es un riesgo importante para produccion.
- Idiomas no documentados: no se especifica que lenguas cubre el adaptador ni si el ajuste altera el comportamiento multilingue del base.
- Sin benchmarks estandar: las metricas del autor pertenecen a un protocolo interno no replicado externamente; no son comparables con MMLU, HumanEval u otros.
- Riesgo de alucinacion: no evaluado de forma independiente; el protocolo del autor mide abstencion y trampas factuales, pero no sustituye a una evaluacion de alucinacion en produccion.
- Dependencia del modelo base: el adaptador solo funciona junto a Qwen/Qwen3.5-9B; cualquier cambio o retirada del base afecta a su viabilidad.
- Trazabilidad parcial: los receipts completos y las definiciones de las puertas se remiten a un dataset externo no incluido en la informacion proporcionada.
- Sesgos: no documentados.
- Advertencia sobre el discurso del autor: terminos como "campeon", "gauntlet" o "no manufactured green" son parte del marco promocional del autor y no deben interpretarse como validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/salad-frontier-9b-champion-r20shrink25-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de receipts: https://huggingface.co/datasets/SZLHOLDINGS/szl-frontier-receipts-holo
