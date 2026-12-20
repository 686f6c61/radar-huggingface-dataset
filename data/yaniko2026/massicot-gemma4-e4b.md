# Yaniko2026/massicot-gemma4-e4b

## Resumen

massicot-gemma4-e4b es una variante derivada de Gemma 4 E4B (instruction-tuned) adaptada al formato MLX para ejecución en dispositivos Apple silicon. La publica el usuario Yaniko2026 y se utiliza como motor de texto del asistente de la aplicación de escritorio Massicot para macOS. No es un modelo publicado, respaldado ni soportado por Google; se trata de una modificación de terceros sobre la cadena de derivación google/gemma-4-E4B-it-qat-q4_0-unquantized → mlx-community/gemma-4-e4b-it-qat-OptiQ-4bit → esta versión.

El modelo es solo de texto: se han eliminado los pesos de visión y audio respecto al modelo base. Además, la tabla de embeddings por capa se ha recuantizado de 8 a 4 bits con tamaño de grupo 32, y el config.json se ha actualizado en consecuencia. El resto de pesos, el tokenizador y la plantilla de chat permanecen sin cambios. El repositorio ocupa 5,3 GB en disco y se recomienda un Mac con Apple silicon y 16 GB de memoria.

Su relevancia es acotada: es una cuantización específica para inferencia local en macOS con MLX, pensada para reducir huella de memoria en un asistente de escritorio. No se han publicado benchmarks generales de esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4 E4B), cuantizada en MLX; detalles de capas y atención no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (QAT en el modelo base; embeddings por capa recuantizados de 8 a 4 bits, group size 32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con enlace a la licencia de Gemma 4 de Google) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 4 E4B en su variante instruction-tuned y con cuantización consciente del entrenamiento (QAT) procedente del modelo base de Google DeepMind. Sobre esa base, mlx-community aplicó cuantización con mlx-optiq a 4 bits, y esta versión añade dos cambios: eliminación de los módulos de visión y audio (queda solo texto) y recuantización de la tabla de embeddings por capa de 8 a 4 bits con group size 32. El config.json se ajustó para reflejar ambos cambios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones técnicas adicionales en esta derivación más allá de la propia cuantización MLX y la poda de modalidades.

## Capacidades

- Generación de texto conversacional en modo instruction-tuned, con plantilla de chat incluida y sin cambios respecto al modelo base.
- Razonamiento y respuesta a instrucciones en un único turno o en conversaciones multi-turno, limitado por la ventana de contexto no documentada.
- Generación de código y tareas de lenguaje general, asumiendo las capacidades heredadas de Gemma 4 E4B (no verificadas en esta versión).
- Sin soporte de visión ni audio: los pesos correspondientes se han eliminado explícitamente.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de escritorio en macOS: es el uso previsto por el autor, integrado en la app Massicot como motor de texto en local con MLX, aprovechando la aceleración de Apple silicon y un consumo de memoria de unos 6 GB.
- Procesamiento de texto offline en portátiles Apple: al ejecutarse íntegramente en local con 16 GB de RAM recomendados, sirve para tareas de redacción, resumen o reescritura sin conexión a servicios externos.
- Prototipado de aplicaciones MLX: como ejemplo funcional de cuantización 4 bits con recuantización de embeddings, útil para desarrolladores que quieran replicar el pipeline sobre otros modelos Gemma.
- Generación de texto en entornos con requisitos de privacidad: al no requerir envío de datos a la nube, encaja en flujos donde el contenido no puede salir del dispositivo.
- Evaluación comparativa de cuantizaciones: permite medir el impacto de recuantizar los embeddings de 8 a 4 bits frente al modelo mlx-community original en tareas concretas de la aplicación.
- Chat conversacional embebido en herramientas de desarrollo para macOS: con la plantilla de chat intacta, puede integrarse en asistentes de edición o documentación local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ejecutó ningún benchmark general sobre esta versión.

## Requisitos de hardware

- Memoria en uso estimada: aproximadamente 6 GB según la model card; el repositorio ocupa 5,3 GB en disco.
- Hardware recomendado: Mac con Apple silicon y 16 GB de memoria unificada.
- GPU compatibles: exclusivamente Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no hay soporte documentado para GPU NVIDIA o AMD.
- Cabe en equipos de consumo: sí, en Mac con 16 GB o más de memoria unificada.
- Opciones de despliegue: librería MLX (mlx-lm) en macOS; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Formato |
|---|---|---|---|---|---|
| Yaniko2026/massicot-gemma4-e4b | No disponible | No disponible | Solo texto | Apache 2.0 | MLX safetensors 4 bits |
| mlx-community/gemma-4-e4b-it-qat-OptiQ-4bit | No disponible | No disponible | Texto, visión y audio (según modelo base) | Apache 2.0 | MLX safetensors 4 bits |
| google/gemma-4-E4B-it-qat-q4_0-unquantized | No disponible | No disponible | Texto, visión y audio | Apache 2.0 | Pesos sin cuantizar |

La diferencia principal frente al modelo de mlx-community es la eliminación de visión y audio y la recuantización de los embeddings por capa, lo que reduce el tamaño a cambio de perder modalidades y, potencialmente, algo de calidad en las representaciones. No hay datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- No es un modelo oficial de Google: es una modificación de terceros sin respaldo ni soporte de Google DeepMind.
- Sin benchmarks: no hay evidencia publicada de que la recuantización de embeddings de 8 a 4 bits preserve la calidad del modelo base; conviene validar en la tarea concreta.
- Riesgo de alucinación: la propia model card advierte de que, como cualquier modelo de lenguaje, puede equivocarse y que hay que verificar las salidas.
- Sin visión ni audio: cualquier caso de uso multimodal queda descartado en esta versión.
- Contexto e idiomas no documentados: no se puede planificar el uso en escenarios que dependan de ventanas largas o de idiomas específicos sin medirlos antes.
- Ejecución restringida a Apple silicon con MLX: no es portable a otros entornos de inferencia sin reconversión.
- Licencia: Apache 2.0 según el repositorio, con enlace a la licencia de Gemma 4 de Google; deben revisarse las condiciones de uso de la marca Gemma, que es trademark de Google LLC.
- Repositorio sin descargas ni likes en el momento de la consulta: madurez y mantenimiento no verificables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yaniko2026/massicot-gemma4-e4b
- Modelo base inmediato: https://huggingface.co/mlx-community/gemma-4-e4b-it-qat-OptiQ-4bit
- Modelo original de Google DeepMind: https://huggingface.co/google/gemma-4-E4B-it-qat-q4_0-unquantized
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
