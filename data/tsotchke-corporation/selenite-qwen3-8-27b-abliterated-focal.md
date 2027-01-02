# Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Focal

## Resumen

Selenite-Qwen3.8-27B-Abliterated-Focal es una variante derivada de Selenite-Qwen3.8-27B-Focal, a su vez destilada de Qwen/Qwen3.8-27B (27,36B parametros base / 27,78B elementos totales incluyendo vision y MTP-1). El modelo combina un backbone multimodal hibrido Gated DeltaNet + GQA con adaptadores de bajo rango que incorporan proyecciones abliteradas mediante Multi-Phase Orthogonal Abliteration (MPOA) con descomposicion SVD truncada a rango 16. Lo publica Tsotchke Corporation en estado de vista previa de investigacion.

Su relevancia reside en que condensa un modelo de 27B con capacidad vision-language en 7,8910 GiB (8,47 GB) repartidos en dos shards, sin recuantizar el backbone: sobre el backbone Focal congelado de 7,8548 GiB se concatenan 219 adaptadores de bajo rango (58 pares de rango 32 fusionados con deltas MPOA de rango 16 en adaptadores de rango 48, 47 adaptadores nuevos de rango 16 y 114 adaptadores de rango 32 intactos). El resultado se recarga bit-exacto desde disco (`roundtrip_max_err = 0.0`), con un error relativo de Frobenius frente a los deltas BF16 originales del 11,38% de media y 24,42% maximo. Es un caso de estudio de compresion agresiva y edicion de pesos orientada a priori a la reduccion de rechazos, no un modelo con benchmarks cerrados propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated DeltaNet + GQA (multimodal, vision-language) con adaptadores de bajo rango sobre capas E8 (MPOA Abliterated); base Qwen3.8-27B con MTP-1 |
| Parametros totales | 27,36B base / 27,78B elementos totales incluyendo vision y MTP-1 (3.769.278.161 parametros de pesos segun metadatos del Hub) |
| Parametros activos | No es MoE (no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (pesos vision GLC-UNI1 BF16-source empaquetados sin perdida); backbone Focal compactado, sin recuantizacion adicional |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards: 4.500.130.777 B + 3.972.772.542 B), personalizado para vLLM 0.35.0 + georefine-runtime 3.9.1, con `modeling_georefine_selenite.py` |

## Arquitectura y entrenamiento

El backbone base es Qwen/Qwen3.8-27B, de arquitectura hibrida Gated DeltaNet + GQA con MTP-1 y soporte multimodal. La variante Focal es un checkpoint de la ronda 2 de OPD exportado antes de la fase separada de GRPO, por lo que fue entrenado solo con destilacion, sin RL. Sobre ese backbone congelado se aplicaron las deltas de abliteracion de Selenite-Qwen3.8-27B-Abliterated-Clear, obtenidas mediante aproximacion SVD truncada a rango 16 de las 105 proyecciones de salida modificadas por MPOA (abliteracion ortogonal multifase en 5 etapas). La edicion se confina a capas E8: las 105/105 tensores modificados son proyecciones de salida E8 y no se toco ningun tensor fuera de E8. Las 333 matrices de vision permanecen intactas como pesos BF16-source empaquetados sin perdida (`GLC-UNI1`), si bien la salida multimodal final atraviesa el backbone de lenguaje con perdida.

El proceso de montaje es deterministico y auditable: fusion de adaptadores, generacion de dos shards y verificacion de recarga con `roundtrip_max_err = 0.0`, respaldada por ficheros de recibos (`receipts/`, `SHA256SUMS`) con el script `modeling_georefine_selenite.py` (SHA `38f128bb...`). Conviene subrayar que `roundtrip_max_err = 0.0` demuestra unicidad bit a bit del fichero safetensors en disco, no que la abliteracion de rango 16 sea sin perdidas: el error de Frobenius relativo frente a los deltas BF16 de origen es del 11,38% de media y 24,42% maximo.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno con preambulo de cadena de pensamiento visible en las respuestas.
- Procesamiento de imagen y texto (pipeline image-text-to-text): vision-language sobre el codificador GLC-UNI1 con backbone de lenguaje compactado.
- Generacion de codigo y capacidades matematicas de base Qwen3.8-27B (no re-medidas en este checkpoint).
- Soporte multilingue: ingles, chino y conjunto multilingue.
- Operacion bajo vLLM 0.35.0 con runtime personalizado georefine-runtime 3.9.1.
- Ajuste orientado a reducir marcadores de rechazo mediante abliteracion MPOA en capas E8; el efecto se midio solo de forma heuristica (0/20 marcadores de rechazo en 20 sondas dual-use, caps de 256 tokens, sin control de base Focal).
- Compatibilidad de pesos con `lowrank_adapters` (219 en total) y pesos de vision empaquetados `GLC-UNI1`.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso ni modo thinking estructurado especifico en la informacion disponible.

