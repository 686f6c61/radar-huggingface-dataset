# Raggs04/contextpii-enc-r2-v1

## Resumen

`contextpii-enc-r2-v1` es un modelo de clasificación de tokens (token-classification) publicado por el usuario Raggs04 en Hugging Face, entrenado como encoder para detectar spans de información personal identificable (PII) y etiquetar su relevancia respecto a una pregunta del usuario. Deriva mediante fine-tuning de `answerdotai/ModernBERT-large` (Answer.AI y LightOn), un encoder de arquitectura ModernBERT con 395.836.421 parámetros.

El modelo forma parte de una submission a una competición denominada ContextPII y se utiliza en tiempo de inferencia para etiquetar tokens con las clases `O`, `B-LOW`, `I-LOW`, `B-HIGH` e `I-HIGH`, es decir, distingue entre PII irrelevante (LOW) y PII relevante (HIGH) para la consulta. El input esperado es el par (`[TRACK] question`, contexto), procesado en ventanas de 512 tokens con stride de 128 según el fichero `contextpii_config.json`.

Su relevancia radica en que aborda un problema práctico de privacidad en sistemas RAG y de atención al cliente: identificar qué fragmentos de un contexto contienen datos personales y, además, priorizar cuáles son pertinentes para la pregunta, lo que permite enmascarar, redactar o filtrar información sensible antes de pasarla a un modelo generativo. Es un repositorio de solo pesos: no incluye datos de entrenamiento, código de entrenamiento ni material de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base `answerdotai/ModernBERT-large`, revision `45bb4654`) |
| Parametros totales | 395.836.421 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Ventanas de 512 tokens con stride de 128 (segun `contextpii_config.json`) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 1.583.363.940 bytes) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT-large afinado para etiquetado de secuencias (token classification). ModernBERT es una arquitectura transformer encoder que combina atención con rotary positional embeddings, alternancia de capas de atención global y local, y optimizaciones de kernel para secuencias largas; en esta variante el contexto efectivo declarado en la configuración de inferencia es de 512 tokens por ventana con solapamiento de 128. Las etiquetas de salida son cinco: `O`, `B-LOW`, `I-LOW`, `B-HIGH` e `I-HIGH`, siguiendo el esquema BIO para delimitar spans de PII y clasificarlos por relevancia frente a la pregunta.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición, proceso de anotación ni si se aplicaron técnicas de ajuste como DPO o RLHF. La model card indica explícitamente que el repositorio contiene únicamente los pesos afinados y que el código, los datos y el material de evaluación no están incluidos. Tampoco se documenta el procedimiento de construcción de las ventanas ni cómo se agregan las predicciones solapadas entre ventanas.

## Capacidades

- Detección de spans de PII sobre texto de contexto: identifica límites de entidades mediante etiquetas BIO (`B-LOW`/`I-LOW`, `B-HIGH`/`I-HIGH`).
- Clasificación de relevancia de la PII respecto a una pregunta: separa datos personales irrelevantes (LOW) de los relevantes para la consulta (HIGH).
- Procesamiento conjunto de pregunta y contexto: el formato de entrada es el par (`[TRACK] question`, contexto), lo que permite condicionar el etiquetado a la consulta del usuario.
- Manejo de contextos largos mediante ventanas deslizantes de 512 tokens con stride de 128.
- Salida compatible con `pipeline("token-classification")` de la librería `transformers`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo explícito. Los idiomas soportados figuran como no disponibles.

## Casos de uso

