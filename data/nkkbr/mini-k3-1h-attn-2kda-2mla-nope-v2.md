# nkkbr/Mini-K3-1H-attn-2kda-2mla-nope-v2

## Resumen

Mini-K3-1H-attn-2kda-2mla-nope-v2 es un checkpoint de preentrenamiento de aproximadamente mil millones de parametros logicos publicado por el usuario nkkbr en Hugging Face. Forma parte de una familia de veinte arquitecturas comparadas de forma controlada, bautizada como Mini-K3-1H v2, que reproduccion a escala reducida los operadores del modelo Kimi-K3: KDA (atención lineal con decaimiento), Gated MLA, residuales de atención por bloques, Stable LatentMoE, activaciones SiTU, puertas de salida y Quantile Balancing. El objetivo no es ofrecer un asistente utilizable, sino servir de proxy de investigación para estudiar cómo afectan distintas decisiones arquitectónicas al coste y a la calidad del preentrenamiento.

El modelo tiene 13 capas decodificadoras (6 KDA y 7 Gated MLA), anchura oculta de 1024, 12 cabezas de atención y una capa MoE con 64 expertos enrutados, 2 compartidos y top-k de 4. Solo activa unos 342 millones de parametros por token, lo que lo convierte en un MoE disperso con una relación de activación cercana a un tercio. Se ha entrenado sobre 16.000 millones de tokens validos con longitud de secuencia de 8192 y sin ninguna fase de post-entrenamiento (ni SFT ni RLHF).

Su relevancia es metodológica: todos los checkpoints de la familia comparten inicialización determinista con semilla 20260914, el mismo orden de mezcla de datos y aislamiento estricto de documentos, de modo que las diferencias de rendimiento entre variantes son atribuibles a la arquitectura y no al azar del entrenamiento. Esta variante concreta sustituye la codificación posicional de MLA por NoPE y usa 128 grupos de decaimiento contiguos por cabeza en KDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador híbrido con capas KDA (atención lineal) y Gated MLA, más MoE disperso (Stable LatentMoE) |
| Parametros totales | 1.005.084.424 |
| Parametros activos | 341.860.104 por token |
| Longitud de contexto | 8192 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos BF16 publicados) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16; estado KDA, convolución, normalización y router en FP32) |

Otros datos técnicos: 13 capas (índices KDA [1, 2, 5, 6, 9, 10]; índices Gated MLA [3, 4, 7, 8, 11, 12, 13]), anchura oculta 1024, 12 cabezas, anchura de cabeza KDA 128, kernel de convolución causal depthwise 4, 128 grupos de decaimiento por cabeza, 1 capa densa antes del MoE, 64 expertos enrutados y 2 compartidos con top-k 4, anchura oculta de experto 512, tamaño de bloque de Attention Residual 4, vocabulario de 163.840 tokens (BOS 163584, EOS de generación 163586, PAD 163839).

## Arquitectura y entrenamiento

La arquitectura combina dos tipos de capa de atención en proporción 6:7. Las capas KDA implementan atención lineal con decaimiento por grupos y convolución causal corta (kernel 4), mientras que las capas Gated MLA usan atención latente multi-cabeza con puerta de salida y, en esta variante, sin codificación posicional (NoPE). Sobre ellas se aplican residuales de atención por bloques de tamaño 4. La parte MoE es un Stable LatentMoE con 64 expertos enrutados más 2 compartidos, selección top-4 mediante puntuaciones sesgadas y combinación con puntuaciones sigmoideas sin sesgo renormalizadas. Las activaciones son SiTU y el modelo incorpora puertas de salida.

El preentrenamiento consumió exactamente 16.000 millones de tokens válidos en 24.415 pasos de optimizador, con secuencia de 8192. Se usó Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0.1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1000 bins. Los documentos empaquetados están aislados: MLA usa máscara causal bloqueada por documento y KDA reinicia su estado recurrente y el historial de convolución en cada frontera de segmento. No hubo post-entrenamiento. Los manifiestos JSON del repositorio contienen las revisiones exactas de las fuentes, cuotas de tokens, hashes del calendario y particiones de validación.

## Capacidades

