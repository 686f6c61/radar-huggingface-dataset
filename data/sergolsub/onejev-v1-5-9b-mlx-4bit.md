# sergolsub/onejev-v1.5-9B-MLX-4bit

## Resumen

OneJev1.5 9B (MLX 4-bit) es una conversión cuantizada a 4 bits en formato MLX del modelo OmniJev/OneJev1.5-9B, publicada por el usuario sergolsub. El modelo original es un transformer de 9.409.813.744 parámetros (aproximadamente 9,4 mil millones) orientado a tareas de decisión estructurada: el modelo no genera texto libre, sino que responde a preguntas cerradas sobre un texto de entrada mediante cabeceras de decisión especializadas (tipo sí/no, elección entre categorías y puntuación ordinal). La arquitectura interna se etiqueta como qwen3_5 en los metadatos de Hugging Face, lo que sugiere una base derivada de la familia Qwen.

La relevancia de esta publicación es práctica: reduce el peso en disco de 18,84 GB (bf16 original) a 7,43 GB, lo que permite ejecutar el modelo en Apple Silicon con memoria unificada moderada. El autor reporta métricas de calidad tras la cuantización medidas sobre un conjunto de evaluación propio, con una precisión agregada del 84,4 % en 4 bits frente al 84,4 % del bf16 original, y una perplejidad de calibración de 2,055 frente a 1,988.

