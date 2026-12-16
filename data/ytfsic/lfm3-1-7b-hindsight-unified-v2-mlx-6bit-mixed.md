# ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed

## Resumen

LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed es una cuantización en formato MLX de 6 bits mixtos del modelo LFM3-1.7B-Hindsight-Unified-v2, un LLM de 1.7B parámetros afinado específicamente para tareas de memoria de agentes de IA mediante el framework Hindsight. Lo publica el usuario ytfsic como exportación optimizada para Apple Silicon, y deriva del checkpoint base del mismo autor.

El modelo resuelve un problema concreto: ejecutar localmente las operaciones de memoria de un agente (extracción de hechos y entidades con Retain, consolidación de memorias, actualización de modelos mentales y respuesta a preguntas con Reflect) sin depender de un modelo fronterizo en la nube. Está orientado a salida estructurada en JSON y soporta tool calling, con soporte bilingüe inglés-portugués.

La relevancia de esta variante concreta es que reduce el peso a 1.755 GB (frente a 1.991 GB en MLX-8bit y 3.458 GB en BF16), aplicando 6 bits a 60 matrices feed-forward interiores y 8 bits a otras 70 matrices grandes. Según el autor, los pesos reconstruidos coinciden con el token top del modelo fuente en 257 de 264 posiciones muestreadas sobre 22 extractos sintéticos, aunque el propio autor advierte que la coincidencia de tokens no garantiza la calidad de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM3, "liquid"); detalles internos no disponibles |
| Parametros totales | 1.7B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit mixto (6 bits en 60 matrices feed-forward interiores, 8 bits en 70 matrices grandes) |
| Idiomas soportados | inglés (en), portugués (pt) |
| Licencia | lfm1.0 (etiquetada como "other" con license_name lfm1.0) |
| Formato de pesos | safetensors (MLX), tamaño de repo 1.8 GB, pesos 1.755 GB |
| Libreria | mlx (mlx==0.32.5, mlx-lm==0.32.2, transformers==5.26.0) |
| Modelo base | ytfsic/LFM3-1.7B-Hindsight-Unified-v2 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo pertenece a la familia LFM3 (Liquid Foundation Models), descrita en las etiquetas como "liquid", lo que sugiere una arquitectura de tipo Liquid Neural Network o híbrida, aunque la model card no detalla la arquitectura interna. El checkpoint base está afinado para el framework Hindsight, orientado a memoria de agentes: extracción de hechos y entidades, consolidación de memorias, actualización de modelos mentales y respuesta basada en memoria (Reflect).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona dos referencias arXiv (2612.00514 y 2512.12818) asociadas al modelo, pero no se detalla su contenido en la información proporcionada.

La innovación técnica destacable de esta variante es la cuantización mixta en MLX: 6 bits para 60 matrices feed-forward interiores y 8 bits para 70 matrices grandes, lo que ahorra 236 MB respecto al export MLX-8bit. El autor advierte explícitamente que las cuantizaciones agresivas pueden hacer que un modelo pequeño pierda una habilidad concreta aunque el JSON siga pareciendo correcto.

## Capacidades

- Generación de texto con salida estructurada en JSON (Retain, Reflect, Consolidation, Mental Models).
- Extracción de hechos y entidades (fact extraction, entity extraction) para memoria de agentes.
- Consolidación de memorias y actualización de modelos mentales.
- Tool calling / function calling, incluyendo la generación de consultas de búsqueda y llamadas a recall.
- Modo "thinking" opcional (etiquetas think) para respuestas finales de Reflect, ediciones de modelos mentales y cambios de consolidación; el modo por defecto se recomienda para Retain.
- Soporte bilingüe inglés y portugués.
- Integración con el framework Hindsight para memoria a largo plazo de agentes.
- Capacidades conversacionales (pipeline text-generation, tag conversational).

## Casos de uso

- Memoria local de agentes de IA: el modelo ejecuta las operaciones de Hindsight (Retain, Reflect, Consolidation) en local sin depender de un modelo fronterizo en la nube, manteniendo los modelos de embedding, recuperación, reranking y decisión existentes del usuario.
- Extracción de hechos en pipelines de información: dado un texto fuente, el modelo devuelve un JSON con hechos extraídos (por ejemplo, "Maya moved the Cedar review to Friday"), adecuado para alimentar bases de conocimiento estructuradas.
- Atención al cliente con memoria persistente: el modelo puede consolidar y actualizar el historial de conversaciones de un usuario en inglés o portugués, aunque el autor recomienda revisar los hechos propuestos antes de guardarlos.
- Generación de consultas de búsqueda para recuperación: según la evaluación del autor, el modelo es especialmente fuerte escribiendo search queries y llamando a recall, lo que lo hace útil como capa de planificación de recuperación en un agente RAG.
- Asistentes personales en Apple Silicon: al ser un export MLX de 1.755 GB, puede ejecutarse localmente en Macs con Metal, sirviendo como motor de memoria de un asistente personal sin conexión.
- Procesamiento de documentos bilingües inglés-portugués: extracción de entidades y hechos de documentos en ambos idiomas para tareas de información estructurada.
- Consolidación de memoria a largo plazo en agentes multi-sesión: el modelo puede fusionar y resumir memorias acumuladas, aunque el autor señala que acortar respuestas y fusionar memorias fueron las tareas más difíciles en su evaluación.

