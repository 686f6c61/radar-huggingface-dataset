# SZLHOLDINGS/a11oy-r1

## Resumen

Llamk'aq r1 (identificador de repositorio `SZLHOLDINGS/a11oy-r1`) es un adaptador PEFT LoRA publicado por SZL Holdings sobre el modelo base `unsloth/Qwen3.5-0.8B`, orientado a generación de texto conversacional. No es un modelo completo, sino un conjunto de pesos de adaptador que debe cargarse junto al modelo base para funcionar. El repositorio ocupa 0.0 GB, lo que confirma que se distribuyen únicamente los pesos diferenciales del adaptador.

El entrenamiento registrado en los recibos del autor indica un ajuste supervisado (SFT) sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft`, con 73 filas, 120 pasos y una pérdida de entrenamiento de 0,9317. Se trata, por tanto, de un ajuste ligero y de alcance muy limitado, más cercano a una prueba de concepto o a un adaptador de nicho que a un modelo de propósito general.

Su relevancia es reducida: 125 descargas, 0 likes en el momento de la consulta y una posición muy baja dentro del catálogo de la organización. Resulta útil como ejemplo de publicación reproducible con recibos verificables (hashes SHA-256 y esquemas de metadatos), pero no hay evidencia publicada de rendimiento que lo haga competitivo frente a alternativas de 0,8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT (LoRA) sobre `unsloth/Qwen3.5-0.8B`, arquitectura transformer del modelo base |
| Parametros totales | No disponible (el adaptador no declara número de parámetros); el modelo base es de 0,8B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información del repositorio |
| Tipos de cuantizacion | No disponible (solo pesos PEFT en safetensors; la cuantización dependerá del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT cargado sobre `unsloth/Qwen3.5-0.8B` (revisión del modelo base `2fc06364715b967f1860aea9cf38778875588b17` según el recibo de entrenamiento). El recibo `adapter-unsloth/training_receipt.json` (esquema `szl.training_receipt.v2`, estado MEASURED) documenta 73 filas de dataset, 120 pasos de optimización y una pérdida final de 0,9317 sobre el dataset `SZLHOLDINGS/szl-1-doctrine-sft` (revisión `091bf9a5df693649d129974e20af2014e78a4e1e`). No se documenta el rango del adaptador, el número de parámetros entrenados, la composición del dataset ni si hubo fases de RLHF o DPO posteriores.

No se han publicado detalles sobre innovaciones técnicas: no hay mención a decodificación especulativa, atención lineal, modos de pensamiento ni técnicas de destilación. El repositorio incluye recibos de auditoría con hashes SHA-256 y una evaluación de humo (`evaluations/smoke-eval-r1.json`) que, según el propio autor, declara "salidas medidas, sin puntuaciones reclamadas", es decir, sin métricas de calidad.

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, heredada del modelo base Qwen3.5-0.8B.
- Ajuste específico sobre el dataset de doctrina de SZL Holdings (73 filas), orientado presumiblemente a respuestas alineadas con esa doctrina interna.
- Capacidades multilingües: no disponibles (el repositorio no declara idiomas).
- Soporte de tool calling o function calling: no disponible en la información del repositorio.
- Soporte de agentes y razonamiento multi-paso: no disponible; el nombre del modelo ("a11oy") sugiere orientación a agentes, pero no hay documentación técnica que lo respalde.
- Modo de razonamiento con etiquetas think: el modelo base podría heredarlo, pero no se documenta en este adaptador.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales de dominio: el adaptador puede cargarse sobre Qwen3.5-0.8B para generar respuestas ajustadas a un corpus doctrinal concreto; al ocupar muy poco disco, es viable en entornos de experimentación con recursos reducidos.
- Evaluación de pipelines PEFT: sirve como caso de prueba para validar la carga de adaptadores safetensors con `peft` o `transformers` antes de pasar a adaptadores de mayor tamaño.
- Reproducibilidad y auditoría: los recibos con hashes SHA-256 permiten verificar la procedencia de los pesos y del dataset en cadenas de custodia internas.
- Ajuste fino incremental sobre modelos pequeños: como punto de partida para seguir entrenando con datos propios sobre la misma base de 0,8B en una única GPU de consumo.
- Filtrado o clasificación rápida de texto: con 0,8B parámetros, el modelo resultante puede ejecutarse en CPU o GPU modesta para tareas de etiquetado de baja latencia.
- Demostraciones educativas de LoRA/SFT: el repositorio documenta pasos, filas y pérdida, lo que lo hace útil para explicar el ciclo completo de entrenamiento y publicación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único artefacto de evaluación es `evaluations/smoke-eval-r1.json`, que el autor describe como salidas medidas sin puntuaciones reclamadas; no incluye MMLU, HumanEval, GSM8K ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Al ser un adaptador sobre un modelo base de 0,8B, la inferencia en fp16 requiere del orden de 2 GB de VRAM para pesos, más overhead de contexto y activaciones; la cifra exacta no está publicada.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar el modelo base en fp16; no hay recomendaciones del autor.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3050, RTX 3060, RTX 4060 o superiores, así como en Apple Silicon con memoria unificada.
- Opciones de despliegue: `peft` y `transformers` son las vías naturales para cargar el adaptador; llama.cpp, Ollama, vLLM o TGI requerirían fusionar primero el adaptador con el modelo base y, en su caso, convertir a GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SZLHOLDINGS/a11oy-r1 (adaptador sobre Qwen3.5-0.8B) | Adaptador sobre base de 0,8B | No disponible | Sin benchmarks | apache-2.0 | Hugging Face |
| unsloth/Qwen3.5-0.8B | 0,8B | No disponible en la información | No disponible en la información | No disponible en la información | Hugging Face |
| Otros adaptadores PEFT de 0,8B | Variable | No disponible | No disponible | Variable | No disponible |

La comparación cuantitativa con alternativas no es posible con la información disponible: no se han publicado métricas de este adaptador ni datos suficientes del modelo base en la documentación consultada.

## Limitaciones y advertencias

- Alcance de entrenamiento mínimo: 73 filas y 120 pasos de SFT configuran una señal de ajuste muy limitada; el adaptador puede degradar capacidades generales del modelo base.
- Riesgo de alucinación: sin benchmarks ni evaluaciones de calidad, no es posible acotar la tasa de alucinación; el ajuste sobre una doctrina interna puede reforzar respuestas no verificables.
- Sesgos conocidos: no se documenta el origen ni la composición del dataset `szl-1-doctrine-sft`, por lo que no se puede evaluar sesgo lingüístico, ideológico o de dominio.
- Idiomas: no se declara soporte multilingüe; el comportamiento en castellano u otros idiomas distintos del corpus de entrenamiento es incierto.
- Uso comercial: la licencia apache-2.0 del adaptador permite uso comercial, pero las condiciones del modelo base y del dataset deben verificarse por separado.
- Verificación: el repositorio incluye recibos con hashes, pero las métricas de rendimiento no existen; cualquier despliegue en producción requiere evaluación propia.
- Mantenimiento: el proyecto tiene escaso interés de la comunidad (0 likes, 125 descargas) y una jerarquía de autoría inusual, lo que aumenta el riesgo de abandono.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/a11oy-r1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
- Evaluación de humo: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/evaluations/smoke-eval-r1.json
- Recibo de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/training_receipt.unsloth.json
- Recibo de entrenamiento del adaptador: https://huggingface.co/SZLHOLDINGS/a11oy-r1/blob/main/adapter-unsloth/training_receipt.json
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
