# rkazants/Qwen3.5-122B-A10B-ov-bf16

## Resumen

Qwen3.5-122B-A10B-ov-bf16 es una conversión al formato OpenVINO en precisión bf16 del modelo Qwen3.5-122B-A10B, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. Esta versión concreta ha sido publicada por el usuario rkazants en Hugging Face y su único propósito aparente es facilitar la inferencia optimizada sobre hardware Intel mediante el runtime OpenVINO, no introducir ninguna modificación en los pesos ni en el comportamiento del modelo original.

El nombre del repositorio indica 122 mil millones de parámetros totales y 10 mil millones de parámetros activos por token, lo que sitúa al modelo en la categoría de MoE de gran escala con activación dispersa. El tamaño del repositorio (250,3 GB) es coherente con un almacenamiento en bf16 de los pesos completos. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es doble: por un lado documenta un modelo de la familia Qwen 3.5, y por otro ilustra el flujo de conversión a OpenVINO para despliegue en CPU y aceleradores Intel. Cabe señalar que la model card publicada no contiene más metadatos que la línea de licencia, por lo que numerosos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; tag `qwen3_5_moe` |
| Parametros totales | 122B (según nomenclatura del repo) |
| Parametros activos | 10B (según nomenclatura del repo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (esta conversión); no se documentan otras en el repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO IR (precisión bf16); no se incluyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

La información disponible confirma únicamente que se trata de un modelo MoE de la familia Qwen 3.5, con 122B parámetros totales y 10B activos. No se dispone de detalles sobre el número de expertos, la política de enrutamiento, la composición del dataset de entrenamiento, el número de tokens vistos ni las etapas de alineación (RLHF, DPO u otras). Tampoco se documentan innovaciones específicas como decodificación especulativa o mecanismos de atención alternativa.

Lo que sí es seguro es que esta publicación no es un modelo entrenado desde cero, sino una conversión de pesos a OpenVINO IR en bf16 realizada por rkazants. Por tanto, las características de entrenamiento son las del Qwen3.5-122B-A10B original, cuya model card no forma parte de la información proporcionada y debería consultarse en el repositorio oficial de Qwen.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen3.5-122B-A10B.
- Capacidad de código y matemáticas: esperable en la familia Qwen, aunque no verificable con los datos disponibles.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el campo de idiomas del repo está vacío.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Inferencia optimizada en hardware Intel gracias a la conversión OpenVINO.

## Casos de uso

- Despliegue en servidores con CPU Intel Xeon: la conversión a OpenVINO IR permite ejecutar el modelo con el runtime de Intel, aprovechando instrucciones vectoriales y AMX en generaciones recientes de Xeon sin necesidad de GPU.
- Inferencia en estaciones de trabajo con GPU Intel Arc: OpenVINO soporta aceleración por GPU Arc, lo que convierte este repo en una vía para probar un MoE de 122B en hardware Intel de gama profesional.
- Evaluación comparativa de backends: útil para medir el rendimiento de OpenVINO frente a vLLM o llama.cpp sobre el mismo modelo base en tareas de generación y razonamiento.
- Prototipado de asistentes conversacionales de contexto largo: si el modelo base conserva la ventana de contexto de la familia Qwen 3.5, podría emplearse en atención al cliente multi-turno, aunque la longitud exacta no está documentada aquí.
- Generación de código en pipelines internos: la activación de solo 10B parámetros por token reduce el coste computacional frente a un modelo denso de tamaño comparable, lo que facilita su integración en herramientas de autocompletado o revisión.
- Investigación sobre eficiencia de MoE: el par 122B/10B permite estudiar el equilibrio entre calidad y coste de inferencia en entornos con recursos limitados.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita el uso comercial sin las restricciones de otras licencias de modelos abiertos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos en bf16 ocupan aproximadamente 250 GB, por lo que la inferencia requiere al menos esa cantidad de memoria combinada entre RAM y VRAM, más overhead del runtime.
- GPU recomendadas: no hay datos específicos; por tamaño, se necesitarían múltiples aceleradores. En el ecosistema Intel, GPUs Arc Pro o Data Center GPU Max; en el ecosistema NVIDIA, varios A100/H100.
- GPU de consumo: no cabe en ninguna GPU de consumo actual en bf16. Sería necesaria una cuantización adicional (no incluida en este repo) para acercarse a configuraciones de 2-4 GPUs de 24 GB.
- Opciones de despliegue: OpenVINO Runtime y OpenVINO GenAI; también podría emplearse el modelo original con vLLM o llama.cpp si se dispone de los pesos en otros formatos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-ov-bf16 | 122B | 10B | no disponible | Apache 2.0 | OpenVINO bf16 |
| Qwen3.5-122B-A10B (original) | 122B | 10B | no disponible | Apache 2.0 | safetensors |
| Otros MoE abiertos de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card no documenta sesgos, riesgos de alucinación ni limitaciones idiomáticas; deben asumirse los del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y sin validación comunitaria.
- El formato OpenVINO IR limita la portabilidad: no es utilizable directamente con vLLM, llama.cpp, Ollama o TGI sin reconversión.
- El tamaño de 250 GB en bf16 hace inviable el despliegue en hardware de consumo y exige infraestructura de servidor.
- Aunque la licencia es Apache 2.0, conviene verificar que la conversión respeta los términos del modelo original y citar adecuadamente al equipo Qwen.
- No hay garantías de paridad numérica exacta entre la conversión bf16 y los pesos originales; pueden aparecer diferencias menores en las salidas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/rkazants/Qwen3.5-122B-A10B-ov-bf16
- Modelo base Qwen3.5-122B-A10B: no disponible en la información proporcionada
- Documentación de OpenVINO: no disponible en la información proporcionada
- Paper o blog del modelo original: no disponible en la información proporcionada