- Generación de texto autoregresiva a nivel de token, como checkpoint base de preentrenamiento.
- Razonamiento y conocimiento factual limitados al preentrenamiento; no se ha evaluado en tareas downstream.
- Capacidad de código y matemáticas no medida; no hay datos de HumanEval ni GSM8K.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso.
- Multilingüismo no especificado; el vocabulario de 163.840 tokens sugiere cobertura amplia, pero no se declaran idiomas.
- Sin modo thinking, visión ni audio: es un modelo exclusivamente de texto.
- Valor principal: servir como banco de pruebas de decisiones arquitectónicas (proporción KDA/MLA, granularidad de decaimiento, longitud de convolución, codificación posicional).

## Casos de uso

- Investigación en arquitecturas híbridas de atención: permite comparar directamente una variante KDA/MLA con NoPE frente a las otras 19 del estudio, ya que comparten inicialización y orden de datos, aislando el efecto de la codificación posicional.
- Estudio de eficiencia de MoE disperso: con 342 millones de parametros activos sobre 1005 millones totales, sirve para medir el equilibrio entre calidad y coste de inferencia en configuraciones top-4 con expertos compartidos.
- Reproducción de recetas de entrenamiento: los manifiestos JSON y los tags inmutables por checkpoint permiten reproducir el calendario de mezcla de datos y verificar la curva de pérdida paso a paso.
- Análisis de atención lineal frente a atención completa: las capas KDA con convolución de kernel 4 y decaimiento agrupado permiten medir el impacto en perplejidad y en memoria de estado recurrente a 8K de contexto.
- Docencia y divulgación: al ser un modelo pequeño con código de modelado autocontenido (`modeling_mini_k3.py`, `configuration_mini_k3.py`), es adecuado para explicar internals de MoE, MLA y atención lineal sin necesidad de infraestructura grande.
- Pruebas de integración de pipelines de preentrenamiento: el paquete standalone y `smoke_test.py` permiten validar cargas de safetensors, inicialización y forward pass en entornos de CI antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo en W&B y en las métricas JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: unos 2 GB solo para pesos (1005 M × 2 bytes), más estado de activaciones y caché; con contexto de 8192 y estado KDA en FP32, el consumo real es mayor.
- En FP16/BF16 cabe con holgura en GPUs de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; en cuantización de 8 bits cabría incluso en GPUs de 8 GB, aunque no se publican pesos cuantizados.
- GPU recomendadas para entrenamiento o evaluación a secuencia completa: A100 40/80 GB o H100, dado el estado de optimizador no publicado y el coste de las capas MLA.
- Opciones de despliegue: al publicarse como paquete PyTorch standalone con `modeling_mini_k3.py`, la vía natural es cargar con `transformers`/PyTorch y `initialize_model.py`; no hay conversiones oficiales a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El tamaño del repositorio (16,5 GB) incluye pesos y artefactos, lo que sugiere que la descarga y carga inicial son el principal coste operativo.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mini-K3-1H-attn-2kda-2mla-nope-v2 | 1,005 M / 342 M | 8192 | no disponible | Hugging Face, 25 descargas |
| Otras variantes de Mini-K3-1H v2 (misma familia) | ~1,005 M / ~342 M | 8192 | no disponible | Hugging Face, mismo autor |
| Kimi-K3 (modelo completo de referencia) | no disponible | no disponible | no disponible | no disponible en la informacion |

No se dispone de datos de benchmarks ni de especificaciones del Kimi-K3 completo en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento: no sigue instrucciones y no debe tratarse como asistente.
- No ha sido evaluado en tareas downstream; cualquier afirmación sobre su calidad es especulativa.
- Riesgo alto de alucinación, repetición y salidas inseguras o sesgadas, según advierte la propia model card.
- El ranking de arquitecturas a esta escala y con 8K de longitud de entrenamiento necesita confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no declarada: no hay autorización explícita para uso comercial; los datasets de origen conservan sus propias licencias y no se redistribuyen.
- Idiomas soportados no declarados; el comportamiento multilingüe es desconocido.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento desde el checkpoint.
- El repositorio pesa 16,5 GB para un modelo de 2 GB en BF16, por lo que incluye artefactos adicionales que conviene revisar antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-attn-2kda-2mla-nope-v2
- Repositorio de la familia Mini-K3-1H v2: no disponible como URL directa en la informacion proporcionada (referenciado como "experiment repository")
- Paper de Kimi-K3: no disponible en la informacion proporcionada
- Blog o demo: no disponibles
