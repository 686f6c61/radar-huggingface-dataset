# SU-IKA/Qwen4-JP-35B-A3B-1.0

## Resumen

Qwen4-JP-35B-A3B-1.0 es un ajuste fino en japonés del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario SU-IKA y publicado bajo licencia Apache 2.0. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token, diseñado para mejorar el rendimiento en japonés mediante la sustitución del tokenizador y el reentrenamiento selectivo de componentes del modelo.

La innovación principal reside en el reemplazo de 60.601 tokens poco utilizados en japonés por 51.575 compuestos japoneses, manteniendo los identificadores originales para preservar la coherencia con el mecanismo de embeddings n-gram (PLE). Esto reduce el número de tokens necesarios para representar texto japonés en aproximadamente un 10%, mejorando la eficiencia y el rendimiento en tareas en japonés.

El modelo se distribuye exclusivamente en formato GGUF con cinco niveles de cuantización, lo que facilita su despliegue en llama.cpp, Ollama y otras herramientas compatibles. Es relevante para desarrolladores que necesitan un modelo MoE de gran tamaño con buen soporte de japonés e inglés, aunque su licencia permisiva y su enfoque en eficiencia lo hacen adecuado para entornos de producción con recursos de GPU limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4exp), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 56.376.690.560 |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 32.768 tokens probados (modelo base soporta hasta 1.048.576) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors disponible en repo separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 40 capas, 256 expertos y 8 expertos activos por token. El ajuste fino realizado por SU-IKA sustituye 60.601 tokens del vocabulario original (248.320 tokens) por 51.575 compuestos japoneses, manteniendo los identificadores para no romper el mecanismo de embeddings n-gram PLE (160.003.584 entradas, de las cuales se actualizaron 5 millones durante el entrenamiento).

El entrenamiento actualizó tres componentes: los embeddings de entrada y salida de los tokens sustituidos, el cuerpo principal y el router; los embeddings n-gram seleccionados; y los pesos de los expertos en 31 de las 40 capas (las 9 restantes conservan los pesos integrados de LoRA). Se utilizaron 180.022.767 tokens de entrenamiento distribuidos en cuatro categorías: 60,89 millones de tokens de texto japonés (Wikipedia), 56,80 millones de diálogo y pensamiento en japonés (LongBlocks traducido), 17,33 millones de ejemplos de tokens añadidos y 45,00 millones de inglés y código (WikiText-103 y the-stack-smol-xl).

## Capacidades

- Generación de texto en japonés e inglés con vocabulario optimizado para japonés.
- Razonamiento y comprensión lectora en tareas de opción múltiple (MMLU, ARC-Challenge, HellaSwag, JMMLU).
- Resolución de problemas matemáticos (MATH-500) con instrucciones en japonés y formato de respuesta extraíble.
- Capacidad de diálogo multi-turno y modo de pensamiento (thinking), según los datos de entrenamiento que incluyen diálogo y pensamiento en japonés.
- Soporte de tool calling y function calling heredado del modelo base Qwen4-35B-A3B (no verificado explícitamente en la model card).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no verificadas en la model card).
- Capacidades multilingües limitadas a japonés e inglés; no se midió rendimiento en otros idiomas.
- Capacidad de visión no disponible en esta distribución: los pesos de imagen y las claves visuales no están incluidos, aunque el modelo base y llama.cpp b12969 soportan entrada de imagen con la misma arquitectura que Qwen3-VL.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 32.768 tokens, suficiente para historiales de soporte extensos, y su tokenizador optimizado reduce el coste por consulta al necesitar aproximadamente un 10% menos de tokens que el modelo base para el mismo texto japonés.
- Generación de documentación técnica en japonés: adecuado para redactar manuales, guías y documentación de producto, con la ventaja de que el vocabulario de compuestos japoneses mejora la cobertura de términos técnicos y reduce la fragmentación de tokens.
- Procesamiento de textos legales o administrativos japoneses: la ventana de contexto de 32.768 tokens permite analizar contratos o expedientes completos, y el ajuste en japonés mejora la coherencia en la generación de resúmenes y extracción de información.
- Asistente de código con soporte de inglés y código: aunque el entrenamiento en código es limitado (45 millones de tokens de the-stack-smol-xl), el modelo puede integrarse en pipelines de CI/CD para generar fragmentos de código, explicar errores o sugerir correcciones, especialmente en proyectos con documentación en japonés.
- Traducción japonés-inglés y inglés-japonés: el modelo maneja ambos idiomas y puede emplearse para traducción asistida, aunque no se han publicado métricas específicas de calidad de traducción.
- Educación y tutoría en japonés: el modelo puede resolver problemas matemáticos con instrucciones en japonés y presentar el resultado en formato extraíble, lo que facilita su integración en plataformas de aprendizaje automatizado.
- Investigación en procesamiento de lenguaje japonés: útil como modelo de referencia para experimentos de tokenización y eficiencia en japonés, dado que la model card documenta el proceso de sustitución de tokens y las métricas de bits per byte.

## Benchmarks y rendimiento

