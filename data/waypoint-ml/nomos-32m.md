# waypoint-ML/nomos-32m

## Resumen

`nomos-32m` es un encoder de decisiones tipadas de 32,1 millones de parámetros desarrollado por waypoint-ML sobre el backbone `knowledgator/EdgeCoder-31M` (DeBERTa-v2 de 8 capas y 384 dimensiones ocultas). No es un modelo generativo: su función es evaluar payloads estructurados de estado y preguntas y devolver decisiones calibradas mediante dos cabezas especializadas, `choice` (ranking de opciones candidatas) y `noul` (verificación binaria).

Resuelve un problema concreto de los sistemas con agentes: decidir de forma rápida y barata qué herramienta invocar, si una llamada a herramienta es pertinente, si un texto contiene un intento de inyección de prompt o si una afirmación se sostiene frente a una evidencia. Con 8.192 tokens de contexto nominal (ajustado hasta 4.096), licencia Apache-2.0 y artefactos en safetensors y ONNX con paridad verificada, está pensado para desplegarse como guardrail o router de baja latencia delante de un LLM grande.

Su relevancia actual radica en que separa la decisión estructurada del razonamiento generativo: en lugar de gastar tokens de un modelo grande en clasificar o enrutar, se delega en un encoder de 32M con probabilidades calibradas post-hoc (temperaturas `T_choice = 1.817` y `T_noul = 2.807`), lo que reduce coste y latencia en pipelines de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (8 capas, 384d hidden) con dos cabezas de decisión: `choice` (scorer de compatibilidad etiqueta-span) y `noul` (`[CLS, MeanPool]` con BCE) |
| Parametros totales | 32.133.378 (31.024.000 encoder + 813.697 cabeza `choice` + 295.681 cabeza `noul`; 14,2M en cuerpo no-embedding) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens máximo; ajuste fino hasta 4.096 tokens |
| Tipos de cuantizacion | No disponible (se distribuyen pesos FP32; el model card menciona ejecución en bf16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `model.safetensors` (122,6 MB) y `onnx/model.onnx` (123,2 MB, FP32) con paridad `max_abs <= 6.9e-6` frente a PyTorch |

## Arquitectura y entrenamiento

El modelo parte del backbone `knowledgator/EdgeCoder-31M`, un transformer DeBERTa-v2 de 8 capas con dimensión oculta de 384, y le añade dos cabezas de decisión independientes. La cabeza `choice` puntúa la compatibilidad entre etiquetas y spans para ordenar opciones candidatas con identificador y descripción; la cabeza `noul` combina representación `[CLS]` y mean pooling en un clasificador binario entrenado con entropía cruzada binaria. El model card indica que cuando se comparan dos textos (premisa e hipótesis, contexto y respuesta) el par se formatea con claves emparejadas para habilitar cross-attention con separación de pares, lo que mejora la precisión en tareas de tipo NLI.

El entrenamiento se realizó exclusivamente con datos en inglés y el autor no publica el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La innovación técnica destacable es la calibración post-hoc de temperaturas por cabeza (`T_choice = 1.817`, `T_noul = 2.807`), que permite interpretar las salidas como probabilidades calibradas, junto con la verificación de paridad numérica entre la implementación PyTorch/FlashDeBERTa y el grafo ONNX exportado.

## Capacidades

- Decisión multi-opción (`choice`): ordena opciones candidatas arbitrarias a partir de sus identificadores y descripciones, para selección de herramientas o funciones, enrutado de intención en tickets de soporte y decisiones de política de autorización estructuradas.
- Verificación binaria (`noul`): cabeza de un solo pase para detección de inyección de prompt, gating de pertinencia de llamadas a herramienta, comprobación de completitud de argumentos y entailment entre afirmación y evidencia.
- Formato de entrada estructurado: consume un payload de `state` y `questions` con preguntas de tipo `choice` o `noul`, cada una con instrucciones y, en el caso de `choice`, un diccionario de criterios.
- Verificación de afirmaciones a nivel de oración (sentence-level claim verification) mediante pares premisa/hipótesis.
- Soporte de dos backends de inferencia: `onnxruntime` y `torch` con safetensors, a través del wrapper `nomos.py` incluido en el repositorio.
- No soporta generación de texto, tool calling generativo, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Enrutado de herramientas en agentes: antes de invocar un LLM grande, el modelo evalúa el estado de la conversación y una lista de herramientas candidatas con sus descripciones, y devuelve la opción más compatible. Es adecuado porque la decisión se resuelve en un solo pase de 32M de parámetros con latencia de milisegundos.
- Gating de llamadas a herramienta: con la cabeza `noul` se comprueba si la petición del usuario justifica realmente ejecutar una herramienta y si los argumentos están completos, evitando llamadas innecesarias o mal formadas antes de llegar al modelo generativo.
- Defensa frente a inyección de prompt: clasificación binaria de entradas de usuario o de contenido recuperado para detectar instrucciones maliciosas antes de que lleguen al LLM principal, como capa de guardrail en pipelines RAG.
- Triaje de tickets de soporte: la cabeza `choice` asigna cada solicitud a categorías como facturación, acceso a cuenta o soporte técnico, usando descripciones de criterio configurables sin reentrenar el modelo.
- Verificación de afirmaciones en respuestas: comparar una afirmación generada con la evidencia recuperada mediante pares premisa/hipótesis, para marcar respuestas no sustentadas antes de mostrarlas al usuario.
- Decisiones de autorización estructuradas: evaluar políticas de acceso descritas en texto frente a la acción solicitada, aprovechando el formato de opciones con criterios para dejar trazabilidad de la decisión.
- Filtrado previo en pipelines de datos: descartar o etiquetar muestras en procesos de anotación o curación masiva gracias al throughput de un encoder pequeño y a la disponibilidad de un grafo ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento publicado en el model card es una latencia aproximada de 15 ms por decisión en bf16 sobre GPU de consumo.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32 los pesos ocupan unos 123 MB, por lo que la inferencia cabe holgadamente en menos de 1 GB de VRAM incluyendo buffers de activación para secuencias de hasta 4.096 tokens; en bf16 el peso de los pesos se reduce a la mitad.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; el model card cita GPU de consumo para la medición de 15 ms por decisión en bf16. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, en cualquier RTX moderna e incluso en iGPU o CPU para cargas por lotes pequeñas.
- Opciones de despliegue: `onnxruntime` con el grafo `onnx/model.onnx`, PyTorch con `model.safetensors` y FlashDeBERTa, y Text Embeddings Inference según los tags del repositorio (`text-embeddings-inference`, `endpoints_compatible`).
- Latencia y throughput estimados: aproximadamente 15 ms por decisión en bf16 sobre GPU de consumo; no se publican cifras de throughput en lote ni de latencia en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `waypoint-ML/nomos-32m` | 32,1M | 8.192 (ajuste a 4.096) | Clasificación de decisiones tipadas (`choice` + `noul`) | Apache-2.0 | Hugging Face, safetensors y ONNX |
| `knowledgator/EdgeCoder-31M` (modelo base) | ~31M | No disponible | Encoder base DeBERTa-v2 | No disponible | Hugging Face |
| Clasificadores DeBERTa-v2 pequeños (p. ej. variantes de 6-8 capas) | ~20-40M | 512-1.024 típicamente | Clasificación de texto de propósito general | Variable | Hugging Face |

La comparativa con alternativas concretas de la misma categoría (encoders de decisión con cabezas múltiples y probabilidades calibradas) no está disponible en la información proporcionada. Frente al backbone base, `nomos-32m` añade las dos cabezas de decisión, la calibración de temperaturas y la exportación ONNX con paridad verificada.

## Limitaciones y advertencias

- Ámbito especializado: diseñado para selección de herramientas, gating de llamadas, detección de inyección de prompt, enrutado de intención y verificación de afirmaciones a nivel de oración. No debe usarse como clasificador zero-shot generalista, moderador de seguridad de contenido ni razonador aritmético multi-paso.
- Solo inglés: entrenado exclusivamente con datos en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Formato de pares: en tareas de comparación entre dos textos es necesario pasar claves emparejadas (`premise` + `hypothesis`, `context` + `response`) para activar la separación de pares por cross-attention; de lo contrario la precisión cae.
- Riesgo de alucinación: al ser un encoder de clasificación, no genera texto, pero sus probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; las temperaturas publicadas son un ajuste post-hoc y no eliminan el sesgo del dataset.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, aunque al entrenarse solo en inglés hereda los sesgos de sus datos de origen.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; conviene revisar las condiciones del modelo base `knowledgator/EdgeCoder-31M`, cuya licencia no se detalla en la información proporcionada.
- Caveat de producción: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el model card no publica benchmarks; se recomienda validación propia antes de desplegarlo en un pipeline crítico.

## Enlaces

- Hugging Face: https://huggingface.co/waypoint-ML/nomos-32m
- Modelo base: https://huggingface.co/knowledgator/EdgeCoder-31M
