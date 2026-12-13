# SZLHOLDINGS/SZL-Paper-Reader-1.7B

## Resumen

SZL-Paper-Reader-1.7B es un adaptador LoRA (QLoRA con rsLoRA) publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo completo, sino de un conjunto de pesos de adaptación (formato PEFT, librería `peft`) pensado para tareas de lectura y respuesta sobre artículos académicos. El autor lo enmarca en su "campaña de resurrección W28T9" y le asigna el nombre de presentación Ñawiriq Paper-Reader-1.7B, aunque el identificador del repositorio no cambia.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con aproximadamente 1.700 millones de parámetros y una ventana de contexto que no se explicita en la información disponible. El entrenamiento se realizó con QLoRA (carga del base en 4 bits) y rsLoRA con rango 8 y alpha 16, aplicado sobre las proyecciones q/k/v/o y gate/up/down, durante 120 pasos sobre un conjunto de datos propio de 34 filas (`SZLHOLDINGS/papers-sft-v1`), con una única GPU RTX A6000 y un tiempo de ejecución de 102,6 segundos.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador de nicho para lectura de papers; por otro, sirve como ejemplo de las prácticas de publicación del ecosistema (receipts de entrenamiento, auditoría de claims, estado "MEASURED" frente a "NOT DEPLOYED"). El autor declara explícitamente que el modelo no está desplegado y que la finalización del entrenamiento no equivale a aprobación para producción. La puntuación medida en la batería de evaluación del propio autor es de 3 sobre 6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-1.7B); adaptador PEFT LoRA sobre el base |
| Parametros totales | ~1.700 millones (modelo base); el adaptador LoRA añade un conjunto reducido de pesos (rango 8) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó max_seq 1536) |
| Tipos de cuantizacion | Base cargado en 4 bits durante el entrenamiento (QLoRA); cuantizaciones de inferencia no especificadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3-1.7B, un transformer denso de la familia Qwen3. La adaptación emplea QLoRA: el modelo base se carga cuantizado en 4 bits y se entrenan únicamente los pesos LoRA, con la variante rsLoRA (rank-stabilized LoRA) de rango 8 y alpha 16, aplicada a las proyecciones de atención q/k/v/o y a las proyecciones del feed-forward gate/up/down. La semilla de entrenamiento es 20260721.

El currículo de entrenamiento es `SZLHOLDINGS/papers-sft-v1` (fichero `train.jsonl`), un conjunto de 34 filas. El schedule consistió en 120 pasos, tasa de aprendizaje 1e-4, batch efectivo de 2x4 y longitud máxima de secuencia de 1536 tokens. El entrenamiento se ejecutó en una RTX A6000 (Massed Compute, nodo 0a63cb475677) con una pérdida final de entrenamiento de 1,5558 y un tiempo de 102,65 segundos, lo que corresponde a 24 épocas sobre el conjunto de datos. No se documentan fases de RLHF, DPO ni ajuste por preferencias; tampoco se detalla la composición del dataset más allá de su nombre y número de filas.

Cabe señalar que 34 filas y 120 pasos configuran un ajuste muy ligero, orientado a especializar el estilo de respuesta más que a inyectar conocimiento nuevo. El autor mantiene un registro de "receipts" (recibos) con hashes sha256 de los ficheros de evaluación y entrenamiento, así como una auditoría de claims que verifica los estados "MEASURED" y "PASS".

## Capacidades

- Generación de texto conversacional en el pipeline `text-generation`, orientada a la lectura y respuesta sobre artículos académicos.
- Especialización declarada en tareas de "paper reading": extracción y síntesis de contenido a partir de papers, según el nombre y el dataset de entrenamiento.
- Herencia de las capacidades del modelo base Qwen3-1.7B (generación, razonamiento básico y multilingüismo), aunque el adaptador no documenta explícitamente qué capacidades preserva o degrada.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles (el campo de idiomas aparece vacío).
- Capacidades especiales (modo thinking, visión, audio): no documentadas para este adaptador.

## Casos de uso

