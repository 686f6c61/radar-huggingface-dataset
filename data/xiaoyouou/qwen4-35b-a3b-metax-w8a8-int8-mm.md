# XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM

## Resumen

Qwen4-35B-A3B-MetaX-W8A8-INT8-MM es una cuantización W8A8 INT8 del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario XiaoYouou. Se trata de un transformer MoE multimodal con 35B parámetros totales y aproximadamente 3B activos por token, que conserva la torre de visión nativa, una ventana de contexto nativa de 1.048.576 tokens (1M) y el mecanismo de decodificación especulativa Multi-Token Prediction (MTP-2) del modelo base. El modelo base lo desarrolla el equipo Qwen (Alibaba) bajo licencia Apache-2.0.

La particularidad de esta ficha es que no es un modelo nuevo, sino un artefacto de cuantización optimizado y verificado en hardware MetaX C550 (64 GiB) con la pila FlagOS vLLM 0.32. El autor cuantiza únicamente las capas lineales de los expertos enrutados del MoE (36 de 40 capas, 256 expertos) mediante cuantización estática simétrica por canal con búsqueda del coeficiente de truncamiento que minimiza el error cuadrático medio, mientras mantiene en BF16 la torre visual, las capas de atención, los expertos compartidos, el embedding, el lm_head y el cabezal MTP.

Es relevante ahora porque demuestra un flujo completo de cuantización INT8 para un MoE multimodal de contexto 1M sobre aceleradores no NVIDIA, con parches de kernel de código abierto y recetas de despliegue medidas en máquina real. El resultado reduce el peso de 105,84 GiB en BF16 a 78,95 GiB y permite servir 1M de contexto con dos C550 en TP=2 dejando solo unos 20-21 GiB de pesos por GPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atención híbrida lineal/dispersa (QSA Indexer), torre de visión y cabezal MTP-2 |
| Parámetros totales | 35B (56.823.261.843 según metadatos del Hub) |
| Parámetros activos | ~3B (MoE, 256 expertos por capa) |
| Longitud de contexto | 1.048.576 tokens (1M) nativos |
| Tipos de cuantización | W8A8 INT8 (compressed-tensors): pesos INT8 simétricos por canal + activaciones INT8 dinámicas por token; resto en BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 fragmentos, 78,95 GiB), formato compressed-tensors int-quantized |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención híbrida: combina capas de atención lineal (GDN), atención dispersa con indexador QSA y atención estándar, además de una torre de visión para entrada image-text-to-text. Incluye un mecanismo Engram PLE con soporte de offload a CPU y un cabezal nativo de Multi-Token Prediction de dos tokens (MTP-2) para decodificación especulativa. La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

Sobre esta base, el autor aplica una cuantización post-entrenamiento sin reentrenamiento: cuantiza solo las proyecciones gate_proj, up_proj y down_proj de los expertos enrutados en 36 de las 40 capas (el 88,7% del peso residente en memoria), usando INT8 estático por canal con búsqueda en rejilla de alpha en [0,80, 1,00] para minimizar el MSE. Reporta una relación señal-ruido de cuantización media de 40,38 dB (rel_L2 = 0,957%), ligeramente superior al absmax clásico (40,31 dB). Las capas 0, 6, 7 y 22, la torre visual (333 tensores, 0,83 GiB), el embedding Engram PLE (38,19 GiB, con offload a CPU), el lm_head y el cabezal MTP (1,60 GiB) se conservan en BF16. El repositorio incluye seis parches de kernel para MetaX C550 y FlagOS vLLM que abordan el cuello de botella O(L²) del indexador QSA a 1M, la estabilidad del muestreador de rechazo en MTP-2, el kernel MoE INT8 fusionado y la compatibilidad de RoPE.

## Capacidades

- Generación de texto y razonamiento multimodal image-text-to-text con la torre de visión intacta en BF16.
- Procesamiento de imágenes múltiples: el autor reporta estabilidad con 45+ imágenes mixtas en una sola petición.
- Contexto largo nativo de 1M tokens, con recuperación precisa verificada en pruebas de aguja en pajar (NIAH) a 931K tokens.
- Decodificación especulativa MTP-2 con dos tokens de borrador para acelerar la generación.
- Soporte de tool calling y function calling heredado del modelo base (no detallado en la model card de la cuantización).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Multilingüe limitado a chino e inglés según los metadatos del Hub.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa en chino e inglés: el modelo puede ingerir contratos, informes o expedientes de hasta 1M tokens en una sola ventana, útil para resumen y extracción de cláusulas sin fragmentación.
- Procesamiento de imágenes por lotes: con la torre visual en BF16 y estabilidad con 45+ imágenes por petición, encaja en tareas de inspección de documentos escaneados, catalogación de producto o moderación de contenido visual.
- Asistentes de código en pipelines de CI/CD: el contexto de 1M permite cargar repositorios completos y el soporte de tool calling facilita integrar el modelo en revisiones automáticas y generación de parches.
- Despliegue en infraestructura MetaX: organizaciones con aceleradores C550 pueden replicar la receta TP=2 con MTP-2 para servir 1M de contexto con unos 21 GiB de pesos por GPU y hasta 2,48M tokens de KV cache en L1 a utilización 0,84.
- Atención al cliente multi-turno: la ventana de 1M y el KV cache amplio permiten mantener historiales largos y contexto de producto sin truncar.
- Investigación en cuantización: el artefacto sirve como referencia reproducible de W8A8 INT8 con MSE óptimo sobre un MoE multimodal, con parches de kernel y scripts de lanzamiento incluidos.
- Recuperación aumentada sobre corpus masivos: con hasta 9,94M-11,29M tokens de KV cache por nodo de 8× C550, se pueden servir múltiples sesiones de contexto largo en paralelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento aportados son de sistema, medidos en MetaX C550:

