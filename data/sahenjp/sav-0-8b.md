# sahenjp/Sav-0.8B

## Resumen

Sav-0.8B es un modelo de decisión ligero y calibrado desarrollado por sahenjp, obtenido mediante ajuste fino supervisado de Qwen/Qwen3.5-0.8B. A diferencia de un modelo generativo convencional, está especializado en responder preguntas estructuradas de tipo sí/no (etiquetadas como "Noul"), opción múltiple ("Choice") y numéricas ("Score") en un único paso de inferencia (single forward pass), devolviendo probabilidades calibradas en lugar de texto libre. Esto lo convierte en un componente de clasificación y puntuación más que en un generador de lenguaje.

El modelo cuenta con 752.393.024 parámetros (aproximadamente 0,75 B) y se distribuye principalmente en formato GGUF para su ejecución mediante llama.cpp. Su propuesta de valor es doble: por un lado, puede ejecutarse de forma autónoma en CPU o en GPUs de gama baja con tan solo 2 GB de VRAM (o 1 GB de RAM en CPU); por otro, actúa como primera etapa rápida dentro de una cascada 0.8B -> 4B junto al modelo mayor sahenjp/Sav-4B, resolviendo los casos sencillos y delegando los complejos.

Es relevante ahora porque ofrece una latencia muy baja (77,8 ms de mediana en GPU local) con una precisión del 69,3% en JevBench-231, lo que lo sitúa como una alternativa económica para tareas de filtrado, enrutamiento y clasificación binaria o de elección múltiple en pipelines de producción, sin necesidad de infraestructura de GPU de alta gama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (derivado de Qwen/Qwen3.5-0.8B) |
| Parametros totales | 752.393.024 (~0,75 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (774 MiB, por defecto) y Q4_K_M (510 MiB) |
| Idiomas soportados | ingles (en) y japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama-cpp); directorio merged/ con tokenizer, chat template y parametros de calibracion (~12 MiB) |

## Arquitectura y entrenamiento

Sav-0.8B parte del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder de aproximadamente 0,75 B de parámetros, y se ajusta mediante fine-tuning supervisado para una tarea concreta: la decisión estructurada en un solo paso de inferencia. En lugar de generar una secuencia de tokens, el modelo produce una respuesta restringida a tres formatos: sí/no ("Noul"), elección múltiple ("Choice") y puntuación numérica ("Score"). El resultado se acompaña de probabilidades calibradas, lo que sugiere la incorporación de un proceso de calibración posterior (el repositorio incluye parámetros de calibración en el directorio merged/).

El detalle sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO o innovaciones como decodificación especulativa no está disponible en la información proporcionada. La model card menciona que el modelo se distribuye principalmente en GGUF para ejecución con llama.cpp, y que puede operar de forma autónoma o como primera etapa de una cascada junto a Sav-4B.

## Capacidades

- Respuesta a preguntas de sí/no ("Noul") con probabilidades calibradas.
- Respuesta a preguntas de opción múltiple ("Choice").
- Asignación de puntuaciones numéricas ("Score") a una entrada.
- Inferencia en un único paso (single forward pass), sin generación autoregresiva de texto libre.
- Ejecución en CPU o GPU pequeña con llama.cpp.
- Soporte de inglés y japonés.
- Integración como primera etapa en una cascada 0.8B -> 4B con Sav-4B.
- Compatible con endpoints (tag endpoints_compatible) y con el servidor API del repositorio github.com/sahenjp/sav.
- No se especifica soporte de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Enrutamiento y filtrado en pipelines: el modelo puede clasificar entradas como "relevante/no relevante" o "pasa/no pasa" con probabilidad calibrada, permitiendo descartar casos triviales antes de invocar un modelo mayor en una cascada.
- Moderación y verificación binaria: dado su formato de salida sí/no, encaja en tareas de comprobación de condiciones (por ejemplo, si un texto cumple una política) con umbral de decisión ajustable gracias a la calibración.
- Clasificación de opción múltiple: útil para etiquetar tickets, correos o consultas en categorías predefinidas, devolviendo la opción más probable y su probabilidad.
- Puntuación numérica de calidad: puede asignar una puntuación a respuestas generadas por otros modelos para seleccionar la mejor candidata en un esquema de reranking.
- Primera etapa de cascada con Sav-4B: el modelo resuelve los casos sencillos con 77,8 ms de latencia mediana y delega los difíciles al modelo de 4B, reduciendo el coste computacional global.
- Despliegue en entornos con recursos limitados: al requerir solo 2 GB de VRAM o CPU con 1 GB de RAM, puede ejecutarse en dispositivos de borde, portátiles o servidores sin GPU para tareas de decisión de baja latencia.
- Servicio de decisión vía API: mediante el servidor llama.cpp del repositorio, puede exponerse como endpoint de clasificación para integrarse en aplicaciones existentes.

## Benchmarks y rendimiento

| Metrica | Sav-0.8B (Q8_0) |
|---|---|
| JevBench-231 Accuracy | 69,3% |
| Latencia (P50, GPU local) | 77,8 ms |
| Hardware minimo | 2 GB VRAM o CPU (1 GB RAM) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para la cuantización Q8_0 (774 MiB de pesos más overhead); la variante Q4_K_M ocupa 510 MiB y reduce el requisito.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo está pensado para GPUs pequeñas o de gama de entrada. No se especifican modelos concretos (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, al requerir solo 2 GB de VRAM.
- Ejecución en CPU: posible con 1 GB de RAM como mínimo.
- Opciones de despliegue: llama.cpp (formato GGUF), con scripts de servidor incluidos en github.com/sahenjp/sav (setup_llama_server.sh, serve_gguf.sh) y cliente Python SavClient.
- Latencia: 77,8 ms de mediana (P50) en GPU local según la model card. No se proporciona throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sav-0.8B | ~0,75 B | no disponible | 69,3% en JevBench-231; 77,8 ms P50 | Apache-2.0 | GGUF en Hugging Face |
| Sav-4B | no disponible | no disponible | no disponible | no disponible | Hugging Face (sahenjp/Sav-4B) |
| Qwen/Qwen3.5-0.8B (base) | ~0,75 B | no disponible | no disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de Sav-4B ni del modelo base en la información proporcionada, por lo que la comparación de rendimiento queda limitada al dato de JevBench-231 de Sav-0.8B.

## Limitaciones y advertencias

- Modelo especializado en decisión estructurada: no está diseñado para generación de texto libre, código ni razonamiento abierto; su uso fuera de las tareas de sí/no, opción múltiple y puntuación numérica no está respaldado por la model card.
- Idiomas limitados a inglés y japonés; el rendimiento en castellano u otros idiomas no está documentado.
- La precisión del 69,3% en JevBench-231 implica un margen de error considerable; en producción conviene aplicar umbrales de confianza y derivar los casos dudosos a un modelo mayor (cascada con Sav-4B).
- Riesgo de alucinación y de calibración deficiente fuera de la distribución de entrenamiento; no se documentan sesgos conocidos.
- No se especifica la longitud de contexto soportada, lo que limita la planificación de entradas largas.
- La licencia Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen/Qwen3.5-0.8B (también Apache-2.0); conviene revisar ambas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.
- No se documentan garantías de soporte ni mantenimiento del proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahenjp/Sav-0.8B
- Modelo complementario Sav-4B: https://huggingface.co/sahenjp/Sav-4B
- Repositorio de código y servidor API: https://github.com/sahenjp/sav
- Modelo base Qwen/Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
