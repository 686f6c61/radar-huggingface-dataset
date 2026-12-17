# okkkk3/halo-frugal-qwen3-4b-grpo-v5

## Resumen

Halo-Frugal · Qwen3 4B GRPO v5 es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507 desarrollado por el equipo liderado por @olegkhomenko en el marco de la competición White Circle Halo. El modelo está especializado en una tarea muy concreta: responder preguntas sobre documentación técnica de proyectos open source (HTTPX, Click, pytest y Caddy) mediante el uso de dos herramientas, `search_docs` y `open_page`, que consultan un índice local de documentación. Su principal innovación es la capacidad de citar la página exacta de la que extrae la evidencia o de abstenerse correctamente cuando la documentación no contiene la respuesta.

El ajuste se realizó en dos fases: primero un SFT con LoRA sobre 1.594 conversaciones del dataset `okkkk3/halo-frugal-open-docs`, y después un entrenamiento con GRPO online sobre 1.922 prompts. El resultado más destacable es el aumento de la tasa de abstención correcta, que pasa del 0% en el modelo base al 91,67% en la versión GRPO v5, junto con una precisión de citación del 44,38% frente al 2,25% del base. La métrica agregada Selection-3 sube del 1,69% al 38,67%.

Es un modelo de nicho, pensado para entornos de recuperación aumentada con herramientas y no para uso generalista. Requiere el entorno de herramientas de Halo para funcionar correctamente y no está diseñado para responder preguntas de parámetros exactos, donde su rendimiento sigue siendo muy bajo (2,86%). Su licencia Apache-2.0 permite uso comercial del modelo, pero los documentos indexados tienen términos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | no disponible (el tamaño del repo es de 8,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (modelo); los documentos indexados tienen terminos propios |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (commit `cdbee75f17c01a7cc42f958dc650907174af0554`) y se ajusta en dos etapas con Halo 1.3.0 y semilla 42. La primera etapa es un SFT con LoRA sobre Modal, usando 1.594 conversaciones del fichero `train/evidence_sft_v4.jsonl`; se selecciona el checkpoint 200. La segunda etapa es un entrenamiento con GRPO online ejecutado en Hugging Face Jobs sobre 1.922 prompts de `train/train_scaled.jsonl`, eligiendo el checkpoint 75 en función de 91 preguntas de validación. White Circle verificó las trayectorias de entrenamiento y marcó 14 respuestas del modelo base frente a 0 del modelo entrenado en esas 91 preguntas.

La configuración de GRPO se encuentra en `project/configs/grpo-qwen3-4b-v5.yaml` y el código en la rama `work` del repositorio `olegkhomenko/halo`. El entrenamiento completo requiere un host Linux con Docker y dos H200, además de credenciales de White Circle para la verificación en vivo. El modelo está diseñado para operar dentro de un bucle de agente con llamadas a herramientas; no es un modelo de chat autónomo.

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso orientado a consulta de documentación.
- Uso de herramientas (tool calling) mediante las funciones `search_docs` y `open_page` sobre un índice local de documentación.
- Citación de la página exacta de la que se extrae la evidencia.
- Abstención explícita cuando la documentación no contiene la respuesta (91,67% de acierto en abstención correcta).
- Razonamiento multi-hop sobre documentación técnica (21,50% en la métrica correspondiente).
- Resolución de problemas de troubleshooting a partir de la documentación (16,13%).
- No soporta visión, audio ni otros modos.
- No está entrenado para responder preguntas de parámetros exactos de forma fiable (2,86% de acierto).

## Casos de uso

- Asistente de documentación para proyectos open source: el modelo consulta un índice local de documentación (HTTPX, Click, pytest, Caddy) y responde citando la página exacta, lo que permite construir un bot de soporte técnico que devuelve enlaces verificables en lugar de respuestas inventadas.
- Atención al cliente técnica con abstención segura: gracias a su 91,67% de abstención correcta, el modelo puede derivar a un humano cuando la documentación no cubre la pregunta, evitando alucinaciones en un entorno de producción.
- Integración en pipelines de CI/CD para validación de documentación: el modelo puede comprobar si las preguntas frecuentes de un proyecto tienen respuesta en la documentación existente y señalar huecos.
- Generación de FAQs y guías de troubleshooting: el modelo puede resolver problemas descritos en lenguaje natural consultando la documentación (16,13% en troubleshooting) y proponer pasos concretos con citas.
- Sistemas de búsqueda aumentada con agentes multi-paso: su capacidad de encadenar `search_docs` y `open_page` en varios turnos (21,50% en multi-hop) lo hace adecuado para consultas que requieren cruzar varias páginas.
- Evaluación comparativa de sistemas RAG: el modelo sirve como referencia para medir la calidad de un índice de recuperación, ya que su rendimiento depende directamente de la calidad de las herramientas y del índice que se le proporcione.
- Prototipado de asistentes de documentación en inglés: su licencia Apache-2.0 permite usarlo comercialmente en productos de soporte técnico en inglés, siempre que se respeten los términos de los documentos indexados.

## Benchmarks y rendimiento

Evaluación en holdout abierto de 113 preguntas sobre HTTPX, Click, pytest y Caddy, ejecutada en una H100 por cada par de modelos con semillas 0, 1 y 2 (media de las ejecuciones):

| Metrica | Base | GRPO v5 |
|---|---:|---:|
| Selection-3 | 1,69% | 38,67% |
| Media de las cinco metricas | 2,11% | 35,31% |
| Parametro exacto | 0,00% | 2,86% |
| Multi-hop | 5,07% | 21,50% |
| Abstencion correcta | 0,00% | 91,67% |
| Precision de citacion | 2,25% | 44,38% |
| Troubleshooting | 3,23% | 16,13% |
| Tokens generados | 22.363,0 | 17.594,3 |
| Llamadas a herramientas | 208,0 | 310,7 |
| Llamadas malformadas | 2,0 | 0,0 |
| Limites de turno alcanzados | 0,0 | 11,7 |
| Segundos transcurridos | 528,5 | 369,2 |

Rerun público con semilla 0 en una H100 de Modal con acceso anónimo a los pesos:

| Metrica | Base guardado | Base rerun | GRPO guardado | GRPO rerun |
|---|---:|---:|---:|---:|
| Selection-3 | 1,69% | 1,69% | 38,03% | 38,03% |
| Media de las cinco metricas | 2,11% | 2,11% | 34,92% | 34,92% |

Comparación SFT frente a GRPO (semilla 0): Selection-3 sube del 34,71% tras SFT al 37,55% tras GRPO; las abstenciones correctas pasan de 21 a 22 sobre 24; los rechazos de preguntas que sí tenían respuesta suben de 7 a 14 sobre 89. En 100 prompts de GSM8K sin herramientas, la precisión cae del 94% al 86%. En el split reservado de 80 preguntas, la media de Selection-3 sube del 6,02% al 54,37%, aunque el split se reutilizó entre versiones y solo sirve como evidencia secundaria.

## Requisitos de hardware

- El repositorio ocupa 8,1 GB, lo que sugiere pesos en safetensors de precisión completa o mixta; la VRAM exacta de inferencia no está publicada.
- La evaluación oficial se ejecutó en una H100 por ejecución, lo que indica que el entorno de referencia requiere GPU de centro de datos.
- El entrenamiento completo requiere un host Linux con Docker y dos H200.
- No se han publicado datos sobre si el modelo cabe en GPU de consumo (RTX 4090, etc.) ni sobre cuantizaciones disponibles.
- Opciones de despliegue: el modelo se ejecuta dentro de Halo 1.3.0 con el script `project/scripts/reproduce_public_eval.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en la evaluación de 113 preguntas, el modelo GRPO v5 tardó 369,2 segundos de media frente a 528,5 segundos del base, con 17.594 tokens generados y 310,7 llamadas a herramientas de media por ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Halo-Frugal Qwen3 4B GRPO v5 | no disponible (base 4B) | no disponible | Tool-use sobre documentacion con abtencion y citas | Apache-2.0 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Modelo generalista de instrucciones | Apache-2.0 |
| SFT checkpoint 200 de Halo-Frugal | no disponible (base 4B) | no disponible | SFT con LoRA sobre el mismo dataset | Apache-2.0 |

El modelo base Qwen3-4B-Instruct-2507 es la alternativa directa para uso generalista, pero obtiene un 1,69% en Selection-3 frente al 38,67% del GRPO v5 en la tarea de documentación con herramientas. El checkpoint SFT intermedio (34,71% en Selection-3 con semilla 0) es una alternativa si se prefiere un modelo con menos rechazos de preguntas respondibles (7 de 89 frente a 14 de 89 en GRPO). No se dispone de comparativas con otros modelos de la misma categoría fuera de la familia Halo.

## Limitaciones y advertencias

- Requiere el entorno de herramientas de Halo (`search_docs` y `open_page`) y un índice local de documentación; sin él, el modelo no funciona según su diseño.
- Las respuestas sobre parámetros exactos siguen siendo poco fiables (2,86% de acierto).
- El modelo rechaza más preguntas que sí tienen respuesta tras GRPO: pasa de 7 a 14 de 89, lo que puede degradar la experiencia en producción.
- La precisión en GSM8K sin herramientas cae del 94% al 86% tras el ajuste, lo que indica una pérdida de capacidades generalistas.
- Alcanza el límite de turnos en 11,7 ocasiones de media por ejecución, lo que puede provocar bucles en el agente.
- Solo soporta inglés.
- La licencia Apache-2.0 cubre el modelo, pero los documentos indexados y los extractos tienen términos propios; es necesario revisar el inventario de licencias del dataset antes de uso comercial.
- El split reservado de 80 preguntas se reutilizó entre versiones, por lo que su evidencia es secundaria.
- No hay datos publicados sobre cuantizaciones, longitud de contexto ni despliegue en GPU de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okkkk3/halo-frugal-qwen3-4b-grpo-v5
- Pesos del checkpoint evaluado: https://huggingface.co/okkkk3/halo-frugal-qwen3-4b-grpo-v5/tree/7361b669c08b11930103b8b1d8fc8014a2c07b6d
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507/tree/cdbee75f17c01a7cc42f958dc650907174af0554
- Dataset: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs
- Inventario de licencias del dataset: https://huggingface.co/datasets/okkkk3/halo-frugal-open-docs#source-license--attribution-inventory
