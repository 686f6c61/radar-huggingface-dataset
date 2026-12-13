# UmutiyaXP/novase

## Resumen

Novase es un modelo de lenguaje causal decoder-only de 4,48 millones de parámetros (4.484.352 exactos) publicado por el usuario UmutiyaXP en Hugging Face. Se trata de un modelo de tipo *tiny-llm* orientado a inferencia conversacional compacta, con una arquitectura transformer convencional de 6 capas, 4 cabezas de atención y un tamaño de embedding de 256 dimensiones. Su ventana de contexto es de solo 96 tokens, lo que lo sitúa en la categoría de modelos experimentales o de demostración más que en la de asistentes de propósito general.

El modelo se distribuye con pesos en `float32` (safetensors, 39 tensores), tokenizador BPE byte-level con vocabulario de 2.048 tokens y un script de inferencia autónomo en NumPy, sin dependencia de PyTorch ni de frameworks de inferencia habituales. Está licenciado bajo MIT y solo declara soporte para inglés. El repositorio no incluye información sobre el dataset de entrenamiento, el número de tokens vistos ni el proceso de alineación.

Su relevancia es limitada en términos de capacidades, pero resulta útil como ejemplo didáctico de arquitectura transformer mínima, como banco de pruebas para pipelines de inferencia en NumPy o como caso de estudio de modelos de juguete publicados en Hugging Face. No debe confundirse con modelos de producción: el contexto de 96 tokens y el vocabulario de 2.048 entradas impiden un uso conversacional realista más allá de una o dos frases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal (`NovaseForCausalLM`) |
| Parámetros totales | 4.484.352 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 96 tokens (`block_size`) |
| Tipos de cuantización | No disponible (pesos publicados en `float32`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`model.safetensors`, 39 tensores, `float32`) |

Otras especificaciones declaradas por el autor:

| Parámetro | Valor |
|---|---|
| Capas (`n_layer`) | 6 |
| Cabezas de atención (`n_head`) | 4 |
| Tamaño oculto (`n_embd`) | 256 |
| Tamaño interno FFN (`n_inner`) | 768 (activación SiLU/Swish) |
| Normalización | RMSNorm (`eps=1e-5`) |
| Codificación posicional | Embeddings absolutos aprendidos |
| LM head | Atada a `tok_emb.weight` (weight tying) |
| Vocabulario | 2.048 tokens, BPE byte-level (1.787 reglas de merge) |
| Tamaño del repositorio | 0,0 GB (redondeado) |

## Arquitectura y entrenamiento

Novase es un transformer decoder-only causal estándar con 6 capas, 4 cabezas de atención, dimensión oculta de 256 y FFN de 768 con activación SiLU. Usa RMSNorm con `eps=1e-5` y embeddings posicionales absolutos aprendidos en lugar de esquemas relativos o rotatorios. La LM head está atada a la matriz de embeddings de tokens, lo que reduce el recuento de parámetros y es coherente con modelos pequeños. El tokenizador es un BPE byte-level con vocabulario de 2.048 tokens y 1.787 reglas de merge.

No se ha publicado información sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni si hubo fases de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o mecanismos híbridos. El script `inference.py` incluido implementa la generación en NumPy puro con muestreo configurable (`temperature=0.35`, `top_k=24`, `repetition_penalty=1.18` por defecto), lo que sugiere que el modelo se diseñó para ejecutarse sin GPU ni frameworks de deep learning.

## Capacidades

- Generación de texto autoregresiva en inglés, limitada a secuencias de hasta 96 tokens.
- Conversación de un solo turno: el script de inferencia mantiene un contexto de una única interacción y se reinicia con `/reset`.
- No se documenta soporte de *tool calling* ni *function calling*.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo *thinking* ni etiquetas think.
- No se documenta capacidad de visión, audio ni multimodalidad.
- Capacidad multilingüe limitada al inglés declarado; el vocabulario de 2.048 tokens byte-level permite en teoría codificar otros idiomas, pero no hay evidencia de calidad fuera del inglés.
- No se documentan capacidades específicas de código o matemáticas.

