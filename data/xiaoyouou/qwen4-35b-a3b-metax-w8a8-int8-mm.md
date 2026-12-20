# XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM

## Resumen

Qwen4-35B-A3B-MetaX-W8A8-INT8-MM es una cuantización W8A8 INT8 en formato `compressed-tensors` del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario XiaoYouou y orientada específicamente a la aceleradora MetaX C550 (64 GiB) con el stack de inferencia FlagOS vLLM. El modelo base es un transformer MoE de 35B parámetros totales con aproximadamente 3B activos, arquitectura híbrida de atención lineal y dispersa, ventana nativa de 1.048.576 tokens (1M) y torre de visión multimodal.

La relevancia de esta ficha radica en que no es una cuantización genérica: el autor aplica una búsqueda de coeficiente de corte óptimo en MSE (`mse_opt`) sobre los expertos MoE (36 de 40 capas, ~88,7% del peso en memoria), mantiene en BF16 las capas sensibles, la torre de visión completa, los embeddings, el `lm_head` y el cabezal de predicción multi-token (MTP), y publica parches de kernel para la C550. El resultado es un checkpoint de 78,95 GiB que reduce el peso original de 105,84 GiB manteniendo capacidades de contexto largo y multimodalidad.

El modelo está pensado para despliegues de producción de alto rendimiento en clústeres MetaX C550, con soporte de decodificación especulativa MTP-3, offload de Engram PLE a CPU y configuraciones TP=2 validadas a escala de 30 aceleradoras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (lineal + dispersa QSA/Indexer), torre de visión y cabezal MTP |
| Parametros totales | 35B (metadatos del Hub: 56.823.261.843 tensores de peso) |
| Parametros activos | ~3B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W8A8 INT8 (`compressed-tensors`): pesos estáticos simétricos per-channel con `mse_opt`; activaciones dinámicas simétricas per-token |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, 78,95 GiB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina una arquitectura MoE con atención híbrida: capas de atención lineal (`linear_attn.*`) y mecanismos de atención dispersa con índice (`QSA`, `Indexer`). Incluye además un módulo Engram PLE (38,19 GiB en BF16, con soporte de offload a CPU) y un cabezal de Multi-Token Prediction (MTP) para decodificación especulativa.

La cuantización de XiaoYouou no reentrena el modelo: parte de los pesos BF16 oficiales (105,84 GiB) y aplica una receta offline `mse_opt` solo sobre las proyecciones `gate_proj`, `up_proj` y `down_proj` de los expertos MoE en 36 de las 40 capas. El autor reporta una SQNR media de 40,38 dB (`rel_L2 = 0,957%`), superior a la cuantización absmax (40,31 dB). Se preservan en BF16 las capas 0, 6, 7 y 22 (consideradas sensibles), todas las capas de atención, GDN, QSA, Indexer, expertos compartidos, `gate`, `embed_tokens`, `lm_head`, la torre de visión (333 tensores, 0,83 GiB) y los 31 tensores `mtp.*` sincronizados con la versión oficial del 2026-12-07.

El autor publica además seis parches de kernel para MetaX C550 en `metax-c550-flagos/patch/`, incluyendo `qwen4_exp_qsa_metax.py` con optimizaciones Opt7 (prefill) y Opt9 (decode) de Tile-Max Top-K exacto, y una lista negra de FlagGems (`argmax`, `max.dim`, `full`, `full_like`) que elimina autotune en caliente y reduce la latencia de primer token.

## Capacidades

