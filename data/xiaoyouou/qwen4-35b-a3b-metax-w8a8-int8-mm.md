# XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM

## Resumen

Qwen4-35B-A3B-MetaX-W8A8-INT8-MM es una cuantización W8A8 INT8 en formato `compressed-tensors` del modelo multimodal Qwen/Qwen4-35B-A3B, desarrollada por el usuario XiaoYouou y verificada en hardware MetaX C550 (64 GiB) con la pila de inferencia FlagOS vLLM. El modelo base es un transformer MoE de 35B parámetros totales con aproximadamente 3B parámetros activos, contexto nativo de 1.048.576 tokens (1M) y torre de visión completa. La cuantización reduce el peso de 105,84 GiB (BF16) a 78,95 GiB en 33 shards safetensors, cuantizando únicamente las capas lineales de expertos MoE (36 de 40 capas, el 88,7% del peso residente en memoria) mediante INT8 simétrico por canal con búsqueda del coeficiente de truncado óptimo por MSE.

El modelo conserva en BF16 la torre de visión (333 tensores `visual.*`), las capas sensibles 0, 6, 7 y 22, las atenciones (GDN, QSA, Indexer), el router, los embeddings, la cabeza de salida, el módulo Engram PLE (con soporte de offload a CPU) y la cabeza de decodificación especulativa Multi-Token Prediction (MTP) sincronizada con la versión oficial del 2026-12-07. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia radica en que demuestra una receta de cuantización reproducible y verificada en hardware alternativo (MetaX C550) con kernels optimizados open source (Opt7 para prefill y Opt9 para decode), alcanzando 150,21 tok/s en B=1 y 1.356,96 tok/s en B=24 sobre un pool de 30 tarjetas C550.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (GDN, QSA, Indexer), torre de visión y MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); ~35B en la denominación del modelo base |
| Parametros activos | ~3B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W8A8 INT8 (`compressed-tensors`): peso estático simétrico por canal con truncado óptimo MSE (`mse_opt`), activación dinámica simétrica por token; capas sensibles en BF16 |
| Idiomas soportados | Chino (zh), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards `model-000xx-of-00033.safetensors`, 78,95 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE de 40 capas con 256 expertos por capa en el bloque MoE, atención híbrida que combina capas de atención lineal (GDN), atención dispersa (QSA) con Indexer en 10 capas, y un módulo Engram PLE de 38,19 GiB que puede descargarse a CPU. La cuantización se aplica exclusivamente a las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos en las capas 1-5, 8-21 y 23-39 (36 capas), con búsqueda en rejilla de `alpha ∈ [0,80, 1,00]` para minimizar el error cuadrático medio de cuantización. El SQNR medio resultante es de 40,38 dB (`rel_L2 = 0,957%`), superior al absmax tradicional (40,31 dB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF o DPO, ya que la model card se centra en la cuantización y no en el preentrenamiento. La innovación técnica destacable es la decodificación especulativa MTP-3 con la cabeza sincronizada al 2026-12-07, que eleva la tasa de acierto de `pos1` en +9 a +19 puntos porcentuales y `pos2` al 37-67%, junto con los kernels Opt7 (prefill, Tile-Max con poda exacta de Top-K) y Opt9 (decode, Tile-Max Top-K sin escritura de logits FP32 a HBM) para MetaX C550.

## Capacidades

- Generación de texto multimodal (image-text-to-text) con torre de visión completa en BF16; soporta 45+ imágenes por petición en pruebas reales.
- Razonamiento y generación de código y matemáticas (capacidades heredadas del modelo base; sin benchmarks publicados en la información disponible).
- Contexto largo nativo de 1M tokens con atención dispersa QSA para prefill y decode.
- Decodificación especulativa Multi-Token Prediction (MTP-3) para acelerar la generación.
- Soporte multilingüe limitado a chino e inglés.
- Offload a CPU del módulo Engram PLE mediante `--engram-config '{"cpu_offload":true}'`.
- Integración con vLLM (FlagOS vLLM 0.32) y `compressed-tensors`.
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente multimodal: el modelo puede procesar capturas de pantalla o documentos escaneados junto con texto en conversaciones multi-turno, aprovechando la ventana de 1M tokens para mantener historial extenso sin truncar.
- Análisis de documentos largos con imágenes: informes de 700K tokens con figuras intercaladas, donde la atención dispersa QSA y los kernels Opt7/Opt9 mantienen latencias de 87 ms por token en TPOT P50 bajo carga.
- Despliegue en clústeres con hardware MetaX C550: el formato W8A8 INT8 y las optimizaciones FlagGems permiten servir el modelo en 2× C550 (TP=2) con 20,23 GiB/GPU de pesos y 2,37× de capacidad KV para ventanas de 1M.
- Procesamiento por lotes de alto rendimiento: con B=24 y MTP-3 + cg=96 se alcanzan 1.356,96 tok/s agregados, adecuado para pipelines de generación masiva de descripciones o anotaciones sobre imágenes.
- Investigación en cuantización: la receta `mse_opt` y los kernels open source en `metax-c550-flagos/patch/` sirven como referencia reproducible para cuantizar modelos MoE multimodales en aceleradores alternativos.
- Evaluación de modelos con contexto extremo: la configuración de 1M tokens con needle 90,23% y cache_hit 98,88% en pruebas de 100K permite validar tareas de recuperación de información en documentos muy largos.
- Integración en pipelines vLLM: al usar `compressed-tensors` y safetensors estándar, puede cargarse en vLLM con configuración de TP y offload de Engram sin conversiones adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son métricas de inferencia en hardware MetaX C550:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput B=1 (JSON) | 150,21 tok/s | 1207 MTP-3 + cg=96 + FlagGems blacklist, TP=2 |
| Throughput B=16 | 1.082,52 tok/s | Mismas condiciones |
| Throughput B=24 | 1.356,96 tok/s | Mismas condiciones |
| Throughput B=16 (pre-blacklist) | 1.007 tok/s | MTP-3 + cg=96 |
| Throughput B=24 (pre-blacklist) | 1.223,6 tok/s (5,85×) | MTP-3 + cg=96 |
| Throughput 725K B=24 | 250,5 tok/s (2,10×) | MTP-3 + cg=96 |
| Pool 30× C550, 100K warm-first | 174,70M TPM / 182,62M TPM pico 10s / 1.676,0 RPM / 4.321,9 Output TPS | cache_hit 98,88%, needle 90,23% |
| Pool 30× C550, 100K cold-start | 122,06M TPM / 3.830,1 Output TPS / P50 TPOT 87,0 ms | 700c estable |
| SQNR medio de cuantización | 40,38 dB (rel_L2 0,957%) | vs 40,31 dB absmax |
| Mejora Opt9 decode | 1,62×–5,24× en operadores CUDA Graph; +26,1% en 720K B=16 | GPU 0 |
| Mejora Opt7+Opt9 vs generación anterior | +59,1% a +90,9% en eficiencia por grupo | Opt7 + MTP-2 |

## Requisitos de hardware

- VRAM estimada para inferencia: con `cpu_offload` de Engram activado, 20,23 GiB/GPU sin MTP y 21,23 GiB/GPU con MTP en topología TP=2 sobre MetaX C550 (64 GiB). Con `--gpu-memory-utilization 0.84`, la KV cache L1 disponible es de 2.481.979 tokens (2.367 bloques), y el pico en 725K×24 es de 59,26 GiB/64 GiB.
- GPU recomendadas: MetaX C550 (64 GiB) es el objetivo verificado; el modelo no se ha validado en A100, H100 ni RTX 4090 según la información disponible.
- Cabe en GPU de consumo: no disponible; el tamaño de pesos (78,95 GiB en total, 20-21 GiB/GPU con TP=2 y offload) excede la VRAM de tarjetas consumer actuales.
- Opciones de despliegue: FlagOS vLLM 0.32 con `compressed-tensors`, parches `metax-c550-flagos/patch/` (Opt7, Opt9, MTP防页错, W8A8 MoE, Top-K determinista) y configuración `--engram-config '{"cpu_offload":true}'`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: P50 TPOT de 87,0 ms en 100K cold-start; 137-146 tok/s en decodificación de un solo flujo en TP=2; 1.007 tok/s en B=16 y 1.223,6 tok/s en B=24.
- Topología recomendada: 4 instancias TP=2 + MTP-3 + cg=96 por servidor de 8× C550, con 9,93M-11,29M tokens de KV L1 y hasta 7,18M tokens adicionales en L2 (160 GiB de memoria fijada); ocupación de host ~438 GiB/1,0 TiB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MetaX-W8A8-INT8-MM (este) | 35B totales / ~3B activos | 1M | W8A8 INT8 `compressed-tensors`, safetensors | Apache-2.0 | Hugging Face, verificado en MetaX C550 |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | BF16, safetensors (105,84 GiB) | Apache-2.0 | Hugging Face |
| Otras cuantizaciones W8A8 de Qwen4-35B-A3B | 35B totales / ~3B activos | 1M | W8A8 INT8 | Apache-2.0 (heredada) | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos frente al modelo base BF16 ni frente a otras cuantizaciones; la única comparación documentada es la mejora de SQNR de `mse_opt` (40,38 dB) frente a absmax (40,31 dB).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el modelo base puede heredar sesgos de sus datos de entrenamiento en chino e inglés.
- Riesgo de alucinación: no evaluado en la model card; el modelo no incluye benchmarks de fidelidad factual.
- Limitaciones de contexto o idioma: solo chino e inglés; no se documenta soporte de otros idiomas. La ventana de 1M tokens requiere configuraciones específicas de KV cache y puede degradar la precisión de recuperación (needle 90,23% en pruebas de 100K).
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base y los pesos derivados deben conservar los avisos de licencia; no se documentan restricciones adicionales del autor de la cuantización.
- Caveats para producción: el modelo está verificado únicamente en MetaX C550 con FlagOS vLLM 0.32 y requiere los parches open source del repositorio para evitar fallos de página en MTP y alcanzar el rendimiento declarado; sin ellos, el rendimiento y la estabilidad no están garantizados. La cuantización W8A8 puede introducir degradación en tareas sensibles a precisión numérica, aunque las capas críticas se mantienen en BF16. El tamaño del repositorio (93,7 GB) y la dependencia de `cpu_offload` para Engram implican requisitos de memoria host elevados (~438 GiB/1,0 TiB en configuraciones de 8 GPU).

## Enlaces

- Hugging Face: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parches de kernels MetaX C550: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM/tree/main/metax-c550-flagos/patch
- README de parches: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM/blob/main/metax-c550-flagos/README.md
- Kernel Opt7/Opt9: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM/blob/main/metax-c550-flagos/patch/qwen4_exp_qsa_metax.py
