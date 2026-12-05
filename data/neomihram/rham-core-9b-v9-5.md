# NeoMihRam/RHAM-CORE-9B-v9.5

## Resumen

RHAM-CORE-9B-v9.5 es un ajuste fino (fine-tune) del modelo Gemma 2 de 9B parámetros en su variante instruct, desarrollado por el usuario NeoMihRam y publicado en Hugging Face. El modelo parte de la versión cuantizada en 4 bits de Unsloth (`unsloth/gemma-2-9b-it-bnb-4bit`) y se ha entrenado con la librería Unsloth, que acelera el proceso de ajuste fino aproximadamente 2x mediante kernels optimizados y reducción de memoria.

El modelo hereda la arquitectura transformer decoder-only de Gemma 2, con 9.000 millones de parámetros y una ventana de contexto de 8.192 tokens (característica de la familia Gemma 2 de 9B). Está orientado a generación de texto en inglés y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

La relevancia de esta ficha es limitada: el repositorio no incluye información sobre el dataset de entrenamiento, los objetivos del ajuste fino, los hiperparámetros utilizados ni resultados de evaluación. Se trata de una publicación de tipo "uploaded model" sin documentación técnica sustancial, por lo que muchos de los datos de esta ficha se marcan como no disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parámetros totales | 9.000 millones (heredados del modelo base) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (heredado de Gemma 2 9B; no confirmado en la model card) |
| Tipos de cuantización | El modelo base está cuantizado en 4 bits (bnb-4bit); el repo contiene safetensors de 0,9 GB, lo que sugiere pesos cuantizados o adaptadores |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `unsloth/gemma-2-9b-it-bnb-4bit`, que a su vez es una versión cuantizada en 4 bits (bitsandbytes) del Gemma 2 9B instruct de Google. La arquitectura subyacente es un transformer decoder-only con atención multi-cabeza, normalización RMSNorm y activación GeGLU, propia de la familia Gemma 2. No se dispone de información sobre modificaciones arquitectónicas en el ajuste fino.

El entrenamiento se realizó con Unsloth y TRL (según los tags del repositorio), pero la model card no especifica el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF/DPO, ni los hiperparámetros del ajuste. Tampoco se documenta si se entrenaron todos los parámetros o solo adaptadores LoRA. El tamaño del repositorio (0,9 GB) es coherente con pesos cuantizados en 4 bits de un modelo de 9B, pero no permite determinar si se trata de un merge completo o de adaptadores.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Gemma 2 9B instruct.
- Razonamiento y respuesta a instrucciones (capacidad instruct del modelo base).
- Generación de código y matemáticas (capacidad del modelo base, no verificada tras el fine-tune).
- Soporte de tool calling / function calling: no documentado en la model card; el modelo base Gemma 2 no lo soporta de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Gemma 2 soporta más idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Prototipado de asistentes conversacionales en inglés: el modelo puede gestionar diálogos multi-turno dentro de la ventana de contexto de 8.192 tokens del modelo base, adecuado para pruebas de concepto.
- Generación de texto creativo y redacción: fine-tune sobre Gemma 2 instruct que puede emplearse para generar borradores, resúmenes o contenido en inglés.
- Experimentación académica con fine-tuning: al estar basado en Unsloth y TRL, sirve como ejemplo de pipeline de ajuste fino eficiente en memoria para investigadores.
- Despliegue en entornos con recursos limitados: los pesos cuantizados en 4 bits (0,9 GB en repo) permiten inferencia en GPU de consumo, útil para demos locales.
- Clasificación y extracción de información en inglés: tareas de NLP que se beneficien de un modelo instruct de 9B.
- Base para nuevos ajustes finos: al ser Apache 2.0, puede servir como punto de partida para fine-tunes posteriores sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en 4 bits ocupan aproximadamente 0,9 GB según el tamaño del repo, pero la inferencia real requiere memoria adicional para activaciones y caché KV; se estiman entre 6 y 8 GB en 4 bits para el modelo completo.
- GPU recomendadas: RTX 3090, RTX 4090, A100, H100 para mayor throughput; el modelo base Gemma 2 9B en 4 bits cabe en GPU de consumo con 8-12 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8 GB de VRAM en cuantización 4 bits (estimación basada en el tamaño del repo, no verificada).
- Opciones de despliegue: transformers, text-generation-inference (tag presente), vLLM, llama.cpp/Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RHAM-CORE-9B-v9.5 | 9B | 8.192 (heredado) | Apache 2.0 | Hugging Face |
| Gemma 2 9B IT (Google) | 9B | 8.192 | Gemma Terms of Use | Hugging Face, Kaggle |
| Llama 3.1 8B Instruct (Meta) | 8B | 128.000 | Llama 3.1 Community License | Hugging Face |
| Mistral 7B Instruct | 7B | 32.000 | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo para RHAM-CORE-9B-v9.5, por lo que la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Ausencia total de documentación sobre el dataset de entrenamiento, objetivos y evaluación: no es posible verificar la calidad ni la naturaleza del ajuste fino.
- Riesgo de alucinación inherente a los modelos de lenguaje de 9B, agravado por la falta de evaluación del fine-tune.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden identificar sesgos específicos introducidos por el ajuste.
- Limitación idiomática: la model card declara solo inglés, aunque el modelo base soporta más idiomas.
- Sin soporte documentado de tool calling ni agentes.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 2 tiene sus propios términos que podrían aplicar en cadena; conviene revisar la licencia de Gemma 2 de Google.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de uso o validación por parte de la comunidad.
- El tamaño del repo (0,9 GB) sugiere que no contiene los pesos completos en precisión original; verificar el contenido antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/NeoMihRam/RHAM-CORE-9B-v9.5
- Modelo base: https://huggingface.co/unsloth/gemma-2-9b-it-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Gemma 2 (Google): no disponible en la información proporcionada
