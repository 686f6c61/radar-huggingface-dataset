# Sinensis/Amuse-Glummer-30B-v1-W8A8-INT8

## Resumen

Amuse-Glummer-30B-v1-W8A8-INT8 es una cuantización INT8 W8A8 (pesos y activaciones) del modelo TheDrummer/Amuse-Glummer-30B-v1, publicada por el usuario Sinensis. Se trata de una conversión no oficial, orientada a GPUs de clase Ampere (sm80/sm86) donde vLLM puede ejecutar las capas lineales cuantizadas sobre los tensor cores INT8 mediante el kernel `CutlassInt8LinearKernel`. El modelo cuenta con unos 29.776 millones de parámetros y una ventana de contexto de 262.144 tokens según la configuración de servicio incluida en la model card.

El repositorio combina el modelo de texto cuantizado (41,3 GB frente a 59,6 GB en BF16) con un drafter de decodificación especulativa DFlash-2 de 3,2 GB alojado en el subdirectorio `assistant/`, que también está cuantizado a INT8 W8A8. La cuantización se aplica a 364 matrices lineales del decodificador de texto (q, k, v, gate, o de atención y gate/up del MLP), mientras que `mlp.down_proj`, el encoder de visión completo, `embed_tokens`, `lm_head` y las normalizaciones permanecen en BF16.

Es relevante ahora porque permite servir un modelo de aproximadamente 30.000 millones de parámetros con contexto largo en dos RTX 3090 de 24 GB, con throughput medido de 56-59 tok/s a temperatura 1,0 usando el drafter (frente a 37,5 tok/s sin él). La model card incluye la configuración exacta de vLLM para reproducir ese despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con encoder de visión y decodificador de texto (`muse_glimmer`); número de capas del decodificador: 52 |
| Parámetros totales | 29.776.626.688 (según metadatos del Hub) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (`--max-model-len 262144` en la configuración de referencia) |
| Tipos de cuantización | INT8 W8A8 con `compressed-tensors` (`int-quantized`); pesos INT8 simétricos, por canal de salida, estáticos; activaciones INT8 simétricas por token, dinámicas; sin datos de calibración |
| Idiomas soportados | No disponible |
| Licencia | No disponible (se indica que aplican los términos del modelo base) |
| Formato de pesos | safetensors; esquema `compressed-tensors`, `int-quantized`; librería declarada: vllm |
| Modelo base | TheDrummer/Amuse-Glummer-30B-v1 |
| Tamaño del repo | 44,5 GB (modelo cuantizado: 41,3 GB; drafter: 3,2 GB) |
| Decodificación especulativa | Drafter DFlash-2 incluido en `assistant/`, cuantizado a INT8 W8A8 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con decodificador de texto de 52 capas y encoder de visión. La cuantización mantiene en BF16 el encoder de visión completo, `mlp.down_proj` en las 52 capas, `embed_tokens`, `lm_head` y las capas de normalización; las 364 lineales restantes del decodificador (`self_attn.{q,k,v,gate,o}_proj` y `mlp.{gate,up}_proj`) se almacenan en INT8. Los pesos INT8 son simétricos, estáticos, con granularidad por canal de salida y escala igual al máximo de la fila dividido entre 127,5 (redondeo al más cercano); las activaciones son simétricas, dinámicas y con granularidad por token. No se emplearon datos de calibración.

El proceso de conversión fue una reescritura directa de los safetensors con el script `quantize_glimmer_w8a8.py` (solo torch y safetensors; no se usó LLM Compressor). Los tensores no cuantizados son idénticos bit a bit a los del modelo fuente, y se conservan la plantilla de chat, el tokenizer y la `generation_config` del modelo base. La model card no documenta detalles de los datos de entrenamiento del modelo original ni si hubo ajuste por RLHF o DPO.

El error relativo de pesos de las lineales cuantizadas, medido como norma de Frobenius del error sobre la del peso, es:

