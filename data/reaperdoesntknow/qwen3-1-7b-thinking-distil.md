# reaperdoesntknow/Qwen3-1.7B-Thinking-Distil

## Resumen

Qwen3-1.7B-Thinking-Distil es un modelo de lenguaje de 1.700 millones de parametros derivado de Qwen3-1.7B, destilado mediante SFT supervisado a partir del profesor Qwen3-30B-A3B-Thinking. Lo desarrolla reaperdoesntknow (Convergent Intelligence LLC, Research Division) y su proposito es capturar los patrones de deliberacion extendida del profesor, es decir, cadenas de razonamiento largas que incluyen backtracking y reevaluacion, y comprimirlos en un estudiante de 1,7B.

La arquitectura es Qwen3ForCausalLM, con 2.031.739.904 parametros de pesos, 28 capas, 2048 de dimension oculta, atencion GQA con 16 cabezas de consulta y 8 de clave-valor, y una ventana de contexto maxima de 40.960 tokens. El entrenamiento se realizo con TRL SFTTrainer en BF16 sobre NVIDIA H100, con una longitud maxima de secuencia de 4096 tokens.

Es relevante para despliegues en el borde y en hardware consumer, ya que ofrece comportamiento de razonamiento deliberativo propio de un modelo mucho mayor con una huella de memoria compatible con GPU de gama media. El modelo base usado para el finetuning es reaperdoesntknow/Disctil-Qwen3-1.7B y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, atencion GQA) |
| Parametros totales | 2.031.739.904 (≈2,03B; el autor indica 1,7B efectivos) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (posicion maxima); entrenado con max seq de 4096 |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el repo usa BF16 y safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

Specs adicionales de arquitectura: hidden size 2048, 28 capas, 16 cabezas de consulta / 8 de clave-valor (GQA), intermediate size 6144, head dimension 128, vocabulario 151.936, activacion SiLU, precision BF16.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, con atencion de grupo de consultas (GQA) que reduce el coste de memoria del KV cache. El proceso de destilacion parte del profesor Qwen3-30B-A3B-Thinking, variante de tipo Mixture-of-Experts que genera cadenas de razonamiento extensas antes de responder. El estudiante es Qwen3-1.7B, y el ajuste se realiza mediante SFT directo con TRL (SFTTrainer), no mediante destilacion a nivel de logits.

El dataset principal es longwriter-6k, con muestras de generacion larga que preservan las trazas de razonamiento extendidas del profesor. La model card tambien lista 0xZee/dataset-CoT-Differential-Equations-636 y 0xZee/dataset-CoT-Linear-Algebra-667 como datasets asociados. La longitud maxima de secuencia en entrenamiento es de 4096 tokens y el hardware utilizado son NVIDIA H100. Segun el autor, la senal esta en la estructura de la generacion (como el profesor aborda, reconsidera y resuelve) mas que en las probabilidades del token final. No se reportan datos sobre composicion del dataset, numero total de tokens de entrenamiento ni etapas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y de formato largo (hasta 2048 tokens recomendados en generacion).
- Razonamiento extendido con cadenas de pensamiento largas, incluyendo backtracking y reevaluacion de hipotesis heredados del profesor Thinking.
- Razonamiento matematico, apoyado en los datasets de CoT de ecuaciones diferenciales y algebra lineal incluidos en el entrenamiento.
- Codigo y generacion estructurada en el contexto de tareas de razonamiento (el autor lo situa frente a la variante Coder, que prioriza descomposicion jerarquica).
- Razonamiento multi-paso aplicado a preguntas tecnicas y cientificas.
- Capacidad multilingue: no disponible (los metadatos del Hub no listan idiomas y la model card no lo detalla).
- Soporte de tool calling, function calling y agentes: no se documenta explicitamente en la informacion disponible.
- Vision y audio: no soportados (modelo de texto unicamente).
- Las etiquetas think del profesor Thinking se reproducen mediante SFT; el autor recomienda dejar que el modelo razone antes de responder.
- Compatible con endpoints de text-generation-inference y con el formato de chat de Qwen3.

## Casos de uso

- Razonamiento tecnico asistido en el borde: el modelo cabe en GPUs consumer y puede ejecutar consultas de fisica, algebra lineal y ecuaciones diferenciales con cadenas de razonamiento largas, util en entornos sin conectividad o con requisitos de privacidad.
- Tutor o asistente educativo de matematicas: dado su entrenamiento con CoT de algebra lineal y ecuaciones diferenciales, puede generar explicaciones paso a paso para ejercicios universitarios y justificar cada transformacion.
- Generacion de documentacion tecnica extensa: su contexto de 40.960 tokens permite procesar ficheros de codigo o especificaciones largas y redactar resumenes o guias manteniendo la coherencia entre secciones.
- Agente local de analisis de incidencias: puede desplegarse en un portatil con GPU para razonar sobre logs y trazas de error, proponer hipotesis de causa raiz y descartarlas de forma explicita.
- Prototipado rapido de razonadores en investigacion: su tamano permite ejecutar experimentos de evaluacion de cadena de pensamiento en H100 con coste contenido y comparar contra modelos mas grandes.
- Chat conversacional multirronda con contexto largo: el formato de chat Qwen3 y la ventana amplia lo hacen adecuado para asistentes tecnicos que mantienen conversaciones extensas sobre un repositorio o una especificacion.
- Pipeline de generacion de preguntas y soluciones con justificacion: para crear datasets sinteticos de razonamiento matematico con trazas completas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni evaluaciones comparativas; tampoco se documentan metricas de latencia o throughput.

