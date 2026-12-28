# ragrawal36/relay-lm-sft

## Resumen

ReLay-LM SFT es un checkpoint de pesos nativos resultante de un ajuste supervisado (SFT) realizado en el paso 100.000 sobre el modelo base Qwen/Qwen3-4B, desarrollado por el usuario ragrawal36 en el contexto del proyecto Retrieval Layers. El modelo está orientado a tareas de recuperación (retrieval) y funciona como inicialización para entrenamiento posterior mediante RL conjunta o con codificador congelado.

El checkpoint se distribuye en formato Orbax bajo la ruta `qwen3_mem_embed/100000/` y está pensado para su uso dentro del repositorio Retrieval Layers, que emplea JAX. Incluye únicamente los pesos del modelo, sin el estado del optimizador ni el cursor de datos del SFT. Para inferencia con vLLM, la model card remite al modelo ReLay-LM RL300.

Es relevante como pieza intermedia de un pipeline de entrenamiento de recuperación aumentada sobre Qwen3-4B, aunque no se publican especificaciones detalladas de licencia, idiomas o cuantizaciones en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-4B); detalles especificos no disponibles |
| Parametros totales | no disponible (modelo base Qwen3-4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Orbax (checkpoint JAX bajo `qwen3_mem_embed/100000/`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso, y se inicializa además con Qwen/Qwen3-Embedding-0.6B como modelo base secundario. El checkpoint corresponde a un ajuste supervisado en el paso 100.000, entrenado presumiblemente con los datasets `ragrawal36/relay-lm-sft-scienceqa`, `ragrawal36/relay-lm-sft-diverseqa`, `ragrawal36/relay-lm-sft-misc-qa` y `ragrawal36/relay-lm-sft-synthetic-multihop`, orientados a preguntas de ciencia, QA diversa y razonamiento multihop sintético.

No se proporcionan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO. El entrenamiento se integra en el repositorio Retrieval Layers bajo un stack JAX/Orbax, con receta de RL posterior (`train/rl rl300`) y soporte para RL conjunta o con codificador congelado. Los arrays de pesos conservan su precisión original.

## Capacidades

- Generación de texto y respuesta a preguntas dentro de un pipeline de recuperación.
- Capacidades de razonamiento multihop, según los datasets sintéticos empleados en el SFT.
- Integración con un codificador de embeddings (Qwen3-Embedding-0.6B) para tareas de retrieval.
- Punto de partida para entrenamiento RL dentro del repositorio Retrieval Layers.
- Soporte de tool calling, agentes o capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Experimentación en retrieval aumentado: el modelo sirve como inicialización para RL conjunto o con codificador congelado en el repositorio Retrieval Layers, en flujos de investigación sobre recuperación y generación.
- Investigación en QA multihop: entrenado con datos sintéticos de razonamiento multihop, es adecuado para estudiar mejoras en cadenas de razonamiento largas en tareas de QA.
- Reproducción de experimentos SFT: el checkpoint permite reproducir o continuar entrenamientos supervisados en JAX/Orbax a partir del paso 100.000.
- Base para fine-tuning posterior: al derivar de Qwen3-4B, puede reutilizarse como punto de partida en pipelines de ajuste específicos de dominio.
- Evaluación comparativa de pipelines de recuperación: útil para medir el efecto del SFT y del RL en métricas de recall y precisión.
- Desarrollo de sistemas de búsqueda semántica experimental: combinado con el codificador de embeddings, permite prototipar flujos de recuperación en investigación.
- No se documentan casos de uso en producción; para inferencia con vLLM se recomienda el checkpoint ReLay-LM RL300.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 17.2 GB en total, lo que sugiere pesos en precisión alta (por ejemplo, bf16/fp32 en múltiples componentes).
- GPU recomendadas: no disponible. Por tamaño del repositorio, se requeriría una GPU con al menos 24 GB de VRAM para cargar los pesos en memoria.
- Cabe en consumer GPU: probablemente en GPUs de 24 GB o superiores, pero no confirmado en la documentación.
- Opciones de despliegue: el checkpoint está en formato Orbax para JAX; la model card recomienda usar ReLay-LM RL300 para inferencia con vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ReLay-LM SFT | no disponible (base Qwen3-4B) | no disponible | no disponible | Hugging Face (ragrawal36) |
| Qwen/Qwen3-4B | 4B (base) | no disponible | no disponible en la informacion | Hugging Face |
| ReLay-LM RL300 | no disponible | no disponible | no disponible | Hugging Face (ragrawal36) |

## Limitaciones y advertencias

- No se especifica licencia, lo que impide confirmar el uso comercial.
- El checkpoint contiene solo pesos, sin optimizador ni cursor de datos; no es directamente utilizable fuera del stack Orbax/JAX sin conversión.
- No hay información sobre sesgos, alucinación o calidad multilingüe.
- Al basarse en Qwen3-4B, hereda las limitaciones del modelo base, no documentadas en esta ficha.
- Recomendado para investigación y experimentación, no para producción sin validación previa.
- No hay resultados de benchmarks que permitan evaluar su rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ragrawal36/relay-lm-sft
- Repositorio Retrieval Layers: https://github.com/rohunagrawal/retrieval-layers/tree/refactor/retrieval-layers-layout
- Directorio de entrenamiento RL: https://github.com/rohunagrawal/retrieval-layers/tree/refactor/retrieval-layers-layout/train/rl
- ReLay-LM RL300: https://huggingface.co/ragrawal36/relay-lm
- Colección Retrieval Layers: https://huggingface.co/collections/ragrawal36/retrieval-layers-6b31f5552edbba71149e3e41
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
