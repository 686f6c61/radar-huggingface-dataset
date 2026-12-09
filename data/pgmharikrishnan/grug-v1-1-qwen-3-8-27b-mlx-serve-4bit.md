# pgmharikrishnan/grug-v1.1-qwen-3.8-27b-MLX-Serve-4bit

## Resumen

grug-v1.1-qwen-3.8-27b-MLX-Serve-4bit es una cuantización de 4 bits en formato MLX del modelo ProCreations/grug-v1.1-qwen-3.8-27b, publicada por el usuario pgmharikrishnan. El modelo base pertenece a la familia Qwen (etiquetado como qwen3_5 en el repositorio) y cuenta con 26.895.993.856 parámetros reales según los safetensors, lo que lo sitúa en la categoría de modelos densos de aproximadamente 27B. Esta versión está pensada específicamente para su uso con la librería mlx-serve sobre hardware Apple Silicon.

El paquete es exclusivamente de texto: no incluye los recursos de visión del modelo de origen, por lo que las capacidades multimodales del modelo base no están disponibles en esta distribución. La cuantización es de tipo afín de 4 bits con tamaño de grupo 64, manteniendo normas, escalas y sesgos en BF16. El resultado es un payload de 15,13 GB (14,09 GiB) en safetensors, una reducción sustancial frente a los pesos en precisión completa.

Su relevancia es práctica: permite ejecutar un modelo de ~27B en equipos con memoria unificada de Apple a través de mlx-serve, con una licencia Apache-2.0 heredada del modelo base que facilita el uso comercial. El repositorio es de reciente creación (septiembre de 2026) y tiene un volumen de descargas bajo (29), por lo que debe considerarse una distribución de nicho dentro del ecosistema MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, etiqueta qwen3_5); detalles internos no disponibles |
| Parametros totales | 26.895.993.856 (26,9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Afín de 4 bits, grupo de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de aproximadamente 27B parámetros, etiquetado en el repositorio como perteneciente a la familia Qwen 3.5. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens procesados ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifican innovaciones arquitectónicas concretas como atención lineal, decodificación especulativa o mecanismos híbridos; estos datos no están disponibles en la información consultada.

La contribución de esta ficha es la cuantización: se aplica cuantización afín de 4 bits con tamaño de grupo 64 sobre los pesos del modelo base, preservando normas, escalas y sesgos en BF16 para limitar la degradación numérica. El resultado se empaqueta en formato MLX, optimizado para el stack de Apple (Metal y memoria unificada), y se distribuye mediante la librería mlx-serve, que requiere la versión v26.10.2 o superior. Al ser una cuantización post-entrenamiento, no hay entrenamiento adicional ni ajuste fino en esta versión.

## Capacidades

- Generación de texto conversacional y continuación de texto, según el pipeline declarado (text-generation) y la etiqueta conversational.
- Razonamiento y conocimiento general propios del modelo base de ~27B; el alcance exacto no está documentado en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: ausentes por diseño; esta distribución es text-only y no incluye los recursos visuales del modelo de origen.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede desplegarse con mlx-serve sobre Apple Silicon y mantener conversaciones multi-turno sin conexión a servicios externos, aprovechando la memoria unificada del equipo para cargar los 15,13 GB de pesos cuantizados.
- Prototipado de aplicaciones de texto en entornos Apple: desarrolladores que trabajan en macOS pueden integrar el modelo mediante el comando `mlx-serve serve` y validar prompts, formatos de salida y flujos conversacionales antes de migrar a infraestructura GPU.
- Generación de contenido y redacción asistida: adecuado para tareas de resumen, reescritura y generación de borradores en local, con la ventaja de que los datos no salen del dispositivo.
- Investigación sobre cuantización: sirve como punto de comparación para estudiar la degradación de calidad de una cuantización afín de 4 bits con grupo 64 frente al modelo base en BF16, especialmente en tareas de razonamiento y generación larga.
- Evaluación de la librería mlx-serve: útil para equipos que quieran probar el rendimiento y la estabilidad de mlx-serve v26.10.2 o superior con un modelo de ~27B en hardware consumer de Apple.
- Despliegue de bajo coste en estaciones de trabajo Mac: para tareas internas de generación de texto donde no se requiere visión ni latencia de centro de datos, el paquete ofrece una alternativa con licencia Apache-2.0 y sin dependencias de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que los benchmarks están pendientes de una repetición reproducible ("Benchmarks pending a reproducible rerun").

## Requisitos de hardware

- VRAM/memoria estimada: el payload de safetensors es de 15,13 GB (14,09 GiB); se necesita memoria adicional para el contexto KV y el runtime, por lo que se recomienda al menos 18-24 GB de memoria unificada disponible.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente (por ejemplo, chips M-series Pro, Max o Ultra). No está diseñado para GPU NVIDIA ni CUDA.
- GPU consumer: no aplica en el sentido habitual; el equivalente es la memoria unificada del SoC de Apple. Un Mac con 16 GB podría quedar muy justo; 24 GB o más es lo aconsejable.
- Opciones de despliegue: mlx-serve v26.10.2 o superior, mediante `mlx-serve serve --model pgmharikrishnan/grug-v1.1-qwen-3.8-27b-MLX-Serve-4bit`. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| grug-v1.1-qwen-3.8-27b-MLX-Serve-4bit | 26,9B | No disponible | 4 bits afín (MLX) | Apache-2.0 | Hugging Face, formato MLX |
| ProCreations/grug-v1.1-qwen-3.8-27b (base) | 26,9B (aprox.) | No disponible | BF16 (presumiblemente) | Apache-2.0 | Hugging Face |
| Alternativas de ~27B en MLX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- La cuantización de 4 bits puede introducir degradación de calidad respecto al modelo base en BF16, especialmente en tareas de razonamiento matemático, código y generación de alta precisión; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El paquete es text-only: no incluye visión, aunque el modelo de origen pudiera tenerla.
- No hay información sobre sesgos, idiomas soportados ni comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos de esta escala; no se han publicado evaluaciones de fidelidad factual.
- La longitud de contexto no está documentada, lo que impide planificar cargas con ventanas largas.
- Dependencia estricta de mlx-serve v26.10.2 o superior y de hardware Apple; no es portable a CUDA sin conversión adicional.
- El repositorio tiene muy poca tracción (29 descargas, 0 likes) y benchmarks pendientes, por lo que su madurez para producción no está validada.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales, no detalladas aquí.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pgmharikrishnan/grug-v1.1-qwen-3.8-27b-MLX-Serve-4bit
- Modelo base: https://huggingface.co/ProCreations/grug-v1.1-qwen-3.8-27b
