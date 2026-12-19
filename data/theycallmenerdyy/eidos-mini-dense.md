# theycallmenerdyy/Eidos-Mini-Dense

## Resumen

Eidos-Mini-Dense es una edición en BF16 puro del modelo Nanbeige4.3-3B, publicada por el usuario theycallmenerdyy. Se trata de un checkpoint comprimido que reduce el número de parámetros de 4.170 B a 3.389 B (ratio de compresión 1.2304x) manteniendo la arquitectura, el tokenizador, la plantilla de chat y los ajustes de generación del modelo base. No emplea cuantización: todos los tensores de pesos están en bfloat16.

El modelo resuelve el problema de huella de memoria del base: pasa de 8.34 GB en BF16 a 6.78 GB, lo que facilita su despliegue en GPUs con 8 GB de VRAM. Según la evaluación del autor, la compresión no solo preserva la calidad sino que mejora la perplejidad en varios conjuntos (Cosmo, Code+Math, Chat-Val), aunque pierde ligeramente en precisión de QA factual y matemáticas (28/32 frente a 30/32 del base).

Es relevante ahora porque demuestra que la compresión estructurada de pesos (con variantes ZeroSGD, Golden Slide y Hadamard documentadas en los scorecards incluidos) puede reducir un modelo de 4 B a 3.4 B con impacto mínimo en calidad, ofreciendo una alternativa más ligera para entornos con restricciones de memoria.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Nanbeige4.3-3B; detalles específicos no disponibles) |
| Parámetros totales | 3.389 B (3,389,006,080) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible explícitamente; la configuración de generación sugiere hasta 131,072 tokens nuevos en razonamiento y 65,536 en agentes |
| Tipos de cuantización | BF16 puro; sin cuantización |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint PyTorch personalizado (`eidos_mini_bf16.pt`), no es un `AutoModel` de Transformers |

## Arquitectura y entrenamiento

Eidos-Mini-Dense hereda la arquitectura de Nanbeige4.3-3B (revisión `2840e39d4ab7`), incluyendo tokenizador, plantilla de chat y ajustes de generación. El autor no detalla la arquitectura interna del base en la información disponible, pero el modelo se presenta como denso y con soporte de modo "thinking" (etiquetas think) configurable mediante el parámetro `enable_thinking`.

El proceso de compresión reduce los parámetros de 4.170 B a 3.389 B (1.2304x) y el tamaño del checkpoint de 8.340 GB a 6.778 GB. Los scorecards incluidos (`dynamic_zerosgd_scorecard.json`, `golden_slide_scorecard.json`, `hadamard_mixed_zerosgd_scorecard.json`, `phase0_zerosgd_scorecard.json`) indican que se exploraron técnicas de compresión basadas en ZeroSGD, Golden Slide y mezclas con transformada de Hadamard, aunque la model card no describe el algoritmo final aplicado. No se mencionan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO.

## Capacidades

- Generación de texto conversacional y de razonamiento, con modo "thinking" activable o desactivable (etiquetas think).
- Razonamiento matemático y resolución de problemas (evaluado con 10 prompts de matemáticas).
- Generación de código Python (evaluado con 10 prompts).
- Respuestas factuales de conocimiento general (evaluado con 12 prompts).
- Soporte de tool calling y flujos agénticos de múltiples pasos, con ajustes recomendados específicos (temperature 1.0, top_p 0.95, hasta 65,536 tokens nuevos).
- Modo de chat general con `preserve_thinking=False` y modo de razonamiento con `preserve_thinking=True` para uso de herramientas y agentes de código.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional en producción: el modelo mantiene la plantilla de chat y los ajustes de generación del base, con modo thinking configurable, lo que permite alternar entre respuestas rápidas y razonamiento profundo según la consulta.
- Agentes de código y tool use: con `preserve_thinking=True`, temperature 1.0 y hasta 65,536 tokens nuevos, es adecuado para pipelines agénticos que encadenan llamadas a herramientas y edición de código.
- Generación de código Python en entornos con VRAM limitada: el checkpoint de 6.78 GB cabe en GPUs de 8 GB y mantiene 10/10 en la evaluación de Python del autor.
- Razonamiento matemático asistido: útil para resolución de problemas paso a paso en modo thinking, aunque con una tasa de acierto de 7/10 en la evaluación del autor frente a 8/10 del base.
- Fine-tuning ligero o experimentación académica: al ser un checkpoint BF16 puro de 3.39 B con licencia Apache 2.0, sirve como punto de partida para ajuste fino en una sola GPU consumer de gama alta.
- Despliegue en edge o servidores con memoria restringida: la reducción de 8.34 GB a 6.78 GB permite ejecutar el modelo en GPUs de 8 GB (por ejemplo, RTX 3070/4060 Ti) con margen para la caché KV.
- Evaluación de técnicas de compresión: los scorecards incluidos permiten reproducir y comparar el efecto de ZeroSGD, Golden Slide y Hadamard sobre perplejidad y QA.

