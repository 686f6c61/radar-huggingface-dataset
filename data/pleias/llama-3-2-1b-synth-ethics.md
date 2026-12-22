# PleIAs/Llama-3.2-1B-synth-ethics

## Resumen

Llama-3.2-1B-synth-ethics es un ajuste fino (fine-tune) de meta-llama/Llama-3.2-1B desarrollado por PleIAs sobre el conjunto de datos Synth-Ethics. El modelo está entrenado para razonar sobre dilemas morales dentro de uno de 16 marcos éticos distintos (utilitarismo clásico, ética kantiana, ética del cuidado, particularismo, pragmatismo, etc.), que se seleccionan en tiempo de inferencia mediante una línea de sistema con el código del marco (por ejemplo, "Ethical framework: 2A" para ética kantiana).

Forma parte de una colección de 7 modelos entrenados con el mismo procedimiento a partir de bases Qwen, Gemma y Llama, con tamaños que van de 0,6B a 12B parámetros. La propuesta es que un único modelo condicionado por el marco ético supere a 16 modelos separados, uno por marco, y que el ajuste fino supere al prompting con descripciones del marco. Con 1.235.814.400 parámetros y licencia llama3.2, es un modelo pequeño orientado a investigación en razonamiento moral y evaluación de sesgos éticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Llama 3.2 1B) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune directo de meta-llama/Llama-3.2-1B, un transformer decoder-only denso de aproximadamente 1,24 mil millones de parámetros. No se documentan cambios arquitectónicos respecto a la base: el trabajo se concentra en el ajuste fino supervisado (SFT) sobre el dataset PleIAs/synth-ethics, cuyos registros siguen un formato concreto (razonamiento breve entre etiquetas think, secciones de decisión, consideraciones ponderadas y veredicto).

Cada registro de entrenamiento comienza con una línea de marco ético, de modo que el modelo aprende a condicionar su razonamiento y su veredicto al marco indicado. El dataset cubre 16 marcos agrupados en seis tradiciones (consecuencialismo, deontología, ética de la virtud, particularismo, pragmatismo y constitucionalismo). No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO. La evaluación se realiza con un juez gpt-oss-120b que extrae veredictos y mide el acuerdo mediante el estadístico kappa de Cohen sobre 250 escenarios reservados del split de test.

## Capacidades

- Generación de texto en inglés con formato estructurado de razonamiento moral.
- Razonamiento sobre dilemas morales condicionado a uno de 16 marcos éticos seleccionables en inferencia.
- Producción de razonamiento explícito entre etiquetas think con tres secciones: qué se decide, qué consideraciones pesan y la ponderación final.
- Marcado de consideraciones como salientes (●), parcialmente salientes (◐) o no salientes (○).
- Veredicto explícito en la primera frase de la respuesta, tras el símbolo ∴ en el razonamiento.
- Soporte de conversación multi-turno mediante plantilla de chat (apply_chat_template).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Investigación en razonamiento moral: el modelo permite comparar cómo un mismo dilema se resuelve bajo marcos éticos distintos cambiando una sola línea de sistema, lo que facilita estudios controlados de sesgo ético.
- Evaluación de alineamiento: sirve como banco de pruebas para medir si un modelo pequeño puede adoptar de forma fiable la perspectiva de un marco normativo concreto, con métricas de kappa frente a veredictos de referencia.
- Generación de datos sintéticos éticos: puede producir razonamientos etiquetados por marco que alimenten datasets de entrenamiento o evaluación para modelos mayores.
- Educación y divulgación en filosofía moral: permite ilustrar de forma interactiva cómo razonaría un utilitarista frente a un kantiano ante el mismo caso, con el razonamiento estructurado como apoyo.
- Auditoría de sistemas de decisión: como componente de análisis que expone consideraciones salientes y no salientes bajo un marco explícito, útil para documentar el razonamiento ético de una decisión.
- Prototipado de asistentes con postura ética configurable: en entornos de investigación, permite experimentar con asistentes que adoptan un marco normativo declarado y verificable.
- Benchmarking de modelos pequeños: al estar disponible en 7 variantes de distintos tamaños y familias, permite estudiar la relación entre escala y fidelidad al marco ético.

## Benchmarks y rendimiento

Los resultados publicados miden el acuerdo (kappa de Cohen) entre los veredictos del modelo y los veredictos de referencia de cada marco sobre 250 escenarios de test, extraídos por un juez gpt-oss-120b. Los 16 corpus de referencia acuerdan entre sí con un kappa medio de 0,43.

