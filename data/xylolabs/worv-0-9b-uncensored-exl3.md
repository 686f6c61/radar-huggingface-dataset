# Xylolabs/WoRV-0-9B-Uncensored-EXL3

## Resumen

WoRV-0-9B-Uncensored-EXL3 es una cuantización EXL3 (formato nativo de ExLlamaV3) del modelo WoRV-0-9B de worv-ai, un vision-language model orientado a robótica con unas 9000 millones de parámetros. La versión publicada por Xylolabs aplica un proceso de "abliteration" (eliminación de direcciones de rechazo en los pesos) para retirar los mecanismos de censura del modelo base, de modo que responda sin negativas aprendidas por alineamiento. El resultado se distribuye en safetensors con el formato EXL3 y se carga mediante la librería exllamav3.

Su relevancia ahora es doble: por un lado, los VLM aplicados a robótica están pasando de prototipos a despliegues reales de percepción y planificación de manipuladores; por otro, la cuantización EXL3 permite comprimir un modelo multimodal a formatos de baja precisión diseñados para GPUs de consumo, algo crítico cuando el modelo debe convivir en el mismo equipo con el stack de control robótico. Es un modelo relativamente pequeño (0,9B en la nomenclatura del autor, aunque en la práctica es un VLM de escala ~9B) y con licencia Apache 2.0, lo que facilita su uso comercial.

La ficha se basa únicamente en los metadatos disponibles en Hugging Face; no se ha publicado información adicional sobre datos de entrenamiento, benchmarks ni requisitos oficiales, y el acceso al repositorio está restringido (gated). Es importante señalar que el modelo base está especializado en robótica y no en conversación general, por lo que las capacidades esperables deben leerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model (transformer multimodal); detalles internos no disponibles |
| Parametros totales | ~9B (según nomenclatura del repo); número exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (formato de cuantización de ExLlamaV3); otros formatos no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (cuantizados en EXL3), librería exllamav3 |

## Arquitectura y entrenamiento

La información disponible indica que el modelo base es `worv-ai/WoRV-0-9B`, un vision-language model de robótica con entrada image-text-to-text. La versión publicada aquí es un finetune del base model mediante abliteration y cuantización EXL3; no se detallan en los metadatos el número de capas, el encoder visual empleado, la composición del dataset ni si hubo RLHF o DPO. Tampoco se especifica el número de tokens de entrenamiento.

Técnicamente, lo destacable es el pipeline de publicación: se parte de un VLM de ~9B, se aplica abliteration para eliminar direcciones latentes asociadas al rechazo y se exporta a EXL3, el formato de cuantización de ExLlamaV3 que combina cuantización de pesos con kernels optimizados para GPU. El repositorio ocupa 62,2 GB, un tamaño que sugiere la inclusión de varios shards del modelo en distintos niveles o configuraciones EXL3; no hay información pública sobre el bit-depth exacto de cada shard ni sobre la calibración utilizada.

## Capacidades

- Generación de texto y procesamiento de pares imagen-texto (pipeline image-text-to-text).
- Percepción visual orientada a robótica: descripción de escenas, interpretación de imágenes de sensores y comprensión de instrucciones visuales.
- Razonamiento multimodal básico para tareas de manipulación y navegación, según la orientación robótica del modelo base.
- Respuestas sin restricciones de censura aprendidas gracias a la abliteration; el modelo no aplica los rechazos típicos del alineamiento del base.
- Soporte de cuantización EXL3 con ExLlamaV3 para inferencia eficiente en GPU.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, entrada de audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Percepción para brazos robóticos en laboratorio: el modelo recibe imágenes de cámara y una instrucción en texto para localizar y describir objetos, integrándose en un bucle de control que decide la siguiente acción de agarre.
- Interpretación de escenas industriales: análisis de imágenes de líneas de producción para detectar anomalías y generar descripciones textuales que alimenten un sistema de alertas.
- Investigación en visión robótica con modelos sin censura: experimentos académicos en los que se requiere evaluar el comportamiento del modelo ante prompts sensibles sin el sesgo de rechazo del alineamiento, útil para estudiar seguridad y robustez.
- Prototipado rápido en GPU de consumo: gracias a EXL3, un investigador con una RTX de gama alta puede desplegar un VLM de ~9B localmente para pruebas de percepción sin depender de servidores.
- Generación de descripciones visuales para registros de operación: transcripción automática de escenas capturadas por sensores en instalaciones autónomas para auditoría y trazabilidad.
- Investigación en procedencia y seguridad de modelos: el modelo sirve como banco de pruebas para estudiar los efectos de la abliteration en VLM y comparar su comportamiento frente a la versión base alineada.
- Análisis de imágenes por lotes en pipelines offline: con ExLlamaV3 se puede procesar un conjunto de capturas de sensores generando texto asociado sin intervención humana.