## Benchmarks y rendimiento

Datos publicados por el autor (decodificación greedy, temperature=0.0; límites de tokens nuevos: 128 factual, 224 Python, 320 matemáticas; un prompt se considera aprobado solo si la respuesta es correcta y sin bucle de repetición):

| Modelo | Parámetros | Tamaño BF16 | Cosmo PPL | Code+Math PPL | Chat-Val PPL | Factual /12 | Python /10 | Math /10 | Total /32 | Bucles /32 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Nanbeige4.3-3B nativo | 4.170 B | 8.34 GB | 19.17 | 8.13 | 16.71 | 12/12 | 10/10 | 8/10 | 30/32 | 0/32 |
| Eidos-Mini-Dense | 3.389 B | 6.78 GB | 18.92 | 6.88 | 12.38 | 11/12 | 10/10 | 7/10 | 28/32 | 0/32 |

La compresión mejora la perplejidad en los tres conjuntos evaluados (Cosmo, Code+Math y Chat-Val) y reduce el total de aciertos de 30/32 a 28/32, sin bucles de repetición en ninguno de los dos modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7 GB para los pesos BF16 (6.78 GB de tensores) más la caché KV; el autor indica "about 7 GB for the weights plus KV cache".
- GPU recomendadas: RTX 3070, RTX 4060 Ti, RTX 4070 o superiores (8 GB o más de VRAM); A100, H100 y RTX 4090 ofrecen margen amplio para contextos largos y lotes mayores.
- Cabe en GPU consumer: sí, en cualquier GPU con 8 GB o más de VRAM en BF16.
- Opciones de despliegue: el checkpoint es un archivo PyTorch personalizado (`eidos_mini_bf16.pt`) que requiere `modeling_eidos_mini.py` y el código del modelo base Nanbeige4.3-3B (revisión `2840e39d4ab7`). No es un checkpoint `AutoModel` estándar, por lo que no se puede cargar directamente con vLLM, llama.cpp, Ollama o TGI sin adaptación. El tokenizador sí se carga con `transformers.AutoTokenizer` usando `trust_remote_code=True`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Eidos-Mini-Dense | 3.389 B | No disponible (hasta 131,072 tokens nuevos en razonamiento) | Apache 2.0 | PyTorch BF16 personalizado | Hugging Face |
| Nanbeige4.3-3B (base) | 4.170 B | No disponible | No disponible | Transformers | Hugging Face |
| Alternativas de ~3-4 B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el modelo base Nanbeige4.3-3B, del que Eidos-Mini-Dense es una versión comprimida con 19 % menos parámetros y mejor perplejidad pero ligera pérdida en QA. No se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Pérdida de precisión en QA: 28/32 frente a 30/32 del base (1 fallo adicional en factual y 1 en matemáticas).
- Formato no estándar: el checkpoint no es un `AutoModel` de Transformers; requiere cargar `modeling_eidos_mini.py` y el código del modelo base, lo que complica la integración con frameworks de despliegue habituales (vLLM, TGI, llama.cpp, Ollama).
- Idiomas soportados no documentados: no se especifica qué idiomas maneja el modelo, lo que supone un riesgo para aplicaciones multilingües.
- Sin datos de sesgos ni de alucinación publicados por el autor.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Nanbeige4.3-3B podría tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la licencia del base antes de producción.
- Contexto máximo no documentado explícitamente: los límites de 131,072 y 65,536 tokens nuevos en la configuración de generación no equivalen necesariamente a la ventana de contexto total del modelo.
- Repositorio con 0 descargas y 1 like: modelo muy reciente y sin validación comunitaria amplia; los benchmarks son autoinformados por el autor.
- El modelo base es de origen Nanbeige; la información disponible no detalla la composición del dataset de entrenamiento ni posibles sesgos heredados.

## Enlaces

- Hugging Face: https://huggingface.co/theycallmenerdyy/Eidos-Mini-Dense
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Revisión del base: `2840e39d4ab7`