## Casos de uso

- Docencia y demostración de arquitectura transformer: el modelo sirve para ilustrar el funcionamiento interno de un decoder-only causal (atención, RMSNorm, weight tying) con un recuento de parámetros manejable y pesos inspeccionables en `float32`.
- Pruebas de pipelines de inferencia en NumPy: el script `inference.py` permite validar implementaciones de muestreo (temperatura, top-k, penalización por repetición) sin depender de PyTorch, útil para entornos embebidos o educativos.
- *Smoke testing* de herramientas de carga de safetensors: al ser un checkpoint pequeño y con estructura estándar, sirve para verificar que un cargador de safetensors, un tokenizador BPE o un servidor de inferencia funciona correctamente antes de pasar a modelos mayores.
- Generación de respuestas cortas en entornos con restricciones extremas de memoria: con 4,48 M de parámetros en `float32` (unos 18 MB), puede ejecutarse en dispositivos con muy poca RAM, aunque la calidad y el contexto de 96 tokens limitan su utilidad práctica.
- Experimentación con tokenizadores de vocabulario reducido: el vocabulario de 2.048 tokens y 1.787 merges permite estudiar el efecto de vocabularios pequeños en la calidad de generación y en la longitud efectiva de las secuencias.
- Reproducción de experimentos de *tiny-llm*: como referencia para comparar curvas de entrenamiento, perplejidad o comportamiento de muestreo en modelos de menos de 10 M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18 MB en `float32` (4.484.352 parámetros × 4 bytes), más el overhead del tokenizador y del script en NumPy.
- GPU recomendadas: no se requiere GPU; el modelo cabe en CPU y en cualquier GPU consumer, incluida una GTX 1050 o una iGPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos unos pocos cientos de MB libres, y también en CPU.
- Opciones de despliegue: el autor proporciona `inference.py` con NumPy y safetensors. No se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni otros servidores de inferencia; la conversión a GGUF no está publicada.
- Latencia y throughput estimados: no disponibles. Con 4,48 M de parámetros y contexto de 96 tokens, la latencia esperada es de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento publicados para Novase, por lo que la comparación se limita a parámetros, contexto y licencia.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Novase (UmutiyaXP) | 4,48 M | 96 tokens | MIT | Hugging Face, safetensors |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | MIT | Hugging Face, safetensors |
| TinyLlama-1.1B (TinyLlama) | 1,1 B | 2.048 tokens | Apache 2.0 | Hugging Face, safetensors/GGUF |
| SmolLM-135M (Hugging Face) | 135 M | 2.048 tokens | Apache 2.0 | Hugging Face, safetensors/GGUF |

La comparación de rendimiento con estas alternativas no está disponible porque Novase no publica resultados de benchmarks. En términos de contexto y tamaño, Novase es aproximadamente 27 veces más pequeño que GPT-2 small y 300 veces más pequeño que SmolLM-135M, con una ventana de contexto 10-20 veces menor.

## Limitaciones y advertencias

- Contexto muy reducido (96 tokens): insuficiente para conversaciones multi-turno, documentos o instrucciones complejas.
- Vocabulario de 2.048 tokens: la tokenización de texto en inglés produce secuencias más largas que con vocabularios de 32k-128k, lo que agrava la limitación de contexto.
- Sin información sobre el dataset de entrenamiento: no se puede evaluar la cobertura, los sesgos ni la calidad de los datos.
- Riesgo de alucinación y de generación incoherente: con 4,48 M de parámetros y sin datos de alineación, la fidelidad factual es muy limitada.
- Solo inglés declarado: no hay evidencia de calidad en castellano ni en otros idiomas.
- Licencia MIT: permite uso comercial, pero el modelo no ofrece garantías de calidad ni de seguridad para producción.
- Sin benchmarks publicados: no es posible comparar su rendimiento de forma objetiva con alternativas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación por parte de la comunidad.
- El script de inferencia usa NumPy puro; no se documenta integración con frameworks de serving estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UmutiyaXP/novase
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información disponible.