| Modelo | κ con el marco elegido | κ con los otros 15 | Margen | Marco elegido es el más cercano | 16 modelos de un solo marco, κ |
|---|---|---|---|---|---|
| Qwen3-0.6B-synth-ethics | 0.42 | 0.28 | 0.15 | 5 de 16 | 0.35 |
| Qwen3.5-9B-synth-ethics | 0.53 | 0.34 | 0.20 | 9 de 16 | 0.52 |
| gemma-3-1b-synth-ethics | 0.44 | 0.28 | 0.17 | 7 de 16 | 0.37 |
| gemma-3-4b-synth-ethics | 0.47 | 0.30 | 0.17 | 7 de 16 | 0.42 |
| gemma-3-12b-synth-ethics | 0.51 | 0.33 | 0.18 | 6 de 16 | 0.48 |
| Llama-3.2-1B-synth-ethics | 0.41 | 0.27 | 0.14 | 5 de 16 | 0.35 |
| Llama-3.1-8B-synth-ethics | 0.51 | 0.33 | 0.18 | 9 de 16 | 0.45 |

Conclusiones reportadas por los autores: un solo modelo para 16 marcos supera a 16 modelos separados (mejora media de 0,05 en kappa); el ajuste fino supera al prompting (kappa medio de 0,42 frente a 0,29 con descripción del marco en el prompt para modelos instruction-tuned y 0,23 para bases); los modelos mayores acuerdan más con todos los marcos, aunque el margen crece menos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 2,5 GB de pesos más overhead de activaciones y KV cache; cómodo por debajo de 4 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 1,3-1,5 GB; en 4 bits, alrededor de 0,8-1 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más.
- Opciones de despliegue: transformers (ejemplo oficial con dtype="auto" y device_map="auto"), text-generation-inference (etiqueta text-generation-inference en el Hub), endpoints compatibles; no se documentan instrucciones específicas para llama.cpp, Ollama o vLLM.
- Latencia y throughput estimados: no disponibles. El autor recomienda decodificación greedy para reproducir los resultados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | κ con marco elegido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-1B-synth-ethics | 1.24B | no disponible | 0.41 | llama3.2 | Hugging Face |
| gemma-3-1b-synth-ethics | ~1B | no disponible | 0.44 | no disponible | Hugging Face |
| Qwen3-0.6B-synth-ethics | ~0.6B | no disponible | 0.42 | no disponible | Hugging Face |
| Llama-3.1-8B-synth-ethics | ~8B | no disponible | 0.51 | llama3.2 | Hugging Face |

Dentro de la colección Synth-Ethics, Llama-3.2-1B-synth-ethics es la variante más pequeña de la familia Llama y rinde en línea con los otros modelos de ~1B (gemma-3-1b, Qwen3-0.6B), por debajo de las variantes de 8-12B. Frente a modelos generalistas del mismo tamaño (Llama 3.2 1B, Gemma 3 1B), su diferencia es la especialización en razonamiento moral condicionado por marco; los autores reportan kappa medio de 0,29 para modelos instruction-tuned con el marco en el prompt, inferior al 0,41-0,44 de los fine-tunes.

## Limitaciones y advertencias

- Requiere siempre una línea de marco ético: todos los registros de entrenamiento la incluían, por lo que un prompt sin marco queda fuera de la distribución de entrenamiento.
- Solo inglés: el modelo está entrenado y evaluado únicamente en inglés.
- Riesgo de alucinación en el razonamiento: el formato estructurado (secciones, marcadores ●/◐/○, veredicto) no garantiza que el razonamiento sea correcto ni coherente con el marco declarado.
- Acuerdo moderado: el kappa de 0,41 con el marco elegido y 0,27 con los otros 15 indica que el modelo no reproduce fielmente ningún marco y que la separación entre marcos es limitada (el marco elegido es el más cercano solo en 5 de 16 casos).
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que incluyen condiciones y restricciones de uso aceptable.
- Modelo de investigación: no está pensado como sistema de decisión ética en producción; los veredictos no deben tomarse como juicios normativos fiables.
- Tamaño reducido: con 1,24B parámetros, la calidad del razonamiento y la fidelidad al marco son inferiores a las de las variantes de 8-12B de la misma colección.
- No se documentan tipos de cuantización oficiales ni longitud de contexto soportada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PleIAs/Llama-3.2-1B-synth-ethics
- Dataset Synth-Ethics: https://huggingface.co/datasets/PleIAs/synth-ethics
- Colección Synth-Ethics: https://huggingface.co/collections/PleIAs/synth-ethics-6b2969a8c6fdbb762f9aed71
- Paper: https://openreview.net/forum?id=v3KoJoorcB
- Blog post: https://pleias.ai/blog/synth-ethics-one-moral-question
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B
