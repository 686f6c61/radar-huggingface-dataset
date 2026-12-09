# yhfgyyf/Qwen4-35B-A3B-DMTP-FP8

## Resumen

Qwen4-35B-A3B-DMTP-FP8 es un modelo borrador (draft model) de decodificación especulativa, no un modelo generativo autónomo. Lo publica el usuario yhfgyyf como cuantización FP8 del borrador BF16 original de Piggy12 (Qwen4-35B-A3B-dmtp), y está diseñado para acelerar la inferencia del modelo objetivo Qwen4-35B-A3B, tanto en su variante NVFP4 como FP8. Implementa el algoritmo D-MTP descrito en el paper arXiv:2611.37561, que mejora la propuesta del primer token en el block drafting aprovechando la cabeza MTP nativa del modelo objetivo.

El artefacto pesa 519,8 MB (frente a los 685 MB del BF16 original) y contiene únicamente los pesos del borrador: una arquitectura de 5 capas (4 de ventana deslizante de 2048 y 1 de atención completa) con hidden=2048, 16 cabezas de consulta y 2 de clave/valor, block_size=8, un selector top-16 de rango 256 y un acondicionador de residuo MTP de rango 256. La cuantización es por canal con criterio MSE-óptimo en float8_e4m3fn mediante compressed-tensors, con activaciones FP8 dinámicas por token (W8A8).

Su relevancia es práctica: en una única RTX 4090 de 48 GB permite elevar la longitud media aceptada por paso (al) de ~2,8 a ~3,4 y el throughput de 235,8 a 257,3 tok/s en modo FP8, y de 128,8 a 311,6 tok/s en modo NVFP4. La verificación especulativa garantiza una distribución objetivo 100% sin pérdida, por lo que la calidad del modelo grande no se degrada. No debe confundirse con el modelo Qwen4-35B-A3B completo: es un componente de aceleración que requiere el checkpoint objetivo con sus pesos MTP nativos actualizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de 5 capas (4 sliding-window 2048 + 1 full-attention), hidden=2048, 16Q/2KV (hd=256), block_size=8, selector top-16 de rango 256, acondicionador de residuo MTP de rango 256 |
| Parametros totales | 358.857.216 (dato real de safetensors) |
| Parametros activos | no disponible (no es MoE; el sufijo A3B corresponde al modelo objetivo) |
| Longitud de contexto | no disponible como valor propio; depende del modelo objetivo (se menciona --context-length 1048576 en el ejemplo de lanzamiento) |
| Tipos de cuantizacion | FP8 float8_e4m3fn con escalas F32 por canal (MSE-óptimo), activaciones W8A8 dinámicas por token, formato compressed-tensors float-quantized |
| Idiomas soportados | no disponible (hereda los del modelo objetivo) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El borrador es un transformer ligero de 5 capas que combina 4 capas de atención con ventana deslizante de 2048 tokens y 1 capa de atención completa, con dimensión oculta 2048 y una relación 16Q/2KV con dimensión de cabeza 256. Sobre esta base se añaden componentes específicos del algoritmo D-MTP: un mtp_prefix_conditioner que utiliza la cabeza MTP nativa del modelo objetivo para predecir el primer token candidato (T1), un candidate_selector top-16 de rango 256 y un hc_mixer junto con módulos attn_hc y mlp_hc por capa. La propuesta se realiza en bloques de 8 tokens (block_size=8) y el borrador se condiciona tanto en T1 como en su representación residual MTP, calculada como E(T1) + W_up W_down RMSNorm(h_MTP).

La cuantización se aplicó offline sobre el checkpoint BF16 de 685 MB, produciendo 519,8 MB. Se cuantizaron 41 tensores (fc.weight y las proyecciones q, k, v, o, output_gate, gate, up y down de las 5 capas) a F8_E4M3 con escalas F32 por canal; se preservaron en BF16 nativo 80 tensores, entre ellos mtp_prefix_conditioner, candidate_selector, hc_mixer, los módulos attn_hc y mlp_hc, las convoluciones de atención y MLP y todos los pesos RMSNorm. No se dispone de información sobre el dataset de entrenamiento del borrador original, el número de tokens ni si hubo RLHF o DPO; el borrador se entrena de forma supervisada contra las salidas del modelo objetivo.

## Capacidades