## Requisitos de hardware

- Inferencia en BF16: los pesos son de ≈2,03B parametros (8,1 GB de repo, 4,06 GB en BF16 puros), por lo que se estima un consumo de VRAM de algo mas de 4 GB solo para pesos, mas el KV cache; con una ventana de 4096 tokens el KV cache es moderado gracias al GQA (8 cabezas KV).
- En cuantizacion de 8 bits se estiman ≈2-3 GB de pesos; en 4 bits, ≈1-2 GB. Estas cifras son estimaciones a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: el entrenamiento se realizo en NVIDIA H100; para inferencia es suficiente una RTX 3060 12 GB, RTX 4070, RTX 4090 o GPUs de datacenter como A100.
- Cabe en GPU consumer de 8 GB o superiores en cuantizacion 8 bits o 4 bits; en BF16 cabe con holgura en 8 GB para contextos moderados.
- Opciones de despliegue: transformers (libreria declarada en el Hub), text-generation-inference (tag endpoints_compatible). No hay confirmacion de pesos GGUF en el repositorio; para llama.cpp u Ollama seria necesario convertir los safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Thinking-Distil | ≈2,03B (1,7B efectivos) | 40.960 | SFT sobre trazas de Qwen3-30B-A3B-Thinking | Apache 2.0 | Hugging Face, 2723 descargas |
| Qwen3-1.7B base | ≈1,7B | 40.960 | Modelo base oficial Qwen | Apache 2.0 | Hugging Face |
| TopologicalQwen | ≈1,7B | No disponible | Pipeline TKD completo con descomposicion BV y formato DualMind | No disponible | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT | ≈1,7B | No disponible | Destilacion del profesor Coder, descomposicion jerarquica | No disponible | Hugging Face |
| DiStil-Qwen3-1.7B-uncensored | ≈1,7B | No disponible | Destilacion informada por DISC sin censura | No disponible | Hugging Face |

El modelo se posiciona como la variante de razonamiento extendido de la coleccion DistilQwen del mismo autor; el autor describe estas variantes como complementarias (razonamiento extendido frente a precision estructural o descomposicion jerarquica). Los datos de rendimiento comparativo no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: es un modelo de 1,7B efectivos; la destilacion no elimina errores de hechos y el autor recomienda repetir penalizacion de 1,1-1,2 para evitar bucles de razonamiento en generaciones largas.
- El entrenamiento se realizo con longitud maxima de 4096 tokens, por debajo de la ventana de 40.960 tokens de la arquitectura; el comportamiento fuera de ese rango de entrenamiento no esta validado.
- La composicion del dataset longwriter-6k no se detalla, por lo que no se puede evaluar sesgo de dominio ni cobertura tematica.
- Idiomas soportados no documentados: no hay garantia de rendimiento en castellano ni en otros idiomas distintos del ingles.
- No esta documentado el soporte de tool calling ni de agentes, aunque la arquitectura Qwen3 subyacente lo permita en otros modelos de la familia.
- Licencia Apache 2.0: permite uso comercial con atribucion y aviso de licencia; conviene verificar que los datasets derivados (longwriter-6k, datasets de 0xZee) no impongan condiciones adicionales.
- Las cifras de cuantizacion y VRAM incluidas en esta ficha son estimaciones derivadas del numero de parametros, no datos publicados.
- El modelo base del finetuning indicado en los metadatos es reaperdoesntknow/Disctil-Qwen3-1.7B, distinto de Qwen3-1.7B directo; el linaje completo de refinamientos no esta documentado en detalle.
- Al ser un modelo pequeno destilado, puede presentar respuestas mas fragiles que su profesor en tareas de alta dificultad y fuera del dominio cubierto por los datasets de razonamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo base del finetuning: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- TopologicalQwen: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- DiStil-Qwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- DistilQwen3-1.7B-uncensored: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Dataset longwriter-6k: https://huggingface.co/datasets/longwriter-6k
- Dataset CoT de ecuaciones diferenciales: https://huggingface.co/datasets/0xZee/dataset-CoT-Differential-Equations-636
- Dataset CoT de algebra lineal: https://huggingface.co/datasets/0xZee/dataset-CoT-Linear-Algebra-667