| Lineal | N.º | Media | Máximo |
|---|---|---|---|
| `mlp.gate_proj` | 52 | 0,0098 | 0,0109 |
| `mlp.up_proj` | 52 | 0,0098 | 0,0109 |
| `self_attn.gate_proj` | 52 | 0,0096 | 0,0108 |
| `self_attn.k_proj` | 52 | 0,0137 | 0,0212 |
| `self_attn.o_proj` | 52 | 0,0108 | 0,0118 |
| `self_attn.q_proj` | 52 | 0,0106 | 0,0142 |
| `self_attn.v_proj` | 52 | 0,0133 | 0,0275 |

## Capacidades

- Generación de texto con ventana de contexto de 262.144 tokens en la configuración de servicio de referencia.
- Razonamiento con parser dedicado (`--reasoning-parser muse_glimmer`), lo que indica soporte de modo de razonamiento con etiquetas think.
- Tool calling y selección automática de herramientas (`--enable-auto-tool-choice --tool-call-parser muse_glimmer`), apto para flujos de agentes.
- Capacidad de visión heredada del modelo base, mediante un encoder de visión que se conserva en BF16; en el ejemplo de la model card se sirve con `--language-model-only`, por lo que la visión queda desactivada en ese despliegue.
- Decodificación especulativa con el drafter DFlash-2: 1,2-1,3 tokens de borrador aceptados por paso a temperatura 1,0.
- Caché KV en FP8 (`--kv-cache-dtype fp8`) en GPUs Ampere.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de razonamiento de contexto largo: con 262.144 tokens de ventana y caché KV de 611k tokens compartida entre dos peticiones concurrentes, permite analizar documentos extensos (código, informes, transcripciones) sin troceado previo.
- Agentes con tool calling en producción: los parsers `muse_glimmer` de razonamiento y de llamada a herramientas permiten integrarlo en vLLM como backend de un agente que consulta APIs o ejecuta acciones multi-paso.
- Generación de código autoalojada en dos RTX 3090: la cuantización W8A8 y el drafter reducen el coste de servidor frente a un despliegue BF16, con 56-59 tok/s a temperatura 1,0.
- Chat de baja latencia con decodificación especulativa: a temperatura 0 el throughput sube a 67,5 tok/s, adecuado para respuestas deterministas (clasificación, extracción estructurada, rellenado de plantillas).
- Servicios de análisis de documentos con entrada de texto extraído: usar `--language-model-only` libera la memoria del encoder de visión y permite un límite de secuencias de 6 sin drafter con 5.277.483.008 bytes de caché KV (1,48M tokens).
- Investigación sobre cuantización INT8 W8A8 en Ampere: el repositorio incluye el script de cuantización, la `recipe.yaml` y los errores relativos por capa, lo que permite reproducir y evaluar la degradación de precisión.
- Evaluación comparativa de cuantizaciones: los tensores no cuantizados son idénticos bit a bit al original, lo que facilita aislar el efecto de la cuantización en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Solo se han publicado métricas de error de cuantización y de rendimiento de inferencia, recogidas en la tabla siguiente.

| Métrica | Valor |
|---|---|
| Error relativo medio de pesos (peor lineal: `self_attn.v_proj`) | 0,0133 (máximo 0,0275) |
| Throughput en 2x RTX 3090, 600 tokens, una secuencia, sin drafter | 37,5 tok/s |
| Throughput con drafter, temperatura 1,0 | 56-59 tok/s (1,2-1,3 tokens de borrador aceptados por paso) |
| Throughput con drafter, temperatura 0 | 67,5 tok/s |
| Memoria en carga (nvidia-smi) | ~23.400 de 24.576 MiB por GPU |

## Requisitos de hardware

