# zzzmahesh/Qwen3.5-0.8B-WSP-Bank8-v2

## Resumen

Qwen3.5-0.8B-WSP-Bank8-v2 es un checkpoint derivado de Qwen/Qwen3.5-0.8B creado por el usuario zzzmahesh mediante tecnicas de weight-space programming (edicion de pesos en espacio de pesos). No es un fine-tuning convencional: el autor sustituye una matriz de salida interna de una capa feed-forward tras una calibracion supervisada sin gradientes, manteniendo el resto del modelo base intacto. El resultado es un especialista en una tarea muy concreta: clasificar tickets de soporte bancario en ocho etiquetas (activate, age, delivery, exchange, lost, pin, refund, duplicate) en un formato de completado de siguiente token.

El modelo tiene 873.438.784 parametros (aproximadamente 0,87 mil millones) y un tamano de repositorio de 1,8 GB en formato safetensors. Su relevancia es fundamentalmente metodologica: demuestra que una edicion puntual de pesos puede alterar drasticamente el comportamiento en una tarea acotada (la precision de etiquetado en Banking77 pasa de 41/320 a 300/320) sin reentrenar el modelo completo. Sin embargo, el propio autor advierte que el efecto es fragil ante cambios de prompt y que no implica mejora general en otras capacidades.

La ficha se basa exclusivamente en los metadatos de Hugging Face y la model card proporcionada; muchos datos habituales (contexto, cuantizaciones, benchmarks generales) no estan disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (detalles internos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor indica cargar en precision original) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B (commit pinneado 2fc06364715b967f1860aea9cf38778875588b17) y aplica una modificacion supervisada de pesos: se reemplaza una matriz de salida interna de una capa feed-forward tras una calibracion de puntuaciones supervisada y sin gradientes. La matriz de reemplazo esta vinculada a la base pinneada y el shard safetensors coincide con el digest almacenado de la prueba original. No se requiere codigo remoto ni hooks de inferencia adicionales; basta cargar con Transformers en la precision original y en modo de evaluacion.

No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es el propio enfoque de weight-space programming: editar una unica matriz para especializar el comportamiento de siguiente token en una tarea de clasificacion, lo que reduce coste computacional frente a un fine-tuning completo. Los cambios y checksums de tensores se documentan en el archivo wsp.json del repositorio.

## Capacidades

- Generacion de texto en formato de completado de siguiente token (next-token specialist).
- Clasificacion de tickets de soporte bancario en ocho intents: activate, age, delivery, exchange, lost, pin, refund, duplicate.
- Especializacion en el formato exacto de prompt descrito en la model card para la tarea Banking77 de ocho clases.
- Capacidad multilingue: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision u otras modalidades: aunque los tags incluyen image-text-to-text, la model card describe el modelo como especialista en siguiente token de texto; no se documentan capacidades de vision.
- El modelo no genera ni evalua soluciones completas de Python, segun el propio autor.

## Casos de uso

- Clasificacion de tickets de atencion al cliente bancaria: el modelo puede etiquetar tickets en una de ocho categorias usando el formato de prompt exacto documentado, con una precision reportada de 300/320 en el conjunto de prueba local. Es adecuado porque la edicion de pesos se calibro especificamente para esa tarea.
- Enrutamiento de solicitudes en un sistema de soporte: usar la etiqueta generada como primer token para dirigir el ticket al equipo correspondiente (tarjetas perdidas, PIN, reembolsos, etc.).
- Investigacion sobre edicion de modelos: sirve como caso de estudio reproducible de weight-space programming, con checksums y resultados por caso en comparison.json.
- Evaluacion de robustez ante cambios de prompt: util para medir hasta que punto una especializacion por edicion de pesos se degrada al variar el formato de entrada.
- Prototipado de pipelines de clasificacion ligera: con menos de mil millones de parametros, puede ejecutarse en hardware modesto para experimentos de etiquetado.
- Comparacion metodologica frente a fine-tuning completo: permite contrastar coste y efecto de una edicion puntual frente a un entrenamiento supervisado tradicional en la misma tarea.
- Analisis de seguridad y limites de especializacion: util para estudiar cuando una mejora localizada en una tarea no se traslada a capacidades generales.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de la comparacion local del autor en la tarea Banking77 de ocho clases y en la tarea de nombrado de funciones del checkpoint anterior:

| Metrica | Base | WSP anterior | Este checkpoint | Ganancias / perdidas vs anterior |
|---|---:|---:|---:|---:|
| Bank8 token | 41/320 | 41/320 | 300/320 | 260 / 1 |
| Secuencia exacta de tokens incluyendo parentesis de apertura | 0/32 | 0/32 | 0/32 | 0 / 0 |
| Nombre de funcion decodificado mas parentesis de apertura | 15/32 | 32/32 | 16/32 | 0 / 16 |

El autor advierte que estas comparaciones son mediciones locales de investigacion bajo reglas de puntuacion declaradas y no establecen habilidad general de programacion, fiabilidad financiera ni preservacion en otras cargas de trabajo. No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 873 millones de parametros en precision original (probablemente 16 bits) el peso ronda los 1,7-1,8 GB, por lo que cabria en GPUs consumer con 4 GB o mas, aunque el dato exacto de precision no esta confirmado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repositorio (1,8 GB), pero no hay confirmacion del autor.
- Opciones de despliegue: Transformers (metodo indicado por el autor, en precision original y modo evaluacion); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-WSP-Bank8-v2 (este) | 873.438.784 | no disponible | Bank8: 300/320 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | no disponible en la ficha | no disponible | Bank8: 41/320 | Apache 2.0 (segun el modelo base) | Hugging Face |
| Qwen3.5-0.8B-weight-edited (WSP anterior) | no disponible | no disponible | Bank8: 41/320; nombrado: 32/32 | Apache 2.0 | Hugging Face |

La comparativa se limita a los tres checkpoints mencionados en la model card; no se dispone de datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- El efecto de la edicion de pesos es fragil: el autor indica que los cambios de prompt pueden eliminar gran parte de la mejora.
- El modelo es un especialista de siguiente token y no genera ni evalua soluciones completas de Python.
- Las metricas son mediciones locales de investigacion y no establecen habilidad general de programacion ni fiabilidad financiera.
- Riesgo de alucinacion: no se documenta, pero al ser un modelo de 0,8B especializado en una tarea acotada, no debe usarse fuera de su formato previsto sin validacion.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la modificacion independiente no implica el respaldo de los autores originales de Qwen.
- Los ejemplos de Banking77 se adaptaron de PolyAI Banking77 (Casanueva et al., 2020) bajo CC BY 4.0, con filtrado de clases, eliminacion de duplicados, seleccion de subconjunto y etiquetas cortas.
- El autor recomienda conservar el checkpoint original para rollback y probar con entradas propias antes de desplegar.
- No se automatizan decisiones sobre clientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-WSP-Bank8-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Checkpoint WSP anterior: https://huggingface.co/zzzmahesh/Qwen3.5-0.8B-weight-edited/tree/e347b276ba31cdd67e6f29bcb1413ed9dbc678ec
- Dataset PolyAI Banking77: https://huggingface.co/datasets/PolyAI/banking77
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Archivos wsp.json y comparison.json: disponibles en el repositorio del modelo en Hugging Face.