- Lectura asistida de artículos científicos: el adaptador se entrenó sobre un dataset de papers (`papers-sft-v1`), por lo que su uso natural es resumir, extraer contribuciones y responder preguntas sobre el contenido de un artículo cargado en el contexto.
- Extracción de metadatos de papers: identificar autores, metodología, dataset y métricas a partir del texto, como paso previo a la ingesta en un gestor de referencias o base de conocimiento.
- Generación de resúmenes estructurados para revisiones bibliográficas: producir resúmenes con secciones fijas (problema, método, resultados) sobre lotes de artículos, dado el bajo coste de inferencia de un modelo de 1,7B.
- Prototipado rápido en local: al ser un adaptador sobre un modelo pequeño, puede ejecutarse en GPU de consumo para experimentar con flujos de lectura de papers antes de escalar a modelos mayores.
- Filtrado y triaje de literatura: clasificar o descartar artículos irrelevantes en un pipeline de revisión sistemática, usando el modelo como primer filtro barato.
- Base para fine-tuning posterior: al ser un adaptador PEFT con licencia Apache 2.0, puede servir como punto de partida para ajustes adicionales sobre dominios científicos específicos.
- Demostraciones educativas de QLoRA/rsLoRA: los receipts de entrenamiento (34 filas, 120 pasos, 102 s en A6000) lo convierten en un ejemplo reproducible de ajuste ligero.

## Benchmarks y rendimiento

El autor publica una única evaluación propia, la "estate battery" de 6 sondas (3 respondibles y 3 no respondibles), ejecutada en una RTX A6000:

| Prueba | Puntuacion | Perdida | Filas | Tiempo de ejecucion |
|---|---|---|---|---|
| Estate battery (3 respondibles + 3 no respondibles) | 3/6 | 1,5557704130808512 | 34 | 102,6487 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. La puntuación de 3 sobre 6 en la batería propia indica un rendimiento parcial: el modelo acierta la mitad de las sondas, incluyendo presumiblemente las no respondibles, lo que sugiere cautela sobre su fiabilidad.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre Qwen3-1.7B, los requisitos son los del modelo base. En fp16, aproximadamente 3,4 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits (GGUF Q4), alrededor de 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16 con contexto moderado; el entrenamiento se realizó en una NVIDIA RTX A6000 (48 GB), aunque el uso de QLoRA permitiría GPUs menores.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070/4080/4090, e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: el adaptador es PEFT, por lo que se carga con `peft` + `transformers`; para servir en producción puede fusionarse con el base y exportarse a GGUF para llama.cpp u Ollama, o servirse con vLLM/TGI tras la fusión. No se documentan configuraciones específicas de despliegue.
- Latencia y throughput estimados: no disponibles. El único dato temporal es el del entrenamiento (102,65 s para 120 pasos), no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SZL-Paper-Reader-1.7B | ~1,7B (base) + adaptador LoRA | no disponible | Apache 2.0 | safetensors (PEFT) | Adaptador de nicho, evaluación propia 3/6, no desplegado |
| Qwen/Qwen3-1.7B | ~1,7B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo base completo; capacidades generales, sin especialización en papers |
| Adaptadores PEFT comparables sobre Qwen3-1.7B | variable | variable | variable | safetensors (PEFT) | No se dispone de datos de modelos comparables específicos en la información proporcionada |

No se dispone de información sobre benchmarks comparativos con alternativas de la misma categoría (lectura de papers o adaptadores sobre Qwen3-1.7B). La comparación con el modelo base es la más directa: el adaptador añade especialización a cambio de un ajuste muy ligero (34 filas) que puede degradar capacidades generales sin garantizar mejoras medibles.

## Limitaciones y advertencias

- El autor declara explícitamente el estado "NOT DEPLOYED": el modelo no ha sido aprobado para producción y la finalización del entrenamiento no constituye dicha aprobación.
- Entrenamiento extremadamente ligero (34 filas, 120 pasos, 24 épocas): alto riesgo de sobreajuste al dataset y de degradación de las capacidades generales del base.
- Puntuación de 3/6 en la única evaluación publicada: rendimiento parcial, insuficiente para inferir fiabilidad en tareas reales.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual ni de calibración; en tareas de lectura de papers, la generación de citas o resultados inexistentes es un riesgo plausible.
- Idiomas soportados no documentados: no hay garantía de comportamiento multilingüe más allá del que herede del base.
- Longitud de contexto no documentada en la ficha; el entrenamiento usó secuencias de 1536 tokens, lo que puede limitar la calidad en documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el adaptador hereda las condiciones del modelo base Qwen3-1.7B, que conviene verificar por separado.
- Ausencia de documentación sobre tool calling, agentes o modo thinking: no debe asumirse su disponibilidad.
- El repositorio tiene 0 "likes" y un volumen de descargas bajo (109), sin señales de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/papers-sft-v1
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Receipt de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/evaluations/estate-battery-6probe.json
- Receipt de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/training_receipt.json
- Receipt de entrenamiento (unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Paper-Reader-1.7B/blob/78f8236eb58922ccdc808b4a5d0e7d0df6de453e/training_receipt.unsloth.json
