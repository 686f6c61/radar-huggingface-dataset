# YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-Profile-Step80

## Resumen

NonCorp-Qwen3.5-4B-GRPO-Profile-Step80 es un checkpoint de ajuste fino del modelo Qwen3.5-4B de Qwen, desarrollado por YuyangZhao, orientado a la negociacion automatizada en entornos simulados. El modelo se entreno mediante GRPO (Group Relative Policy Optimization) contra un vendedor fijo basado en Qwen3.5-27B, con 64 escenarios y 8 negociaciones completas por paso, una tasa de aprendizaje de 1e-6 y sin termino KL. Este checkpoint corresponde al paso 80 del optimizador.

La peculiaridad del modelo es que durante el entrenamiento cada llamada del comprador incluia un "perfil del oponente" que proporciona el coste real del vendedor, la descripcion de su persona y estadisticas historicas de como respondieron vendedores de la misma categoria a ofertas previas (frecuencia de contraofertas, aceptaciones, abandonos y donde cayeron las contraofertas). El modelo puede evaluarse con o sin ese perfil, pero los resultados con perfil no son comparables con compradores que no lo ven.

Es relevante como caso de estudio de aprendizaje por refuerzo aplicado a negociacion multi-turno con modelado de oponente, aunque su uso esta restringido a investigacion en negociacion simulada. El checkpoint incluye tokenizador y plantilla de chat, pero no el estado del optimizador ni los logs de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base Qwen3.5-4B |
| Parametros totales | 5.174.964.736 (~5,17 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 10,4 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer multimodal de tipo image-text-to-text, y se ajusta mediante GRPO en un entorno de negociacion comprador-vendedor. El entrenamiento se realizo contra un vendedor fijo Qwen3.5-27B, con 64 escenarios por paso y 8 negociaciones completas en cada uno, tasa de aprendizaje de 1e-6 y sin termino KL de penalizacion. El checkpoint publicado corresponde al paso 80 del optimizador.

La innovacion tecnica principal es la inyeccion de un perfil del oponente en cada llamada del comprador, situado entre el objetivo del comprador y las reglas de la negociacion. Ese perfil incluye el coste real del vendedor, la descripcion de su persona y estadisticas agregadas de respuestas de vendedores de la misma categoria en partidas de un comprador no entrenado sobre items de entrenamiento (frecuencia de contraofertas, aceptaciones, abandonos y posicion de las contraofertas). Cabe senalar que esta ejecucion es anterior al limite duro de presupuesto que se aplico a compradores posteriores de NonCorp: durante el entrenamiento se permitia cerrar un acuerdo por encima del presupuesto del comprador, puntuandolo con recompensa negativa.

## Capacidades

- Generacion de texto y razonamiento en el contexto de negociacion multi-turno.
- Negociacion simulada comprador-vendedor con formato de acciones JSON.
- Modelado de oponente a partir de un perfil inyectado en el prompt (coste real, persona y estadisticas historicas).
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no se documenta su uso en la tarea de negociacion.
- Soporte de modo "thinking" del modelo base, si bien la evaluacion original recomienda desactivarlo.
- No se documenta soporte de tool calling, function calling ni uso como agente general fuera del entorno de negociacion.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en negociacion automatizada: el modelo sirve como comprador de referencia en entornos simulados frente a vendedores LLM, permitiendo estudiar el efecto del modelado de oponente en el resultado de la negociacion.
- Evaluacion de politicas de RL: al ser un checkpoint intermedio (paso 80) de una ejecucion GRPO, es util para analizar la curva de aprendizaje y comparar con checkpoints posteriores o con compradores sin perfil de oponente.
- Estudio de mecanismos de perfil de oponente: permite medir cuanto mejora el resultado del comprador cuando dispone de informacion sobre el coste y la persona del vendedor, y cuanto empeora cuando esa informacion no esta disponible.
- Analisis de fallos por ausencia de limite de presupuesto: al entrenarse sin limite duro de presupuesto, el modelo es un caso de estudio de como penalizar acuerdos fuera de presupuesto mediante recompensa negativa frente a restricciones duras.
- Generacion de datos sinteticos de negociacion: las trayectorias del modelo pueden usarse para construir datasets de dialogo de negociacion con anotaciones de acciones JSON.
- Comparacion de estrategias de comprador: sirve como linea base frente a compradores entrenados con otros algoritmos o con distintos formatos de observacion del oponente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con ~5,17 mil millones de parametros, en FP16 se situaria en torno a 10-11 GB de pesos, y en cuantizacion de 8 bits o 4 bits aproximadamente 5-6 GB y 3-4 GB respectivamente (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; por tamano de pesos seria viable en GPUs de consumo con 12 GB o mas en cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: el repo usa la libreria transformers y esta marcado como compatible con endpoints; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de modelos comparables documentados en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen3.5-4B (mismo tamano y licencia Apache 2.0) y se entrena contra Qwen3.5-27B como vendedor, pero no hay metricas publicadas que permitan una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NonCorp-Qwen3.5-4B-GRPO-Profile-Step80 | ~5,17 B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | ~4 B (segun nombre) | no disponible | no disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.5-27B (vendedor en entrenamiento) | ~27 B (segun nombre) | no disponible | no disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Los resultados obtenidos con el perfil del oponente no son comparables con los de compradores que no ven ese perfil, porque el modelo conoce el coste real del vendedor.
- El entrenamiento es anterior al limite duro de presupuesto: el modelo puede cerrar acuerdos por encima del presupuesto del comprador, penalizados solo con recompensa negativa.
- Uso previsto exclusivamente para investigacion en negociacion simulada; no se documenta su idoneidad para produccion.
- La evaluacion original requiere el prompt de comprador de NonCorp, el formato de acciones JSON y el modo "thinking" desactivado; fuera de ese protocolo el comportamiento no esta caracterizado.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto en la informacion disponible.
- El checkpoint no incluye estado del optimizador ni logs de entrenamiento, lo que limita la reproducibilidad completa del proceso.
- Licencia Apache 2.0: permite uso comercial segun los terminos de la licencia, pero el autor restringe el proposito a investigacion en negociacion simulada.

## Enlaces

- Hugging Face: https://huggingface.co/YuyangZhao/NonCorp-Qwen3.5-4B-GRPO-Profile-Step80
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
