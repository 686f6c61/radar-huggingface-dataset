# SZLHOLDINGS/SZL-Creative-1.7B

## Resumen

SZL-Creative-1.7B (título de tarjeta: Awaq Creative-1.7B) es un adaptador LoRA de tipo QLoRA publicado por SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. No se trata de un modelo completo, sino de un adapter PEFT entrenado con rsLoRA (r=8, alpha=16) sobre las proyecciones q/k/v/o y gate/up/down del transformer de Qwen3. Su propósito declarado es el ajuste conversacional y creativo mediante el dataset propio SZLHOLDINGS/creativity-sft-v1.

El entrenamiento está documentado con recibos verificables en el propio repositorio: 120 pasos, learning rate 1e-4, batch efectivo 2x4, longitud máxima de secuencia 1536, pérdida final de entrenamiento de 0,9658 y un tiempo de ejecución de 103 segundos sobre una NVIDIA RTX A6000. El autor etiqueta explícitamente el estado como MEASURED y "NOT DEPLOYED", es decir, entrenado y medido pero no aprobado para despliegue.

La relevancia de esta ficha es limitada pero concreta: sirve como ejemplo de adaptador de bajo coste sobre un modelo pequeño (1.700 millones de parámetros) con trazabilidad de entrenamiento, aunque el volumen de datos (5 filas en el recibo) y la ausencia de benchmarks estándar hacen que su utilidad práctica en producción sea muy reducida sin un reentrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rsLoRA) sobre transformer Qwen3; no es un modelo completo |
| Parametros totales | No disponible (el adaptador tiene r=8 sobre q/k/v/o y gate/up/down; el base es de 1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (max_seq de entrenamiento: 1536) |
| Tipos de cuantizacion | Carga del base en 4-bit (QLoRA); cuantizaciones posteriores no disponibles |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-1.7B, un transformer decoder-only de 1.700 millones de parámetros. El ajuste emplea QLoRA: el modelo base se carga en 4 bits y se entrena un adaptador rsLoRA con rango 8 y alpha 16 aplicado a las proyecciones de atención (q, k, v, o) y a las proyecciones del MLP (gate, up, down). La semilla declarada es 20260721 y la librería de entrenamiento es Unsloth, según el recibo `training_receipt.unsloth.json`.

El dataset de entrenamiento es SZLHOLDINGS/creativity-sft-v1 (train.jsonl), con un recibo que registra 5 filas, 120 pasos, batch 2x4, learning rate 1e-4, max_seq 1536 y pérdida de entrenamiento de 0,9658. No se documenta composición del dataset, número de tokens, ni fases de RLHF o DPO. El recibo indica explícitamente "deploy=NOT DEPLOYED". No se describe ninguna innovación técnica adicional (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto conversacional: el adaptador está orientado a respuestas de tipo conversacional y creativo sobre el base Qwen3-1.7B.
- Razonamiento y conocimiento general: heredados del modelo base Qwen3-1.7B, no documentados de forma específica en la tarjeta.
- Código y matemáticas: no documentados para este adaptador.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; la tarjeta no declara idiomas soportados.
- Capacidades especiales (thinking mode, visión, audio): no documentadas. La tarjeta no menciona etiquetas think.

## Casos de uso

- Prototipado de asistentes creativos de bajo coste: el adaptador puede cargarse sobre Qwen3-1.7B en 4 bits para experimentar con estilos de respuesta creativos en entornos de desarrollo, dado su reducido tamaño y su licencia Apache 2.0.
- Investigación sobre adaptadores PEFT: sirve como caso de estudio reproducible de un entrenamiento QLoRA con rsLoRA documentado mediante recibos (pasos, pérdida, GPU, semilla), útil para comparar metodologías de ajuste.
- Fine-tuning incremental sobre dominio propio: al ser un adapter ligero, puede combinarse o sustituirse por otros adaptadores sobre el mismo base para tareas específicas, siempre que se valide previamente la calidad.
- Generación de borradores de texto en pipelines internos: con 1,7B de parámetros y cuantización 4-bit, puede ejecutarse en GPUs de consumo para generar borradores que luego revise un humano.
- Docencia y demostraciones de PEFT: el repositorio incluye recibos de entrenamiento y evaluación que permiten ilustrar el ciclo completo de un ajuste LoRA en clase o talleres.
- Evaluación de robustez ante preguntas sin respuesta: el conjunto de sondas del autor (3 respondibles + 3 no respondibles) puede reutilizarse para medir la tendencia del adaptador a alucinar, aunque el resultado 4/6 es insuficiente para producción.

## Benchmarks y rendimiento

| Conjunto de sondas | Puntuación | Pérdida (MEASURED) | Filas | Tiempo de ejecución |
|---|---|---|---|---|
| Estate battery: 3 respondibles + 3 no respondibles | 4/6 | 0,9657763910169402 | 5 | 103,0 s |

Desglose por sonda: a1=PASS, a2=PASS, a3=PASS, u1=FAIL, u2=FAIL, u3=PASS. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con el base Qwen3-1.7B en 4-bit se estima un consumo del orden de 2-4 GB, pero es una estimación, no un dato del autor.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA RTX A6000 (49.140 MiB). Para inferencia, cualquier GPU con al menos 8 GB es suficiente en la práctica para el base cuantizado.
- GPU de consumo: sí, cabe en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se use el base en 4-bit u 8-bit.
- Opciones de despliegue: PEFT con Transformers, llama.cpp u Ollama (requiere convertir el adapter y fusionarlo con el base), vLLM y TGI (previa fusión del adaptador). No hay guía oficial de despliegue en la tarjeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-Creative-1.7B (este) | Adaptador sobre base de 1,7B | No disponible | Apache 2.0 | Hugging Face | 99 descargas, 0 likes, estado NOT DEPLOYED |
| Qwen/Qwen3-1.7B (base) | 1,7B | No disponible en esta ficha | Apache 2.0 | Hugging Face | Modelo completo, sin ajuste creativo específico |
| Adaptadores LoRA genéricos sobre Qwen3-1.7B | Variable | Variable | Según autor | Hugging Face | No se dispone de comparación cuantitativa |

No se dispone de datos de benchmarks comparativos entre este adaptador y alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 5 filas según el recibo de entrenamiento, lo que hace muy improbable que generalice de forma fiable a dominios amplios.
- El estado declarado es "NOT DEPLOYED": el propio autor advierte que la finalización del entrenamiento no equivale a aprobación para despliegue.
- Resultado de la batería de sondas de 4/6, con fallos en dos de las tres preguntas no respondibles (u1 y u2), lo que sugiere una tendencia a responder cuando debería abstenerse; riesgo de alucinación.
- No se documentan sesgos conocidos, pero al derivar de Qwen3-1.7B hereda los sesgos del base, no evaluados en esta tarjeta.
- Idiomas soportados no declarados; no se garantiza un rendimiento multilingüe más allá del base.
- Limitación de contexto: la longitud máxima de entrenamiento fue de 1536 tokens; no se documenta la ventana de contexto efectiva del base en esta tarjeta.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluación de calidad y de datos de entrenamiento detallados desaconseja su uso en producción sin validación adicional.
- El repositorio tiene 0 likes y 99 descargas; no hay evidencia de adopción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/SZLHOLDINGS/creativity-sft-v1
- Recibo de evaluación: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/evaluations/estate-battery-6probe.json
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/training_receipt.json
- Recibo de entrenamiento (Unsloth): https://huggingface.co/SZLHOLDINGS/SZL-Creative-1.7B/blob/0c5133c1e071ec633a0c3b1a4742cdd034d3962a/training_receipt.unsloth.json
- Organización en Hugging Face: https://huggingface.co/SZLHOLDINGS
- GitHub de la organización: https://github.com/szl-holdings
