# the-Xy/makora-dreamer-1.7b

## Resumen

makora-dreamer-1.7b es un adaptador LoRA sobre LiquidAI/LFM3-1.7B desarrollado por el usuario the-Xy para el proyecto makora, un sistema de gestión de memoria para agentes de programación. El modelo resuelve un problema muy concreto: durante la fase de consolidación de memoria (que el autor denomina "dreaming"), cada nueva afirmación extraída de una sesión de trabajo debe compararse con las afirmaciones ya almacenadas y clasificarse según su relación semántica. El adaptador etiqueta cada par de afirmaciones con una de cinco categorías (`same`, `refines`, `updates`, `contradicts`, `distinct`) y devuelve un JSON con la relación y una justificación de una frase.

La relevancia del modelo radica en su especialización extrema: no genera texto libre ni mantiene conversaciones, sino que actúa como un clasificador de relaciones semánticas dentro de un pipeline de memoria. Con solo 1.700 millones de parámetros y un adaptador LoRA de rango 16, el coste computacional es mínimo (16 minutos de entrenamiento en una única NVIDIA L4) y puede desplegarse en hardware de consumo mediante las versiones GGUF publicadas por el mismo autor.

El modelo base, LFM3-1.7B, es un transformer de Liquid AI con 1.700 millones de parámetros y capacidades de razonamiento (etiquetas think). El adaptador está entrenado exclusivamente en inglés y hereda la licencia LFM Open License v1.0, que restringe el uso comercial a entidades con menos de 10 millones de dólares de facturación anual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (LFM3 de Liquid AI) con adaptador LoRA |
| Parametros totales | 1.700 millones (modelo base LFM3-1.7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (build oficial); LoRA en safetensors bf16 |
| Idiomas soportados | ingles |
| Licencia | LFM Open License v1.0 (uso comercial solo para entidades con menos de 10 M USD de facturacion anual) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) y GGUF (build separado) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LiquidAI/LFM3-1.7B, un transformer de 1.700 millones de parámetros desarrollado por Liquid AI que incorpora un modo de razonamiento con etiquetas think activado por defecto. El LoRA tiene rango 16, alpha 32, dropout 0.05 y se aplica a todas las capas lineales. El entrenamiento usó bf16, learning rate 2e-4 con schedule coseno y 5% de warmup, batch efectivo de 16 y secuencias de hasta 2.048 tokens. La pérdida se calcula únicamente sobre los tokens de respuesta (left padding, `logits_to_keep`) y se seleccionó la mejor de tres épocas por pérdida de validación (época 2). Todo el entrenamiento se completó en 16 minutos en una única NVIDIA L4.

El conjunto de datos es the-Xy/makora-memory-relations, con 1.352 pares de afirmaciones para entrenamiento (415 sintéticos) divididos por sesión para evitar fugas de información. Cada par contiene una afirmación antigua y una nueva, con metadatos de tipo, origen, fecha y citas de evidencia. El modelo no escribe texto de memoria: solo clasifica la relación y el código de makora aplica la operación correspondiente. Una innovación destacable es la recomendación explícita de cargar el modelo sin `trust_remote_code`, ya que con transformers 5.24 el código propio del repositorio LFM3 falla tras el primer token generado, mientras que la implementación integrada funciona correctamente.

## Capacidades

- Clasificación de relaciones semánticas entre pares de afirmaciones en cinco categorías: `same`, `refines`, `updates`, `contradicts`, `distinct`.
- Salida estructurada en JSON con la relación y una justificación de una frase (máximo 25 palabras).
- Distinción entre actualización de una decisión previa (`updates`) y contradicción no resuelta (`contradicts`), basándose en el significado y no en la formulación literal.
- Manejo de metadatos contextuales: tipo de afirmación (hecho, decisión, preferencia), origen, fecha y citas de evidencia.
- Capacidad de razonamiento del modelo base (etiquetas think), aunque se recomienda desactivarla para esta tarea.
- Soporte de tool calling y function calling: no documentado para este adaptador.
- Soporte de agentes y razonamiento multi-paso: no documentado; el adaptador está diseñado para una única clasificación por llamada.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: ninguna más allá de la clasificación de relaciones de memoria.

## Casos de uso

- Consolidación de memoria en agentes de programación: el modelo etiqueta cada par de afirmaciones durante la fase de "dreaming" de makora, permitiendo que el sistema añada evidencia, refine una afirmación, marque una decisión como obsoleta o abra un conflicto. Es su caso de uso principal y el único para el que fue entrenado.
- Detección de decisiones revertidas en proyectos de software: cuando un usuario cambia una decisión técnica (por ejemplo, cambiar de framework o de estrategia de pruebas), el modelo etiqueta la nueva afirmación como `updates` y el sistema marca la anterior como posiblemente obsoleta.
- Gestión de conflictos en bases de conocimiento de equipos: si dos afirmaciones se contradicen sin evidencia de cuál prevalece, el modelo las marca como `contradicts` y el sistema abre un conflicto para resolución humana.
- Deduplicación semántica de registros: afirmaciones que dicen lo mismo con distintas palabras se etiquetan como `same`, evitando duplicados en la memoria sin perder las citas de evidencia.
- Refinamiento progresivo de especificaciones: cuando una afirmación posterior es más precisa que la anterior, el modelo la etiqueta como `refines` y el sistema conserva ambas formulaciones en una sola entrada.
- Clasificación por lotes de pares de texto en pipelines de datos: aunque el adaptador está especializado en afirmaciones sobre proyectos de código, su formato de entrada (par de textos con metadatos) puede reutilizarse para tareas de detección de contradicciones o actualizaciones en otros dominios documentales, con la cautela de que no fue entrenado para ellos.
- Despliegue local en estaciones de trabajo de desarrollo: gracias a las versiones GGUF Q4_K_M y Q8_0, el modelo puede ejecutarse con llama.cpp u Ollama en hardware de consumo, integrándose en el flujo local de un agente de programación sin depender de APIs externas.

