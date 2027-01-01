# Raytensor22/zils-lite-b1

## Resumen

Zils-lite-b1 es un ajuste fino por LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario Raytensor22 y publicado en Hugging Face con licencia Apache 2.0. El modelo parte de un "soup" semanal público de la comunidad zils-ai (z3-lite-weekly 2026-w53) y ha sido ajustado sobre preguntas públicas de decisión con licencia comercial del conjunto de datos tasksource, tras lo cual la LoRA se ha fusionado en los pesos base.

Con 852.985.920 parámetros (aproximadamente 0,85 mil millones), se trata de un modelo muy pequeño orientado a tareas de decisión y clasificación de opciones múltiples, no a generación abierta generalista. Su relevancia radica en la combinación de un tamaño reducido, que permite inferencia en CPU o GPU de gama baja, y una licencia permisiva Apache 2.0 compatible con uso comercial.

El repositorio ocupa 1,7 GB y distribuye los pesos en formato safetensors con código personalizado (qwen3_5, custom_code), lo que exige confiar en el código remoto del autor o revisarlo antes de cargarlo con `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante Qwen3.5, según tag qwen3_5) con código personalizado |
| Parametros totales | 852.985.920 (~0,85B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatible con cuantización posterior a BBVA/Q4/Q8 vía herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen/Qwen3.5-0.8B, un transformer denso de aproximadamente 0,85 mil millones de parámetros, marcado en el Hub con el tag `qwen3_5` y requisitos de `custom_code`. No se dispone de información sobre el número de capas, dimensiones ocultas, cabezas de atención ni longitud de contexto del modelo base a través de la información proporcionada.

El entrenamiento consta de dos etapas: primero se parte del "soup" semanal público zils-ai/z3-lite-weekly 2026-w53 (fusión de pesos de la comunidad), y después se aplica un ajuste fino con LoRA sobre preguntas públicas de decisión del dataset tasksource, con fines comerciales. Finalmente la LoRA se fusiona en los pesos base ("merged"), por lo que el repositorio no contiene adaptadores separados. No hay información sobre número de pasos, hiperparámetros de LoRA, datación de tokens vista ni uso de RLHF o DPO.

## Capacidades

- Respuesta a preguntas de decisión con opciones múltiples (formato típico de tasksource).
- Clasificación y selección entre alternativas de forma binaria o multirrespuesta.
- Generación de texto breve; no se describe un modo de razonamiento explícito ni etiquetas think.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (la model card no lista idiomas).
- Capacidades especiales (visión, audio): no disponibles.

## Casos de uso

- Clasificación de decisiones binarias en triaje: el modelo puede asignar una probabilidad a respuesta "sí" o "no" ante preguntas cerradas de tipo tasksource, útil en filtros previos a moderación o enrutamiento.
- Enrutamiento de consultas en un pipeline de soporte: dadas dos opciones de política (por ejemplo, escalar a humano o responder automáticamente), el modelo decide con latencia muy baja por su tamaño de 0,85B, apto para ejecución en CPU.
- Etiquetado asistido de datasets: clasificación automática de preguntas de decisión sobre ítems pendientes de anotar, con revisión humana posterior.
- Evaluación A/B de prompts de política: por su reducido coste, se puede ejecutar en lote y comparar formulaciones para detectar sesgos de enunciado antes de usar modelos mayores.
- Prototipado en entornos sin GPU: con 0,85B parámetros el modelo cabe en menos de 1 GB en Q4, lo que permite ejecutarlo en portátiles y Raspberry Pi para validar una idea antes de invertir en hardware.
- Servicio de CPU en infraestructura de bajo coste: desplegado con llama.cpp u Ollama, puede atender consultas de decisión en contenedores sin GPU y con SLA relajado.
- Investigación de merging y soup: el modelo sirve como caso de estudio reproducible de cómo un "soup" comunitario + LoRA específico sobre tasksource afecta a las capacidades del modelo base de 0,8B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 1,7 GB de pesos más activaciones; en cuantización Q4 los pesos rondan 0,5 GB.
- GPU recomendadas: cualquiera con al menos 4 GB de VRAM (RTX 3050, RTX 4090, A10, A100, H100) son suficientes; el cuello de botella es el ancho de memoria, no el cómputo.
- Cabe en GPU de consumo: sí, en cualquier GPU de 4 GB o superior; en Q4 también en GPUs integradas y en CPU con AVX2.
- Opciones de despliegue: llama.cpp, Ollama, vLLM (con soporte custom_code), TGI; conversión a GGUF necesaria para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponible; por tamaño (0,85B) cabría esperar decenas de tokens/s en CPU y cientos en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Raytensor22/zils-lite-b1 | 852.985.920 | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (modelo base) | ~0,8B | no disponible | no disponible | Hugging Face |
| zils-ai/z3-lite-weekly 2026-w53 (soup de partida) | no disponible | no disponible | no disponible | Hugging Face |
| otra alternativa | no disponible |

Comparación de rendimiento y calidad frente a alternativas: no disponible; no se han publicado métricas del modelo ni del base.

## Limitaciones y advertencias

- Riesgo de alucinación: es un modelo de 0,85B, con capacidad limitada de razonamiento y verificación factual; conviene usarlo en clasificación y no en producción de respuestas abiertas sin revisión.
- Código personalizado: la carga requiere `trust_remote_code=True`, por lo que hay que auditar el código `qwen3_5` antes de ejecutarlo en entornos de producción.
- Sesgos: el ajuste sobre tasksource (preguntas de decisión) puede introducir sesgos hacia formatos y estilos de enunciado concretos; no hay datos de análisis de sesgo.
- Idiomas: desconocidos; la model card no lista idiomas y el ajuste es en inglés, lo que cabría esperar que degrade el comportamiento en español.
- Longitud de contexto: no especificada; no confiar en ventanas largas sin verificar el max_position_embeddings del config.
- Licencia: Apache 2.0 permisiva para uso comercial, pero incluye una cláusula de patentes y obligaciones de atribución a preservar al redistribuir.
- Repositorio con 0 descargas y 0 likes: sin comunidad que valide el modelo, sin issues ni reportes de fallos; usarlo con cautela en producción.
- El modelo se construye sobre un "soup" comunitario cuya trazabilidad exacta de datos y pesos no puede verificarse a través de la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Raytensor22/zils-lite-b1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Soup de partida: https://huggingface.co/zils-ai/z3-lite-weekly (nombre referido como zils-ai/z3-lite-weekly 2026-w53; no se dispone de URL directa del snapshot)
- Paper, blog y demos: no disponibles.