- Redacción de PII en pipelines RAG: antes de construir el prompt que se envía al LLM generativo, se pasa el contexto recuperado junto a la pregunta por este encoder para localizar y enmascarar spans de PII, reduciendo el riesgo de fuga de datos personales.
- Filtrado selectivo de contexto por relevancia: gracias a las etiquetas HIGH/LOW, se puede eliminar del contexto los datos personales no pertinentes para la consulta y conservar solo los necesarios, optimizando el uso de ventana del modelo generativo.
- Cumplimiento normativo y auditoría de documentos: etiquetar automáticamente expedientes, correos o registros antes de almacenarlos o compartirlos, generando un inventario de ubicaciones de PII.
- Preprocesado para anonimización en atención al cliente: al procesar conversaciones multi-turno, el modelo marca los datos del cliente (nombres, identificadores) que deben sustituirse por marcadores antes de la persistencia o el análisis.
- Detección de PII en corpus de entrenamiento: pasada batch sobre datasets para identificar y limpiar datos personales antes de usarlos en el entrenamiento de otros modelos.
- Componente dentro de un sistema de control de accesos: dado un documento y la pregunta de un usuario, el etiquetado HIGH permite decidir si la respuesta expone PII relevante que requiera autorización adicional.
- Enmascarado diferencial en buscadores internos: mostrar fragmentos con PII redactada salvo para usuarios con permisos, usando la distinción LOW/HIGH para decidir el nivel de redacción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo de pesos (395,8 M de parámetros), más activaciones y memoria del tokenizer; en la práctica, 4-8 GB de VRAM son suficientes para batches moderados de 512 tokens.
- En fp16/bf16: unos 0,8 GB de pesos, con huella total típica por debajo de 4 GB en inferencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para lotes moderados (RTX 3070/4060 en adelante); A100, H100 o L40 para procesamiento por lotes de alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más; incluso es viable en CPU para volúmenes pequeños (es un encoder de 395 M de parámetros).
- Opciones de despliegue: `transformers` con `pipeline("token-classification")`; exportación a ONNX Runtime para CPU/GPU; `vLLM` no aplica (no es un modelo generativo); `llama.cpp` no aplica sin conversión previa a GGUF, no documentada.
- Latencia y throughput: no disponibles (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Raggs04/contextpii-enc-r2-v1 | ModernBERT encoder fine-tuned | 395,8 M | 512 tokens por ventana (stride 128) | PII + relevancia (5 clases BIO) | Apache 2.0 | Hugging Face |
| answerdotai/ModernBERT-large | ModernBERT encoder base | 395,8 M | Hasta 8.192 tokens (según modelo base) | Masked LM base | Apache 2.0 | Hugging Face |
| Modelos NER genéricos tipo BERT-large / DeBERTa-v3-large para PII | Encoder fine-tuned | 300-435 M | 512 tokens | NER de entidades (PER, ORG, LOC, etc.) | Varias (MIT/Apache) | Hugging Face |

La diferencia clave frente a modelos NER genéricos es la doble anotación PII + relevancia respecto a la consulta, y frente al ModernBERT-large base, el fine-tuning específico para token-classification de PII. No hay datos de rendimiento disponibles para comparar métricas.

## Limitaciones y advertencias

- No se publican datos de entrenamiento ni evaluación, por lo que no hay evidencia pública de calidad, cobertura de tipos de PII ni tasas de error.
- Los idiomas soportados no están declarados; no hay garantía de comportamiento multilingüe.
- Riesgo de alucinación de spans: como cualquier modelo de etiquetado, puede marcar falsos positivos o negativos, especialmente en entidades ambiguas o formatos poco comunes.
- La agregación de predicciones entre ventanas solapadas (stride 128) no está documentada; los usuarios deben implementarla y validarla por su cuenta.
- La ventana efectiva es de 512 tokens por segmento; contextos muy largos dependen de la estrategia de ventaneo elegida.
- El repositorio está congelado en su primera revisión; las actualizaciones se publicarán como repositorios nuevos, lo que complica el versionado de dependencias.
- Aunque la licencia es Apache 2.0 (permite uso comercial), el cumplimiento normativo en materia de protección de datos recae sobre el usuario final.
- No es un modelo generativo: no produce texto ni respuestas, solo etiquetas por token.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raggs04/contextpii-enc-r2-v1
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-large
- Repositorio de ModernBERT (Answer.AI/LightOn): no disponible en la información proporcionada
