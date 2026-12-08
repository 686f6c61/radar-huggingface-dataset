# nkkbr/Mini-K3-1H-llama-mha-standard-v1

## Resumen

Mini-K3-1H-llama-mha-standard-v1 es un checkpoint de investigación publicado por el usuario nkkbr en Hugging Face. Se trata de un modelo de lenguaje solo texto de aproximadamente 980 millones de parámetros lógicos, construido como control arquitectónico dentro de un experimento comparativo de cuatro modelos que contrastan mecanismos de atención (MHA frente a GQA) y mecanismos residuales sobre una base inspirada en Kimi-K3. El modelo conserva componentes propios de K3, como el enrutador Stable LatentMoE, la primera capa densa con activación SiTU-GLU, el tokenizador y el esquema de Quantile Balancing en línea, pero sustituye los 13 mezcladores de secuencia por atención multi-cabeza estándar sin sesgos y con RoPE de cabeza completa.

El problema que aborda es metodológico: aislar el efecto de la atención MHA frente a GQA manteniendo constantes el resto de decisiones de diseño, la inicialización y la secuencia de datos. Para ello, todos los brazos del experimento comparten semilla base, inicialización determinista por nombre y forma, y el mismo calendario inmutable de mezcla de datos. Es relevante para investigadores interesados en ablaciones de arquitectura a escala reducida y en la reproducibilidad de recetas de preentrenamiento tipo Kimi-K3.

El modelo ha consumido 16.000 millones de tokens válidos en secuencias de 8.192 tokens, con 24.415 pasos de optimizador, y no ha recibido post-entrenamiento alguno. Es, por tanto, un checkpoint intermedio de preentrenamiento, no un asistente instruido, y el propio autor advierte que no debe evaluarse como modelo de instrucciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con 13 capas, todas MHA estándar, y Mixture of Experts (Stable LatentMoE) |
| Parámetros totales | 979.928.832 (lógicos) |
| Parámetros activos | 316.704.512 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con código de modelado propio en PyTorch |

Otros datos técnicos relevantes: anchura oculta de 1.024, 8 cabezas Q, 8 cabezas KV, anchura de cabeza 128, vocabulario de 163.840 tokens, BOS 163.584, EOS de generación 163.586 y PAD 163.839. Expertos enrutados/compartidos y top-k: 64 / 2 / 4, con anchura oculta de experto enrutado de 512. Una capa densa antes del MoE.

## Arquitectura y entrenamiento

La arquitectura es un decoder transformer de 13 capas en el que todos los mezcladores de secuencia usan atención multi-cabeza ordinaria sin sesgos en las proyecciones Q/K/V/O, sin compresión MLA y sin puerta de salida de atención. La codificación posicional es RoPE de cabeza completa con theta 10.000,0, reiniciada en cada frontera de documento empaquetado. El mecanismo residual es PreNorm estándar. Sobre esta columna se mantiene el Stable LatentMoE de K3 con 64 expertos enrutados, 2 compartidos y top-k 4, seleccionados con puntuaciones sesgadas y combinados con puntuaciones sigmoideas sin sesgo renormalizadas. La primera capa es densa con SiTU-GLU.

El entrenamiento emplea Per-Head Muon para las matrices Q/K/V, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0,1, QK-Clip por cabeza consciente de GQA, decaimiento coseno y un 1 % de warmup lineal. El enrutador usa Quantile Balancing en línea con histograma de 1.000 bins. Los documentos empaquetados se aíslan mediante atención THD de longitud variable de Transformer Engine. La inicialización es determinista por clave de nombre y forma con semilla base 20260914, de modo que los parámetros compartidos entre arquitecturas empiezan byte a byte idénticos. No se realizó post-entrenamiento (ni RLHF ni DPO).

## Capacidades

- Generación de texto autoregresiva como modelo base de preentrenamiento.
- Razonamiento y conocimiento factual limitados al preentrenamiento, sin ajuste instructivo.
- Capacidad de continuación de texto y modelado de lenguaje en contexto de hasta 8.192 tokens.
- Soporte de tool calling: no disponible (no ha recibido post-entrenamiento para ello).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no documentadas; el tokenizador de K3 sugiere cobertura amplia, pero no hay evaluación publicada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles; el modelo es solo texto.

## Casos de uso

- Ablación de arquitectura: servir como brazo de control MHA en la comparación de cuatro modelos, permitiendo aislar el efecto de la atención frente a GQA con inicialización y datos idénticos.
- Estudio de mecanismos residuales: al usar PreNorm estándar, permite contrastar el rendimiento con variantes de mecanismo residual bajo la misma receta.
- Investigación sobre enrutamiento MoE: el esquema de Quantile Balancing en línea y la configuración 64/2/4 lo hacen útil para analizar estabilidad del enrutador a escala de 1B.
- Reproducibilidad de recetas: los manifiestos JSON con revisiones congeladas, cuotas de tokens y hashes de calendario permiten replicar el preentrenamiento y verificar la equivalencia de inicializaciones.
- Pruebas de infraestructura de entrenamiento: la atención THD de longitud variable y el aislamiento de documentos sirven para validar pipelines de datos empaquetados antes de escalar.
- Desarrollo de código de modelado: el repositorio incluye `modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py` y `smoke_test.py`, útiles para integrar la arquitectura en marcos propios sin depender del checkout original de entrenamiento.
- Base para experimentos de continuación: al ser un checkpoint intermedio, puede usarse como punto de partida para estudiar dinámicas de preentrenamiento adicional o de ajuste fino controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento en W&B y en las métricas JSONL de la ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los ~980 millones de parámetros ocupan aproximadamente 1,96 GB de pesos; con caché KV y estados del enrutador, el consumo práctico ronda los 3-5 GB según longitud de contexto. En FP32, los pesos ascenderían a unos 3,9 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para BF16 en contexto corto; A100 o H100 para entrenamiento o evaluación a longitud completa de 8.192 tokens.
- GPU de consumo: cabe en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070/4080 y RTX 4090; también en GPUs de 8 GB con contexto reducido.
- Opciones de despliegue: el repositorio usa PyTorch con código de modelado propio (`modeling_mini_k3.py`), por lo que la carga requiere ese código o una implementación compatible. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; la conversión a GGUF no está disponible en la información proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks ni referencias a modelos comparables de la misma categoría. El propio diseño del experimento implica comparaciones internas con otros tres brazos (variantes GQA y de mecanismo residual) del mismo proyecto, pero no se ofrecen sus métricas en esta ficha.

## Limitaciones y advertencias

- Es un checkpoint intermedio de preentrenamiento y no un asistente que siga instrucciones; no debe usarse en producción como chatbot.
- Las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas, según advierte el autor.
- No se han publicado evaluaciones downstream, por lo que se desconoce su calidad real en tareas concretas.
- Los rankings de arquitectura a esta escala y con longitud de entrenamiento de 8K necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- La licencia no está disponible, lo que impide determinar si se permite uso comercial; debe consultarse con el autor antes de cualquier uso productivo.
- Los idiomas soportados no están documentados.
- El estado del optimizador no se publica deliberadamente, lo que limita la reanudación exacta del entrenamiento.
- Los datasets de origen conservan sus propias licencias y el repositorio no redistribuye su texto.
- El tamaño del repositorio (16 GB) es notablemente superior al de los pesos en BF16, probablemente por artefactos adicionales; conviene revisar los archivos antes de descargar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-llama-mha-standard-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
