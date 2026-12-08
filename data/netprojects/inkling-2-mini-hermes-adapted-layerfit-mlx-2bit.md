# netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2bit

## Resumen

Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2bit es una cuantización de 2 bits del modelo Inkling-2-Mini-hermes-adapted, publicada por netprojects en formato MLX para su ejecución en hardware Apple Silicon. El modelo base original es Inkling 2 Mini, desarrollado por Thinking Machines Lab, sobre el que Harness Hub aplicó un adaptador estilo Hermes; esta versión fusiona dicho adaptador en 96 tensores de atención verificados y posteriormente los recuantiza siguiendo el layout estándar de LayerFit. El resultado es un checkpoint de 26.070.385.152 parámetros (aproximadamente 26.000 millones) que ocupa 9,4 GB en disco, lo que permite ejecutar un modelo de ese tamaño en equipos con memoria unificada modesta.

La relevancia de esta ficha radica en que combina tres técnicas poco habituales de forma conjunta: cuantización extrema a 2 bits, fusión de adaptadores LoRA directamente en los pesos y empaquetado específico para el stack MLX. No requiere un LoRA separado ni un drafter especulativo, y el runner incluido rechaza explícitamente la entrada de imágenes, por lo que se trata de un modelo estrictamente de texto. La licencia es Apache-2.0, lo que facilita su uso comercial.

Conviene subrayar que se trata de un artefacto derivado y no de un modelo con benchmarks públicos propios: la model card solo menciona una prueba local de API que verificó nombre de herramienta, argumentos y una llamada de seguimiento que usó el resultado de la herramienta. No hay evaluación amplia de calidad ni comparativas publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Inkling 2 Mini, adaptado con Hermes y recuantizado con LayerFit); detalles de atención no disponibles |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits (LayerFit MLX 2-bit); el modelo base se distribuye en otras variantes, incluida una de 4 bits según los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 9,4 GB en disco |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Inkling 2 Mini (Thinking Machines Lab) al que se le ha aplicado un adaptador de tipo Hermes desarrollado por Harness Hub. El proceso de esta variante consiste en fusionar ese adaptador en 96 tensores de atención verificados y, a continuación, recuantizar esos tensores con el layout estándar de LayerFit en 2 bits para MLX. No se necesita un LoRA independiente en tiempo de inferencia ni se incluye un drafter especulativo.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO y las innovaciones de atención del modelo original no están disponibles en la información proporcionada. La model card únicamente documenta el proceso de fusión y cuantización, no el preentrenamiento del modelo base. Se excluyen los pesos de visión, de modo que el modelo es solo de texto.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline text-generation, tag conversational).
- Soporte de tool calling / function calling: la model card indica que el paquete pasó una prueba local de API que verificó nombre de herramienta, argumentos y una llamada de seguimiento que utilizó el resultado de la herramienta.
- Razonamiento de varios pasos con herramientas, en la medida en que el adaptador Hermes lo permita (no hay evaluación amplia publicada).
- Capacidades multilingües: no disponibles.
- Capacidades de visión: excluidas explícitamente; el runner incluido rechaza la entrada de imágenes.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse con MLX-VLM 0.8.2 en un equipo Apple Silicon con memoria unificada suficiente, sin depender de servicios en la nube, gracias a sus 9,4 GB de pesos en 2 bits.
- Automatización de flujos con herramientas: el soporte de tool calling verificado permite integrar el modelo en pipelines donde deba invocar funciones (por ejemplo, consultas a APIs internas) y encadenar el resultado en una respuesta.
- Prototipado rápido de agentes: al no requerir LoRA separado ni drafter especulativo, el checkpoint se puede cargar directamente y usar para experimentar con razonamiento multi-paso antes de invertir en infraestructura mayor.
- Generación de texto en aplicaciones de escritorio para macOS: el formato MLX y el runner `serve_text.py` permiten levantar un servidor local en `127.0.0.1:8000` para pruebas de integración.
- Evaluación de técnicas de cuantización extrema: investigadores que estudien el impacto de 2 bits con LayerFit sobre un modelo de 26.000 millones de parámetros pueden usar este checkpoint como referencia reproducible.
- Despliegue en entornos con restricciones de memoria: para escenarios donde un modelo de 26.000 millones en precisión completa no cabría, esta variante de 9,4 GB ofrece una alternativa con licencia Apache-2.0 para uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona una prueba local de API de tool calling (nombre de herramienta, argumentos y seguimiento con el resultado), y aclara explícitamente que no es una prueba de cliente Hermes Agent ni un benchmark amplio de calidad.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 9,4 GB en disco; se necesita memoria unificada adicional para el contexto y el estado de inferencia, por lo que se recomienda un equipo con al menos 16 GB de memoria unificada y preferiblemente 24-32 GB.
- GPU recomendadas: hardware Apple Silicon (serie M) compatible con MLX; no se indica soporte para GPU NVIDIA en esta variante.
- ¿Cabe en GPU de consumo? No aplica en el sentido habitual: está empaquetado para MLX, no para CUDA. En Apple Silicon cabe en equipos con memoria unificada suficiente.
- Opciones de despliegue: MLX-VLM 0.8.2 con el script `serve_text.py` incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2bit (este) | 26.070.385.152 | no disponible | 2 bits MLX | Apache-2.0 | Hugging Face, MLX |
| harness-hub/Inkling-2-Mini-hermes-adapted (base) | no disponible | no disponible | sin cuantizar (adaptador) | no disponible en la información | Hugging Face |
| netprojects/Inkling-2-Mini-LayerFit-MLX-2bit (layout de referencia) | no disponible | no disponible | 2 bits MLX | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias; la información proporcionada no incluye benchmarks.

## Limitaciones y advertencias

- La cuantización a 2 bits puede degradar la calidad respecto al modelo base; no hay evaluación publicada que cuantifique esa pérdida.
- Solo texto: los pesos de visión se han excluido y el runner rechaza imágenes.
- No incluye drafter especulativo, por lo que no se beneficia de decodificación especulativa.
- La model card advierte de que la prueba de tool calling es limitada y no constituye una validación amplia de calidad ni de comportamiento de agente.
- Idiomas soportados y sesgos conocidos: no disponibles.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero deben revisarse los ficheros `LICENSE` y `NOTICE` del repositorio, así como las condiciones del modelo base y del adaptador originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.
- Es necesario descargar el repositorio en local y revisar `serve_text.py` antes de ejecutarlo, según indica el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-hermes-adapted-LayerFit-MLX-2bit
- Modelo base: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted (árbol del adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-hermes-adapted/tree/df327d81a82f124e6f8abf2ae303c04922ee5130)
- Layout LayerFit de referencia: https://huggingface.co/netprojects/Inkling-2-Mini-LayerFit-MLX-2bit/tree/24dfe3a357af9da6c608a9a2ef838047d9df4308
- Guía de variantes de Inkling 2 Mini: https://huggingface.co/spaces/netprojects/README/blob/main/guides/inkling-2-mini.md#pick-a-build
