# Sovereign13/SmolLM2-135M-Ternary

## Resumen

SmolLM2-135M-Ternary es una cuantización ternaria completa del modelo base SmolLM2-135M, publicado por el equipo Smol Models Research de Hugging Face. El autor de esta derivada es el usuario Sovereign13, que transforma los 134.515.008 parámetros aprendidos del modelo original (repartidos en 272 tensores) a códigos ternarios (−1, 0, +1), incluyendo los embeddings atados, la cabeza de salida y todas las ganancias de RMSNorm. El objetivo es reducir drásticamente el espacio de almacenamiento manteniendo la mayor parte de la precisión del modelo original.

El checkpoint empaquetado ocupa 80.449.054 bytes y emplea 1,6097 bits por parámetro en el flujo de trits, o 4,7845 bits por parámetro si se incluyen escalas, índices y metadatos. Según la model card, el modelo retiene el 98,0038 % de la precisión media del modelo BF16 original en 14.256 preguntas de evaluación, lo que lo convierte en una propuesta interesante para despliegues con restricciones extremas de memoria.

Es relevante ahora porque explora los límites de la cuantización extrema (por debajo de 2 bits por peso) sobre un modelo pequeño de 135 millones de parámetros, un nicho donde la investigación de cuantización ternaria aún tiene pocos ejemplos públicos con verificación reproducible. La licencia Apache 2.0 del modelo base se mantiene en esta derivada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-135M) |
| Parámetros totales | 134.515.008 parámetros aprendidos en 272 tensores |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | Ternaria (−1, 0, +1) con escalas FP16 e índices en codebooks; 1,6097 bits/parámetro en el flujo de trits, 4,7845 bits/parámetro en el archivo completo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetado (requiere loader de referencia para reconstruir BF16 en memoria) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del SmolLM2-135M de Hugging Face, un transformer decoder-only denso con embeddings atados a la cabeza de salida y normalización RMSNorm. Sobre esa base, esta derivada aplica una cuantización ternaria post-entrenamiento a todos los parámetros aprendidos, incluidos los mencionados embeddings y las ganancias de RMSNorm, lo cual es poco habitual: la mayoría de esquemas de cuantización dejan las normalizaciones en mayor precisión.

El esquema técnico usa transformadas de Hadamard firmadas de 64 elementos sobre los pesos del decoder con grupos de escala mixtos. Cinco bloques emplean grupos de dos pesos y los 62 tensores auxiliares usan índices a codebooks de escalas en FP16. No se especifica en la información disponible si hubo entrenamiento adicional, destilación o ajuste fino tras la cuantización; la model card describe el proceso como una conversión del checkpoint BF16 fijado a una revisión concreta del modelo base.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del SmolLM2-135M base.
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño del modelo original.
- Razonamiento aritmético y de sentido común a pequeña escala (evaluado en ARC-Easy, PIQA y HellaSwag).
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso explícito.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.
- Inferencia reproducible: la model card indica que una réplica en RTX 5090 reprodujo cada predicción.

## Casos de uso

- Despliegue en dispositivos con memoria ultrarreducida: con 80,4 MB de pesos empaquetados, el modelo cabe en microcontroladores de gama alta o en memoria flash de dispositivos embebidos, permitiendo generación de texto local sin conexión.
- Prototipado educativo de cuantización ternaria: sirve como referencia reproducible para investigar esquemas de cuantización por debajo de 2 bits, con verificaciones y artefactos de cobertura incluidos en el repositorio.
- Pruebas de pipelines de inferencia con loaders personalizados: el repositorio incluye un loader de referencia que reconstruye tensores BF16 en memoria, útil para validar integraciones antes de portar el esquema a otros frameworks.
- Generación de texto de baja latencia en CPU: al reducir el ancho de banda de memoria necesario para cargar los pesos, es adecuado para tareas de completado corto en entornos sin GPU.
- Filtrado y clasificación ligera de texto: tareas de etiquetado o scoring que toleran la pérdida de precisión del 2 % respecto al modelo BF16 pueden ejecutarse en hardware muy limitado.
- Investigación de compresión de modelos: permite comparar el impacto de la cuantización ternaria total (incluidas RMSNorm) frente a esquemas que preservan capas en mayor precisión.
- Reproducción de evaluaciones: los artefactos de verificación permiten replicar los resultados en ARC-Easy, PIQA y HellaSwag para auditar la metodología.

