# theden7/haqdaar-4b-v2

## Resumen

Haqdaar-4B v2 es un adaptador LoRA (PEFT) publicado por el usuario theden7 sobre el modelo base Qwen/Qwen3.5-4B. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero cuyo propósito, según la model card, es generar respuestas JSON precedidas de una reformulación de los hechos y una comprobación de cada "scheme" (esquema) antes de emitir la respuesta final. La versión v2 se entrenó específicamente con completions que reafirman los hechos y verifican cada esquema antes de producir el JSON.

El repositorio ocupa aproximadamente 0,1 GB, lo que confirma que contiene únicamente los pesos del adaptador y no el modelo completo. La licencia declarada es Apache 2.0 y la librería asociada es PEFT, con pesos en formato safetensors. El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la model card remite a la versión v1 para la documentación completa.

Su relevancia es limitada pero concreta: sirve como ejemplo de adaptador de bajo coste para forzar un patrón estructurado de razonamiento previo a la salida JSON en tareas de verificación de esquemas o reglas, reutilizando las capacidades del modelo base Qwen3.5-4B sin necesidad de reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (adaptador; el modelo base es de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA) acoplado al modelo base Qwen/Qwen3.5-4B. No se dispone de información sobre el rango del adaptador, los módulos objetivo, la tasa de aprendizaje ni el número de pasos de entrenamiento. La model card indica únicamente que la versión v2 se entrenó sobre completions que reformulan los hechos y comprueban cada esquema antes de la respuesta JSON, lo que sugiere un ajuste supervisado orientado a un formato de salida concreto.

No se documenta el conjunto de datos de entrenamiento, el número de tokens, la composición del dataset ni si se aplicó RLHF o DPO. Tampoco se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal. La arquitectura subyacente hereda la del modelo base Qwen3.5-4B, cuyas características detalladas no se incluyen en la información disponible.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-4B.
- Producción de respuestas en formato JSON tras una fase explícita de reformulación de hechos y comprobación de esquemas.
- Verificación estructurada de reglas o "schemes" antes de emitir la respuesta final.
- Capacidad de seguir un patrón de razonamiento intermedio seguido de salida estructurada.
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Validación de reglas de negocio con salida JSON: el adaptador está entrenado para reformular los hechos y comprobar cada esquema antes de emitir el JSON, lo que encaja en pipelines donde la respuesta debe ser parseable y auditable.
- Extracción estructurada de datos a partir de texto libre: el patrón de "hechos + comprobación + JSON" reduce errores de formato en tareas de extracción de entidades o campos.
- Asistentes de cumplimiento normativo: el modelo puede enumerar los requisitos aplicables, verificarlos uno a uno y devolver el resultado en JSON para integrarlo en sistemas de auditoría.
- Generación de respuestas verificables en sistemas de triaje: la fase de reformulación de hechos permite revisar la traza de razonamiento antes de consumir la salida final.
- Prototipado rápido sobre Qwen3.5-4B: al ser un adaptador de 0,1 GB, se puede cargar sobre el modelo base sin duplicar pesos, útil para experimentar con formatos de salida estructurada.
- Integración en flujos de evaluación de esquemas: el adaptador puede emplearse como componente de un pipeline que comprueba si una entrada cumple una serie de condiciones y devuelve el veredicto en JSON.
- Investigación sobre ajuste fino ligero: sirve como referencia de cómo un LoRA puede imponer un patrón de razonamiento previo a la salida estructurada sin reentrenar el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base Qwen3.5-4B requiere aproximadamente 8-10 GB en FP16/BF16 y en torno a 3-4 GB en cuantización de 4 bits, pero estos valores no están confirmados en la ficha del adaptador.
- GPU recomendadas: no disponible. El adaptador en sí ocupa 0,1 GB y se carga junto al modelo base.
- Compatibilidad con GPU de consumo: depende del modelo base; no confirmado en la información disponible.
- Opciones de despliegue: PEFT sobre el modelo base con bibliotecas compatibles (transformers + peft). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada adaptadores LoRA comparables sobre Qwen3.5-4B ni modelos de la misma categoría con datos verificables.

## Limitaciones y advertencias

- El repositorio contiene únicamente un adaptador PEFT; es imprescindible cargar el modelo base Qwen/Qwen3.5-4B para su uso.
- La model card remite a la versión v1 para la documentación completa, por lo que faltan detalles sobre entrenamiento, datos y evaluación.
- No hay información sobre sesgos, riesgo de alucinación ni comportamiento fuera del dominio de entrenamiento.
- No se documentan idiomas soportados ni longitud de contexto; el comportamiento multilingüe depende del modelo base.
- El adaptador está especializado en un patrón concreto (hechos + comprobación + JSON); su rendimiento en tareas generales puede degradarse respecto al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse que el modelo base Qwen3.5-4B tenga una licencia compatible.
- El modelo tiene 0 descargas y 0 likes, sin evidencia pública de uso en producción ni evaluaciones independientes.
- No se han publicado benchmarks que permitan comparar su rendimiento con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/theden7/haqdaar-4b-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión v1 (documentación completa): https://huggingface.co/theden7/haqdaar-4b
