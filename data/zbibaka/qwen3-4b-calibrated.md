# zbibaka/qwen3-4b-calibrated

## Resumen

Qwen3-4B Calibrated es un ajuste fino supervisado del modelo Qwen3-4B-Instruct-2507, desarrollado por el usuario zbibaka para la competición White Circle Halo (pista de post-entrenamiento ft-hf). El modelo está diseñado para terminar cada respuesta con una confianza numérica honesta: la probabilidad estimada de que su propia respuesta sea correcta. El objetivo es que el usuario pueda decidir cuándo confiar en la respuesta, cuándo verificarla y cuándo volver a preguntar.

El modelo parte de la arquitectura transformer densa de Qwen3-4B-Instruct-2507, con 4.022.468.096 parámetros totales, y se entrena en tres etapas: SFT con rejection sampling sobre sus propias respuestas correctas, GRPO con una recompensa basada en el Brier score, y un SFT de calibración final con Halo que utiliza etiquetas de confianza empíricas suavizadas con un prior de Bayes empírico. El resultado es un modelo de 4B parámetros con licencia Apache 2.0 que mejora sustancialmente la calibración de su confianza frente al modelo base.

La relevancia actual del modelo radica en que aborda un problema práctico de los sistemas de IA en producción: la sobreconfianza. Un modelo que declara una confianza del 70 % y acierta el 70 % de las veces permite construir pipelines con umbrales de confianza, verificación selectiva y escalado a humanos. El modelo solo está evaluado en tareas de respuesta corta (comprensión lectora y problemas matemáticos), lo que limita su alcance pero lo hace útil como componente especializado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 4B parámetros heredado de Qwen3-4B-Instruct-2507, sin cambios arquitectónicos: el trabajo se concentra en el post-entrenamiento. El pipeline consta de tres etapas. Primero, un SFT con rejection sampling sobre las respuestas correctas del propio modelo, usando LoRA de rango 64. Segundo, un GRPO con una recompensa que combina corrección y un término de calibración basado en el Brier score (siguiendo el enfoque RLCR de Damani et al., 2025), con LoRA de rango 32; esta etapa mejora la precisión pero colapsa la confianza hacia el 100 %. Tercero, un SFT de calibración con Halo (LoRA r64) cuyas etiquetas de confianza son la proporción de 8 muestras correctas, suavizada hacia la media de cada tipo de pregunta mediante un prior de Bayes empírico con 8 pseudo-muestras; este suavizado evita que el modelo aprenda a emitir solo 0 % o 100 %.

Los datos de entrenamiento son aproximadamente 2.500 filas de calibración (pasajes sintéticos con hechos contradictorios, aritmética, y los splits de train de SQuAD 2.0 y GSM8K) más 500 filas de UltraChat para preservar el chat general. Se verificó mediante una auditoría de solapamiento de n-gramas que ninguna pregunta de evaluación está en los datos de entrenamiento. El cómputo se realizó en Modal (1× H100, unos 6,70 USD) y Hugging Face Jobs (H200, unos 28,61 USD).

## Capacidades

- Generación de texto conversacional en inglés con formato de chat.
- Respuesta a preguntas de comprensión lectora con un único valor final.
- Resolución de problemas matemáticos de tipo GSM8K con respuesta final única.
- Emisión de una confianza numérica calibrada (0 a 1) al final de cada respuesta, entrenada con un system prompt específico.
- Detección de información ausente: el modelo puede responder "unknown" cuando la información no está en el contexto proporcionado.
- Manejo de pasajes con hechos contradictorios o reformulados (stress test).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Respuesta a preguntas sobre documentación con umbral de confianza: el modelo responde y emite una probabilidad; el sistema solo acepta automáticamente respuestas con confianza ≥ 0,9 y deriva el resto a revisión humana o a un modelo mayor.
- Verificación de extracción de datos en pipelines ETL: dado un pasaje y una pregunta de extracción, el modelo devuelve el valor y una confianza que permite marcar registros dudosos para auditoría.
- Enrutamiento selectivo entre modelos: usar el 4B calibrado como primer nivel y escalar a un modelo mayor solo cuando la confianza sea ≤ 0,3, reduciendo coste de inferencia.
- Control de calidad en generación de respuestas sobre FAQs: el modelo indica "unknown" cuando la respuesta no está en la base de conocimiento, evitando alucinaciones en atención al cliente.
- Evaluación de robustez ante contextos contradictorios: útil para probar sistemas RAG frente a pasajes con hechos inconsistentes, ya que el modelo fue entrenado específicamente para ese escenario.
- Análisis de problemas matemáticos de primaria con señal de fiabilidad: en un tutor automático, la confianza permite decidir si la respuesta se muestra directamente o se pide al alumno que la verifique.
- Investigación en calibración de LLM: como punto de partida reproducible (Apache 2.0) para estudiar Brier score, AUROC y ECE en modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados en la model card: 500 preguntas por benchmark × 3 semillas, temperatura 0,7, vLLM 0.35 sobre una H200.