- Generación de texto en chino e inglés con razonamiento multi-paso.
- Procesamiento multimodal imagen-texto (pipeline `image-text-to-text`): la torre de visión se mantiene en BF16 y el autor reporta soporte estable de 45 o más imágenes mixtas por solicitud.
- Contexto nativo de 1M tokens, adecuado para documentos largos, bases de código extensas y conversaciones multi-turno de gran duración.
- Decodificación especulativa MTP-3 con `max_cudagraph_capture_size=96` para acelerar la generación.
- Soporte de tool calling y function calling heredado del modelo base (no se detalla en la información disponible).
- Capacidades de agente y razonamiento multi-paso (heredadas del modelo base; no se detallan métricas específicas).
- Offload de Engram PLE a CPU para reducir la huella de VRAM por GPU.
- No se mencionan capacidades de audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Atención al cliente automatizada de largo recorrido: con 1M tokens de contexto, el modelo puede mantener historiales extensos de conversación y documentación de producto sin truncar, gestionando diálogos multi-turno con conocimiento persistente.
- Análisis de documentos extensos con imágenes: informes financieros, expedientes legales o manuales técnicos con figuras y tablas, aprovechando la torre de visión BF16 y el contexto de 1M tokens.
- Generación y revisión de código en repositorios grandes: el contexto de 1M permite cargar múltiples ficheros y dependencias; el soporte de tool calling facilita la integración en pipelines de CI/CD.
- Procesamiento por lotes de alto rendimiento en clúster: el autor reporta 174,70M TPM en régimen estable con 30 aceleradoras C550 en configuración 15×TP=2, adecuado para servicios de inferencia a gran escala.
- Asistentes multimodales sobre capturas y diagramas: la preservación en BF16 del visual tower permite razonar sobre interfaces, gráficos y esquemas técnicos en inglés y chino.
- Despliegue en infraestructura MetaX C550: el checkpoint está específicamente adaptado y verificado en esa aceleradora con FlagOS vLLM, lo que lo hace adecuado para entornos que ya operan hardware MetaX.
- Sistemas de recuperación aumentada (RAG) con contexto largo: la ventana de 1M y el soporte de 2,37× de capacidad KV en un solo TP=2 permiten mantener múltiples documentos en caché simultáneamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluación (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de rendimiento de inferencia en MetaX C550:

| Escenario | Metrica | Valor |
|---|---|---|
| 30× C550 (15×TP=2), 100K warm-first | TPM estable | 174,70M |
| 30× C550, pico 10s | TPM pico | 182,62M |
| 30× C550, 100K | RPM | 1.676,0 |
| 30× C550, 100K | Output TPS | 4.321,9 |
| 30× C550, 100K | cache_hit / needle | 98,88% / 90,23% |
| TP=2, B=1 JSON | tok/s | 150,21 |
| TP=2, B=16 | tok/s | 1.082,52 |
| TP=2, B=24 | tok/s | 1.356,96 |
| TP=2, 720K B=16 (Opt9) | mejora decode | +26,1% |
| TP=2, 725K B=24 | tok/s | 250,5 |
| SQNR medio de cuantización | dB | 40,38 |

## Requisitos de hardware

- VRAM estimada: 20,23 GiB/GPU con `--engram-config '{"cpu_offload":true}'`, 21,23 GiB/GPU con MTP activado, en topología TP=2 sobre MetaX C550 (64 GiB).
- GPU recomendadas: MetaX C550 (64 GiB) es la plataforma objetivo y verificada. No hay datos publicados de funcionamiento en A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no disponible; el checkpoint está dimensionado para aceleradores de 64 GiB y el offload de Engram PLE requiere configuración específica del stack FlagOS vLLM.
- Opciones de despliegue: FlagOS vLLM 0.32 con los parches de `metax-c550-flagos/patch/`. No se menciona compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: en TP=2 con `--gpu-memory-utilization 0.84`, MTP-3 y `cg=96` se reportan 137–146 tok/s en decodificación de un solo flujo y 1.007 tok/s con B=16; P50 TPOT de 87,0 ms en el escenario de 100K en frío.
- Capacidad KV: 2.481.979 tokens (2.367 bloques) en un TP=2 con 1M de ventana; un nodo de 8× C550 soporta 4 instancias TP=2 y entre 9,93M y 11,29M tokens de KV en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MetaX-W8A8-INT8-MM | 35B totales / ~3B activos | 1M | Si (vision tower BF16) | Apache-2.0 | Hugging Face (387 descargas, 1 like) |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | 1M | Si | Apache-2.0 | Hugging Face, pesos BF16 (105,84 GiB) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con el modelo base sin cuantizar: el checkpoint cuantizado reduce el tamaño de 105,84 GiB a 78,95 GiB con una SQNR de 40,38 dB y mantiene intactas las capas sensibles, la torre de visión y el cabezal MTP.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; hereda los sesgos del modelo base Qwen4-35B-A3B.
- Riesgo de alucinación: no cuantificado en la información disponible; la cuantización INT8 introduce una pérdida de precisión de `rel_L2 = 0,957%` en los expertos MoE.
- Limitaciones de idioma: solo se declaran chino e inglés; no hay garantía de calidad en castellano ni otros idiomas.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribución y sin restricciones de campo de uso.
- Compatibilidad de hardware: el checkpoint está optimizado y verificado exclusivamente para MetaX C550 con FlagOS vLLM; el uso en otras GPU (NVIDIA, AMD) no está documentado y puede requerir adaptaciones.
- Dependencia de parches externos: las mejoras de rendimiento reportadas dependen de los seis parches de kernel publicados en el repositorio; sin ellos, el rendimiento puede degradarse.
- Configuración de memoria: el despliegue requiere `--gpu-memory-utilization 0.84` y `max_cudagraph_capture_size=96` para evitar desbordamientos de memoria en cargas de 725K×24; valores distintos pueden provocar errores `-12`.
- Madurez: el repositorio tiene 387 descargas y 1 like, lo que indica una validación comunitaria limitada.
- No se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan comparar la degradación real frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parches de kernel MetaX C550: `./metax-c550-flagos/patch/` (ruta relativa dentro del repositorio del modelo)
- README de parches: `./metax-c550-flagos/README.md` (ruta relativa dentro del repositorio del modelo)
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
