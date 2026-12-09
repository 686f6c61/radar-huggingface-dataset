# nkkbr/Mini-K3-1H-attnres-block6-v1_C

## Resumen

Mini-K3-1H-attnres-block6-v1_C es un checkpoint de investigación de tipo text-only publicado por el usuario nkkbr en Hugging Face. Se trata de un modelo pequeño (1.016.780.524 parámetros lógicos, 353.556.204 activos por token) con arquitectura de mezcla de expertos (MoE) y atención lineal, concebido como proxy a escala reducida de la familia Kimi-K3. Su propósito no es el uso en producción, sino servir de ablación controlada dentro de un estudio sobre mecanismos de residuales por profundidad (Attention Residuals): compara el PreNorm estándar, tres granularidades de bloque y una variante AttnRes a nivel de subcapa. El único cambio arquitectónico respecto al baseline Block-4 (`nkkbr/Mini-K3-1H-v2`) es el mecanismo residual sobre grupos de 6 capas del decodificador.

El modelo se entrenó desde cero con 16.000 millones de tokens válidos en secuencias de 8.192 tokens, sin ninguna fase de post-entrenamiento (ni RLHF ni DPO). Combina 13 capas de decodificador: 9 con KDA (atención lineal con convolución causal depthwise) y 4 con Gated MLA (atención multi-cabeza latente con modo posicional NoPE y puerta de salida). La MoE enruta 64 expertos enrutados y 2 compartidos con top-k 4, con anchura oculta de 512 por experto.

Su relevancia es metodológica: ofrece pesos BF16 en safetensors con código de modelado autocontenido y manifiestos JSON con hashes de dataset, semillas y configuración del optimizador, lo que permite reproducir y auditar la comparación arquitectónica. No obstante, es un checkpoint intermedio de preentrenamiento sin evaluación en tareas downstream, por lo que no debe emplearse como asistente conversacional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder con MoE, híbrido KDA (atención lineal) + Gated MLA, residual por bloques de 6 capas |
| Parámetros totales | 1.016.780.524 (lógicos) |
| Parámetros activos | 353.556.204 por token |
| Longitud de contexto | 8.192 tokens (longitud de secuencia de entrenamiento) |
| Tipos de cuantización | no disponible (solo se publican pesos BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16), con estado de decaimiento KDA, convolución, normalización y router en FP32 |

Otros datos técnicos: 13 capas de decodificador (9 KDA en índices [1, 2, 3, 5, 6, 7, 9, 10, 11] y 4 Gated MLA en [4, 8, 12, 13]); anchura oculta 1.024; 12 cabezas de atención; anchura de cabeza KDA 128; kernel de convolución causal depthwise KDA 4; 128 grupos de decaimiento contiguos por cabeza; MLA en modo posicional NoPE con puerta de salida; 1 capa densa antes de la MoE; 64 expertos enrutados, 2 compartidos y top-k 4; anchura oculta de experto enrutado 512; vocabulario 163.840 (BOS 163.584, EOS de generación 163.586, PAD 163.839).

## Arquitectura y entrenamiento

El modelo es un decoder de 13 capas que alterna dos mecanismos de atención: KDA, una atención lineal con convolución causal depthwise de kernel 4 y 128 grupos de decaimiento por cabeza, y Gated MLA, una atención multi-cabeza latente sin codificación posicional (NoPE) con puerta de salida. Tras una capa densa inicial, la red aplica una MoE con 64 expertos enrutados y 2 compartidos, seleccionando 4 por token mediante puntuaciones sesgadas y combinándolos con puntuaciones sigmoideas no sesgadas renormalizadas. La innovación objeto de estudio es el mecanismo residual: en lugar de residuales estándar PreNorm, se aplica atención residual sobre grupos de 6 capas del decodificador (modo block, 6 capas por bloque).

El entrenamiento consumió exactamente 16.000 millones de tokens válidos en 24.415 pasos de optimizador, con secuencias de 8.192 tokens y una mezcla congelada de 16B tokens en orden fijo. Se usó Muon por cabeza para las matrices Q/K/V expandidas por cabeza, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0,1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en línea con histograma de 1.000 bins. Los documentos empaquetados están aislados: MLA usa máscara causal bloqueada por documento y KDA reinicia estado recurrente e historial de convolución en cada frontera de segmento. La inicialización es canónica por nombre y forma con semilla base 20260914, de modo que los parámetros compartidos entre ejecuciones empiezan byte a byte idénticos. No hubo post-entrenamiento.

## Capacidades

