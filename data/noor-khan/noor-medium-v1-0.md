# Noor-Khan/noor-medium-v1.0

## Resumen

Noor Medium v1.0 es un modelo de lenguaje causal (decoder-only Transformer) de aproximadamente 50 millones de parámetros entrenado desde cero por Noorullah Zamindar (Noor-Khan) sobre el conjunto de datos TinyStories. Forma parte de la familia Noor / ARK AI, siendo el quinto modelo de la serie tras Noor Nano v1.0 (10,5M), Noor Mini v1.0 (25,2M), Noor Wiki v1.0 (25,2M) y Noor Vision v1.0 (4,8M). No es un modelo de propósito general: su objetivo declarado es la generación de texto narrativo sencillo y servir como material didáctico para comprender el entrenamiento completo de un Transformer pequeño.

La arquitectura es un Transformer decoder-only de 10 capas con d_model 512, 8 cabezas de atención, MLP SwiGLU de 2048, RoPE con base 10000, pre-LayerNorm y un tokenizador BPE propio de vocabulario 8192. La longitud de contexto es de 512 tokens. El entrenamiento se realizó en una única GPU de consumo (NVIDIA GeForce RTX 5060 Laptop, 8,55 GB de VRAM) durante 3.967 pasos, con AdamW, learning rate 3e-4, schedule coseno y precisión bf16.

Su relevancia es fundamentalmente educativa y de referencia: demuestra que es posible entrenar un modelo de ~50M de parámetros desde cero en hardware de consumo y obtener una perplejidad de validación de 6,12 sobre TinyStories, superando a su predecesor Noor Mini v1.0 (6,75). No está pensado para uso comercial general, atención al cliente ni tareas factuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-LayerNorm, RoPE, SwiGLU |
| Parametros totales | 50.353.152 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un Transformer decoder-only con 10 bloques. Cada bloque contiene atención causal multi-cabeza (8 cabezas, head_dim 64, proyecciones QKV 512 -> 1536 y salida 512 -> 512), un MLP SwiGLU (512 -> 2048 -> 512), pre-LayerNorm y conexiones residuales, sumando 4.196.352 parámetros por bloque (41.963.520 en total). La embedding de tokens es de 8192 x 512 (4.194.304 parámetros) y no hay tabla de posiciones separada: la posición se codifica mediante RoPE con base 10000. La cabeza LM no está atada a la embedding (untied) y aporta otros 4.194.304 parámetros. El total verificado es de 50.353.152 parámetros.

El tokenizador es un BPE propio entrenado únicamente sobre las historias de entrenamiento de TinyStories, con vocabulario 8192, frecuencia mínima 2, pre-tokenizador de espacios en blanco y tokens especiales [PAD] 0, [UNK] 1, [BOS] 2, [EOS] 3; el post-procesador añade [BOS] al inicio y [EOS] al final. El entrenamiento usó modelado de lenguaje causal desde inicialización aleatoria, sin fine-tuning ni destilación, con AdamW a learning rate 3e-4, schedule coseno, bf16 y una época sobre 300.000 historias (split 300.000 / 2.000 / 2.000). Se ejecutaron 3.967 pasos, con reanudación desde el paso 2000 tras un reinicio del equipo, y un pico de VRAM de 7,417 GB. La pérdida es entropía cruzada sobre el siguiente token con bloques empaquetados de 512 tokens y EOS entre historias. No hubo RLHF, DPO ni alineamiento de seguridad.

## Capacidades

- Generación de texto narrativo sencillo en inglés, con estructura de cuento infantil (personajes simples, tramas lineales).
- Continuación de prompts del estilo "Once upon a time" con coherencia local limitada al dominio de TinyStories.
- Modelado de lenguaje causal a nivel de token; útil para experimentos de perplejidad y evaluación de tokenizadores.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: únicamente inglés; no se documenta soporte de otros idiomas.
- No dispone de modo de razonamiento (thinking), visión ni audio.
- No tiene instruction tuning ni alineamiento de seguridad.

## Casos de uso

