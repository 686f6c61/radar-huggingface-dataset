# purplejedi/lore-keeper-sft

## Resumen

LoreKeeper Qwen3.5-2B SFT v1 es un ajuste fino supervisado (SFT) del modelo Qwen3.5-2B, desarrollado por el usuario purplejedi. Se distribuye como un checkpoint BF16 independiente en el que el adaptador LoRA entrenado se ha fusionado con el modelo base fijado. El modelo resuelve una tarea muy concreta: la gestión de estado narrativo y mecánicas de un sistema de rol o simulación llamado LoreKeeper (Estado S4), produciendo mutaciones de campo controladas y estructuradas frente a entradas de escenario.

Técnicamente se trata de un modelo multimodal de tipo image-text-to-text con arquitectura Qwen3_5ForConditionalGeneration y 2.213.241.664 parámetros totales. El ajuste se realizó sobre la ruta de texto del modelo, con LoRA dirigido a las proyecciones q_proj y v_proj de la atención, empleando 300 demostraciones docentes revisadas de un corpus congelado (270 de entrenamiento, 30 de validación) y un total de 417.792 parámetros entrenables.

Su relevancia es acotada pero específica: demuestra un flujo de trabajo de ajuste fino reproducible con métricas de evaluación explícitas (precisión de campo modificado, tasa de mutación inesperada, corrección mecánica completa) y un protocolo de evaluación definido (lk_eval_v1). No es un modelo de propósito general, sino una pieza de un pipeline mayor de simulación narrativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, image-text-to-text) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (longitud máxima de entrenamiento: 8192 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint publicado en BF16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B, un transformer multimodal de tipo image-text-to-text, y aplica un ajuste fino supervisado mediante LoRA sobre la ruta de texto. El adaptador LoRA se dirigió a las proyecciones q_proj y v_proj de la atención del modelo de lenguaje, con rango 8, alpha 16 y dropout 0.05, lo que resulta en 417.792 parámetros entrenables. Tras el entrenamiento, el LoRA se fusionó en el modelo base fijado, dando lugar a un checkpoint BF16 autónomo.

El entrenamiento utilizó 300 demostraciones docentes revisadas del corpus congelado LoreKeeper S4 SFT v1, con 270 ejemplos de entrenamiento y 30 de validación. Se aplicó pérdida supervisada solo sobre las respuestas del asistente, con semilla 42, 10 épocas, 680 pasos, tasa de aprendizaje 0.0001, batch de 1 con 4 pasos de acumulación y longitud máxima de 8192 tokens. La mejor pérdida de validación fue 0.8498 en el checkpoint-680. Las demostraciones docentes provienen de DeepSeek. El dataset de entrada tiene revisión congelada 39c07f42cd4985da35e49c367fd276afdb4cb2ab y hash SHA-256 del JSONL de escenarios 64576d11285ed81cb2bd0d6cda12ecbd01d8bc9ca7c6b236ae3863b80ad9389b. Se excluyeron los escenarios de evaluación reservados; los diez identificadores de evaluación históricamente expuestos son s4-0031, 0281, 0391, 0471, 0211, 0421, 0131, 0032, 0282 y 0392.

## Capacidades

- Generación de texto y razonamiento dentro del dominio específico de LoreKeeper (gestión de estado narrativo S4).
- Producción de mutaciones de campo estructuradas y mecánicamente correctas sobre escenarios JSONL.
- Ajuste a un formato de delimitadores literal (LoreKeeper V1) y a una plantilla de chat con etiquetas think.
- Capacidad multimodal heredada del modelo base Qwen3.5-2B (pipeline image-text-to-text), aunque el ajuste solo afectó a la ruta de texto.
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no documentado como capacidad general; el modelo está especializado en una tarea de mutación de estado.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Modo thinking: la model card menciona el uso de la plantilla de chat con etiquetas think del tokenizer nativo fijado.

## Casos de uso

- Simulación de rol y narrativa interactiva: el modelo aplica mutaciones de estado controladas sobre escenarios S4, manteniendo la coherencia mecánica entre turnos, lo que lo hace adecuado para motores de juego de rol por turnos.
- Validación de estado en pipelines de ficción interactiva: dado un escenario JSONL, genera los cambios de campo esperados y permite verificar la corrección mecánica (82,14% de corrección mecánica completa en desarrollo).
- Generación de eventos de mundo en simulaciones: produce actualizaciones de campo con una tasa de mutación inesperada muy baja (0,32% macro), útil para sistemas que requieren estabilidad del estado.
- Prototipado de asistentes de dirección de juego: sirve como componente de un sistema mayor que decide transiciones narrativas a partir de entradas estructuradas.
- Investigación en ajuste fino con LoRA: el checkpoint y los hashes publicados permiten reproducir el entrenamiento y estudiar la fusión de adaptadores en modelos multimodales pequeños.
- Evaluación de metodologías de SFT con pocos datos: con solo 270 ejemplos de entrenamiento y métricas explícitas, es un caso de referencia para experimentos de ajuste con presupuesto reducido.
- Despliegue en entornos con recursos limitados: al tener 2.213 millones de parámetros, puede ejecutarse en una sola GPU consumer para tareas de inferencia acotadas.

## Benchmarks y rendimiento

Resultados de desarrollo con lk_eval_v1 en modo greedy sobre 28 encuentros (27 parseables):

| Metrica | Todos | Parseables |
|---|---:|---:|
| changed_field_accuracy_macro | 1.0 | 1.0 |
| unexpected_mutation_rate_macro | 0.0032 | 0.0032 |
| complete_mechanical_correctness | 0.8214 | 0.8519 |
| critical_violation_rate | 0.0714 | 0.0741 |

Con muestreo de ocho completaciones por prompt se obtuvo 81,25% de Pass@1 y 100% de Pass@8. Solo 12 de 28 grupos produjeron recompensas densas distintas; la puerta de varianza congelada exige el 50%. El rendimiento en conjuntos reservados, la calidad creativa y la generalización fuera de familia no se han medido.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 de 2.213 millones de parámetros ocupa aproximadamente 4,4 GB en disco; en BF16 requiere del orden de 4,5 GB de VRAM solo para pesos, más memoria para el contexto y el tokenizer. En cuantización de 8 bits se reduciría a unos 2,3 GB, y en 4 bits a unos 1,2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en BF16 con contexto amplio; una A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más de VRAM en BF16 para contextos moderados; en 4 bits cabría en GPUs de 4-6 GB.
- Opciones de despliegue: transformers (con AutoModelForImageTextToText y AutoTokenizer, revision fijada 9f2d04abbcb55205fe8527a518f3ba6919d1835a), y potencialmente vLLM, llama.cpp u Ollama si se generan conversiones, aunque no están documentadas por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| purplejedi/lore-keeper-sft | 2.213 M | no disponible (entrenamiento 8192) | apache-2.0 | SFT especializado en estado narrativo S4 |
| Qwen/Qwen3.5-2B (base) | ~2.000 M | no disponible | apache-2.0 | Modelo multimodal generalista |
| Alternativas de 2B para tareas de agente | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (mutaciones de estado LoreKeeper S4); su rendimiento fuera de ese dominio no se ha medido y probablemente sea pobre.
- La tasa de violación crítica en desarrollo es del 7,14% (7,41% en parseables), lo que implica que aproximadamente una de cada catorce salidas incumple reglas críticas.
- La corrección mecánica completa es del 82,14%, por lo que cerca de una quinta parte de las salidas no es mecánicamente correcta en el conjunto de desarrollo.
- La puerta de varianza congelada exige el 50% de grupos con recompensas densas distintas, pero solo el 42,9% (12/28) las produjo, lo que indica baja diversidad en las recompensas.
- La calidad creativa, la generalización fuera de familia y el rendimiento en conjuntos reservados no se han medido.
- No se declaran idiomas soportados; el ajuste se realizó sobre demostraciones en un idioma no especificado.
- El entrenamiento usó un checkout "sucio" del repositorio LoreKeeper, lo que puede afectar a la reproducibilidad exacta.
- Licencia apache-2.0: permite uso comercial, pero el modelo hereda las limitaciones y sesgos del modelo base Qwen3.5-2B, no documentados aquí.
- Riesgo de alucinación: no evaluado específicamente; en tareas de mutación de estado estructurado el riesgo se manifiesta como mutaciones inesperadas (0,32% macro en desarrollo).
- Solo 41 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/purplejedi/lore-keeper-sft
- Dataset: https://huggingface.co/datasets/purplejedi/lorekeeper-s4-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio LoreKeeper: https://github.com/sriramrathinavelu/LoreKeeper/tree/f75a534e7e26e078cb83e78ebccf88e724ba1eef
- Métricas de entrenamiento (W&B): https://wandb.ai/chillyskywalker/lorekeeper/runs/w7zk2nn7
