# NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42

## Resumen

`ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42` es un ajuste fino completo (full fine-tuning) de `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, un modelo de 3.429.006.336 parámetros publicado por NexaNLP el 24 de diciembre de 2026. El checkpoint está especializado en una tarea de extracción de relaciones entre entidades (cross-document relation extraction, CrossRE) sobre el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics`, entrenado con semilla 42 y sin el prefijo `Sentence:` en las entradas, lo que sitúa el entrenamiento en una condición experimental concreta.

El modelo no es de propósito general: es un checkpoint de investigación de baja difusión (0 descargas, 0 likes en el momento de la consulta, repositorio de 6,9 GB) diseñado para evaluar el comportamiento de un modelo pequeño de la familia Ministral-3 sobre una tarea de recuperación de relaciones en documentos periodísticos y políticos. Su interés técnico reside en el tamaño reducido (3,4 B parámetros) combinado con un ajuste fino específico de dominio y una evaluación sistemática en diez condiciones guardadas en `evaluation/`.

La información pública disponible es escasa: el README no detalla arquitectura interna, datos de entrenamiento, licencia explícita ni idiomas soportados. La licencia aplicable depende de la del modelo base según indica la propia model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Derivada de Ministral-3 (modelo base `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`); detalles internos no disponibles |
| Parámetros totales | 3.429.006.336 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en BF16 según el nombre del modelo base) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible explícitamente; la model card remite a la licencia del modelo base |
| Formato de pesos | safetensors (tamaño del repo: 6,9 GB) |

## Arquitectura y entrenamiento

El modelo se presenta como un ajuste fino completo del checkpoint `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly`, un derivado inst ruido de la familia Ministral-3 de Mistral AI. No se especifica si el ajuste congeló alguna componente o si modificó todas las capas, aunque el término «full fine-tuning» indica actualización de todos los pesos. El checkpoint final contiene 3.429.006.336 parámetros, coherente con un modelo dense de 3 B clase.

El entrenamiento se realizó sobre el dataset `fahmidiqbal/crossre_without_instructions_news-politics`, una variante de CrossRE en la que las entradas incluyen el prefijo `Sentence:` y se centra en noticias y política. El sufijo `autoregressive-seed42` indica una condición de evaluación de generación autorregresiva con semilla fija. La model card menciona que se guardaron diez condiciones de evaluación en el directorio `evaluation/` del repositorio, pero no publica los datos de entrenamiento (número de tokens, composición, uso de RLHF/DPO, etc.) ni innovaciones técnicas específicas.

## Capacidades

- Generación de texto autoregresiva sobre el modelo base Ministral-3.
- Extracción de relaciones entre entidades (CrossRE) en el dominio de noticias y política, bajo la condición sin prefijo `Sentence:`.
- Instrucciones ausentes: el entrenamiento se realizó según el nombre del artefacto «without instructions», orientado a tareas de recuperación y no a conversación general.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en extracción de relaciones: el checkpoint permite reproducir y comparar los resultados de la condición experimental concreta (semilla 42, sin prefijo `Sentence:`) frente a otras condiciones guardadas en `evaluation/`.
- Benchmarking de modelos de 3 B en tareas de IE: sirve para medir cuánto rinde un modelo dense pequeño cuando se ajusta completamente a un corpus de noticias y política, en lugar de usar un modelo de propósito general.
- Análisis de noticias y política en bases documentales: el modelo puede aplicarse a la extracción de pares de entidades relacionadas en artículos periodísticos, aunque no hay datos de rendimiento que confirmen la calidad en producción.
- Experimentos de ablación sobre prompts: al eliminar la instrucción, el checkpoint permite medir el efecto de la formulación de entrada en tareas CrossRE.
- Reproducibilidad académica: la semilla fija (42) y el conjunto de diez condiciones facilitan la réplica de resultados en entornos de investigación controlados.
- Punto de partida para otros ajustes finos: al ser un full fine-tuning sobre Ministral-3-3B, puede reutilizarse como base para adaptar a otros dominios o lenguas si la licencia lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 7 GB de pesos (3,43 B parámetros × 2 bytes), más memoria para KV cache y activaciones; no disponible el detalle exacto por contexto.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5 GB de pesos.
- GPU recomendadas: para BF16 en contexto corto, GPUs consumer con 8–12 GB (RTX 3060 Ti, RTX 4070, RTX 3080) pueden ser suficientes; en contextos largos o con batch grande, se recomienda RTX 4090, A10, L4 o A100.
- Cabe en GPU consumer: sí, previsiblemente en modelos con 8 GB o más en BF16 y con 4–6 GB en cuantización de 8 bits.
- Opciones de despliegue: al usar safetensors, puede cargarse con `transformers`, vLLM, TGI o convertirse a GGUF para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42` | 3,43 B | no disponible | no disponible (hereda la del base) | Hugging Face, repositorio de 6,9 GB |
| `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly` (modelo base) | ~3,4 B | no disponible | no disponible | Hugging Face |
| Modelos Ministral-3 generales | ~3 B | no disponible | licencia asociada a Ministral-3 (no detallada aquí) | Hugging Face |
| Modelos de CrossRE de 3 B de propósito general | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información suministrada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un ajuste fino sobre un corpus de noticias y política, puede heredar sesgos del dataset y de la prensa recogida.
- Riesgo de alucinación: no se han publicado evaluaciones; en tareas de extracción de relaciones, la generación autorregresiva puede producir entidades o relaciones inexistentes.
- Limitaciones de contexto o idioma: no disponibles; el dataset base es en inglés (noticias y política), lo que limita la aplicabilidad a otros idiomas.
- Restricciones de licencia: la licencia del checkpoint no se especifica; la model card remite a la licencia del modelo base, por lo que su uso comercial depende de la licencia de `Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly` y de Ministral-3.
- Caveats para producción: repositorio con 0 descargas y evaluaciones no publicadas; no está validado para uso fuera de la tarea experimental CrossRE. El modelo se entrenó sin instrucciones y sin prefijo `Sentence:`, por lo que su comportamiento fuera de esa condición puede degradarse.
- El directorio `evaluation/` contiene resultados, pero no se han incluido ni resumido en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/NexaNLP/ministral3-3b-crossre-news-politics-nosentence-without-instructions-autoregressive-seed42
- Modelo base: https://huggingface.co/Aratako/Ministral-3-3B-Instruct-2512-BF16-TextOnly
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Los resultados de búsqueda web proporcionados no contienen enlaces relevantes sobre el modelo (solo referencias a reparación de porcelana y cuidado de vajilla).
