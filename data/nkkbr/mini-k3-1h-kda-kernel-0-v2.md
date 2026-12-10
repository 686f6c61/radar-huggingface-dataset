# nkkbr/Mini-K3-1H-kda-kernel-0-v2

## Resumen

Mini-K3-1H-kda-kernel-0-v2 es un checkpoint de preentrenamiento de aproximadamente mil millones de parametros logicos desarrollado por el usuario nkkbr. Forma parte de una familia de 20 arquitecturas comparadas de forma controlada, disenadas como proxies a pequena escala de la arquitectura Kimi-K3. El modelo conserva los operadores KDA (Kimi Delta Attention) y Gated MLA, los bloques de Attention Residuals, Stable LatentMoE, activaciones SiTU, compuertas de salida y Quantile Balancing. En esta variante concreta, la convolucion causal depthwise de las capas KDA tiene kernel 0.

Se trata de un checkpoint exclusivamente de investigacion, sin post-entrenamiento ni ajuste por instrucciones. Su relevancia es metodologica: permite estudiar el comportamiento de decisiones arquitectonicas de Kimi-K3 a escala de 1B de parametros, con inicializacion y mezcla de datos identicas entre variantes para aislar el efecto de cada cambio. El checkpoint final ha consumido exactamente 16.000 millones de tokens con una longitud de secuencia de 8.192 tokens.

La arquitectura combina 13 capas decoder (9 KDA y 4 Gated MLA) con un MoE de 64 expertos enrutados y 2 compartidos, top-k de 4, activando 353 millones de parametros por token. El vocabulario es de 163.840 entradas y los pesos se distribuyen en BF16 con estado de control en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido decoder-only con capas KDA y Gated MLA, MoE con Stable LatentMoE |
| Parametros totales | 1.016.614.636 |
| Parametros activos | 353.390.316 por token |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (BF16, con estado de control en FP32) |

## Arquitectura y entrenamiento

El modelo es un decoder-only de 13 capas con atencion hibrida: 9 capas KDA en los indices 1, 2, 3, 5, 6, 7, 9, 10 y 11, y 4 capas Gated MLA en los indices 4, 8, 12 y 13. La anchura oculta es de 1.024, con 12 cabezas de atencion y anchura de cabeza KDA de 128. La convolucion causal depthwise de KDA tiene kernel 0 en esta variante, y el decaimiento KDA se agrupa en 128 grupos contiguos por cabeza. Las capas MLA usan modo posicional NoPE y compuerta de salida activada. Hay una capa densa antes del bloque MoE, que emplea 64 expertos enrutados y 2 compartidos con top-k de 4 y anchura oculta de experto de 512. Los bloques de Attention Residual tienen tamano 4.

El entrenamiento consumio 16.000 millones de tokens objetivo validos en 24.415 pasos de optimizador, con secuencias de 8.192 tokens. Se uso Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay de 0,1, QK-Clip por cabeza, decaimiento coseno, 1% de warmup lineal y Quantile Balancing en linea con histograma de 1.000 bins. El enrutador selecciona expertos con puntuaciones sesgadas y los combina con puntuaciones sigmoideas sin sesgo renormalizadas. Los documentos empaquetados estan aislados de forma estricta: MLA usa mascara causal bloqueada por documento y KDA reinicia su estado recurrente y el historial de convolucion corta Q/K/V en cada frontera de segmento. No se realizo post-entrenamiento.

## Capacidades

- Generacion de texto autoregresiva como modelo base de preentrenamiento.
- Razonamiento y modelado de lenguaje general a escala de 1B de parametros logicos.
- Capacidad multilingue: no documentada; no disponible.
- Tool calling / function calling: no soportado (sin post-entrenamiento).
- Uso como agente o razonamiento multi-paso: no soportado de forma nativa.
- Capacidades especiales: ninguna documentada (modelo solo texto, sin vision ni audio).
- Modo thinking: no disponible.
- Uso principal como sujeto de experimentos de ablacion arquitectonica.

## Casos de uso

- Investigacion de arquitecturas de atencion: comparar el efecto del kernel de convolucion KDA a 0 frente a otras variantes de la familia Mini-K3-1H, manteniendo inicializacion y datos constantes.
- Estudios de escalado de Kimi-K3: usar el checkpoint como proxy de 1B para validar hipotesis sobre la relacion KDA/MLA antes de extrapolar a modelos mayores.
- Analisis de eficiencia de MoE: medir el coste y el comportamiento de 64 expertos enrutados con top-k 4 y 353M parametros activos en cargas de inferencia controladas.
- Reproduccion de recetas de entrenamiento: el repositorio incluye manifiestos JSON con revisiones de codigo, cuotas de tokens, hashes de schedule y configuracion de optimizador para replicar el pipeline.
- Pruebas de aislamiento de documentos: validar el comportamiento de la mascara causal bloqueada en MLA y el reinicio de estado en KDA en contextos empaquetados.
- Base para experimentos de post-entrenamiento a pequena escala: partir de un checkpoint preentrenado de 1B con contexto de 8K para probar tecnicas de ajuste, siempre asumiendo que el modelo no es un asistente.
- Docencia y divulgacion: ilustrar en un entorno manejable las decisiones de diseno de un transformer hibrido con atencion lineal y MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el checkpoint no ha sido evaluado en tareas downstream y que solo se registran NLL y perplejidad de desarrollo fijo durante el entrenamiento en W&B y en las metricas JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.016M parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-12 GB para secuencias largas.
- VRAM estimada en FP32: aproximadamente 4,1 GB para pesos, mas activaciones.
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100; cualquier GPU con al menos 12-16 GB es suficiente para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas para BF16; con cuantizacion a 8 bits o 4 bits cabria en GPUs de 8 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- Opciones de despliegue: requiere el codigo incluido en el repositorio (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`); no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mini-K3-1H-kda-kernel-0-v2 | 1.016M | 353M | 8.192 | no disponible | Hugging Face |
| Otras variantes Mini-K3-1H (familia de 20 ablaciones) | ~1.000M | no disponible | 8.192 | no disponible | Hugging Face (mismo autor) |
| Modelos base de ~1B de proposito general | ~1.000M | densos | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada; la comparacion con modelos base comerciales de ~1B no es posible sin benchmarks publicados.

## Limitaciones y advertencias

- Modelo exclusivamente de preentrenamiento: no sigue instrucciones y no debe tratarse como asistente.
- No ha sido evaluado en tareas downstream; su calidad real en generacion es desconocida.
- Riesgo alto de salidas inexactas, sesgadas, inseguras o repetitivas.
- Licencia no especificada: no hay autorizacion explicita para uso comercial; debe contactarse con el autor antes de cualquier uso en produccion.
- Idiomas soportados no documentados; el comportamiento multilingue es incierto.
- Contexto limitado a 8.192 tokens de entrenamiento; no se garantiza generalizacion a secuencias mayores.
- Los rankings de arquitecturas a esta escala y con 8K de longitud de entrenamiento requieren confirmacion antes de extrapolarse a Kimi-K3 completo.
- Los datasets de origen conservan sus propias licencias y no se redistribuyen en el repositorio.
- El estado del optimizador no se publica, lo que limita la reanudacion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-kda-kernel-0-v2
- Repositorio del experimento: no disponible en la informacion proporcionada
- Paper o blog: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
