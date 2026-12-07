# reaperdoesntknow/Disctil-Qwen3-1.7B

## Resumen

Disctil-Qwen3-1.7B es un ajuste fino por supervisión (SFT) del modelo reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored, publicado por el usuario reaperdoesntknow bajo el paraguas de Convergent Intelligence LLC (Research Division). Se trata de un modelo de generación de texto de 2.031.739.904 parámetros (aproximadamente 2,03 mil millones) derivado de la familia Qwen3, entrenado con la librería TRL 0.29.1 y Transformers 5.0.0. El modelo se distribuye en formato safetensors con un repositorio de 4,1 GB y acumula 1.918 descargas en Hugging Face.

El modelo forma parte de la cadena de destilación DistilQwen, en la que el autor aplica una metodología propia denominada "Discrepancy Calculus" (DISC) sobre el espacio de pesos. Según la model card, esta técnica busca preservar fronteras estructurales que el ajuste fino convencional difumina, apoyándose en una descomposición de identidad fundamental y en un teorema de discrepancia meta. Es relevante para desarrolladores interesados en modelos compactos de ~2B parámetros orientados a despliegue en el borde (edge), con licencia no especificada y sin datos publicados de benchmarks.

La información disponible es limitada: la model card no documenta el dataset de entrenamiento, la longitud de contexto, los idiomas soportados ni resultados de evaluación. El modelo base declarado es una variante "uncensored", lo que condiciona su comportamiento y sus advertencias de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3); detalles no disponibles |
| Parametros totales | 2.031.739.904 (~2,03 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume BF16 por el tamaño del repo) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card indica "licence: license" sin especificar) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) mediante TRL sobre el checkpoint DiStil-Qwen3-1.7B-uncensored, que a su vez procede de la familia Qwen3 de aproximadamente 1,7B parámetros (el recuento real en safetensors es de 2,03B, probablemente por inclusión de embeddings y capas de salida). No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO posteriores al SFT.

La innovación técnica declarada es el marco "Discrepancy Calculus" (DISC), descrito en la model card como un enfoque de teoría de la medida que cuantifica el desajuste entre integración y diferenciación mediante un operador de discrepancia. El autor afirma que la refinación DISC aplica una descomposición de identidad fundamental al espacio de pesos para identificar y preservar fronteras estructurales. Se cita el trabajo "On the Formal Analysis of Discrepancy Calculus" (CIx, 2026; Convergent Intelligence LLC). No hay validación independiente de esta metodología en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato de chat (la model card muestra un ejemplo con pipeline y lista de mensajes con rol de usuario).
- Ajuste fino orientado a instrucciones mediante SFT.
- Destilación de conocimiento desde un modelo mayor de la familia Qwen3 (según la cadena DistilQwen declarada).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible; la variante base es una versión "uncensored", sin que se documenten modos adicionales.

## Casos de uso

- Prototipado rápido de asistentes conversacionales: al ser un modelo de ~2B parámetros con pesos safetensors y pipeline estándar de Transformers, permite montar un chatbot básico en pocas líneas de código para validar flujos de producto antes de escalar a modelos mayores.
- Despliegue en el borde (edge): la etiqueta "edge" de la model card y su tamaño compacto lo hacen candidato para inferencia en dispositivos con recursos limitados o GPUs de consumo, siempre que se cuantice adecuadamente.
- Generación de texto en entornos con presupuesto de cómputo reducido: su tamaño permite servir múltiples instancias concurrentes en una sola GPU, útil para tareas de generación masiva de texto de baja criticidad.
- Experimentación académica con metodologías de destilación: investigadores interesados en el marco DISC pueden reproducir o contrastar el pipeline de destilación descrito por el autor.
- Filtrado y clasificación de texto generativo: tareas de resumen corto, reformulación o generación de borradores donde no se requiera razonamiento profundo.
- Integración en pipelines de Transformers/TRL: al entrenarse con TRL 0.29.1 y Transformers 5.0.0, encaja en flujos de experimentación con versiones recientes de la librería.
- Base para ajustes finos posteriores: sirve como punto de partida para SFT específico de dominio, dado su tamaño manejable y su formato estándar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 4,1 GB solo para pesos (2,03B parámetros × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 5 y 6 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,1 GB para pesos; en 4 bits, aproximadamente 1,1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 (RTX 3060 Ti, RTX 4060, RTX 4070); A100/H100 sobredimensionadas para este tamaño, útiles solo para servir muchas instancias concurrentes.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en BF16, y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: Transformers (pipeline), text-generation-inference (etiqueta "text-generation-inference" en el repo), vLLM y llama.cpp/Ollama si se generan pesos GGUF (no se confirma su disponibilidad en la información).
- Latencia y throughput: no disponibles; dependerán del hardware y la cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Disctil-Qwen3-1.7B | ~2,03 B | no disponible | no disponible | Hugging Face (safetensors) |
| Qwen3-1.7B (base de la familia) | ~1,7 B | no disponible en esta ficha | según Qwen (no confirmado aquí) | Hugging Face |
| DiStil-Qwen3-1.7B-uncensored (modelo base directo) | ~2,03 B | no disponible | no disponible | Hugging Face |
| Qwen3-1.7B-Coder-Distilled-SFT (misma colección) | ~2 B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas con estas alternativas.

## Limitaciones y advertencias

- Licencia no especificada: la model card indica "licence: license" sin texto legal; no se puede confirmar el uso comercial sin contactar al autor.
- Modelo base "uncensored": la variante de la que deriva está etiquetada como sin censura, lo que implica mayor riesgo de generar contenido inapropiado, sesgado o dañino; requiere filtros adicionales en producción.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad; en modelos de ~2B el riesgo es habitualmente elevado, pero no hay datos concretos en la información disponible.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento en conversaciones largas ni en tareas de recuperación sobre documentos extensos.
- Idiomas no documentados: no se confirma soporte multilingüe ni la calidad en castellano.
- Metodología DISC sin validación independiente: las afirmaciones teóricas de la model card provienen del propio autor y no se han contrastado con resultados empíricos publicados.
- Datos de entrenamiento no disponibles: no se puede evaluar la composición del dataset, posibles sesgos ni contaminación de benchmarks.
- Sin benchmarks publicados: la idoneidad para tareas concretas debe validarse empíricamente antes de adoptarlo en producción.
- Trazabilidad limitada: el autor declara una cadena de destilación desde Qwen3-30B-A3B, pero no se aportan detalles reproducibles del pipeline.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Modelo base: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Colección DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Modelo destacado de la colección (Qwen3-1.7B-Coder-Distilled-SFT): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
- Paper "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Página del paper en Hugging Face: https://huggingface.co/reaperdoesntknow/Structure-Over-Scale
- Paper "Three Teachers to Dual Cognition": https://doi.org/10.57967/hf/8184
- Página del paper "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper "Discrepancy Calculus": https://doi.org/10.57967/hf/8194
- Página del paper "Discrepancy Calculus": https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus
- Repositorio TRL: https://github.com/huggingface/trl