## Benchmarks y rendimiento

La model card reporta resultados de evaluación sobre 14.256 preguntas retenidas, comparando el checkpoint empaquetado con el modelo BF16 fijado. El modelo retiene el 98,0038 % de la precisión media del BF16 en el conjunto de tareas.

| Tarea | Aciertos | Preguntas |
|---|---:|---:|
| ARC-Easy | 1.458 | 2.376 |
| PIQA | 1.222 | 1.838 |
| HellaSwag | 3.974 | 10.042 |

La información proporcionada no incluye cifras absolutas de precisión del modelo base ni comparaciones con otros modelos, solo el porcentaje de retención respecto al BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos empaquetados ocupan 80,4 MB; tras la reconstrucción a BF16 en memoria, el modelo requiere aproximadamente 270 MB para los pesos, más activaciones y caché KV.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre es suficiente; el modelo es viable en GPUs integradas y en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (RTX 3050, RTX 4060, etc.), e incluso en hardware embebido.
- Opciones de despliegue: el repositorio incluye un loader de referencia (`run_smol_packed.py`) con PyTorch, Transformers y SafeTensors sobre Python 3.12. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible, ya que el formato empaquetado requiere reconstrucción previa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SmolLM2-135M-Ternary | 134,5 M | No disponible | Apache 2.0 | Safetensors empaquetado | Cuantización ternaria completa, 4,78 bits/parámetro en archivo |
| SmolLM2-135M (base) | 134,5 M | No disponible | Apache 2.0 | Safetensors BF16 | Referencia de precisión; este derivado retiene el 98,0038 % |
| SmolLM2-360M | 360 M | No disponible | Apache 2.0 | Safetensors | Mayor tamaño, mayor capacidad, sin cuantización ternaria documentada |
| Modelos de cuantización ternaria comparables | No disponible | No disponible | No disponible | No disponible | No se dispone de datos de alternativas ternarias verificables en la información proporcionada |

## Limitaciones y advertencias

- El modelo base SmolLM2-135M es de capacidad limitada; el conocimiento factual y el razonamiento complejo son acotados incluso en BF16.
- La cuantización ternaria introduce una pérdida de precisión del 1,9962 % en la media de tareas evaluadas, que puede ampliarse en dominios no cubiertos por ARC-Easy, PIQA y HellaSwag.
- Solo soporta inglés según la model card; no se documenta cobertura multilingüe.
- Riesgo de alucinación inherente a modelos pequeños; la cuantización ternaria puede agravarlo en tareas de conocimiento factual.
- El formato empaquetado requiere el loader de referencia o una implementación equivalente; no es directamente compatible con runtimes estándar de inferencia sin conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente más allá de la verificación del autor.
- La licencia Apache 2.0 permite uso comercial, pero el autor indica que esta derivada modifica los pesos y su formato de almacenamiento; conviene revisar el archivo LICENSE del repositorio.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información proporcionada.
- La longitud de contexto no se especifica; no debe asumirse la del modelo base sin verificación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sovereign13/SmolLM2-135M-Ternary
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M
- Revisión fijada del modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M/tree/93efa2f097d58c2a74874c7e644dbc9b0cee75a2
- Artefacto de cobertura de tensores: `coverage.json` (incluido en el repositorio)
- Resultados de evaluación y réplica: `verification.json` (incluido en el repositorio)
- Licencia: `LICENSE` (incluido en el repositorio)
