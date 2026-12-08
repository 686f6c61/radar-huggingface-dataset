# Saladin2/fable-manual-1b

## Resumen

fable-manual-1b es un experimento de edición manual de pesos publicado por el usuario Saladin2 en Hugging Face. No se trata de un modelo entrenado de forma convencional, sino de una modificación directa de tensores realizada sin descenso de gradiente: se combinaron las tensores de atención (y otros) de un modelo derivado de Fable con 72 tensores feed-forward provenientes de MiniCPM5-1B. El resultado se distribuye como un archivo GGUF cuantizado en Q4_K_M.

La relevancia del proyecto es metodológica más que práctica: explora si es posible mejorar el comportamiento de un modelo mediante cirugía de pesos selectiva en lugar de reentrenamiento. El autor reporta 8/10 aciertos en un conjunto propio de 10 tareas frente a 5/10 del modelo de partida, pero advierte explícitamente que la muestra es demasiado pequeña para concluir una mejora general.

En el momento de redactar esta ficha, los pesos del modelo no están disponibles en el repositorio: el autor indica que el archivo GGUF editado está en proceso de localización y que antes de publicarlo debe confirmar los derechos y licencias de los modelos de origen y verificar el hash exacto del archivo. Por tanto, se trata de una ficha de un artefacto experimental con disponibilidad pendiente, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (basada en MiniCPM5-1B), 24 capas |
| Parametros totales | Aproximadamente 1.100 millones (1,1 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (unica cuantizacion publicada) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de MiniCPM5-1B: un transformer denso de 24 capas y aproximadamente 1.100 millones de parámetros. Sobre esa base, el autor realizó una edición manual de pesos sin descenso de gradiente, sustituyendo 72 tensores feed-forward por los de MiniCPM5-1B y combinando tensores de atención y otros componentes de un modelo derivado de Fable. No se documenta ningún proceso de preentrenamiento, ajuste supervisado, RLHF ni DPO asociado a esta variante.

La innovación técnica declarada es precisamente el método: edición directa de tensores en lugar de entrenamiento. El autor enlaza un repositorio de experimentos (llm-weight-editing) con la metodología y los resultados registrados. La evaluación se realizó sobre un conjunto propio de 10 tareas retenidas, con 8/10 aciertos frente a 5/10 del modelo de partida; el propio autor señala que el tamaño muestral es insuficiente para establecer una mejora generalizable. No se especifican datos de entrenamiento, composición del dataset ni número de tokens.

## Capacidades

- Generación de texto: es la tarea declarada en el pipeline (text-generation).
- Razonamiento y tareas de formato corto: el conjunto de evaluación propio sugiere cierta capacidad en tareas acotadas, aunque sin datos públicos que lo confirmen.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Al ser un derivado de MiniCPM5-1B, podría heredar parte de las capacidades del modelo base, pero no hay documentación que lo verifique en esta variante editada.

## Casos de uso

- Investigación en edición de pesos: el caso de uso principal es reproducir y auditar el experimento de cirugía de tensores, comparando el comportamiento del modelo editado con el de MiniCPM5-1B original sobre el mismo conjunto de tareas.
- Estudio de metodologías sin gradiente: sirve como referencia para investigadores que exploran alternativas al fine-tuning clásico en modelos de ~1 B de parámetros.
- Pruebas de concepto en entornos con recursos limitados: un GGUF Q4_K_M de ~1 B puede ejecutarse en hardware modesto para validar pipelines de inferencia local.
- Evaluación de riesgos de procedencia: útil para estudiar cómo se comportan artefactos derivados de modelos con licencias no confirmadas antes de su publicación.
- Docencia sobre trazabilidad de modelos: ejemplo práctico de por qué los hashes SHA-256 y la verificación de licencias son pasos críticos antes de distribuir pesos.
- Benchmarking de conjuntos de evaluación pequeños: permite analizar la fiabilidad estadística de resultados obtenidos con 10 tareas y su extrapolación indebida.

## Benchmarks y rendimiento

| Conjunto | Modelo editado | Modelo de partida | Notas |
|---|---|---|---|
| Conjunto propio de 10 tareas (held-out) | 8/10 | 5/10 | Muestra pequeña; el autor no lo considera evidencia de mejora general |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~1,1 B en Q4_K_M ocupa aproximadamente 0,7-0,9 GB de pesos; con overhead de contexto, cabe holgadamente en GPUs de 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también puede ejecutarse en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, e incluso en sistemas integrados.
- Opciones de despliegue: llama.cpp y Ollama son las vías naturales para GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| fable-manual-1b | ~1,1 B | No disponible | No disponible | Pesos no publicados actualmente | Experimento de edición de pesos |
| MiniCPM5-1B | ~1,1 B | No disponible en esta ficha | No disponible en esta ficha | Modelo base público | Fuente de la arquitectura y de 72 tensores FFN |
| Modelo derivado de Fable | No disponible | No disponible | No disponible | No disponible | Fuente de tensores de atención |

No se dispone de datos suficientes para comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- Los pesos no están disponibles en el repositorio en el momento de la consulta; el autor indica que el GGUF editado está pendiente de localización.
- La licencia no está declarada y el propio autor advierte que debe confirmar los derechos de los modelos de origen (MiniCPM5-1B y el modelo derivado de Fable) antes de publicar; el uso comercial es incierto.
- La evaluación se basa en 10 tareas, muestra insuficiente para inferir mejoras generales; riesgo alto de sobreajuste a ese conjunto concreto.
- No hay información sobre sesgos, alucinación, idiomas soportados ni longitud de contexto.
- El método de edición manual de pesos no cuenta con validación independiente ni revisión por pares.
- Antes de usar el archivo, conviene verificar el SHA-256 esperado (`907fe08c...`) frente al archivo descargado, dado que la procedencia es experimental.
- No apto para producción sin una evaluación propia y sin aclaración legal de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Saladin2/fable-manual-1b
- Repositorio del experimento: https://github.com/Sal-sal-sal/llm-weight-editing