## Benchmarks y rendimiento

Los resultados publicados miden la concordancia con las etiquetas de Claude Opus 5.5 en un conjunto de 352 pares reales de sesiones reservadas de makora-memory-relations. No miden verdad objetiva, sino acuerdo con el etiquetador de referencia.

| Modelo | Concordancia con Opus | Macro-F1 | Cambios de memoria correctos |
|---|---|---|---|
| LFM3-1.7B base (sin fine-tune) | 22,7% | 0,14 | 13% |
| makora-dreamer sin cuantizar (transformers) | 84,9% | 0,59 | 60% |
| makora-dreamer Q8_0 GGUF | 85,2% | 0,59 | 63% |
| makora-dreamer Q4_K_M GGUF | 83,0% | 0,54 | 55% |

La métrica "cambios de memoria correctos" mide, entre los pares que el modelo etiqueta con algo distinto de `distinct`, la proporción en que Opus coincide. Por etiqueta (Q8_0 en test), `distinct` y `same` son fiables, mientras que `updates` (15 pares) y `contradicts` (5 pares) son débiles y sus cifras son ruidosas con ese tamaño de muestra. En un piloto sobre sesiones reales de makora, el modelo concordó con Opus en el 91% de 987 pares; sus errores principales fueron etiquetar como `refines` afirmaciones solapadas y no detectar reversiones (`updates`).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5 GB en bf16 para el modelo base más el adaptador; alrededor de 2 GB en GGUF Q8_0 y 1,2 GB en Q4_K_M.
- GPU recomendadas: NVIDIA L4 (usada para entrenamiento), A100, H100 para despliegues de alto rendimiento; RTX 4090, RTX 3090 y GPUs con 4 GB o más para inferencia local.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM en cuantización Q4_K_M o Q8_0.
- Opciones de despliegue: transformers + peft (sin `trust_remote_code`), llama.cpp (llama-server), Ollama (con `"think": false`), y el build GGUF the-Xy/makora-dreamer-1.7b-GGUF.
- Latencia y throughput: no disponibles. El entrenamiento completo requirió 16 minutos en una NVIDIA L4; la inferencia es de una sola clasificación por llamada con temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| makora-dreamer-1.7b | 1,7 B (LoRA) | no disponible | Clasificacion de relaciones de memoria | LFM Open License v1.0 (comercial < 10 M USD) | Hugging Face (adaptador + GGUF) |
| LFM3-1.7B base | 1,7 B | no disponible | Modelo de lenguaje general | LFM Open License v1.0 | Hugging Face |
| Modelos de deteccion de contradicciones NLI (p. ej. DeBERTa fine-tuneados) | 0,1-0,4 B | 512 tokens tipicamente | Clasificacion NLI de 3 clases | Variable (MIT, Apache 2.0) | Hugging Face |
| LLM generales de 7-8 B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-8 B | 32 K-128 K | Proposito general con prompting | Variable | Hugging Face |

La comparación con modelos NLI es la más directa en cuanto a tarea: un DeBERTa fine-tuneado para NLI clasifica pares de textos, pero con tres etiquetas (entailment, neutral, contradiction) y sin la distinción entre `updates` y `contradicts` que este adaptador sí aprende. Frente a LLMs generales de 7-8 B, makora-dreamer ofrece un coste mucho menor y una salida JSON consistente, a cambio de estar limitado a una única tarea y al inglés.

## Limitaciones y advertencias

- El modelo solo clasifica relaciones entre afirmaciones; no genera, reescribe ni consolida texto de memoria. El código de makora aplica las operaciones.
- Entrenado exclusivamente en inglés; no se ha evaluado su comportamiento en castellano ni en otros idiomas.
- Las etiquetas `updates` y `contradicts` son débiles: con 15 y 5 pares en test, respectivamente, las métricas son ruidosas y el modelo tiende a no detectar reversiones de decisiones.
- El modelo confunde con frecuencia afirmaciones solapadas con `refines`, según el piloto sobre sesiones reales.
- Los benchmarks miden concordancia con Claude Opus 5.5, no verdad objetiva; un sesgo del etiquetador se propaga a las métricas.
- Riesgo de alucinación en la justificación (`reason`): aunque la salida es JSON estructurado, la frase explicativa puede no reflejar fielmente la relación.
- Restricción de licencia: uso comercial permitido solo a entidades con menos de 10 millones de dólares de facturación anual; el límite se aplica a todos los usuarios del modelo.
- No es un modelo oficial de Liquid AI; el autor lo declara explícitamente.
- Debe cargarse sin `trust_remote_code` con transformers 5.24, ya que el código propio del repositorio LFM3 falla tras el primer token generado.
- Es necesario desactivar el modo de razonamiento (etiquetas think) y usar temperatura 0 para obtener resultados reproducibles.
- El prompt del sistema debe usarse literalmente; desviarse de él puede degradar la calidad de la clasificación.
- El repositorio tiene 19 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/the-Xy/makora-dreamer-1.7b
- Build GGUF: https://huggingface.co/the-Xy/makora-dreamer-1.7b-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/the-Xy/makora-memory-relations
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio del proyecto makora: https://github.com/mr-jones123/makora
