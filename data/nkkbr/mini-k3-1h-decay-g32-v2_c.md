# nkkbr/Mini-K3-1H-decay-g32-v2_C

## Resumen

Mini-K3-1H-decay-g32-v2_C es un checkpoint de preentrenamiento de aproximadamente mil millones de parámetros lógicos publicado por el usuario nkkbr en Hugging Face. Forma parte de una familia de modelos "Mini-K3" que reproduce a pequeña escala los operadores arquitectónicos de Kimi-K3: KDA (atención lineal con decaimiento), Gated MLA, Attention Residuals por bloques, Stable LatentMoE, activaciones SiTU, output gates y Quantile Balancing. El objetivo no es ofrecer un modelo listo para producción, sino servir como proxy de investigación para comparar variantes arquitectónicas bajo condiciones controladas.

Este repositorio concreto corresponde a una ablación de granularidad de decaimiento: 32 grupos de decaimiento contiguos por cabeza en las capas KDA, frente al valor base de la familia. Según la model card, el run original se detuvo antes del checkpoint de inicialización por una discrepancia en el layout de serialización de `dt_bias`; el entrenamiento se reinició desde cero tokens con el mismo orden de datos congelado, semilla, arquitectura y receta de optimizador, cambiando únicamente la serialización portable.

El checkpoint final ha consumido exactamente 16.000.000.000 de objetivos válidos de next-token en 24.415 pasos de optimizador con secuencias de 8.192 tokens. No ha recibido post-entrenamiento ni evaluación downstream, por lo que debe tratarse como material de estudio arquitectónico, no como asistente. Su interés actual reside en que permite inspeccionar el comportamiento de operadores híbridos KDA/MLA y de un MoE con 64 expertos enrutados a escala de 1B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder híbrido: 9 capas KDA (atención lineal) + 4 capas Gated MLA, con Attention Residuals por bloques y MoE |
| Parámetros totales | 1.015.443.052 |
| Parámetros activos | 352.218.732 por token |
| Longitud de contexto | 8.192 tokens (longitud de entrenamiento; no se documenta extensión posterior) |
| Tipos de cuantización | no disponible (solo se publican pesos BF16 con estado de control en FP32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (`model.safetensors`), con código standalone `modeling_mini_k3.py` y `configuration_mini_k3.py` |

Otros datos técnicos relevantes: 13 capas decoder, índices KDA `[1, 2, 3, 5, 6, 7, 9, 10, 11]`, índices Gated MLA `[4, 8, 12, 13]`, anchura oculta 1024, 12 cabezas de atención, anchura de cabeza KDA 128, kernel de convolución depthwise causal 4, MLA en modo NoPE con output gate activo, 1 capa densa antes del MoE, 64 expertos enrutados y 2 compartidos con top-k 4, anchura oculta de experto enrutado 512, tamaño de bloque de Attention Residual 4, vocabulario 163.840 con BOS 163.584, EOS de generación 163.586 y PAD 163.839.

## Arquitectura y entrenamiento

La arquitectura combina dos mecanismos de atención en el mismo decoder: nueve capas KDA, una atención lineal recurrente con convolución depthwise causal de kernel 4 y decaimiento agrupado, y cuatro capas Gated MLA, atención multi-head latente con output gate y sin codificación posicional explícita (NoPE). Las capas se intercalan según los índices indicados y se agrupan en bloques de Attention Residual de tamaño 4. La primera capa es densa y el resto utiliza Stable LatentMoE con 64 expertos enrutados, 2 compartidos y top-k 4, con anchura de experto 512. Las activaciones son SiTU y el router emplea Quantile Balancing con histograma online de 1.000 bins, selección por scores sesgados y combinación con scores sigmoideos no sesgados renormalizados.

El entrenamiento consumió 16.000.000.000 de tokens en 24.415 pasos con secuencias de 8.192 tokens, usando Muon por cabeza para las matrices Q/K/V expandidas, Muon para el resto de matrices, AdamW como respaldo para vectores y embeddings, weight decay 0,1, QK-Clip por cabeza, decaimiento coseno y warmup lineal del 1%. Los documentos empaquetados están aislados de forma estricta: MLA usa máscara causal bloqueada por documento y KDA reinicia su estado recurrente y el historial de la convolución corta Q/K/V en cada frontera de segmento. Las 20 variantes del estudio comparten inicialización canónica por nombre y forma con semilla base 20260914, de modo que los parámetros con el mismo nombre y forma comienzan byte a byte idénticos. No se aplicó RLHF, DPO ni ningún otro post-entrenamiento.

## Capacidades

- Generación de texto autoregresiva como modelo base preentrenado, sin ajuste instructivo.
- Razonamiento de siguiente token sobre contextos de hasta 8.192 tokens.
- Procesamiento de documentos largos con aislamiento por segmento gracias a las máscaras bloqueadas por documento y al reinicio de estado en KDA.
- Modelado de secuencias con atención lineal eficiente en las capas KDA, potencialmente más favorable en coste de memoria que atención cuadrática completa.
- Enrutamiento condicional mediante MoE con 64 expertos, lo que activa solo 352 millones de parámetros por token.
- Capacidad multilingüe: no documentada; la model card no especifica composición lingüística del corpus.
- Tool calling, function calling, agentes y razonamiento multi-paso: no disponibles, al no existir post-entrenamiento ni formato de chat.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Estudio de ablaciones arquitectónicas: comparar esta variante de 32 grupos de decaimiento contra las otras 19 arquitecturas del mismo estudio bajo idéntica inicialización, orden de datos y receta de optimizador, para aislar el efecto de la granularidad de decaimiento en KDA.
- Investigación sobre atención lineal híbrida: analizar cómo se distribuye la carga entre las 9 capas KDA y las 4 capas Gated MLA en tareas de modelado de lenguaje, usando las métricas NLL y perplejidad registradas en W&B y en los JSONL del run.
- Reproducción de experimentos de preentrenamiento a escala 1B: el paquete standalone (`modeling_mini_k3.py`, `configuration_mini_k3.py`, `initialize_model.py`, `smoke_test.py`) permite cargar el checkpoint sin depender del checkout original de entrenamiento.
- Validación de recetas de optimizador: el uso de Muon por cabeza, QK-Clip y Quantile Balancing con histograma online de 1.000 bins puede estudiarse como referencia para recetas de MoE a pequeña escala.
- Pruebas de infraestructura de serialización: dado que el run se recuperó tras un fallo de layout en `dt_bias`, el repositorio sirve para verificar pipelines de checkpoint portable y comparación de hashes de código y manifiesto.
- Generación de texto exploratoria en entornos de investigación: con 8K de contexto y 352M de parámetros activos, puede emplearse para experimentos de continuación de texto y análisis de perplejidad, nunca como asistente de usuario final.
- Base para estudios de eficiencia de MoE: comparar el coste real de activar 352M de parámetros por token frente a un denso de tamaño comparable en hardware de una sola GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que el checkpoint no ha sido evaluado en tareas downstream y que solo existen métricas de NLL y perplejidad en desarrollo fijo registradas en W&B y en los JSONL del run.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2,1 GB solo para pesos (1.015.443.052 parámetros × 2 bytes), más estado de control FP32 (decaimiento KDA, convolución, normalización y router), cachés y activaciones; en la práctica, un presupuesto de 4-8 GB es razonable según longitud de contexto y batch.
- El tamaño del repositorio es de 16,7 GB, lo que sugiere que incluye artefactos adicionales además de los pesos; conviene verificar el contenido antes de descargar.
- GPU recomendadas: cualquier GPU con al menos 8-16 GB de VRAM para inferencia en BF16; A100, H100 o RTX 4090 son holgadas para este tamaño. Para entrenamiento o ajuste fino, se recomienda A100/H100 por el estado del optimizador y las secuencias de 8.192 tokens.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3090, RTX 4090, RTX 4080 y GPUs con 12 GB o más, siempre que se ajuste el batch y la longitud de contexto.
- Opciones de despliegue: al ser un paquete PyTorch standalone con código propio, la vía natural es cargar `model.safetensors` con `modeling_mini_k3.py`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI; la arquitectura híbrida KDA/MLA y el MoE con enrutamiento personalizado probablemente requieran implementación específica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Evaluación downstream |
|---|---|---|---|---|---|
| Mini-K3-1H-decay-g32-v2_C | 1.015.443.052 | 352.218.732 | 8.192 | no disponible | no realizada |
| Otras variantes del estudio Mini-K3-1H (19 runs) | ~1B lógicos | no disponible por variante | 8.192 | no disponible | no realizada |
| Kimi-K3 (modelo de referencia a gran escala) | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con las otras 19 arquitecturas del mismo estudio controlado, que comparten inicialización, orden de datos y receta. No se dispone de datos públicos de benchmarks ni de especificaciones de Kimi-K3 en la información proporcionada, por lo que no es posible establecer comparaciones cuantitativas con modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo exclusivamente preentrenado: no sigue instrucciones, no tiene formato de chat ni alineación; no debe usarse como asistente.
- La model card advierte de que las salidas pueden ser inexactas, sesgadas, inseguras o repetitivas.
- No se han realizado evaluaciones downstream; el rendimiento en tareas reales es desconocido.
- Los rankings arquitectónicos a esta escala y con longitud de entrenamiento de 8K necesitan confirmación antes de extrapolarse a Kimi-K3 completo.
- Licencia no disponible: no está claro si se permite uso comercial; debe contactarse con el autor antes de cualquier uso en producción.
- Idiomas soportados no documentados; se desconoce la composición lingüística del corpus y el comportamiento multilingüe.
- Contexto limitado a 8.192 tokens de entrenamiento; no se documenta extensión por RoPE u otro método.
- El run sufrió un reinicio por un fallo de serialización de `dt_bias`; aunque se conservaron datos, semilla y receta, conviene revisar los manifiestos JSON y los hashes adjuntos para verificar comparabilidad.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento desde el checkpoint.
- El repositorio ocupa 16,7 GB, muy por encima de los ~2 GB de pesos en BF16; verificar artefactos antes de descargar.
- Uso previsto: investigación arquitectónica y experimentación, no despliegue en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkkbr/Mini-K3-1H-decay-g32-v2_C
- Repositorio del experimento (referenciado en la model card como "experiment repository"): no disponible como URL concreta en la información proporcionada
- Métricas de entrenamiento en W&B: no disponible como URL concreta en la información proporcionada
- Paper de Kimi-K3: no disponible en la información proporcionada
- Archivos internos del repo citados en la model card: `ARCHITECTURE_PACKAGE_README.md`, `ARCHITECTURE.md`, `VARIANT.md`, `initialize_model.py`, `smoke_test.py`, `modeling_mini_k3.py`, `configuration_mini_k3.py`
