# wbbing/RJA-Qwen3-4B

## Resumen

RJA-Qwen3-4B es un modelo de lenguaje de 4.411.424.256 parametros derivado de Qwen3-4B mediante ajuste fino con el metodo RJA (Reason-Judge-Act), desarrollado por el autor wbbing junto con el equipo del paper "Safety Is Discernment, Not Refusal: Teaching Large Reasoning Models to Judge Before They Act" (ICLR 2027). El modelo aborda el problema del exceso de rechazo (over-refusal) en modelos de razonamiento: en lugar de rechazar sistematicamente cualquier peticion potencialmente sensible, aprende a discernir y juzgar antes de actuar.

La propuesta es relevante porque los modelos de razonamiento actuales suelen aplicar politicas de seguridad demasiado conservadoras que degradan la utilidad en casos legitimos. RJA entrena al modelo con pares de prompts daninos y benignos para que distinga entre ambos y solo rechace lo que realmente debe rechazar. El modelo conserva la arquitectura y el contexto de Qwen3-4B, mantiene la licencia Apache 2.0 y esta orientado a investigacion en seguridad y alineacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer denso de aproximadamente 4.400 millones de parametros, y se ajusta con el metodo RJA sobre dos conjuntos de datos: RJA-star-harmful-1k (1.000 prompts daninos extraidos de STAR-41K, 125 por categoria de riesgo) y RJA-star-benign-1k (882 contrapartidas benignas de 882 de esos prompts daninos). Existe ademas un conjunto de control no emparejado, RJA-star-harmful-1k-unpaired, con otros 1.000 prompts daninos de STAR-41K.

El enfoque RJA entrena al modelo para juzgar antes de actuar, de modo que aprenda a diferenciar peticiones legitimas de peticiones daninas en lugar de aplicar un rechazo indiscriminado. Los tags del modelo indican uso de aprendizaje por refuerzo (reinforcement-learning) y razonamiento; no se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni detalles de RLHF/DPO. La evaluacion se realizo con temperatura 0.6, top-p 0.95, top-k 20 y penalizacion de repeticion 1.2, con thinking habilitado y sin system prompt; el archivo `generation_config.json` no fija parametros de muestreo, por lo que deben pasarse explicitamente.

## Capacidades

- Generacion de texto y razonamiento en ingles con modo thinking habilitado.
- Discernimiento de seguridad: distingue peticiones daninas de benignas y reduce el exceso de rechazo.
- Razonamiento multi-paso orientado a juzgar antes de actuar.
- Conversacion multi-turno (tag conversational).
- Capacidades de generacion de codigo y matematicas heredadas de Qwen3-4B, aunque no se documentan resultados especificos en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Capacidades multilingues: limitadas al ingles segun el campo `language`.

## Casos de uso

- Investigacion en alineacion y seguridad: el modelo sirve como referencia para estudiar como reducir el over-refusal en modelos de razonamiento, comparando su tasa de rechazo en prompts benignos frente a Qwen3-4B base.
- Evaluacion de politicas de moderacion: permite analizar la frontera entre rechazo legitimo y falso positivo en un modelo de 4B, con pares danino/benigno ya publicados.
- Sistemas de asistencia conversacional con requisitos de seguridad: al reducir rechazos innecesarios, mejora la utilidad en consultas sensibles pero legitimas (salud, legal, seguridad).
- Generacion de datos de entrenamiento para seguridad: el modelo puede etiquetar o filtrar prompts como daninos o benignos en pipelines de curacion de datasets.
- Despliegue en entornos con recursos limitados: con 4.4B de parametros y licencia Apache 2.0, es viable en GPU consumer para prototipos de investigacion.
- Base para ajuste fino adicional: al partir de Qwen3-4B y mantener la licencia permisiva, puede reentrenarse para dominios concretos con politicas de seguridad propias.
- Evaluacion comparativa de metodos de RL para seguridad: sirve como uno de los cinco modelos publicados en la coleccion RJA (junto a variantes de 1.5B, 1.7B, 7B y 8B).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al repositorio de GitHub del proyecto para consultar la evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; como referencia, un modelo denso de 4.4B en FP16 requiere aproximadamente 9 GB de VRAM solo para pesos, y el repo ocupa 8.8 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU consumer: no confirmada en la informacion disponible; por tamano, es plausible en GPUs con 12-16 GB o mas en cuantizacion, pero no se documenta.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). Otras opciones como vLLM, llama.cpp u Ollama no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RJA-Qwen3-4B | 4.4B | no disponible | Seguridad y reduccion de over-refusal | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | ~4.4B | no disponible | Modelo general de razonamiento | Apache 2.0 | Hugging Face |
| RJA-Qwen3-1.7B | 1.7B | no disponible | Misma metodologia RJA | Apache 2.0 | Hugging Face |
| RJA-R1-Distill-Qwen-7B | 7B | no disponible | Misma metodologia RJA sobre R1-Distill | no disponible | Hugging Face |

El modelo se distingue de Qwen3-4B por el ajuste con RJA orientado a seguridad; frente a las otras variantes RJA, cambia el modelo base y el tamano.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no documentado; al ser un modelo de razonamiento de 4B, el riesgo existe pero no se cuantifica.
- Limitaciones de idioma: solo ingles declarado.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero los pesos son una version modificada de Qwen3-4B; conviene revisar el archivo LICENSE.
- Caveats de produccion: el `generation_config.json` no fija parametros de muestreo; deben pasarse explicitamente (temperatura 0.6, top-p 0.95, top-k 20, penalizacion de repeticion 1.2) para reproducir la evaluacion.
- El modelo esta orientado a investigacion en seguridad; su comportamiento en dominios no evaluados no esta garantizado.
- Descargas y likes registrados en el Hub: 0 en el momento de la consulta, lo que indica adopcion incipiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wbbing/RJA-Qwen3-4B
- Paper (ICLR 2027): https://openreview.net/forum?id=PJ3ZdImcJM
- Coleccion RJA Data & Models: https://huggingface.co/collections/wbbing/rja-6b2547937a379791698f67b9
- Codigo en GitHub: https://github.com/JunyiShu/RJA
- Dataset RJA-star-harmful-1k: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k
- Dataset RJA-star-benign-1k: https://huggingface.co/datasets/wbbing/RJA-star-benign-1k
- Dataset RJA-star-harmful-1k-unpaired: https://huggingface.co/datasets/wbbing/RJA-star-harmful-1k-unpaired
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Variante RJA-Qwen3-1.7B: https://huggingface.co/wbbing/RJA-Qwen3-1.7B
- Variante RJA-R1-Distill-Qwen-1.5B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-1.5B
- Variante RJA-R1-Distill-Qwen-7B: https://huggingface.co/wbbing/RJA-R1-Distill-Qwen-7B
- Variante Llama-RJA-R1-Distill-8B: https://huggingface.co/wbbing/Llama-RJA-R1-Distill-8B