| Métrica | Resultado reportado |
|---|---|
| SQNR medio de cuantización | 40,38 dB (rel_L2 = 0,957%) |
| Peso total tras cuantización | 78,95 GiB (frente a 105,84 GiB en BF16) |
| Peso por GPU en TP=2 con offload Engram | 20,23 GiB (21,23 GiB con MTP-2) |
| KV cache L1 por grupo TP=2 a utilización 0,90 | 2.821.469 tokens (con MTP-2) |
| KV cache L1 por grupo TP=2 a utilización 0,84 | 2.485.630 tokens |
| Aceleración del indexador QSA (100K-1M) | 2,17×-4,17× |
| Aceleración en prefill frío (900K) | 314,3 s → 128,9 s (2,44×) |
| Aceleración NIAH en caliente (900K) | +55,3% |
| Aceleración del kernel MoE INT8 | +12,3% a +26,7% por capa; +19,9% en prefill |
| Aceleración de decodificación | +17,5% a +31% |
| TPM de entrada en 8 GPU en frío | +14,2% |

## Requisitos de hardware

- VRAM estimada: 20,23 GiB por GPU en TP=2 con offload de Engram a CPU; 21,23 GiB por GPU con MTP-2 activo.
- GPU objetivo: MetaX C550 de 64 GiB, verificada en máquina real con FlagOS vLLM 0.32.
- Configuración recomendada: TP=2 con --gpu-memory-utilization 0,84, --max-num-batched-tokens 8192 y offload Engram a CPU.
- Nodo completo: 8× C550 permiten 4 instancias TP=2 con MTP-2 y 9,94M-11,29M tokens de KV cache L1; con L2 en memoria de host paginada de 160 GiB se añaden 7,18M tokens.
- Memoria de host: unos 438 GiB de 1,0 TiB en el escenario con L2 de 160 GiB.
- GPU de consumo: no hay datos de despliegue en RTX 4090 u otras GPU de consumo; el artefacto está pensado para C550 y la pila vLLM/FlagOS.
- Opciones de despliegue: vLLM con FlagOS y los parches incluidos; no se documenta soporte para llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor reporta aceleraciones relativas de kernel y prefill (ver tabla de benchmarks), pero no cifras absolutas de tokens por segundo en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MetaX-W8A8-INT8-MM | 35B totales, ~3B activos | 1M | W8A8 INT8 + BF16 selectivo | Apache-2.0 | Hugging Face, 290 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, ~3B activos | 1M | BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base | 35B totales, ~3B activos | 1M | no disponible | Apache-2.0 (presumible) | no disponible |

La información disponible no permite comparar con alternativas de otros fabricantes en la misma categoría con datos de rendimiento verificables.

## Limitaciones y advertencias

- Solo se documentan chino e inglés; el rendimiento en castellano no está verificado y probablemente sea inferior.
- No hay benchmarks de calidad publicados para esta cuantización; el impacto de la cuantización INT8 en tareas de razonamiento fino no está medido más allá del SQNR.
- El artefacto está optimizado y verificado exclusivamente para MetaX C550 con FlagOS vLLM 0.32; el despliegue en NVIDIA u otro hardware no está validado y algunos parches son específicos de MACA Triton.
- El repositorio incluye parches de kernel que modifican rutas de ejecución de vLLM; deben auditarse antes de usarlos en producción.
- Riesgo de alucinación inherente al modelo base, no mitigado por la cuantización.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar los términos del modelo base y de las dependencias de vLLM y FlagOS.
- El proyecto lo mantiene un único autor (XiaoYouou) con 1 like y 290 descargas; no es un artefacto oficial de Qwen y su soporte a largo plazo no está garantizado.
- La configuración de memoria es sensible: el autor advierte de errores de desbordamiento de VRAM (-12) si se sube la utilización por encima de 0,84 en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Parches de kernel MetaX C550: carpeta metax-c550-flagos/patch/ dentro del repositorio del modelo
- Script de lanzamiento: launch_tp2_1m_mtp2.sh dentro del repositorio del modelo
- No se han encontrado en la información proporcionada enlaces a papers, blogs o demos adicionales.