- VRAM estimada: 41,3 GB de pesos del modelo cuantizado más el drafter de 3,2 GB; en el despliegue de referencia con tensor parallel 2 sobre 2x RTX 3090 (24 GB) se alcanzan ~23.400 MiB por GPU bajo carga, con `--cpu-offload-gb 1.3` y `embed_tokens` en RAM del host.
- GPUs recomendadas: Ampere (sm80/sm86), con las RTX 3090 como caso validado por el autor. No se documentan cifras para A100, H100 u otras generaciones.
- Cabe en GPU de consumo: sí, en dos RTX 3090 de 24 GB; no se documenta un despliegue en una única tarjeta de consumo.
- Opciones de despliegue: vLLM (librería declarada; probado con vLLM 0.36.0) con `--tensor-parallel-size 2`, caché KV FP8, `--kv-cache-memory-bytes 2379218944` por GPU, `--offload-backend uva` y `--language-model-only` para uso solo texto. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: 37,5 tok/s sin drafter; 56-59 tok/s con drafter a temperatura 1,0; 67,5 tok/s a temperatura 0.
- Ajuste de las cachés KV: 611k tokens compartidos entre dos peticiones con drafter; 1,48M tokens con `--max-num-seqs 6` y 5.277.483.008 bytes por GPU sin drafter.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Sinensis/Amuse-Glummer-30B-v1-W8A8-INT8 | 29.776.626.688 | 262.144 | INT8 W8A8 `compressed-tensors`, safetensors | No disponible | Cuantización no oficial en Ampere; drafter DFlash-2 incluido |
| TheDrummer/Amuse-Glummer-30B-v1 | No disponible | No disponible | BF16, safetensors | No disponible | Modelo base; 59,6 GB frente a 41,3 GB del cuantizado |
| Dissuade3/Muse-Glimmer-1.5-30B-W8A8-INT8 | No disponible | No disponible | INT8 W8A8 `compressed-tensors` | No disponible | Receta usada como referencia (`recipe.yaml`) |
| meta-models/Muse-Glimmer-1.5-30B-assistant | No disponible | No disponible | BF16, safetensors | No disponible | Drafter del modelo base; origen del `assistant/` cuantizado |

## Limitaciones y advertencias

- Es una cuantización no oficial: no está producida ni respaldada por los autores del modelo fuente, y se aplican los términos del modelo base.
- La licencia no está declarada en el repositorio, por lo que no se puede confirmar la viabilidad de uso comercial sin consultar la licencia de TheDrummer/Amuse-Glummer-30B-v1.
- Los idiomas soportados no están documentados.
- La cuantización introduce error numérico en las 364 lineales convertidas (error relativo máximo de 0,0275 en `self_attn.v_proj`); no se han publicado evaluaciones de calidad que cuantifiquen el impacto sobre tareas de razonamiento o código.
- El drafter incluido no fue reentrenado para este finetune: procede de meta-models/Muse-Glimmer-1.5-30B-assistant, por lo que su tasa de aceptación puede no ser óptima para Amuse-Glummer.
- En Ampere con `--kv-cache-dtype fp8`, el drafter exige `"kv_cache_dtype": "fp8_e5m2"` en `--speculative-config`; con E4M3 su kernel falla al arrancar.
- En la configuración de referencia el encoder de visión queda sin cargar (`--language-model-only`) porque no hay memoria disponible para él; las capacidades de visión requieren otro despliegue con más VRAM.
- La configuración de memoria documentada está pensada para dos tarjetas vacías: con otros procesos en las GPUs hay que reducir `--kv-cache-memory-bytes`.
- No se han publicado datos de sesgos ni de riesgo de alucinación para esta cuantización.
- Riesgo de alucinación: no cuantificado en la información disponible; aplica el comportamiento general de un modelo de 30B sin datos específicos de evaluación.

## Enlaces

- [Hugging Face: Sinensis/Amuse-Glummer-30B-v1-W8A8-INT8](https://huggingface.co/Sinensis/Amuse-Glummer-30B-v1-W8A8-INT8)
- [Modelo base: TheDrummer/Amuse-Glummer-30B-v1](https://huggingface.co/TheDrummer/Amuse-Glummer-30B-v1)
- [Receta de referencia: Dissuade3/Muse-Glimmer-1.5-30B-W8A8-INT8](https://huggingface.co/Dissuade3/Muse-Glimmer-1.5-30B-W8A8-INT8)
- [Drafter original: meta-models/Muse-Glimmer-1.5-30B-assistant](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant)
- `assistant/README.md`: documentación de la cuantización del drafter, incluida en el repositorio.
- `quantize_glimmer_w8a8.py` y `recipe.yaml`: scripts y receta incluidos en el repositorio.
