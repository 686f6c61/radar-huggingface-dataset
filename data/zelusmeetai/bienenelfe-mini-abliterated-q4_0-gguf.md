# zelusmeetai/Bienenelfe-Mini-Abliterated-Q4_0-GGUF

## Resumen

Bienenelfe-Mini-Abliterated-Q4_0-GGUF es una cuantización pura en Q4_0 del modelo Bienenelfe-Mini-Abliterated, publicada por el usuario zelusmeetai a partir del GGUF Q4_K_M de onemunanoyo. El modelo base cuenta con aproximadamente 11.924 millones de parámetros en pesos completos y se distribuye como un único archivo GGUF de 6,78 GB, con licencia Apache-2.0.

La razón de ser de esta variante es técnica: el backend Qualcomm Hexagon (NPU) de llama.cpp y determinadas pruebas de autodiagnóstico en GPU requieren bloques de pesos exclusivamente en Q4_0, mientras que los GGUF publicados originalmente mezclan otros tipos de cuantización. Esta versión reempaqueta todos los bloques cuantizables en Q4_0 para garantizar compatibilidad con esos entornos.

Es relevante para desarrolladores que despliegan modelos de ~12B en dispositivos con NPU o en GPUs de gama media, donde un formato homogéneo Q4_0 simplifica la carga y evita problemas de compatibilidad de kernels. La información pública disponible es escasa: no se detallan arquitectura interna, contexto, idiomas ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | 11.924.513.024 (~11,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (pura, todos los bloques cuantizables) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 6.780.843.232 bytes) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura interna del modelo base (tipo de transformer, atención, normalización, etc.) ni sobre el proceso de entrenamiento: número de tokens, composición del dataset, uso de RLHF o DPO, o técnicas de alineación. El nombre "Abliterated" sugiere que el modelo base ha sido sometido a un proceso de eliminación de rechazos (abliteration), pero no hay documentación que lo confirme ni que describa el método empleado.

La única innovación documentada en esta ficha es el proceso de cuantización: se partió del archivo `Bienenelfe-Mini-Abliterated-Q4_K_M.gguf` (SHA-256 `2729e6d96eaedf1db91b36145f717c72157a8873aebfddb786f86178ff137cc0`) y se aplicó `llama-quantize` de llama.cpp release b13368 con los parámetros `--allow-requantize --pure` y tipo `Q4_0`. El resultado es un GGUF con todos los bloques cuantizables en Q4_0, pensado para el backend Hexagon NPU y pruebas de GPU.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` indica que el modelo está orientado a diálogo, aunque no se detallan capacidades específicas.
- Compatibilidad con llama.cpp: al ser un GGUF puro Q4_0, es cargable por llama.cpp y por los backends que exigen este formato (Hexagon NPU, pruebas de GPU).
- Ejecución on-device: la etiqueta `on-device` sugiere despliegue en dispositivos locales, aunque no se especifican requisitos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en dispositivos con NPU Qualcomm Hexagon: el formato Q4_0 puro es requisito del backend Hexagon de llama.cpp, por lo que este archivo permite ejecutar el modelo en plataformas con NPU que rechazan GGUF con cuantizaciones mixtas.
- Inferencia local en GPU de gama media: con ~6,8 GB de pesos, el modelo cabe en GPUs con 8 GB o más de VRAM usando llama.cpp, lo que facilita prototipos y demos en estaciones de trabajo.
- Pruebas de autodiagnóstico de GPU: el autor indica que sus pruebas de GPU requieren Q4_0, por lo que este archivo sirve como referencia reproducible para validar kernels de cuantización.
- Integración en pipelines de CI con llama.cpp: al ser un único archivo con SHA-256 publicado, se puede verificar la integridad y cargar en entornos automatizados de prueba.
- Evaluación comparativa de cuantizaciones: permite medir la degradación de calidad de Q4_0 puro frente a Q4_K_M en el mismo modelo base, útil para decidir el formato de despliegue.
- Chat conversacional local: la etiqueta `conversational` y el tamaño (~12B) lo hacen apto para asistentes de texto en local, siempre que se validen contexto e idiomas no documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6,8 GB solo para pesos en Q4_0; con overhead de contexto y KV cache, se recomienda al menos 8 GB de VRAM para secuencias moderadas.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, encaja en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100, aunque el propósito declarado es el backend Hexagon NPU.
- Cabe en GPU consumer: sí, en modelos con 8 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070).
- Opciones de despliegue: llama.cpp (release b13368 o posterior), backend Qualcomm Hexagon NPU de llama.cpp; no se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Bienenelfe-Mini-Abliterated-Q4_0-GGUF | ~11,9B | no disponible | GGUF Q4_0 puro | Apache-2.0 | Cuantización pura para NPU Hexagon |
| Bienenelfe-Mini-Abliterated-GGUF (Q4_K_M) | ~11,9B | no disponible | GGUF Q4_K_M | Apache-2.0 | Modelo fuente; cuantización mixta |
| Alternativas de ~12B en GGUF | no disponible | no disponible | GGUF | variable | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con modelos de terceros de la misma categoría.

## Limitaciones y advertencias

- Información muy escasa: no hay datos de arquitectura, contexto, idiomas ni entrenamiento, lo que impide evaluar su idoneidad en producción sin pruebas propias.
- El nombre "Abliterated" sugiere que se han eliminado mecanismos de rechazo del modelo base; esto puede aumentar el riesgo de generar contenido inapropiado o no alineado con políticas de seguridad.
- Riesgo de alucinación: no cuantificado; al ser un modelo de ~12B sin benchmarks publicados, se recomienda validación exhaustiva.
- La cuantización Q4_0 pura puede degradar la calidad respecto a Q4_K_M; no se han publicado métricas de la pérdida.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base original por si impone condiciones adicionales.
- Sin garantías de soporte ni mantenimiento: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- No se documentan idiomas soportados; no asumir un buen rendimiento en castellano sin evaluarlo.

## Enlaces

- Hugging Face: https://huggingface.co/zelusmeetai/Bienenelfe-Mini-Abliterated-Q4_0-GGUF
- Modelo base (GGUF): https://huggingface.co/onemunanoyo/Bienenelfe-Mini-Abliterated-GGUF
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
