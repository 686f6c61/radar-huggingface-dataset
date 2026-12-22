# Saltorious/qwen35-2b-harness-dispatcher

## Resumen

Qwen3.5-2B Harness Dispatcher (v5) es un paquete de despliegue publicado por el usuario Saltorious que combina el modelo base Qwen/Qwen3.5-2B en cuantizacion Q4_K_M (formato GGUF) con cuatro adaptadores LoRA especificos de tarea que `llama-server` carga de forma dinamica dentro del framework Harness. El objetivo declarado es actuar como "dispatcher" de un enjambre de agentes: enrutamiento de tareas, llamada a herramientas, evaluacion de turnos e informes, redaccion de resúmenes y generacion de respuestas conversacionales con una voz concreta.

El repo ocupa 1,5 GB e incluye el GGUF base congelado, los cuatro adaptadores (`route`, `judge`, `writer` y `voice`) y un checkpoint de referencia SFT previo al entrenamiento con GRPO. Es un artefacto muy especializado y de nicho (11 descargas, 0 likes en el momento de la consulta), orientado a quien ya opera un stack Harness con `llama-server` y necesita un modelo pequeno (2B) que haga de capa de coordinacion entre agentes.

Su relevancia es acotada: no es un modelo generalista, sino una configuracion de inferencia reproducible con licencia Apache 2.0 que demuestra el patron de "base congelada + LoRA intercambiables" para tareas de orquestacion en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3.5-2B); adaptadores LoRA sobre la base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el nombre indica 2B para el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (base); adaptadores LoRA en GGUF |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (base y adaptadores LoRA); incluye `reference/route-sft.gguf` como checkpoint de referencia |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5, congelado en cuantizacion Q4_K_M. Sobre esa base se anaden cuatro adaptadores LoRA en formato GGUF que `llama-server` carga dinamicamente segun la tarea:

- `loras/route.gguf`: enrutamiento de enjambre y tool calling, entrenado con SFT seguido de GRPO (Group Relative Policy Optimization).
- `loras/judge.gguf`: evaluador de turnos, informes y respuestas rechazadas.
- `loras/writer.gguf`: redaccion de briefs de hilo y resúmenes.
- `loras/voice.gguf`: formulacion de respuestas con tono de "buddy"/voz.
- `reference/route-sft.gguf`: checkpoint SFT previo a GRPO, solo como referencia.

No se proporcionan datos sobre el numero de tokens de entrenamiento, composicion del dataset, hiperparametros LoRA (rango, alpha) ni detalles del proceso de RLHF/DPO. La innovacion tecnica destacable es el propio patron de carga dinamica de LoRA en `llama-server` para conmutar comportamiento sin recargar el modelo base, lo que permite servir varias funciones de orquestacion desde un unico GGUF de 2B.

## Capacidades

- Generacion de texto conversacional en el rol de "dispatcher" de un enjambre de agentes.
- Enrutamiento de tareas y llamada a herramientas (tool calling / function calling) mediante el adaptador `route`.
- Evaluacion de turnos, informes y respuestas declinadas mediante el adaptador `judge`.
- Redaccion de briefs de hilo y resúmenes mediante el adaptador `writer`.
- Formulacion de respuestas con tono conversacional concreto mediante el adaptador `voice`.
- Razonamiento multi-paso orientado a la coordinacion de agentes (segun el proposito declarado del adaptador `route`).
- Capacidades multilingues: no disponibles / no documentadas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Orquestacion de enjambres de agentes: el adaptador `route` permite que el modelo decida a que agente o herramienta derivar cada subtarea, usando tool calling sobre la base Qwen3.5-2B con un coste de inferencia muy bajo (2B en Q4_K_M).
- Evaluacion automatica de turnos en pipelines conversacionales: el adaptador `judge` puede puntuar respuestas, detectar declinaciones y generar informes de calidad sin salir del mismo `llama-server`.
- Generacion de resúmenes de hilos largos: el adaptador `writer` produce briefs y resúmenes de conversaciones multi-turno, util en sistemas de soporte o moderacion.
- Capa de voz para asistentes: el adaptador `voice` da un tono consistente a las respuestas de un asistente o "buddy", manteniendo el resto del stack en la misma instancia.
- Prototipado de agentes en hardware modesto: al ser un 2B cuantizado a Q4_K_M, cabe en GPUs de consumo y permite iterar sobre logica de enrutamiento sin infraestructura grande.
- Reproducibilidad de experimentos SFT + GRPO: el repo incluye el checkpoint `reference/route-sft.gguf` previo a GRPO, lo que facilita comparar el efecto del entrenamiento por refuerzo frente al SFT puro.
- Servidor unico multi-rol: cargando los cuatro LoRA en `llama-server` se pueden conmutar funciones de dispatcher, juez, redactor y voz sin levantar varios modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; el repo ocupa 1,5 GB en disco (base Q4_K_M + LoRA + checkpoint de referencia). Un 2B en Q4_K_M suele requerir del orden de 1,5-2,5 GB de VRAM para inferencia, pero es una estimacion no confirmada por el autor.
- GPU recomendadas: no disponibles. Por tamano, el modelo es apto para GPUs de consumo; no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 2B en Q4_K_M, aunque el autor no lo documenta.
- Opciones de despliegue: `llama-server` (requerido para la carga dinamica de LoRA descrita en la model card); no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de benchmarks ni de modelos comparables en la informacion disponible. Como referencia estructural, el modelo base es Qwen/Qwen3.5-2B, pero no se dispone de cifras para comparar rendimiento, contexto o licencia frente a alternativas.

## Limitaciones y advertencias

- Es un artefacto de nicho con muy poca traccion (11 descargas, 0 likes); no hay validacion externa ni benchmarks publicados.
- La model card no documenta idiomas soportados, longitud de contexto, hiperparametros LoRA ni composicion del dataset de entrenamiento.
- El recuento de parametros del repo no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Depende de `llama-server` y del framework Harness para la carga dinamica de LoRA; fuera de ese stack las capacidades descritas no estan garantizadas.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados por el autor.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no se indican restricciones adicionales en la informacion disponible.
- El modelo base Qwen3.5-2B tiene sus propias limitaciones de capacidad (2B parametros) que se heredan en todas las tareas del dispatcher.

## Enlaces

- Hugging Face: https://huggingface.co/Saltorious/qwen35-2b-harness-dispatcher
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