El modelo está pensado para integración en pipelines de clasificación y enrutamiento (triage de tickets, detección de intención, asignación a equipos, puntuación de severidad) más que para generación conversacional abierta. La licencia es Apache 2.0, heredada de los pesos originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de metadatos qwen3_5), con cabeceras de decisión especializadas |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (MLX), derivada de una conversión previa a 8 bits; existe versión 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout MLX, 3 shards), más scripts Python de carga (`onejev_mlx.py`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la etiqueta qwen3_5 en los metadatos y del hecho de que el modelo incorpora cabeceras de decisión (`decision_config.json`, `joint_config.json`, `onejev_mlx.py`). El uso mostrado en la model card revela una interfaz `decide(texto, especificación)` en la que cada pregunta se define con un tipo (`noul`, `choice`, `score`) y criterios asociados, y el modelo devuelve una decisión estructurada. Esto apunta a un modelo base de lenguaje con cabeceras de clasificación entrenadas específicamente, no a un modelo generativo de propósito general.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. La conversión a 4 bits se realizó por dequantización desde la conversión 8-bit del mismo autor y requantización afín con el mismo tamaño de grupo, sin reentrenamiento ni cambios de arquitectura. El autor reporta una auditoría de divergencia mediante KL por fila sobre las probabilidades de decisión: KL medio original→4-bit de 1,34e-02 nats (p95 5,16e-02, máximo 9,30e-02) sobre 100 filas.

## Capacidades

- Decisión binaria tipo sí/no mediante el tipo `noul` (por ejemplo, "¿el cliente quiere un reembolso?").
- Elección entre categorías definidas por el usuario mediante el tipo `choice`, con criterios descriptivos por categoría.
- Puntuación ordinal mediante el tipo `score`, con una lista de niveles (por ejemplo, "cosmetic", "annoying", "blocks").
- Procesamiento de texto de entrada en lenguaje natural para tareas de triage y enrutamiento.
- Interfaz programática específica (`OneJev.decide`) con una llamada por tipo de tarea.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Triage de tickets de soporte: clasificar cada mensaje entrante con el tipo `choice` para asignarlo al equipo adecuado (facturación, envíos, técnico), usando los criterios descriptivos que define el operador.
- Detección de intención de reembolso: aplicar el tipo `noul` sobre el texto del cliente para decidir si solicita un reembolso y activar el flujo correspondiente.
- Priorización de incidencias: usar el tipo `score` con niveles de severidad para ordenar la cola de trabajo de un equipo de operaciones.
- Enrutamiento en mesas de ayuda internas: decidir a qué departamento corresponde una solicitud a partir de una descripción breve, sin necesidad de un LLM generativo completo.
- Moderación o etiquetado ligero: clasificar contenido en categorías predefinidas con criterios explícitos, aprovechando que el modelo devuelve una decisión estructurada en lugar de texto libre.
- Ejecución local en portátiles Apple Silicon: al ocupar 7,43 GB en disco y unos 8,24 GB de memoria residente máxima, permite clasificación en local sin depender de la nube, útil para datos sensibles.
- Prototipado de pipelines de decisión: la API `decide` con especificación de criterios permite iterar rápidamente sobre reglas de negocio sin reentrenar.

## Benchmarks y rendimiento

El autor publica una evaluación propia (no benchmarks estándar como MMLU o HumanEval) sobre un conjunto de decisión, comparando las tres versiones medidas en la misma máquina (Mac mini M4 Pro, 48 GB):

| Version | Precision | noul | choice | score | PPL | KL salida vs original | Disco | Latencia mediana |
|---|---|---|---|---|---|---|---|---|
| original (bf16) | 84,4 % | 87,5 % | 80,0 % | 84,0 % | 1,988 | referencia | 18,84 GB | 747 ms |
| 8-bit MLX | 83,3 % | 87,5 % | 80,0 % | 80,0 % | 1,985 | 2,06e-04 | 11,4 GB | 1650 ms |
| 4-bit MLX | 84,4 % | 90,0 % | 80,0 % | 80,0 % | 2,055 | 1,34e-02 | 7,43 GB | 1591 ms |

Divergencia KL por fila sobre probabilidades de decisión (100 filas):

| Par | Media | p95 | Máximo |
|---|---|---|---|
| original → 8-bit | 2,06e-04 | 7,38e-04 | 2,25e-03 |
| 8-bit → 4-bit | 1,37e-02 | 4,69e-02 | 1,04e-01 |
| original → 4-bit | 1,34e-02 | 5,16e-02 | 9,30e-02 |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria residente máxima medida: 8,24 GB en MLX 4-bit (Mac mini M4 Pro, 48 GB).
- Tamaño en disco: 7,43 GB (tres shards safetensors de 4,01 GB, 3,41 GB y el resto de ficheros pequeños).
- Tiempo de carga medido: 5,14 s en la máquina de referencia.
- Latencia de decisión: mediana de 1591 ms; rendimiento sostenido de 1,1 decisiones cortas por segundo.
- Cabe en equipos Apple Silicon con al menos 16 GB de memoria unificada; el autor lo midió en un M4 Pro de 48 GB.
- Despliegue mediante `mlx_lm` y el script `onejev_mlx.py` incluido en el repositorio (requiere `huggingface_hub` para descargar pesos y loader).
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el formato es MLX, específico de Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sergolsub/onejev-v1.5-9B-MLX-4bit | 9,41 B | no disponible | Apache 2.0 | Hugging Face (MLX) | 7,43 GB, 4 bits, API de decisión |
| sergolsub/onejev-v1.5-9B-MLX-8bit | 9,41 B | no disponible | Apache 2.0 | Hugging Face (MLX) | 11,4 GB, 8 bits, misma API |
| OmniJev/OneJev1.5-9B (original) | 9,41 B | no disponible | Apache 2.0 | Hugging Face | 18,84 GB en bf16, referencia de calidad |

No se dispone de información sobre otros modelos comparables de la misma categoría (clasificación por cabeceras de decisión) en la documentación proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: la interfaz está limitada a decisiones estructuradas (`noul`, `choice`, `score`); no se documenta generación de texto libre.
- La evaluación de calidad es propia del autor, sobre un conjunto no publicado, con 100 filas para el cálculo de KL; la muestra es pequeña y no permite generalizar a otros dominios.
- La cuantización a 4 bits introduce una divergencia media de 1,34e-02 nats frente al bf16; el percentil 95 llega a 5,16e-02 y el máximo a 9,30e-02, lo que puede afectar a decisiones límite.
- La perplejidad de calibración empeora de 1,988 (bf16) a 2,055 (4 bits).
- El rendimiento es más lento que el original en la máquina medida: 1591 ms de mediana frente a 747 ms del bf16, pese a ocupar menos memoria.
- Solo se ha validado en Apple Silicon con MLX; no hay soporte documentado para CUDA, ROCm ni otras plataformas.
- No se documentan idiomas soportados ni sesgos conocidos.
- La licencia Apache 2.0 se hereda de los pesos originales; ante cualquier conflicto prevalece la licencia del repositorio upstream.
- Riesgo de alucinación no evaluado en la información disponible; al tratarse de un modelo de decisión, el riesgo principal es la clasificación errónea, no la fabricación de texto.
- El repositorio tiene 95 descargas y 0 likes en el momento de la consulta, lo que indica una adopción muy limitada y poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sergolsub/onejev-v1.5-9B-MLX-4bit
- Modelo base original: https://huggingface.co/OmniJev/OneJev1.5-9B
- Versión 8-bit del mismo autor: https://huggingface.co/sergolsub/onejev-v1.5-9B-MLX-8bit
