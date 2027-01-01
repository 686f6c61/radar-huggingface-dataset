# SLM-Records/ciborro__CILLM-2XS

## Resumen

CILLM-2XS es un modelo de lenguaje base en inglés de 49.805.056 parámetros entrenado desde cero por Przemysław Ciborowski (ciborro) sobre una única RTX 4090. Se publica en Hugging Face bajo el identificador `SLM-Records/ciborro__CILLM-2XS` (el README del autor referencia `ciborro/CILLM-2XS`) como checkpoint en el paso 529.981, equivalente a 8.683.208.705 posiciones de token procesadas. No es un modelo fusionado ni ajustado por instrucciones: es un preentrenamiento puro.

El interés técnico está en su arquitectura híbrida: un decodificador causal de 15 bloques que combina nueve filtros depthwise causales con puerta y tres tomas (three-tap) con seis capas de atención global con grouped-query attention. Usa un tokenizador byte-level Unigram de 16.384 entradas, optimizadores Muon y AdamW, y requiere código personalizado (`modeling_cillm.py`) con `trust_remote_code=True`.

Es relevante como objeto de estudio de escalado de modelos pequeños y como ejemplo de arquitectura híbrida (SSM-like + atención) entrenable en hardware de consumo. Sus resultados en benchmarks están muy por debajo de modelos pequeños convencionales, lo que lo convierte en una referencia de investigación más que en una herramienta de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida A6: decodificador causal con 9 bloques de filtros depthwise causales con puerta (three-tap) y 6 capas de atención global con grouped-query attention (RoPE, normalización QK) |
| Parámetros totales | 49.805.056 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.024 tokens (límite indicado por el autor para prompt + completion) |
| Tipos de cuantización | no disponible (evaluado en FP32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimensión del modelo (width) | 512 |
| Capas de atención | 6 (8 cabezas de query, 2 cabezas KV) |
| Bloques de filtro | 9 |
| Ancho SwiGLU | 1.216 |
| Normalización | RMSNorm |
| Embeddings | atados (tied) |
| Tokenizador | R22 byte-level Unigram, 16.384 entradas (incluye 4 tokens especiales) |
| Librería | transformers (custom_code) |
| Pesos en el Hub (metadatos) | 49.805.056 |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseño híbrido denominado A6: 15 bloques totales, de los cuales nueve son filtros causales depthwise con puerta y tres tomas, y seis son capas de atención global con grouped-query attention (8 cabezas de query, 2 de clave/valor), RoPE y normalización QK. La anchura es 512, la SwiGLU tiene anchura 1.216 y se aplica RMSNorm con embeddings atados. El tokenizador es un byte-level Unigram con 16.384 entradas que empareja dígitos ASCII desde la derecha y usa un marcador reversible para distinguir un dígito inicial con relleno de un cero literal; el autor recomienda decodificar secuencias completas en lugar de fragmentos individuales.

El corpus de entrenamiento en inglés se compone de FineWeb-Edu, DCLM, Cosmopedia, FineMath, Wikipedia y libros, con exposiciones repetidas (las 8.683.208.705 posiciones de token no son datos únicos). El autor indica que no se usaron tareas de evaluación públicas como ejemplos de entrenamiento, aunque el cribado no garantiza solapamiento cero. El entrenamiento emplea Muon y AdamW; la rama final retoma el checkpoint previo al cambio de mezcla en el paso 483.328. La tasa de aprendizaje se reduce a la mitad durante 30 minutos y después a cero durante 60 minutos adicionales. El punto final alcanzó el mejor valor de validación de bits por byte de esa rama (0,97226). Las puntuaciones públicas se monitorizaron durante el desarrollo y se compararon entre fases de cooldown, por lo que no son resultados ciegos.

## Capacidades

- Generación de texto en inglés (completado causal, sin plantilla de chat).
- Modelo base de preentrenamiento: no está ajustado por instrucciones ni por preferencias (sin RLHF/DPO documentado).
- Evaluación zero-shot de elección múltiple mediante `acc_norm`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso específico.
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de visión, audio ni modo de pensamiento avanzado.
- Contexto máximo práctico de 1.024 tokens para prompt y completion conjuntos.
- La generación recalcula el prefijo sin caché KV, lo que limita el rendimiento en secuencias largas.

## Casos de uso

- Investigación en arquitecturas híbridas: permite reproducir en una RTX 4090 el efecto de sustituir capas de atención por filtros depthwise causales en un decodificador de 50 millones de parámetros, útil para comparar eficiencia y calidad frente a transformers densos del mismo tamaño.
- Experimentos de tokenización byte-level: el tokenizador R22 Unigram con emparejamiento de dígitos ASCII y marcador reversible sirve para estudiar el impacto del tratamiento de números en tareas aritméticas y de razonamiento numérico.
- Línea base para escalado de SLM: con 49,8 millones de parámetros y 8.683 millones de posiciones de token, sirve como punto de referencia en estudios de leyes de escalado o de currículum de datos en corpus como FineWeb-Edu y DCLM.
- Docencia de preentrenamiento y técnicas de optimización: el uso combinado de Muon y AdamW, junto con fases de cooldown de learning rate y seguimiento de bits por byte de validación, proporciona un caso reproducible de entrenamiento completo en hardware de consumo.
- Evaluación local con LM Evaluation Harness: sirve para validar pipelines HFLM con tareas renderizadas localmente, normalización por longitud de caracteres y comprobaciones de consistencia entre codificaciones conjuntas y separadas de sufijos.
- Experimentación con cuantización y despliegue en transformers: al ser un modelo de 0,2 GB con safetensors, es adecuado para probar flujos de carga con `trust_remote_code=True` y revisión fijada antes de aplicar técnicas de cuantización.

## Benchmarks y rendimiento

Resultados zero-shot `acc_norm` del autor, sin plantilla de chat, en FP32, con token BOS incluido, usando LM Evaluation Harness 0.4.12 con backend HFLM sobre tareas renderizadas localmente y normalización por longitud de caracteres. Todos los 58.032 ítems de respuesta conservaron el texto de prompt y continuación; las codificaciones separadas y conjuntas de sufijos coincidieron. Son mediciones del autor, no verificadas por un leaderboard.

| Tarea | Split | Correctas | Precisión |
|---|---|---:|---:|
| HellaSwag | validation | 3165 / 10042 | 31,52 % |
| PIQA | validation | 1101 / 1838 | 59,90 % |
| ARC-Easy | test | 987 / 2376 | 41,54 % |
| ARC-Challenge | test | 292 / 1172 | 24,91 % |

ArithMark-4 no se evaluó localmente. El autor no publica comparación directa con modelos similares en la información disponible.

## Requisitos de hardware

- Tamaño de pesos: 49.805.056 parámetros en aproximadamente 0,2 GB de repositorio, lo que corresponde a unos 0,2 GB en FP32.
- VRAM estimada para inferencia: el modelo cabe con holgura en cualquier GPU consumer (por debajo de 1 GB en FP32, incluyendo overhead del runtime). El autor no publica cifras de VRAM medidas.
- GPU recomendadas: el entrenamiento original se realizó en una única RTX 4090. Para inferencia, cualquier GPU con más de ~1 GB de VRAM es suficiente, incluidas GPUs integradas o CPU.
- Cabe en GPU consumer: sí, en toda GPU consumer moderna y también en CPU.
- Opciones de despliegue: transformers con código personalizado (`trust_remote_code=True` y revisión fijada), PyTorch 2.8.0, Transformers 4.57.6 y tokenizers 0.22.2. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras publicadas. El autor señala que la generación recalcula el prefijo sin caché KV, por lo que la latencia crece con la longitud de la secuencia; conviene mantener prompt y completion en 1.024 tokens o menos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados por el autor en la información proporcionada. Se indican los datos conocidos de este modelo y las alternativas de referencia del mismo rango, marcando como "no disponible" los campos sin datos verificados en esta ficha.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento publicado |
|---|---|---|---|---|
| CILLM-2XS | 49,8 M | 1.024 tokens | no disponible | HellaSwag 31,52 %, PIQA 59,90 %, ARC-Easy 41,54 %, ARC-Challenge 24,91 % (autor) |
| Alternativas de ~50 M parámetros | no disponible | no disponible | no disponible | no disponible en esta búsqueda |
| Alternativas de ~100–135 M parámetros | no disponible | no disponible | no disponible | no disponible en esta búsqueda |

## Limitaciones y advertencias

- El propio autor advierte de que este modelo pequeño de investigación puede generar texto inexacto, sesgado o incoherente, y que no es un asistente conversacional.
- Licencia no disponible en los metadatos del Hub: no se puede confirmar el permiso de uso comercial ni las condiciones de redistribución.
- Requiere `trust_remote_code=True` por su arquitectura híbrida con código personalizado; el autor recomienda revisar `modeling_cillm.py` y fijar una revisión concreta al cargar el modelo.
- La generación no usa caché KV y recalcula el prefijo, lo que limita el rendimiento y la viabilidad en tareas de contexto moderado.
- Contexto efectivo de 1.024 tokens para prompt y completion juntos; no es apto para conversaciones largas ni documentos extensos.
- Idioma limitado al inglés; no hay datos de soporte multilingüe.
- Tokenizador byte-level con reglas especiales para dígitos: el autor indica decodificar secuencias completas y no fragmentos individuales, y recomienda emparejar codificaciones de sufijos.
- Datos de entrenamiento con exposiciones repetidas: las 8.683 millones de posiciones de token no equivalen a datos únicos, lo que puede sesgar el comportamiento hacia los dominios del corpus (FineWeb-Edu, DCLM, Cosmopedia, FineMath, Wikipedia y libros).
- El cribado de solapamiento con tareas de evaluación públicas no puede garantizar coincidencia cero, especialmente con tests privados.
- Las puntuaciones de benchmark son mediciones del autor monitorizadas durante el desarrollo, no resultados ciegos ni verificados en leaderboard.
- No hay datos publicados de cuantización, despliegue en servidores de inferencia ni latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/ciborro__CILLM-2XS
- Repositorio del autor referenciado en el README: https://huggingface.co/ciborro/CILLM-2XS
- Archivo de modelado personalizado: `modeling_cillm.py` dentro del repositorio del modelo
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