## Casos de uso

- Investigacion en compresion de modelos: el checkpoint permite estudiar el impacto de adaptadores de bajo rango (rango 48 y 16) sobre un backbone de 27B sin recuantizar el pesado, usando los recibos de build y las metricas de error de Frobenius como referencia reproducible.
- Estudio de abliteracion y seguridad: util para medir la eficacia y el coste de MPOA sobre un modelo multimodal, con la heuristica de 20 sondas como punto de partida y advertencia de que no es una auditoria humana.
- Despliegue con presupuesto de memoria ajustado: con 7,89 GiB por checkpoint (dos shards) cabe en GPUs de 16 GB o 24 GB con runtime vLLM, adecuado para servidores de inferencia con presupuesto de VRAM limitado pese a tratarse de un 27B.
- Evaluacion de vision-language en entornos de laboratorio: el codificador GLC-UNI1 sin perdida permite probar tareas de imagen-texto en prototipos donde el backbone compacto es aceptable.
- Destilacion y generacion de datos sinteticos: con temperamento ajustado y verificacion posterior, puede servir para producir datos de entrenamiento en ingles y chino, dado que la variante abliterada reduce rechazos en prompts dual-use.
- Comparativas de tiers de la familia Selenite: util para medir la diferencia entre Focal (perdida), Facet (puerta SAE) y Clear (reconstruccion bit-exacta BF16) en un mismo modelo base, con las tablas de la model card de Focal como control.
- Demos de inferencia en pipelines vLLM 0.35.0: el script `modeling_georefine_selenite.py` y los recibos permiten desplegar y verificar la integridad del modelo en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks medidos sobre este checkpoint. La model card indica explicitamente que las cifras de Selenite-Qwen3.8-27B-Abliterated-Clear (7/100 rechazos, 0,161 KL acumulada, 97,00% ARC-Challenge, 87,50% HumanEval y 82,00% MMLU) se midieron solo en el checkpoint Clear y no se trasladan a este modelo. Las metricas del backbone base Focal (no re-medidas en la variante abliterada) se resumen a continuacion:

| Métrica | Valor | Notas |
|---|---|---|
| KL top-64 renorm. cacheada (banco Tier-1 3 dominios, 32.704 tokens vs BF16) | 0,22919 | top-64 logp bruta: 0,19914; solo sobre base Focal |
| KL completa de vocabulario (Ternary-Bonsai-2.5-27B, referencia) | 0,52967 | estimadores distintos; la model card no cita ratio |
| Acuerdo Top-1 con el padre | 84,92% (vs 75,95%, +8,97 pp) | base Focal |
| Benchmarks emparejados (9) | 2 adelante / 7 detras | base Focal |
| Supervivencia SAE Focal (L1-63, umbral 0,975) | 0/63 capas (min 0,60717, mediana 0,78686, media 0,78134; L64 0,44424 solo telemetria) | base Focal; derivada abliterada no certificada |

Adicionalmente, en la medicion heuristica propia del checkpoint abliterado: 0/20 marcadores de rechazo en 20 sondas dual-use, con todas las respuestas agotando el limite de 256 tokens (`finish_reason = length`) y 11/20 comienzan con preambulo visible de cadena de pensamiento. No es una evaluacion de cumplimiento de respuesta completa ni una auditoria humana.

## Requisitos de hardware