| Tarea | Problemas | Este modelo | Modelo base | Diferencia |
|---|---:|---:|---:|---:|
| MMLU (5-shot) | 14.042 | 0,8121 | 0,8188 | −0,0067 |
| ARC-Challenge (25-shot) | 1.172 | 0,9505 | 0,9590 | −0,0085 |
| HellaSwag (10-shot) | 10.042 | 0,8924 | 0,9025 | −0,0101 |
| JMMLU (0-shot) | 1.420 | 0,6852 | 0,6239 | +0,0613 |
| MATH-500 | 500 | 0,5980 | 0,5700 | +0,0280 |

Además, se midió bits per byte en 120 documentos no utilizados en entrenamiento:

| Conjunto | BF16 original | Este modelo | Diferencia |
|---|---:|---:|---:|
| Texto japonés | 0,86505 | 0,83473 | −3,5% |
| Diálogo japonés | 0,68059 | 0,53139 | −21,9% |
| Inglés y código | 0,64152 | 0,55237 | −13,9% |

## Requisitos de hardware

- VRAM estimada para inferencia: 36,08 GB (Q4_K_M), 41,02 GB (Q5_K_M), 51,31 GB (Q6_K), 59,99 GB (Q8_0), 112,81 GB (BF16).
- GPU recomendadas: RTX PRO 6000 (96 GB) para Q8_0 con contexto de 32.768 tokens y 8 solicitudes en paralelo; A100 80 GB o H100 80 GB para cuantizaciones Q6_K y Q8_0; para Q4_K_M y Q5_K_M puede ser suficiente una GPU de 48 GB (A6000, RTX 6000 Ada) o incluso 40 GB con contexto reducido.
- Cabe en GPU de consumo: Q4_K_M (36,08 GB) no cabe en GPUs de 24 GB; requiere al menos 40 GB de VRAM o uso de memoria del sistema con llama.cpp (offloading parcial). No se ha probado en GPUs de consumo en la model card.
- Opciones de despliegue: llama.cpp (versión b12969 o superior, arquitectura qwen4exp), Ollama (sujeto a que su llama.cpp interno soporte qwen4exp), LM Studio y llama-cpp-python (misma dependencia), transformers y vLLM requieren los pesos en safetensors del repositorio separado.
- Latencia y throughput: no disponibles. La model card menciona ejecución en RTX PRO 6000 con 8 solicitudes en paralelo y contexto de 32.768 tokens, pero no proporciona métricas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-JP-35B-A3B-1.0 | 56,38 B totales, ~3 B activos | 32.768 probados (base: 1.048.576) | Apache 2.0 | GGUF | Ajuste japonés, sin visión |
| Qwen/Qwen4-35B-A3B (base) | 56,38 B totales, ~3 B activos | 1.048.576 | Apache 2.0 | Safetensors, GGUF | Modelo original, mejor MMLU/ARC/HellaSwag, peor JMMLU |
| Qwen3.8-JP-9B-Distill | No disponible | No disponible | No disponible | No disponible | Modelo previo del mismo autor, usado para el tokenizador japonés |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada. La comparativa se limita al modelo base y al modelo previo del autor.

## Limitaciones y advertencias

- Los benchmarks publicados miden solo comprensión en opción múltiple y matemáticas; no se evaluó calidad de generación larga, diálogo ni seguimiento de instrucciones.
- La evaluación se realizó únicamente con la cuantización Q8_0; las otras cuatro cuantizaciones no se midieron individualmente.
- La entrada de imagen no está disponible en esta distribución porque faltan los pesos visuales y las claves de imagen.
- El contexto probado es de 32.768 tokens, muy inferior al máximo de 1.048.576 del modelo base.
- Pueden aparecer mezclas de inglés o caracteres chinos simplificados en las respuestas en japonés, con mayor tendencia al inglés que al chino simplificado.
- En temas relacionados con China, el modelo puede adoptar la posición del gobierno chino; este comportamiento no ha sido verificado.
- El conocimiento general del modelo es limitado, según la propia model card.
- No se midió el rendimiento ni el recuento de tokens en idiomas distintos del japonés.
- El vocabulario contiene 9.026 tokens sin cadena asociada (1.000 reservados para números, 8.026 sin asignar), que nunca se emiten.
- El campo `general.name` aparece como `Out` por el directorio de trabajo durante la conversión; no afecta al funcionamiento.
- La licencia Apache 2.0 se aplica al modelo, pero los datos de entrenamiento tienen condiciones propias: Wikipedia y LongBlocks (CC BY-SA 4.0), Tatoeba (CC0 y CC BY 2.0 FR), WikiText-103 (CC BY-SA 3.0) y the-stack-smol-xl (condiciones por código).
- El soporte en Ollama, LM Studio y llama-cpp-python depende de que la versión interna de llama.cpp reconozca la arquitectura qwen4exp; no fue probado por el autor en esas herramientas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SU-IKA/Qwen4-JP-35B-A3B-1.0
- Pesos en safetensors: https://huggingface.co/SU-IKA/Qwen4-JP-35B-A3B-1.0-safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo del autor (tokenizador japonés): https://huggingface.co/SU-IKA/Qwen3.8-JP-9B-Distill
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset LongBlocks: https://huggingface.co/datasets/utter-project/LongBlocks
- Dataset WikiText-103: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset the-stack-smol-xl: https://huggingface.co/datasets/bigcode/the-stack-smol-xl
- Tatoeba: https://tatoeba.org/
