# YTan2000/Muse-Glimmer-1.5-30B-TQ

## Resumen
Muse-Glimmer-1.5-30B-TQ es una colección de cuantizaciones TurboQuant (TQT v2) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario YTan2000 en Hugging Face. El paquete incluye cuatro variantes de texto (TQ_XS, TQ_S, TQ_M y TQ_L) en formato GGUF, un proyector de visión de 50 capas en BF16 y dos drafters especulativos DFlash2 (block_size=16) derivados del modelo auxiliar Muse-Glimmer-1.5-30B-assistant.

El problema que resuelve es el despliegue de un modelo de alrededor de 30B parámetros con visión y contexto largo en GPUs de consumo: la variante TQ_L ocupa 15,12 GB y las más agresivas rondan los 12 GB, permitiendo servir texto, imagen y decodificación especulativa en una única RTX 3090 de 24 GB. Las métricas reportadas por el autor muestran 196/200 en GSM8K-200 en las cuatro cuantizaciones y 90,91% en GPQA Diamond con TQ_L + DFlash2 Q8_0, con aceleraciones de hasta 5,71x (RTX 3090) y 6,79x (DGX Spark GB10) en decodificación.

Es relevante ahora porque demuestra que la cuantización de precisión mixta (3,39–4,34 bits por peso) combinada con decodificación especulativa y KV cache en 4 y 8 bits permite alcanzar ventanas de hasta 1.048.576 tokens en hardware de 16–24 GB sin degradar la exactitud del decodificado greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo base no especificado en detalle en la model card); proyector de visión ViT de 50 capas + projector; los drafter usan DFlash2 con block_size=16 |
| Parametros totales | 2.772.159.744 (metadatos del Hub); el nombre del modelo indica 30B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 1.048.576 tokens con KV cache q4_0 (verificado en RTX 3090 y DGX Spark GB10); 65.536 con q8_0 y 32.768 con bf16 en 24 GB |
| Tipos de cuantizacion | TQT v2: TQ_XS (3,39 bpw), TQ_S (3,44 bpw), TQ_M (3,60 bpw), TQ_L (4,34 bpw); Q8_0 (29,61 GB) para el modelo base; BF16 para el proyector; Q8_0 y Q4_0 para los drafters DFlash2; KV cache bf16, q8_0 y q4_0 |
| Idiomas soportados | en (según la model card y los metadatos) |
| Licencia | Apache-2.0, sujeta a los términos y política de uso de meta-models/Muse-Glimmer-1.5-30B y meta-models/Muse-Glimmer-1.5-30B-assistant |
| Formato de pesos | GGUF (TQ_L, TQ_M, TQ_S, TQ_XS), mmproj-BF16.gguf, drafter Q8_0 y Q4_0 |

## Arquitectura y entrenamiento
El modelo base es Muse-Glimmer-1.5-30B, un modelo multimodal de meta-models orientado a image-text-to-text, con un conversor de visión compuesto por un ViT de 50 capas y proyector. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO, por lo que esos datos no están disponibles. La particularidad destacable de esta publicación es la cuantización TurboQuant TQT v2, que reduce el almacenamiento a 3,39–4,34 bits por peso manteniendo una similitud top-1 del 89,85–95,20% frente a la referencia BF16 y una KLD media de 0,03788–0,10554.

Sobre esa base se añade decodificación especulativa con DFlash2 (block_size=16): los drafters son el modelo auxiliar Muse-Glimmer-1.5-30B-assistant cuantizado a Q8_0 (2,95 GB) o Q4_0 (1,56 GB). El autor verifica que la salida greedy con verificación especulativa es idéntica byte a byte a la del modelo sin drafter en código C++ corto (short_256). El proyector de visión mantiene similitud coseno de 0,999542 frente al original.

## Capacidades
- Generación de texto y razonamiento multi-paso, con modo pensamiento accesible mediante los tokens de razonamiento del modelo auxiliar (la model card no explicita etiquetas think, pero el rendimiento en GPQA Diamond con max_tokens=32768 indica razonamiento extendido).
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text, mmproj necesario para visión).
- Codificación y matemáticas de alto nivel: 196/200 en GSM8K-200 y 90,91% en GPQA Diamond.
- Decodificación especulativa DFlash2 para acelerar la inferencia entre 5,71x y 6,79x sin pérdida de exactitud en greedy.
- Contexto muy largo: hasta 1.048.576 tokens con KV q4_0 y atención NoPE global.
- Multilingüe: solo inglés declarado (en).
- Tool calling y agentes: no confirmados explícitamente en la información disponible; la model card no los lista.

## Casos de uso
- Atención al cliente con contexto extenso: el modelo admite hasta 1M de tokens con KV q4_0, lo que permite mantener hilos de conversación muy largos e incluir documentación histórica sin truncar, con dos GPU de 24 GB o una DGX Spark.
- Generación de código en producción: la variante TQ_L con DFlash2 alcanza 273,88 tok/s en código en RTX 3090 y 288,89 tok/s con dos GPU, adecuado para autocompletado y revisión en pipelines de CI/CD con contextos de 64K–256K.
- Razonamiento técnico y escolar: GPQA Diamond 90,91% y GSM8K 196/200 permiten usarlo como asistente de problemas científicos y matemáticos en modo greedy reproducible.
- Análisis de imágenes en una sola GPU: con el mmproj BF16 y TQ_L o TQ_S cabe en una RTX 3090 con 18,2–20,6 GB, pudiendo describir capturas, diagramas y documentos escaneados.
- Despliegue en estaciones de trabajo modestas: TQ_XS con DFlash2 Q4_0 cabe en una Tesla V100 de 16 GB a 28 tok/s, útil para entornos on-premise sin GPU de última generación.
- Investigación en contexto largo: la verificación con passkey de 248.347 tokens y contexto final de 1.048.576 el permite probar recuperación en ventanas extensas sobre hardware consumer.
- Ejecución en Apple Silicon: la variante MLX Q4-g64 reportada corre en M5 Pro de 48 GiB a 15,28 tok/s, para prototipado local en portátiles.

