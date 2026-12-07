# rkazants/Qwen3.5-122B-A10B-ov-int2

## Resumen

Qwen3.5-122B-A10B-ov-int2 es una conversión al formato OpenVINO en precisión INT2 del modelo Qwen3.5-122B-A10B, un transformer de arquitectura Mixture-of-Experts (MoE) desarrollado por Alibaba Qwen. El autor de esta conversión es el usuario rkazants, que publica los pesos optimizados para ejecución en hardware Intel mediante el runtime OpenVINO. El modelo base emplea 122.000 millones de parámetros totales con 10.000 millones activos por token, lo que lo sitúa en la categoría de MoE de gran escala con coste de inferencia reducido respecto a un modelo denso equivalente.

La relevancia de esta ficha radica en la cuantización extrema a INT2: reduce drásticamente el espacio de almacenamiento (el repositorio ocupa 36,6 GB) y permite desplegar un modelo de 122B en entornos con memoria limitada, a costa de una degradación de calidad que no está documentada en la información disponible. Es una opción orientada a experimentación e inferencia en CPU/GPU Intel con OpenVINO, no a producción de alta fidelidad.

La model card publicada es prácticamente vacía (solo contiene la licencia Apache 2.0), por lo que la mayor parte de los datos técnicos del modelo base no están confirmados en la información proporcionada y se indican como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; tag `qwen3_5_moe` |
| Parametros totales | 122B (según el nombre del modelo) |
| Parametros activos | 10B (según el nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT2 (OpenVINO); otros formatos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | OpenVINO (IR); no se especifican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts, tal como indica el tag `qwen3_5_moe` y la nomenclatura A10B (10B parámetros activos de un total de 122B). Esta configuración implica que cada token activa solo una fracción de los expertos, reduciendo el coste computacional por token frente a un modelo denso del mismo tamaño total. No se dispone de información sobre el número de expertos, la estrategia de enrutamiento, la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no los documenta.

La innovación técnica de esta publicación concreta es la conversión a OpenVINO con cuantización INT2, que comprime los pesos a 2 bits por parámetro. Esto permite almacenar el modelo en 36,6 GB y ejecutarlo en hardware Intel (CPU con instrucciones AVX-512, GPU integradas o discretas compatibles con OpenVINO). No hay información sobre el proceso de calibración de la cuantización, las técnicas de preservación de precisión ni el impacto medido en la perplejidad.

## Capacidades

- Generación de texto y razonamiento: heredadas del modelo base Qwen3.5, aunque no verificadas en esta conversión INT2.
- Codificación y matemáticas: presumibles por la familia Qwen3.5, sin datos confirmados en la información disponible.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (el campo de idiomas está vacío).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en hardware Intel mediante OpenVINO: capacidad confirmada por el formato de pesos.

## Casos de uso

- Experimentación con cuantización extrema: investigadores que estudien el impacto de INT2 en modelos MoE de gran escala pueden usar esta conversión para medir degradación de calidad frente al modelo original en FP16/BF16.
- Inferencia en CPU Intel: el formato OpenVINO permite ejecutar un modelo de 122B en servidores con CPU Xeon sin GPU dedicada, usando los 36,6 GB de pesos cuantizados.
- Despliegue en edge o entornos con memoria limitada: la reducción a 36,6 GB facilita probar el modelo en máquinas con 64 GB de RAM, algo inviable con los pesos originales.
- Evaluación comparativa de runtimes: útil para comparar OpenVINO frente a llama.cpp, vLLM u otros backends en el mismo modelo base.
- Prototipado de pipelines de generación de texto en entornos Intel: integrable en aplicaciones que ya usan OpenVINO para otros modelos (visión, ASR) y quieran añadir un LLM sin cambiar de stack.
- Docencia y demostraciones: permite mostrar el comportamiento de un MoE de 122B en hardware asequible, aceptando la pérdida de calidad de INT2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los pesos ocupan 36,6 GB en INT2; se necesita al menos esa cantidad de memoria más overhead de activaciones y KV cache (no cuantificado en la información disponible).
- GPU recomendadas: no disponibles; el formato OpenVINO es compatible con GPU Intel (Arc, Data Center GPU Max) y CPU Intel con AVX-512.
- ¿Cabe en GPU consumer? No hay datos confirmados; en teoría, una GPU con 48 GB o más (RTX 6000 Ada, A6000) podría alojar los pesos, pero no está verificado.
- Opciones de despliegue: OpenVINO Runtime (Python/C++), OpenVINO GenAI; no se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3.5-122B-A10B-ov-int2 | 122B | 10B | no disponible | Apache 2.0 | OpenVINO INT2 |
| Qwen3.5-122B-A10B (original) | 122B | 10B | no disponible | Apache 2.0 | safetensors (presumible) |
| Otros MoE de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas.

## Limitaciones y advertencias

- La cuantización INT2 puede degradar significativamente la calidad de generación; no hay evaluación publicada del impacto.
- La model card está vacía: no se documentan sesgos, idiomas, contexto ni capacidades reales.
- Riesgo de alucinación: inherente al modelo base y potencialmente amplificado por la cuantización extrema.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre el comportamiento del modelo cuantizado.
- Compatibilidad limitada al ecosistema OpenVINO; no es directamente usable en vLLM, llama.cpp u Ollama sin conversión adicional.
- Cero descargas y cero likes en el momento de la consulta: no hay validación comunitaria de la calidad de la conversión.
- El repositorio se creó y actualizó el mismo día (7 de diciembre de 2026), lo que sugiere una publicación sin ciclo de revisión.

## Enlaces

- Hugging Face: https://huggingface.co/rkazants/Qwen3.5-122B-A10B-ov-int2
- OpenVINO: https://github.com/openvinotoolkit/openvino
- OpenVINO GenAI: https://github.com/openvinotoolkit/openvino.genai
- Familia Qwen (organización): https://huggingface.co/Qwen
