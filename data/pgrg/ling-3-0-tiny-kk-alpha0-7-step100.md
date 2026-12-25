# PGRG/Ling-3.0-tiny-KK-Alpha0.7-step100

## Resumen
Ling-3.0-tiny-KK-Alpha0.7-step100 es un modelo de generación de texto obtenido mediante ajuste fino (fine-tuning) a partir del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. El modelo está orientado a tareas conversacionales y, según la model card, ha sido entrenado específicamente sobre datos del dominio "Knights and Knaves" durante 100 pasos con una tasa de aprendizaje de 1e-6 y semilla 42, reportando una precisión en dominio del 90,24% sobre tres semillas de evaluación.

Los pesos ocupan 7.893.392.800 parámetros (aproximadamente 7,9 mil millones) y el repositorio ocupa 15,8 GB en formato safetensors. La model card indica que el prompt y la respuesta se combinan con dirección Adam y un peso de prompt de 0,7 ("Alpha0.7"). Se trata de una publicación con actividad muy reducida (12 descargas, 0 likes) y creada y actualizada el 25 de diciembre de 2026, por lo que conviene tratarla como un artefacto experimental de investigación más que como un modelo listo para producción.

Su relevancia radica en que ejemplifica un ajuste fino con hiperparámetros documentados y verificación por checksums, sobre una arquitectura híbrida bailing_hybrid derivada de Ling-3.0-tiny. La información pública sobre arquitectura interna, contexto y datos de entrenamiento es escasa y procede mayoritariamente de los metadatos del Hub y del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | bailing_hybrid (arquitectura híbrida, según el tag del Hub; el modelo base es inclusionAI/Ling-3.0-tiny) |
| Parámetros totales | 7.893.392.800 (≈ 7,9 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos publicados están en BF16 con 59 tensores en FP32 preservados) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (índice raíz con cuatro shards estándar + archivos originales en rank_shards/) |

Otros datos técnicos: precisión de inferencia BF16 con 59 tensores FP32 preservados; SHA256 de los pesos en checksums.json; repositorio de 15,8 GB; revisión del modelo base fijada en 9a98e35fe1c9ee255f78dd64771c7ae15a799481.

## Arquitectura y entrenamiento
El modelo se apoya en la arquitectura bailing_hybrid del modelo base inclusionAI/Ling-3.0-tiny, que requiere código remoto (trust_remote_code) para su carga. La model card indica que todos los tensores conservan sus nombres, formas y tipos originales, y que los archivos de rank_shards/ contienen tensores disjuntos por nombre, sin Python personalizado alojado en el repositorio. No se proporcionan detalles sobre el número de capas, atención, mecanismos de estado o composición del dataset del modelo base.

El ajuste fino cubre 100 pasos sobre datos de "Knights and Knaves", con learning rate 1e-6, semilla 42 y una combinación de direcciones Adam de prompt y respuesta con peso de prompt 0,7. La model card reporta una precisión en dominio del 90,24% (media de tres semillas de evaluación). No se documenta el tamaño del conjunto de entrenamiento, el uso de RLHF o DPO, ni procesos de alineación adicionales.

## Capacidades
- Generación de texto en tarea de conversación (pipeline text-generation).
- Resolución de problemas del dominio "Knights and Knaves" (acertijos lógicos de caballeros y escuderos), dominio principal de entrenamiento.
- Ajuste fino orientado a razonamiento lógico restringido a ese dominio; no se documentan capacidades generales de razonamiento, código o matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (los idiomas no están declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso
- Evaluación de ajustes finos en razonamiento lógico: útil como referencia reproducible para experimentos de fine-tuning de 100 pasos con hiperparámetros documentados y checksums verificables.
- Investigación sobre dirección Adam de prompt/respuesta: permite reproducir el efecto del peso Alpha 0,7 en el entrenamiento y comparar con otras configuraciones del mismo modelo base.
- Benchmark en dominio Knights and Knaves: sirve como modelo de partida para medir precisión en acertijos de caballeros y escuderos (reportado 90,24%) y comparar con el modelo base sin ajustar.
- Experimentación académica con arquitecturas híbridas: al cargarse con código remoto del base fijado a una revisión concreta, permite estudiar el comportamiento de bailing_hybrid en tareas controladas.
- Prototipado de pipelines de evaluación con seeds: los tres seeds de evaluación documentados permiten crear un arnés de pruebas reproducible para validar consistencia de inferencia.
- Base para ajustes posteriores en dominios acotados: el repositorio conserva los tensores por rank y checksums, lo que facilita continuar el entrenamiento desde este checkpoint en entornos de investigación controlados.

## Benchmarks y rendimiento
| Benchmark | Resultado |
|---|---|
| Precisión en dominio Knights and Knaves (media de 3 semillas de evaluación) | 90,24% |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: en BF16 con ~7,9 mil millones de parámetros se requiere aproximadamente 16 GB solo de pesos, más overhead de activaciones y KV cache (no documentado); en FP32 los 59 tensores preservados añaden algo más de memoria.
- GPU recomendadas: A100 40 GB / H100 80 GB para BF16 con margen; RTX 4090 24 GB puede ajustar los pesos en BF16 pero con margen limitado según longitud de contexto (no disponible).
- Cabe en GPU de consumo: posible en GPUs de 24 GB o superiores (RTX 3090/4090) en BF16 para contextos cortos; no se documentan configuraciones cuantizadas.
- Opciones de despliegue: la carga documentada usa transformers con trust_remote_code y safetensors; no se indica soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-KK-Alpha0.7-step100 | ~7,9 B | no disponible | 90,24% en Knights and Knaves | MIT | Hugging Face (12 descargas) |
| inclusionAI/Ling-3.0-tiny (base) | no disponible en esta información | no disponible | no disponible | no disponible en esta información | Hugging Face |
| Otros modelos de ~7-8 B (p. ej. llama-family o Mistral) | ~7-8 B | no disponible | no disponible | variable | no disponible |

No hay datos suficientes para comparar con alternativas concretas de la misma categoría.

## Limitaciones y advertencias
- Modelo experimental con muy poca adopción (12 descargas, 0 likes) y publicado recientemente; no hay evidencia de uso en producción.
- Entrenado específicamente en el dominio "Knights and Knaves"; es previsible que el rendimiento fuera de ese dominio sea mucho menor.
- Idiomas soportados no declarados; no asumir capacidad multilingüe.
- Riesgo de alucinación: no evaluado ni documentado.
- Sesgos conocidos: no documentados.
- Requiere trust_remote_code y el código del modelo base fijado a una revisión específica; revisar el código antes de habilitar ejecución remota.
- La model card indica que los pesos son para inferencia; no se garantiza su idoneidad para reentrenamiento.
- Licencia MIT: permite uso comercial, pero la ausencia de evaluación general hace recomendable no desplegarlo en producción sin validación propia.
- No se publican métricas fuera del dominio de entrenamiento, por lo que no se puede estimar calidad general.

## Enlaces
- Hugging Face: https://huggingface.co/PGRG/Ling-3.0-tiny-KK-Alpha0.7-step100
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revisión fijada del base: https://huggingface.co/inclusionAI/Ling-3.0-tiny/tree/9a98e35fe1c9ee255f78dd64771c7ae15a799481