## Benchmarks y rendimiento

| File | Size (GB) | bpw | KLD media vs BF16 | Top-1 vs BF16 (%) | GSM8K-200 | GPQA Diamond |
|---|---:|---:|---:|---:|---:|---:|
| TQ_L | 15,12 | 4,34 | 0,03788 | 95,20 | 196/200 | 180/198 (90,91%) |
| TQ_M | 12,52 | 3,60 | 0,07286 | 92,18 | 196/200 | - |
| TQ_S | 11,97 | 3,44 | 0,10399 | 89,94 | 196/200 | - |
| TQ_XS | 11,80 | 3,39 | 0,10554 | 89,85 | 196/200 | - |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores y de la matriz de throughput.

## Requisitos de hardware
- VRAM estimada: TQ_L 15,12 GB de pesos + DFlash2 Q8_0 2,95 GB + mmproj 3,85 GB; en RTX 3090 se reportan picos de 19.865–20.594 MiB según contexto y si se usa visión.
- GPU recomendadas: RTX 3090 24 GB (hasta 1M de contexto con TQ_S y KV q4_0), 2x RTX 3090 48 GB (262.144 tokens con q8_0 y 288,89 tok/s), DGX Spark GB10 128 GB (1M de contexto y 105,47 tok/s), Tesla V100 16 GB (solo TQ_XS + DFlash2 Q4_0, 28 tok/s).
- Cabe en consumer GPU: sí, en RTX 3090 de 24 GB con TQ_L, TQ_M, TQ_S y TQ_XS; no cabe en GPUs de 16 GB salvo V100 con la variante TQ_XS y KV reducido.
- Despliegue: tqLLM 3.5.0 o superior con tqserve; instalación vía pip (tqllm), Docker (ytan2000/tqllm:latest) o script curl; soporte Linux CUDA, DGX Spark Docker y macOS Metal. No se mencionan vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 273,88 tok/s de código (47,98 plain) y 202,85 tok/s de razonamiento en 1x RTX 3090 a 32K; prefill de 2.535,9 tok/s a 16,6K. DGX Spark GB10: 105,47 tok/s con el decodificado; prefill 1.056,8 tok/s. Mejora de DFlash2 hasta 5,71x en RTX 3090 y 6,79x en GB10.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento disponible | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-TQ (TQ_L) | 30B (2.772.159.744 según Hub) | hasta 1.048.576 (q4_0) | GSM8K-200 196/200; GPQA 90,91%; 273,88 tok/s en 3090 | Apache-2.0 | HF: YTan2000/Muse-Glimmer-1.5-30B-TQ |
| Muse-Glimmer-1.5-30B-TQX | no disponible | no disponible (orientado a 16 GB con sparse attention) | no disponible | Apache-2.0 (derivada) | HF: YTan2000/Muse-Glimmer-1.5-30B-TQX |
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | referencia BF16 | no disponible en esta ficha | HF: meta-models/Muse-Glimmer-1.5-30B |
| Muse-Glimmer-1.5-30B-assistant | no disponible | no disponible | usado como drafter DFlash2 | no disponible en esta ficha | HF: meta-models/Muse-Glimmer-1.5-30B-assistant |

No se dispone de datos de otros modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias
- El modelo solo declara inglés como idioma, por lo que el resto de idiomas tienen riesgo de calidad degradada.
- Las cuantizaciones TQ_S y TQ_XS presentan KLD media 0,10399–0,10554 y top-1 del 89,85–89,94% frente a BF16, lo que implica pérdida medible frente al modelo de referencia.
- La licencia Apache-2.0 está condicionada a los términos y la política de uso del modelo base y del assistant de meta-models, que no se detallan en la información disponible.
- Requiere tqLLM 3.5.0 o superior y el ecosistema tqserve; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI, lo que limita la portabilidad.
- El contexto de 1M de tokens solo es viable con KV q4_0 y modelos TQ_S/TQ_XS; con TQ_L en 24 GB el contexto práctico se reduce a 64K–131K.
- El nombre indica 30B pero los metadatos del Hub reportan 2.772.159.744 parámetros; conviene verificar el tamaño real antes de dimensionar hardware.
- El autor es un usuario individual (YTan2000) y las cuantizaciones no proceden del equipo original del modelo base, por lo que la reproducibilidad y el mantenimiento no están garantizados.
- No hay datos publicados sobre sesgos, alucinación o tool calling en la información disponible.

## Enlaces
- https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQ
- https://huggingface.co/YTan2000/Muse-Glimmer-1.5-30B-TQX
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- https://github.com/turbo-tan/tqllm
- https://tqllm.com/install.sh