- Docencia y aprendizaje: sirve para ilustrar el pipeline completo de entrenamiento de un Transformer (tokenizador, embedding, atención, MLP, exportación) en un curso o tutorial, ya que el autor publica el código y la documentación de arquitectura paso a paso.
- Experimentación con tokenizadores BPE: al incluir un tokenizador entrenado desde cero sobre TinyStories, permite comparar decisiones de vocabulario y pre-tokenización con impacto medible en perplejidad.
- Generación de cuentos sintéticos para data augmentation: puede producir historias infantiles simples que alimenten pipelines de generación de datos o pruebas de sistemas de TTS y narrativa.
- Benchmark de referencia en hardware de consumo: con 50M de parámetros y 7,4 GB de pico de VRAM en entrenamiento, es un caso práctico para medir throughput y latencia en GPUs modestas.
- Pruebas de infraestructura de inferencia: útil para validar integraciones con librerías de generación (PyTorch, posiblemente llama.cpp tras conversión) antes de escalar a modelos mayores.
- Investigación sobre currículos de datos: al compararse con Noor Mini v1.0 sobre el mismo dataset, permite estudiar el efecto del tamaño del modelo en la perplejidad de validación (6,12 frente a 6,75).
- Base para fine-tuning educativo: punto de partida para experimentos de instruction tuning o DPO a pequeña escala, dado su bajo coste computacional.

## Benchmarks y rendimiento

| Split | Loss | Perplejidad |
|---|---|---|
| Validación | 1,8115 | 6,12 |
| Test | No evaluado todavía | No evaluado todavía |

El autor reporta pérdida de validación final de entrenamiento de 1,8202 (perplejidad 6,17), con una evaluación en el paso 3500 de 1,8379 / 6,28 y una evaluación posterior del script sobre `latest.pt` de 1,8115 / 6,12. La perplejidad de referencia aleatoria es 8192 (tamaño del vocabulario). Noor Mini v1.0 (25,2M) obtuvo validación 1,9098 / 6,75 y test 1,8754 / 6,52, por lo que Noor Medium le supera en validación. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,2 GB en fp32 (50,35M parámetros x 4 bytes) más overhead de activaciones y contexto; en fp16/bf16 alrededor de 0,1 GB. Cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el propio autor entrenó en una RTX 5060 Laptop con 8,55 GB. Funciona en RTX 3060, RTX 4060, GTX 1650 y similares.
- Cabe en GPU de consumo: sí, en todas las gamas actuales; también podría ejecutarse en CPU para inferencia puntual.
- Opciones de despliegue: el autor documenta inferencia mediante `scripts/inference.py` con PyTorch. No se documenta soporte nativo de vLLM, llama.cpp, Ollama ni TGI; sería necesaria una conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño, se espera una latencia muy baja en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad (TinyStories val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Noor Medium v1.0 | 50,35M | 512 | 6,12 | MIT | Hugging Face |
| Noor Mini v1.0 | 25,2M | No disponible | 6,75 | No disponible | Hugging Face (misma familia) |
| Noor Nano v1.0 | 10,5M | No disponible | No disponible | No disponible | Hugging Face (misma familia) |
| Noor Wiki v1.0 | 25,2M | No disponible | No disponible (entrenado en WikiText-2) | No disponible | Hugging Face (misma familia) |

No se dispone de datos de benchmarks estándar ni de comparación con modelos externos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Vocabulario y conocimiento del mundo muy limitados: entrenado solo con cuentos infantiles sintéticos de TinyStories.
- Salida potencialmente repetitiva, incoherente o sin sentido; no apto para respuestas factuales.
- Sin instruction tuning, sin alineamiento de seguridad y sin RLHF; no debe usarse como chatbot general.
- Solo inglés y frases simples; no soporta otros idiomas.
- Contexto de 512 tokens, insuficiente para conversaciones multi-turno largas o documentos extensos.
- Riesgo de alucinación elevado si se usa fuera del dominio narrativo.
- Licencia MIT para el modelo, pero el dataset TinyStories tiene su propia licencia que debe verificarse antes de un uso comercial.
- No se ha evaluado el split de test, por lo que las cifras de generalización son provisionales.
- Sin datos publicados sobre sesgos; al entrenarse con historias sintéticas, puede reflejar los sesgos presentes en el generador del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Noor-Khan/noor-medium-v1.0
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Documentación del proyecto: `docs/PROJECT_DOCUMENTATION.md` (en el repositorio del autor)
- Arquitectura detallada: `docs/ARCHITECTURE.pdf` (en el repositorio del autor)
- Código de entrenamiento e inferencia: `scripts/train.py` y `scripts/inference.py` (en el repositorio del autor)

Nota: los resultados de búsqueda web proporcionados corresponden a una cantante y a una plataforma educativa homónimas, sin relación con este modelo; no se han incluido como enlaces relevantes.