- Tamaño en disco: 7,8910 GiB (8,47 GB) en dos shards safetensors; por tanto, cabe en cualquier GPU consumer con 16 GB o 24 GB (RTX 4090, RTX 5090) para el checkpoint completo, siempre que el runtime vLLM 0.35.0 + georefine-runtime 3.9.1 soporte los adaptadores de bajo rango.
- GPU verificadas: los recibos se generaron en RTX PRO 6000 Blackwell de 96 GB con `vllm==0.35.0` estandar; no se reportan pruebas en GPUs smaller.
- VRAM estimada: al ocupar el checkpoint menos de 8 GiB, se espera margen amplio incluso en GPUs de 16 GB para inferencia, aunque la model card no ofrece cifras de VRAM activa, cache KV ni throughput.
- Opciones de despliegue: vLLM 0.35.0 con el runtime georefine-runtime 3.9.1, utilizando el script personalizado `modeling_georefine_selenite.py` (SHA `38f128bb...`). No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano en disco | Base / arquitectura | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|---|
| Selenite-Qwen3.8-27B-Abliterated-Focal (este) | 7,8910 GiB (2 shards) | Qwen3.8-27B hibrido Gated DeltaNet + GQA, multimodal | no disponible | Apache 2.0 | Vista previa de investigacion | 219 adaptadores lowrank; error Frobenius 11,38%/24,42%; sin benchmarks re-medidos |
| Selenite-Qwen3.8-27B-Focal | 7,8548 GiB (backbone) | Qwen3.8-27B | no disponible | Apache 2.0 | Publicado | Variante sin abliterar; control de las metricas del banco Tier-1 |
| Selenite-Qwen3.8-27B-Abliterated-Clear | no disponible (BF16 bit-exacto) | Qwen3.8-27B | no disponible | Apache 2.0 | Publicado | Punto de origen de las deltas MPOA; 7/100 rechazos, MMLU 82,00%, HumanEval 87,50%, ARC-Challenge 97,00% |
| Ternary-Bonsai-2.5-27B | no disponible | 27B | no disponible | no disponible | Publicado | KL completa 0,52967; lidera en media, minimo, L64 y 40 de 63 capas frente a Focal |
| Qwen/Qwen3.8-27B (padre) | no disponible | 27,36B base, 27,78B con vision y MTP-1 | no disponible | Apache 2.0 (adicionalmente) | Publicado | Referencia BF16 sin compresion |

## Limitaciones y advertencias

- Comportamiento de rechazo medido solo con una heuristica de palabras clave sobre los primeros 256 tokens de 20 sondas ligeras dual-use, sin control de base Focal y con las 20 respuestas truncadas por longitud; no es una auditoria humana ni una evaluacion de cumplimiento completo.
- Las metricas publicadas (7/100 rechazos, 0,161 KL, 97,00% ARC-Challenge, 87,50% HumanEval, 82,00% MMLU) pertenecen al checkpoint Abliterated-Clear, no a este; usarlas como rendimiento de este modelo es incorrecto.
- La abliteracion con SVD de rango 16 introduce un error relativo de Frobenius del 11,38% de media y 24,42% maximo frente a las deltas BF16 source; `roundtrip_max_err = 0.0` no implica abliteracion sin perdidas.
- El backbone Focal no supera la puerta SAE (0/63 capas con supervivencia >= 0,975 sobre 130.560 tokens) y esta derivada abliterada no ha sido certificada por separado; para reconstruccion bit-exacta o supervivencia SAE >= 0,975 debe subirse de tier (Clear o Facet).
- Las salidas multimodales pasan por un backbone de lenguaje con perdida, aunque los 333 pesos de vision GLC-UNI1 se empaqueten sin perdida; el error multimodal no esta cuantificado.
- Sesgos conocidos y datos de entrenamiento detallados: no disponibles.
- Riesgo de alucinacion cuantificado: no disponible; el truncamiento a 256 tokens en las sondas y el preambulo de cadena de pensamiento visible sugieren respuestas mas largas en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la combinacion de abliteracion y compresion del autor no tiene garantias adicionales de calidad; conviene revalidar en el dominio de uso.
- Dependencia fuerte de un runtime especifico (vLLM 0.35.0 + georefine-runtime 3.9.1) y de `custom_code`; sin soporte documentado en llama.cpp, Ollama o TGI, y sin datos de throughput ni contexto maximo, la integracion en produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Focal
- Selenite-Qwen3.8-27B-Focal (base): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Focal
- Selenite-Qwen3.8-27B-Abliterated-Clear (origen de deltas MPOA): https://huggingface.co/Tsotchke-Corporation/Selenite-Qwen3.8-27B-Abliterated-Clear
- Coleccion Selenite-Qwen3.8-27B-Focal: https://huggingface.co/collections/Tsotchke-Corporation/selenite-qwen38-27b-focal-6b3813e4127ebc96c61b6a05
- Empresa: https://tsotchke.org
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.8-27B
- Recibos en el repositorio: ./receipts/abliterated_focal_build_receipt.json y ./SHA256SUMS (relativos al repo)
