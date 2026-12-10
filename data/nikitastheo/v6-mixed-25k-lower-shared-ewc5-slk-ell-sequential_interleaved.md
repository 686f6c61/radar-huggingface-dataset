# nikitastheo/v6-mixed-25k-lower-shared-ewc5-slk-ell-sequential_interleaved

## Resumen
El modelo `nikitastheo/v6-mixed-25k-lower-shared-ewc5-slk-ell-sequential_interleaved` es un modelo de lenguaje causal de tipo GPT-2 entrenado desde cero por el usuario nikitastheo, publicado en Hugging Face con la librería transformers. Con 123.886.080 parámetros, se sitúa en la categoría de modelos pequeños, comparable en escala a GPT-2 small/medium, y está orientado a generación de texto autoregresiva. El identificador del modelo sugiere un experimento de entrenamiento continuo o multi-etapa (las siglas EWC apuntan a Elastic Weight Consolidation, una técnica de aprendizaje continuo para mitigar el olvido catastrófico), con un tokenizador específico de 25.000 tokens y un cambio de idioma planificado en la época 10.

El modelo se entrenó con un script propio basado en Hugging Face Accelerate (`train_clm.py`), sin usar la clase `Trainer`, partiendo de una configuración base GPT y del tokenizador `nikitastheo/goldfish-25k-slk-lower-tokenizer`. El nombre incluye términos como "mixed", "lower", "shared", "slk" y "sequential_interleaved" que apuntan a variantes experimentales de entrenamiento (posiblemente currículo secuencial intercalado y embeddings compartidos), aunque la model card no detalla su significado.

La relevancia de este modelo es limitada fuera de su contexto de investigación: tiene 16 descargas y 0 likes, no declara licencia ni idiomas, y no publica benchmarks. Es útil como referencia para quienes estudian técnicas de entrenamiento continuo, tokenizadores personalizados o recetas de entrenamiento con Accelerate en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo GPT-2 (config base `gpt_base_config.json`) |
| Parametros totales | 123.886.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tokenizador | `nikitastheo/goldfish-25k-slk-lower-tokenizer` (25k tokens) |
| Tamano del repo | 1.0 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento
La arquitectura es un transformer causal decoder-only con configuración GPT base, implementado en la librería transformers y compatible con text-generation-inference y endpoints. El entrenamiento se realizó con `train_clm.py`, un script de entrenamiento causal-LM basado en Hugging Face Accelerate (sin `Trainer`), durante un máximo de 23.080 pasos con learning rate 0,0001, scheduler lineal, 2.308 pasos de warmup, batch size de 32 por dispositivo y sin acumulación de gradientes (batch total 32). La model card menciona una "language switch epoch" en la época 10, lo que sugiere un cambio planificado de idioma o de distribución de datos durante el entrenamiento.

El identificador del modelo incluye indicios de técnicas de aprendizaje continuo: "ewc5" probablemente hace referencia a Elastic Weight Consolidation con un coeficiente o variante 5, usada para preservar conocimiento previo al entrenar secuencialmente; "sequential_interleaved" apunta a una estrategia de mezcla intercalada de datos o tareas; y "lower_shared" podría referirse a embeddings o capas compartidas con vocabulario en minúsculas. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades
- Generación de texto autoregresiva en modo causal-LM.
- Compatible con el pipeline `text-generation` de transformers y con text-generation-inference.
- Compatible con endpoints alojados (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (la model card no declara idiomas; el cambio de idioma en la época 10 sugiere entrenamiento con más de una lengua, pero no se especifica cuáles).
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso
- Experimentación académica en aprendizaje continuo: el modelo sirve como banco de pruebas para reproducir recetas con EWC y entrenamiento secuencial intercalado, comparando el olvido catastrófico frente a un fine-tuning convencional.
- Evaluación de tokenizadores personalizados: permite analizar el comportamiento de un tokenizador de 25k tokens con normalización a minúsculas en tareas de generación y medir su impacto en la perplejidad y en la longitud efectiva de las secuencias.
- Generación de texto de dominio acotado: al ser un modelo pequeño entrenado desde cero, puede usarse para completar texto en un corpus específico (por ejemplo, descripciones técnicas o datos sintéticos) siempre que se valide su calidad en ese dominio.
- Prototipado rápido en local: con ~124M de parámetros, se puede cargar en CPU o en GPUs de consumo para experimentos de generación sin infraestructura dedicada.
- Base para fine-tuning posterior: sirve como punto de partida para ajustar tareas concretas (clasificación mediante cabeza, generación condicionada) con coste computacional bajo.
- Docencia y demostraciones de pipelines de transformers: útil para mostrar el flujo completo de carga, tokenización y generación con un checkpoint pequeño y reproducible.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: ~0,5 GB (124M parámetros × 4 bytes); en fp16/bf16: ~0,25 GB; en int8: ~0,13 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son sobradas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para generación no interactiva.
- Opciones de despliegue: transformers (pipeline `text-generation`), text-generation-inference, endpoints de Hugging Face; cuantización y despliegue en llama.cpp/Ollama requerirían conversión a GGUF, no disponible en el repo.
- Latencia y throughput estimados: no disponibles; por el tamaño, se espera generación en tiempo real en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nikitastheo/v6-mixed-25k-lower-shared-ewc5-slk-ell-sequential_interleaved | 123,9M | no disponible | no disponible | Hugging Face (16 descargas) |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face, ampliamente soportado |
| GPT-2 medium | 355M | 1024 tokens | MIT | Hugging Face |
| DistilGPT-2 | 82M | 1024 tokens | Apache 2.0 | Hugging Face |

La comparación con GPT-2 small es la más directa por número de parámetros; sin embargo, no hay datos de rendimiento del modelo de nikitastheo que permitan establecer diferencias de calidad, y su licencia no está declarada, lo que limita su uso comercial frente a alternativas con licencia permisiva.

## Limitaciones y advertencias
- Licencia no declarada: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para producción.
- Idiomas no declarados: se desconoce si el modelo genera texto coherente en castellano u otras lenguas; el cambio de idioma en la época 10 sugiere entrenamiento multilingüe, pero sin garantías.
- Riesgo de alucinación y texto incoherente: al ser un modelo pequeño entrenado desde cero con un tokenizador propio, la calidad de generación puede ser limitada y no validada.
- Sin benchmarks publicados: no hay evidencia de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas estándar.
- Longitud de contexto desconocida: no se puede planificar su uso en conversaciones multi-turno o documentos largos sin verificar la configuración.
- Sesgos: no se documentan sesgos conocidos ni procesos de alineación (RLHF/DPO), por lo que puede reproducir sesgos de los datos de entrenamiento.
- Madurez del proyecto: 16 descargas y 0 likes indican un experimento personal sin validación comunitaria; no se recomienda para producción sin evaluación propia.
- Compatibilidad: el tag `gpt2` y el tokenizador personalizado implican que hay que cargar el tokenizador correcto para evitar discrepancias de vocabulario.

## Enlaces
- Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-slk-ell-sequential_interleaved
- Tokenizador: https://huggingface.co/nikitastheo/goldfish-25k-slk-lower-tokenizer
- Script de entrenamiento: `train_clm.py` (referenciado en la model card, no enlazado)
- Configuración base: `configurations/gpt_base_config.json` (referenciada en la model card, no enlazada)
- Paper, blog, repositorio o demo adicionales: no disponibles
