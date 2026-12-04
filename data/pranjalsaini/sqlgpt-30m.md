# pranjalsaini/SQLGPT-30M

## Resumen

SQLGPT-30M es un modelo de lenguaje decoder-only de tipo GPT entrenado desde cero para la generación de consultas SQL a partir de preguntas en lenguaje natural (text-to-SQL). Lo desarrolla el usuario pranjalsaini y se distribuye en Hugging Face bajo licencia MIT. El modelo está específicamente orientado a esquemas de estilo WikiSQL y emplea un tokenizador GPT-2 BPE con un vocabulario de 50.257 tokens.

Con aproximadamente 30 millones de parámetros (embedding de 512 dimensiones, 8 capas y 8 cabezas de atención), es un modelo muy compacto pensado para ejecutarse en CPU o en hardware de gama baja. Su ventana de contexto es de 512 tokens, suficiente para preguntas y esquemas de tablas sencillos típicos de WikiSQL.

Es relevante como ejemplo de modelo pequeño y entrenado desde cero para una tarea concreta, pero conviene señalar una advertencia importante: la release de Hugging Face contiene la arquitectura, configuración, tokenizador y pesos iniciales sin entrenar. Los checkpoints entrenados del notebook de Colab no se incluyen, por lo que el modelo tal como se descarga no genera SQL útil hasta sustituir los pesos por los entrenados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT, causal LM head no atado) |
| Parámetros totales | ~30M (estimado a partir de dim 512, 8 capas, vocab 50.257) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | no disponible (pesos en formato PyTorch) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (pytorch_model.bin) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only autorregresivo con cabeza de lenguaje causal no atada, 8 capas, dimensión de embedding de 512, 8 cabezas de atención, dropout de 0,1 y sin sesgo en las proyecciones QKV. Usa el tokenizador GPT-2 BPE de tiktoken con 50.257 tokens, empleando el token de fin de texto (id 50256) como EOS y PAD. El prompt admite un formato de instrucción ("### Instruction:" / "### SQL:") y un formato base ("Question:" / "SQL:").

El entrenamiento declarado se realizó sobre el split de entrenamiento del dataset WikiSQL (shahrukhkhan/wikisql) con objetivo de modelado de lenguaje causal (predicción del siguiente token), optimizador AdamW, scheduling de learning rate coseno con warmup, acumulación de gradientes, precisión mixta automática (AMP), label smoothing, dropout, parada temprana y guardado del mejor checkpoint. No se documenta el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Advertencia clave: la model card indica explícitamente que la release contiene arquitectura, configuración, tokenizador y pesos iniciales sin entrenar. Los checkpoints entrenados del notebook de Colab no se incluyen en el repositorio.

## Capacidades

- Generación de consultas SQL a partir de preguntas en lenguaje natural, orientada a esquemas de estilo WikiSQL.
- Generación de texto autorregresiva básica propia de un modelo GPT pequeño.
- Soporte de dos formatos de prompt: instrucción y base.
- Capacidad de recibir un esquema de tabla como contexto junto a la pregunta.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Razonamiento matemático y generación de código general: no documentados.

## Casos de uso

- Prototipado de text-to-SQL en entornos de investigación: sirve como base ligera para experimentar con generación de SQL sobre esquemas WikiSQL, sustituyendo los pesos por checkpoints entrenados propios.
- Fine-tuning educativo: al ser un modelo de 30M entrenado desde cero, es adecuado para prácticas de entrenamiento de modelos de lenguaje en recursos limitados (CPU o una única GPU consumer).
- Generación de consultas en asistentes de bases de datos sencillas: con un esquema de tabla plano, el modelo puede mapear preguntas directas a SELECT con filtros, siempre que se disponga de pesos entrenados.
- Integración en pipelines de datos de bajo coste: por su tamaño, puede desplegarse en CPU para tareas de traducción pregunta-SQL de baja latencia en tablas pequeñas.
- Benchmarking de referencia: útil como línea base minúscula frente a modelos text-to-SQL mayores para medir la relación entre tamaño y calidad.
- Docencia sobre arquitecturas GPT: su configuración compacta y explícita facilita explicar atención causal, tokenización BPE y objetivos de entrenamiento.
- Pruebas de prompt engineering para text-to-SQL: permite comparar formatos de instrucción y base en un modelo pequeño antes de escalar a modelos mayores.

## Benchmarks y rendimiento

El model-index declara una entrada para SQLGPT-30M con la lista de resultados vacía. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; un modelo de ~30M parámetros en fp32 ocupa alrededor de 120 MB de pesos, y en fp16 unos 60 MB, más el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria; funciona también en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: el uso documentado es mediante la librería propia `sqlgpt` (SQLGPT.from_pretrained) en CPU o GPU; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SQLGPT-30M | ~30M | 512 | MIT | Hugging Face (pesos sin entrenar) | Entrenado desde cero para WikiSQL |
| Alternativas text-to-SQL de tamaño pequeño | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información sobre modelos comparables en la documentación facilitada.

## Limitaciones y advertencias

- Los pesos incluidos en la release son iniciales y no entrenados; el modelo no produce SQL útil sin sustituir pytorch_model.bin por un checkpoint entrenado.
- Entrenado exclusivamente sobre WikiSQL, por lo que su generalización a esquemas reales complejos (joins, subconsultas, múltiples tablas) es muy limitada.
- Ventana de contexto de 512 tokens, insuficiente para esquemas de bases de datos grandes.
- Solo soporta inglés.
- Modelo muy pequeño (~30M parámetros), con capacidad de razonamiento y generalización reducida.
- Riesgo de alucinación y de generar SQL sintácticamente inválido o semánticamente incorrecto.
- No se documentan sesgos específicos, pero al entrenarse sobre WikiSQL puede heredar los sesgos y la distribución de ese dataset.
- Licencia MIT, que permite uso comercial, pero sin garantías de calidad ni de idoneidad para producción.
- No se documentan métricas de evaluación ni datos de entrenamiento en tokens, lo que dificulta valorar su calidad real.

## Enlaces

- Hugging Face: https://huggingface.co/pranjalsaini/SQLGPT-30M
- Dataset WikiSQL en Hugging Face: https://huggingface.co/datasets/shahrukhkhan/wikisql