## Benchmarks y rendimiento

La evaluación publicada por el autor se realizó con el formato GGUF Q8_0, no con este export MLX-6bit-mixed. En 200 comparaciones de síntesis de Hindsight frente a un modelo fronterizo, Q8_0 registró 105 victorias, 51 empates y 44 derrotas. El autor indica que fue más fuerte escribiendo search queries y llamando a recall, y más débil acortando respuestas y fusionando memorias.

| Prueba | Resultado |
|---|---|
| Hindsight synthesis (200 comparaciones, Q8_0 vs modelo fronterizo) | 105 victorias, 51 empates, 44 derrotas |
| Retain estricto (24 pruebas) | Q8_0: 20/24; Q6_K: 19/24; Q5_K_M: 18/24; Q4_K_M: 19/24 |
| Pantalla corta (120 casos) | Q4_K_M: 111/120; Q8_0: 110/120 |
| Coincidencia de token top (MLX-6bit-mixed vs fuente, 264 posiciones, 22 extractos) | 257/264 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el peso del export es de 1.755 GB, por lo que la inferencia requiere al menos esa memoria más el overhead del runtime MLX.
- GPU recomendadas: Apple Silicon con soporte Metal (el export es MLX); el autor incluye un modo `--cpu` para comprobaciones básicas de generación, aunque advierte que no establece paridad de tareas con Q8.
- Cabe en GPU de consumo: sí, en Macs con Apple Silicon; no se indica compatibilidad con GPU NVIDIA/AMD para este export concreto (para esas plataformas el autor recomienda GGUF).
- Opciones de despliegue: MLX (mlx==0.32.5, mlx-lm==0.32.2, transformers==5.26.0) con los scripts `lfm3_mlx.py` y `run_mlx.py` incluidos; para llama.cpp, CPU/GPU, Docker, LM Studio u Ollama el autor remite al export GGUF (Q8_0 o Q6_K).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed (este) | 1.7B | no disponible | MLX 6-bit mixto, 1.755 GB | lfm1.0 | Optimizado para Apple Silicon; 236 MB menos que MLX-8bit |
| LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit | 1.7B | no disponible | MLX 8-bit, 1.991 GB | lfm1.0 | Recomendado por el autor como primer snapshot a probar |
| LFM3-1.7B-Hindsight-Unified-v2-GGUF | 1.7B | no disponible | GGUF Q8_0 (1.846 GB) o Q6_K (1.428 GB) | lfm1.0 | Recomendado para llama.cpp, Ollama, LM Studio, Docker |
| LFM3-1.7B-Hindsight-Unified-v2 (BF16) | 1.7B | no disponible | Safetensors BF16, 3.458 GB | lfm1.0 | Checkpoint fuente para adaptación o conversión |
| LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16 | 1.7B | no disponible | ONNX BF16, 3.458 GB | lfm1.0 | Para ONNX Runtime en CPU con decoder incluido |

No se dispone de comparativas con modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- La evaluación de calidad se realizó con GGUF Q8_0, no con este export MLX-6bit-mixed; el autor advierte que la coincidencia de tokens no establece la calidad de memoria.
- Las cuantizaciones agresivas pueden hacer perder habilidades específicas aunque el JSON parezca correcto; el autor documenta un caso de atribución de hablante que Q8_0 superó y Q4_K_M falló.
- Para Retain, el autor recomienda revisar los hechos propuestos antes de guardarlos.
- En la evaluación frente a un modelo fronterizo, el modelo perdió 44 de 200 comparaciones; sus puntos débiles son acortar respuestas y fusionar memorias.
- Riesgo de fuga de razonamiento y truncamiento al usar el modo thinking; el autor recomienda repetir los prompts y comprobar ambos.
- Soporte de idiomas limitado a inglés y portugués.
- La licencia lfm1.0 ("other") puede imponer restricciones para uso comercial; no se detallan los términos en la información disponible.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El modelo está pensado para ejecutarse con los scripts incluidos; el autor recomienda revisar `lfm3_mlx.py` y `run_mlx.py` antes de ejecutarlos y mantener juntos la arquitectura Python y el tokenizador incluidos.
- No se dispone de información sobre sesgos conocidos ni sobre la longitud de contexto.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-6bit-mixed
- Checkpoint fuente: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2
- Export GGUF: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Export MLX-8bit: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-MLX-8bit
- Export ONNX BF16: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-ONNX-BF16
- Colección Hindsight Unified v2: https://huggingface.co/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
- Discusiones: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2/discussions
- Framework Hindsight: https://github.com/hindsightai/hindsight
- Referencias arXiv citadas en las etiquetas: arxiv:2612.00514 y arxiv:2512.12818
