# SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B

## Resumen

SZL-Puzzle-Reasoner-1.7B es un adaptador LoRA (QLoRA con rsLoRA) publicado por SZL Holdings sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo completo, sino de un delta de pesos entrenado mediante ajuste fino supervisado (SFT) sobre un corpus propio de acertijos de razonamiento, `SZLHOLDINGS/reasoning-puzzles-sft-v1`. El repositorio contiene únicamente los pesos del adaptador en formato safetensors (0,1 GB), por lo que requiere cargar el modelo base Qwen3-1.7B para su uso.

El modelo se enmarca en la campaña interna del autor denominada W28T9 "resurrection lane" y lleva el nombre de presentación "Watuchi" (quechua para "acertijo"), aunque el identificador del repositorio no ha cambiado. El entrenamiento se realizó con 300 pasos sobre 242 filas, r=16, alpha=32, learning rate 1e-4 y una longitud máxima de secuencia de 1536 tokens, en una GPU NVIDIA RTX A6000. La pérdida de entrenamiento registrada es de 0,182.

La relevancia de esta ficha es limitada y debe interpretarse con cautela: el propio autor indica explícitamente que el modelo está "MEASURED" pero no desplegado, y la única evaluación publicada es una batería interna de 6 pruebas con un resultado de 4/6. No hay benchmarks estándar (MMLU, HumanEval, GSM8K) ni datos de idiomas declarados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA/rsLoRA sobre q/k/v/o y gate/up/down |
| Parametros totales | 1,7B (modelo base Qwen3-1.7B); el adaptador añade un delta de pesos no cuantificado en la ficha |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1536 tokens (longitud máxima usada en entrenamiento); contexto nativo del base no disponible en la información |
| Tipos de cuantizacion | Base cargado en 4-bit durante el entrenamiento (QLoRA); cuantizaciones publicadas del adaptador: no disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base Qwen/Qwen3-1.7B |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-1.7B, un transformer decoder-only. El ajuste se realizó con QLoRA: el modelo base se carga en 4 bits y se entrenan adaptadores de bajo rango con rsLoRA (rank-stabilized LoRA) de r=16 y alpha=32 sobre las proyecciones de atención (q, k, v, o) y las proyecciones del MLP (gate, up, down). La semilla indicada es 20260721.

El corpus de entrenamiento es `SZLHOLDINGS/reasoning-puzzles-sft-v1` (train.jsonl), con 242 filas, batch 2×4, 300 pasos, learning rate 1e-4 y max_seq 1536, lo que supone aproximadamente 9,69 épocas. El tiempo de ejecución registrado es de 458,6 segundos en una RTX A6000. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT, ni la composición detallada del dataset más allá de su temática de acertijos de razonamiento. Tampoco se describen innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional, según el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento orientado a acertijos y problemas de lógica, derivado del corpus de SFT específico.
- Herencia de las capacidades del base Qwen3-1.7B (generación, código, matemáticas básicas, multilingüismo), aunque no se documentan explícitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de razonamiento lógico acotado: el adaptador puede emplearse para experimentar con resolución de acertijos y problemas de lógica sencillos, aprovechando el ajuste específico sobre el corpus de puzzles y el bajo coste de un modelo de 1,7B.
- Investigación sobre ajuste fino eficiente: sirve como ejemplo reproducible de QLoRA con rsLoRA sobre Qwen3-1.7B, útil para estudiar configuraciones de rango, alpha y currículum de datos en entornos con una sola GPU.
- Evaluación de adaptadores pequeños en pipelines de CI: por su tamaño (0,1 GB) y su licencia Apache 2.0, puede integrarse en pruebas automatizadas que verifiquen la carga de adaptadores PEFT junto al base.
- Generación de texto conversacional ligera en local: con el base cuantizado en 4 bits, puede ejecutarse en GPUs de consumo para tareas de chat de baja exigencia, siempre que se acepte la falta de benchmarks estándar.
- Docencia y demostraciones: adecuado para mostrar el flujo completo de entrenamiento y publicación de un adaptador en Hugging Face con recibos de entrenamiento auditables.
- Experimentos de razonamiento con datos sintéticos: puede usarse como punto de partida para comparar el efecto de distintos corpus de puzzles sobre un mismo base de 1,7B.

## Benchmarks y rendimiento

| Conjunto de prueba | Puntuación | Pérdida (MEASURED) | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Batería interna del autor: 3 respondibles + 3 no respondibles | 4/6 | 0,18228317817052206 | 242 | 458,6 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La única métrica publicada es la batería interna de 6 pruebas del propio autor, que no es comparable con evaluaciones externas.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa unos 0,1 GB; el base Qwen3-1.7B en FP16 requiere aproximadamente 3,5 GB, y en 4 bits alrededor de 1,2-1,5 GB (estimación orientativa, no publicada por el autor).
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX A6000 (49 GB). Para inferencia basta con GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090.
- Cabe en GPU de consumo: sí, con el base cuantizado en 4 u 8 bits; en FP16 también cabe en GPUs con 8 GB o más.
- Opciones de despliegue: carga mediante PEFT + Transformers; el base puede servirse con vLLM, TGI o llama.cpp/Ollama tras fusionar el adaptador o convertirlo a GGUF. La información no documenta configuraciones específicas de despliegue.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Puzzle-Reasoner-1.7B | 1,7B + adaptador LoRA | 1536 (entrenamiento) | Apache 2.0 | Hugging Face, 119 descargas | Solo adaptador; sin benchmarks estándar |
| Qwen/Qwen3-1.7B (base) | 1,7B | Contexto nativo de Qwen3 (no disponible en esta ficha) | Apache 2.0 | Hugging Face | Modelo completo con benchmarks publicados por el autor original |
| Adaptadores LoRA comunitarios sobre Qwen3-1.7B | 1,7B + delta | Variable | Variable | Hugging Face | Sin evaluación estandarizada en la mayoría de casos |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo está "MEASURED" pero no desplegado: la finalización del entrenamiento no constituye aprobación para producción.
- Corpus de entrenamiento muy reducido (242 filas, 300 pasos), lo que limita la generalización y aumenta el riesgo de sobreajuste al dominio de puzzles.
- Sin benchmarks estándar publicados; la única evaluación es una batería interna de 6 pruebas (4/6) no comparable con MMLU, HumanEval o GSM8K.
- Idiomas soportados no declarados; no se puede garantizar un comportamiento multilingüe fiable más allá del base Qwen3-1.7B.
- Riesgo de alucinación inherente a un modelo de 1,7B ajustado con SFT sobre datos limitados; no se documenta alineación adicional (RLHF/DPO).
- Sesgos conocidos: no documentados en la información disponible; se heredan los del base Qwen3-1.7B.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador requiere el base Qwen3-1.7B, cuya licencia también debe respetarse.
- Longitud de contexto de entrenamiento limitada a 1536 tokens; usos con contextos más largos pueden degradar la calidad.
- La model card incluye terminología interna de la campaña del autor ("resurrection lane", "holo-stats", "receipts") que no aporta información técnica verificable externamente.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/reasoning-puzzles-sft-v1
- Organización del autor: https://huggingface.co/SZLHOLDINGS
- Repositorio GitHub del autor: https://github.com/szl-holdings
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B/blob/1f93cc1c06a002b0e7e48d4cd4f64852cc220531/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Puzzle-Reasoner-1.7B/blob/1f93cc1c06a002b0e7e48d4cd4f64852cc220531/training_receipt.json