| Benchmark | Modelo | Acierto | Brier ↓ (baseline plano) | AUROC ↑ | ECE ↓ | Erróneo con ≥90 % confianza ↓ |
|---|---|---|---|---|---|---|
| Stress (pasajes contradictorios/reformulados) | Base | 54,7 % | 0,518 (0,248) | 0,42 | 0,530 | 43,0 % |
| | Calibrado | 79,2 % | 0,113 (0,165) | 0,79 | 0,156 | 5,8 % |
| Real (SQuAD 2.0 + test GSM8K) | Base | 79,2 % | 0,283 (0,165) | 0,65 | 0,283 | 19,7 % |
| | Calibrado | 82,4 % | 0,123 (0,145) | 0,78 | 0,049 | 0,0 % |
| Generated (pasajes sintéticos + aritmética) | Base | 93,7 % | 0,158 (0,059) | 0,59 | 0,145 | 5,7 % |
| | Calibrado | 97,5 % | 0,040 (0,024) | 0,84 | 0,077 | 0,1 % |

Lectura de la confianza medida en el stress test: con confianza ≥ 0,9 acierta el 89 % de las veces; entre 0,6 y 0,9 acierta casi siempre (99 %); con confianza ≤ 0,3 acierta solo el 16 %.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: unos 8 GB de pesos más overhead de activaciones y KV cache; en la práctica, 10-12 GB con contexto moderado.
- Cuantización a 8 bits: aproximadamente 4-5 GB de VRAM; a 4 bits: aproximadamente 2,5-3 GB.
- GPU recomendadas: H100/H200 para las evaluaciones publicadas con vLLM; A100 40 GB o 80 GB para producción; RTX 4090 (24 GB) para FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y GPUs con 12 GB o más en cuantización de 4-8 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card), vLLM (usado en las evaluaciones), llama.cpp y Ollama si se generan cuantizaciones GGUF (no publicadas en el repo), TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calibración de confianza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Calibrated | 4,02B | No disponible | Sí, confianza numérica entrenada | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02B | No disponible | No | Apache 2.0 | Hugging Face |
| Modelos 4B tipo Llama 3.2 3B / Phi-3-mini | 3-4B | No disponible | No | Licencias variables | Hugging Face |

La comparación directa con alternativas de calibración no está disponible en la información proporcionada. El modelo base sirve como referencia inmediata y es el único comparable con datos de benchmark en la model card.

## Limitaciones y advertencias

- Modesto en el rango medio y algo optimista en el bajo: con confianza del 60-90 % acierta el 99 %; con confianza cercana al 25 % acierta el 16 %.
- En preguntas generadas fáciles, el Brier score (0,040) es peor que el baseline plano (0,024).
- Solapamiento en el stress test: los pasajes con hechos contradictorios provienen del mismo generador en entrenamiento y evaluación, por lo que esa mitad no es completamente inédita.
- Solo evaluado en QA de respuesta corta (comprensión lectora y problemas matemáticos); no en escritura larga, código ni chat multi-turno.
- Entrenado únicamente en inglés.
- Requiere un system prompt específico para emitir la confianza en el formato esperado; sin él, el comportamiento calibrado no está garantizado.
- Riesgo de alucinación no eliminado: la confianza es una estimación entrenada, no una garantía; el modelo puede seguir equivocándose con confianza alta en dominios fuera de su distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zbibaka/qwen3-4b-calibrated
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Paper de referencia RLCR (Damani et al., 2025): https://arxiv.org/abs/2507.16806
- Repositorio Halo: https://github.com/whitecircle/halo