- Generación de texto autoregresiva a nivel de token, como checkpoint de preentrenamiento.
- Razonamiento y código: no evaluados ni documentados en la información disponible.
- Tool calling / function calling: no soportado; no hay post-entrenamiento ni formato de herramientas.
- Agentes y razonamiento multi-paso: no soportado por diseño (modelo solo preentrenado).
- Capacidades multilingües: no documentadas; el vocabulario de 163.840 entradas sugiere cobertura amplia, pero no se especifican idiomas.
- Capacidad especial: modo de atención híbrida con estado recurrente KDA que permite procesar secuencias de hasta 8.192 tokens con coste lineal en las capas KDA.
- No dispone de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Ablación arquitectónica controlada: comparar el residual por bloques de 6 capas frente a PreNorm, otras granularidades de bloque y AttnRes a nivel de subcapa, manteniendo fija la mezcla de datos, la semilla y el schedule; es el uso principal declarado por el autor.
- Estudio de atención lineal frente a MLA: analizar el comportamiento de las 9 capas KDA y las 4 Gated MLA en un mismo modelo, midiendo NLL y perplejidad en el conjunto de desarrollo fijo registrado en W&B y en las métricas JSONL.
- Investigación sobre enrutamiento MoE: inspeccionar el equilibrio de carga con Quantile Balancing y las puntuaciones sesgadas/no sesgadas del router en 64 expertos enrutados con top-k 4.
- Reproducción de recetas de entrenamiento: los manifiestos JSON con hashes de revisiones de dataset, cuotas de tokens, hashes de schedule y configuración del optimizador permiten replicar el pipeline de preentrenamiento a pequeña escala.
- Pruebas de infraestructura y código de carga: el paquete autocontenido (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`) sirve para validar pipelines de carga de safetensors y ejecución en BF16 antes de escalar.
- Docencia y experimentación académica: con 1.016 millones de parámetros lógicos y 353 millones activos, es un banco de pruebas manejable para estudiar mecanismos residuales sin el coste de un modelo de escala completa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento (en W&B y en las métricas JSONL de la ejecución).

## Requisitos de hardware

- VRAM estimada: los pesos en BF16 ocupan aproximadamente 2,0 GB (1.016.780.524 parámetros × 2 bytes); el repositorio completo pesa 16,7 GB, presumiblemente por checkpoints y artefactos adicionales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en BF16 con overhead de activaciones; una RTX 3060 de 12 GB o superior es suficiente. Para entrenamiento o ajuste fino conviene una A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más en BF16; en FP16 el peso es similar. No se documentan cuantizaciones GGUF ni INT8/INT4.
- Opciones de despliegue: el paquete incluye código PyTorch propio (`modeling_mini_k3.py`), por lo que la carga estándar es mediante `transformers`/PyTorch con `initialize_model.py` y `smoke_test.py`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, dado que la arquitectura híbrida KDA+MLA no es estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-attnres-block6-v1_C | 1.016.780.524 | 353.556.204 | 8.192 | no disponible | Hugging Face (22 descargas) |
| nkkbr/Mini-K3-1H-v2 (baseline Block-4) | no disponible en la información | no disponible | no disponible | no disponible | Hugging Face |
| Kimi-K3 (modelo completo) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el baseline Block-4 del mismo autor, que comparte inicialización, mezcla de datos y schedule; la diferencia es únicamente el mecanismo residual. No se dispone de datos de rendimiento de ninguno de los dos en la información proporcionada, por lo que no puede establecerse una comparación cuantitativa.

## Limitaciones y advertencias

- Modelo solo preentrenado: no sigue instrucciones, no es un asistente y no debe usarse en producción conversacional.
- Sin evaluación downstream: no hay métricas de MMLU, HumanEval, GSM8K ni similares; el rendimiento real en tareas es desconocido.
- Riesgo de alucinación, sesgo, contenido inseguro y repetición, tal como advierte el propio autor.
- Contexto limitado a 8.192 tokens de entrenamiento; no se garantiza generalización a secuencias mayores.
- Idiomas no documentados; no puede afirmarse soporte multilingüe.
- Licencia no disponible: no se autoriza explícitamente el uso comercial y los datasets de origen conservan sus propias licencias y términos; el repositorio no redistribuye su texto.
- Escala reducida: las conclusiones sobre ranking de arquitecturas a este tamaño y con 8K de longitud de entrenamiento requieren confirmación antes de extrapolarse a Kimi-K3 completo.
- Estado del optimizador no publicado deliberadamente, lo que impide reanudar el entrenamiento desde el checkpoint.
- Compatibilidad limitada con ecosistemas estándar de inferencia (vLLM, llama.cpp) al tratarse de una arquitectura híbrida no convencional.

## Enlaces

- Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-attnres-block6-v1_C
- Baseline Block-4: https://huggingface.co/nkkbr/Mini-K3-1H-v2
- No se han encontrado en la búsqueda web papers, blogs, repositorios ni demos adicionales.