- Aceleración de decodificación especulativa: propone bloques de hasta 8 tokens candidatos que el modelo objetivo verifica en paralelo.
- Predicción del primer token mediante la cabeza MTP nativa del objetivo (T1), con condicionamiento en el residuo MTP.
- Verificación sin pérdida: la distribución de salida del modelo objetivo se mantiene matemáticamente idéntica (100% lossless).
- Compatibilidad con dos formatos de objetivo: Qwen4-35B-A3B-NVFP4 y Qwen4-35B-A3B-FP8.
- Soporte de caché KV en fp8_e4m3 y de HiCache multinivel en el motor de inferencia.
- Funcionamiento en modo greedy (temp=0.0) y no greedy (temp=1.0), incluida la verificación de logprobs no greedy.
- Integración con sglang mediante el algoritmo especulativo DFLASH (--speculative-algorithm DFLASH).
- No es un modelo conversacional: no genera respuestas de forma autónoma ni soporta tool calling, agentes o visión por sí mismo; esas capacidades corresponden al modelo objetivo.

## Casos de uso

- Servicio de chat de baja latencia en una sola GPU: desplegar Qwen4-35B-A3B-NVFP4 con este borrador en una RTX 4090 de 48 GB eleva el throughput de 128,8 a 311,6 tok/s con temp=0,0, lo que permite atender conversaciones interactivas con tiempos de respuesta notablemente menores.
- Inferencia por lotes de alta concurrencia: con B=32 y NVFP4, el sistema alcanza 11.100 tok/s en pico de estado estacionario con alta tasa de acierto, adecuado para procesar grandes volúmenes de prompts en pipelines de generación masiva.
- Contextos ultra largos: en turnos multi-turno de 232K a 245K tokens con temp=0, el borrador mantiene 315,3 a 373,3 tok/s y un TTFT de 87,7 ms a 240K, útil para análisis de documentos extensos o bases de código completas.
- Asistentes de código en producción: al integrarse en sglang con el objetivo FP8, acelera la generación de parches y completados sin alterar la distribución del modelo grande, manteniendo la calidad del código generado.
- Investigación en decodificación especulativa: sirve como referencia reproducible del algoritmo D-MTP frente al borrador legacy DFlash2, con métricas comparadas publicadas para validar variantes de selector y condicionador.
- Despliegue con caché multinivel: combinado con --hicache-ratio 1.5 en NVFP4 permite 3,66M de tokens de caché L1+L2, útil para cargas con prompts repetidos o system prompts largos compartidos entre peticiones.
- Evaluación de cuantización FP8: permite medir el impacto de la cuantización por canal MSE-óptima en la tasa de aceptación del borrador frente al BF16 original en un mismo hardware.

## Benchmarks y rendimiento

Datos medidos por el autor en una única RTX 4090 de 48 GB con sglang-Qwen4-35B-A3B-4090 v2.5.0, comparando contra DFlash2-FP8 en v2.4.0:

| Carga de trabajo | FP8 + DFlash2 (v2.4.0) | FP8 + DMTP-FP8 (v2.5.0) | NVFP4 + DFlash2 (v2.4.0) | NVFP4 + DMTP-FP8 (v2.5.0) |
|---|---:|---:|---:|---:|
| KV en GPU / HiCache | 554K (2,22M 3x) / B=10 | 345.216 GPU (1,38M 3x) / B=10 | ~2,14M (0,91) / B=32 | 1.464.640 GPU (0,89; 3,66M 1,5x) / B=32 |
| Prompts diarios B=1 (temp=0,0) | al=2,87 / 235,8 tok/s | al=3,35 / 257,3 tok/s | al=2,80 / 128,8 tok/s | al=3,38 / 311,6 tok/s (2,42x) |
| Prompts diarios B=1 (temp=1,0) | al=2,74 / 212,3 tok/s | al=3,43 (3,56 en 8 prompts) / 245,0 tok/s | al=2,70 / 104,3 tok/s | al=3,24 / 288,7 tok/s (2,77x) |
| Multi-turno ultra largo (232K-245K, temp=0) | ~255 tok/s | 250,8-274,6 tok/s (TTFT 87,7 ms a 240K) | 95,0 tok/s | 315,3-373,3 tok/s (al=3,85-4,12; 3,3-3,9x) |
| Mezcla diaria concurrente B=8 (temp=1,0) | 301,3 wall (al=2,50) | 549,1 wall (+82,2%; pico 752,4) | 346,8 wall (al=2,55) | 785,5 wall (2,27x; pico 1.072,5) |
| Pico estado estacionario alta tasa de acierto (al≈7,97-7,98) | B=1 651 / B=10 3.934 | B=1 674,2 / B=10 4.535,2 (+15,3%) | B=10 4.751 / B=32 9.640 | B=24 8.555 wall / B=32 11.100,0 (+15,1%) |
| Visión + logprob no greedy + NIH 3/3 | PASS | PASS (NIH 3/3) | PASS | PASS (NIH 3/3) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para este borrador en la información disponible; al ser un modelo de decodificación especulativa, su calidad efectiva es la del modelo objetivo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,54 GB para los pesos FP8 del borrador (519,8 MB), adicionales a la VRAM del modelo objetivo.
- GPU recomendadas: RTX 4090 de 48 GB (sm_89), plataforma sobre la que se publicaron las mediciones; no se documentan pruebas en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: sí, siempre que se acompañe del modelo objetivo, que requiere el grueso de la VRAM; el borrador por sí solo ocupa menos de 1 GB.
- Motor de despliegue: sglang, con el fork específico yhfgyyf/sglang-Qwen4-35B-A3B-4090 v2.5.0 o superior, que autodetecta DMTP; también es posible lanzar con python -m sglang.launch_server usando --speculative-algorithm DFLASH, --speculative-num-draft-tokens 8 y --speculative-draft-kv-cache-dtype fp8_e4m3.
- Variable de entorno relevante: SGLANG_ALLOW_OVERWRITE_LONGER_CONTEXT_LEN=1 cuando se usa --context-length 1048576.
- Throughput y latencia: 257,3 tok/s (FP8, B=1, temp=0) y 311,6 tok/s (NVFP4, B=1, temp=0); picos de 4.535,2 tok/s (FP8, B=10) y 11.100,0 tok/s (NVFP4, B=32) en estado estacionario con alta tasa de acierto.
- No se documenta compatibilidad con llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput B=1 (temp=0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DMTP-FP8 (este) | 358,9 M | depende del objetivo | 257,3 tok/s (FP8) / 311,6 tok/s (NVFP4) | Apache-2.0 | Hugging Face y ModelScope |
| DFlash2-FP8 (legacy) | no disponible | depende del objetivo | 235,8 tok/s (FP8) / 128,8 tok/s (NVFP4) | no disponible | Hugging Face |
| DMTP BF16 original (Piggy12) | no disponible (685 MB) | depende del objetivo | no disponible | no disponible | Hugging Face y ModelScope |

La comparación se limita a los borradores publicados por el mismo autor, ya que no se dispone de datos de otros borradores especulativos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el checkpoint objetivo Qwen4-35B-A3B (NVFP4 o FP8) con sus pesos MTP nativos actualizados; sin ellos no funciona.
- Dependencia de motor: el soporte está ligado a sglang y, para el rendimiento medido, al fork específico v2.5.0 o superior; otros motores no están documentados.
- Sin datos de sesgo ni de alucinación propios: al heredar la distribución del objetivo, cualquier sesgo del modelo grande se mantiene intacto.
- Idiomas soportados no disponibles en la model card; dependen del modelo objetivo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la licencia del checkpoint objetivo y del borrador BF16 de origen antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación independiente de las métricas publicadas.
- Los benchmarks proceden exclusivamente del autor y se midieron en una única RTX 4090 de 48 GB; el rendimiento en otros hardware o configuraciones puede diferir.
- El contexto máximo efectivo y el comportamiento con caché KV en fp8_e4m3 dependen de la configuración del servidor y no están garantizados por el propio borrador.

## Enlaces

- Hugging Face: https://huggingface.co/yhfgyyf/Qwen4-35B-A3B-DMTP-FP8
- ModelScope: https://modelscope.cn/models/yhfgyyf/Qwen4-35B-A3B-DMTP-FP8
- Borrador BF16 de origen: https://huggingface.co/Piggy12/Qwen4-35B-A3B-dmtp
- ModelScope del BF16: https://modelscope.cn/models/piggyshen/Qwen4_35B_A3B_dmtp
- Paper D-MTP: https://arxiv.org/abs/2611.37561
- Blog D-MTP: https://sylvan820.github.io/D-MTP/
- Motor de inferencia: https://github.com/yhfgyyf/sglang-Qwen4-35B-A3B-4090
- Borrador legacy DFlash2-FP8: https://huggingface.co/yhfgyyf/Qwen4-35B-A3B-Dflash2-FP8