(No se dispone de documentación sobre integración con stacks de robótica concretos como ROS ni sobre formatos de instrucción específicos.)

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un VLM de ~9B cuantizado en EXL3 se espera que la carga de pesos ocupe considerablemente menos que la versión en BF16 (que rondaría los 18 GB), pero no hay cifras publicadas en el repositorio; además, el repo de 62,2 GB incluye varias shards, por lo que el tamaño en disco no equivale al de un único shard en memoria.
- GPU recomendadas: no disponibles en la documentación; ExLlamaV3 está optimizado para GPUs NVIDIA de arquitecturas recientes (Ampere en adelante), aunque no se especifica una lista oficial para este modelo.
- GPU de consumo: posible en teoría con GPUs de gama alta como RTX 4090 (24 GB) si el shard EXL3 elegido se ajusta a la VRAM disponible, pero no está confirmado por el autor.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato EXL3). vLLM, llama.cpp, Ollama y TGI no soportan EXL3 de forma nativa, por lo que requerirían reconvertir los pesos; no se indica que existan versiones GGUF del modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/WoRV-0-9B-Uncensored-EXL3 | ~9B | no disponible | apache-2.0 | EXL3 safetensors | Abliterated, gated, orientado a robótica |
| worv-ai/WoRV-0-9B (base) | ~9B | no disponible | no disponible en esta ficha | no disponible | Modelo base alineado del que deriva este |
| VLM de ~9B de propósito general (p. ej. familia Qwen2-VL o similar) | ~7-9B | variable | variable | safetensors, GGUF | Alternativas genéricas de VLMs; no disponibles datos concretos de comparación |

En la información proporcionada no se documentan resultados comparativos de rendimiento frente a otros VLMs. La única comparación directa es con el modelo base `worv-ai/WoRV-0-9B`, del que esta versión es un finetune con abliteration y cuantización.

## Limitaciones y advertencias

- Alucinación: es un modelo de ~9B con entrenamiento orientado a robótica; se espera riesgo de alucinación en descripciones visuales y en razonamiento complejo, aunque no hay estudio publicado específico.
- Abliteration: la eliminación de direcciones de rechazo puede degradar la calidad general del modelo y aumentar la probabilidad de respuestas inapropiadas o inseguras; es un caveat serio para uso en producción.
- Modelo especializado en robótica: no es un chatbot general; su dominio y calidad en conversación abierta no están documentados.
- Idiomas: no disponibles; no se garantiza soporte multilingüe.
- Contexto: no disponible; no se recomienda asumir ventanas largas.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso al repo es restringido (gated) y requiere aceptar condiciones en Hugging Face; además, el finetune procede de un base model cuyo régimen de licencia no se detalla en esta ficha.
- Despliegue: el formato EXL3 limita la portabilidad; fuera de ExLlamaV3 no hay conversión documentada a GGUF o a otros runtimes, lo que dificulta integrarlo en stacks estándar de servidores de inferencia.
- Tamaño del repo (62,2 GB): verificar qué shard concreto se descarga antes de desplegar en GPU de consumo.
- Sin benchmarks ni pruebas oficiales publicadas: cualquier decisión de producción debe pasar por evaluación propia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/WoRV-0-9B-Uncensored-EXL3
- Modelo base: https://huggingface.co/worv-ai/WoRV-0-9B
- Referencia académica indicada en tags: arXiv 2612.47164 (sin enlace directo verificado)
- Repositorio de ExLlamaV3 y documentación del formato EXL3: no disponible en la información proporcionada
