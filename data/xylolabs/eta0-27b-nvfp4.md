# Xylolabs/ETA0-27B-NVFP4

## Resumen

ETA0-27B-NVFP4 es una versión cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del checkpoint OpenMOSS-Team/ETA0-27B, publicada por Xylolabs el 13 de diciembre de 2026. Se trata de un modelo multimodal de tipo image-text-to-text orientado a conversación y agentes, con 27B de parámetros según el nombre del checkpoint y 64 capas de decodificador.

La ficha relevante está en que reduce el peso en disco a 19,74 GB (frente a lo esperado en BF16 para un modelo de ese tamaño) manteniendo una divergencia KL media de 0,03354 respecto al BF16 en modo W4A16 y de 0,06817 en modo W4A4, con un acuerdo top-1 del 93,92 % y del 90,42 % respectivamente. La cuantización se ha realizado con OBS/GPTQ sobre las 64 capas del decodificador, dejando en BF16 los embeddings, el `lm_head`, las proyecciones `linear_attn.in_proj_a/b`, las normas y todo el codificador visual (`model.visual.*`).

El objetivo es desplegar una versión de ETA0-27B con requisitos de memoria reducidos en vLLM con soporte `compressed-tensors`, de forma que pueda ejecutarse en hardware con poca VRAM por GPU (el autor lo valida en un NVIDIA DGX Spark con `--gpu-memory-utilization 0.8` y `--max-model-len 32768`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con 64 capas de decodificador (familia `qwen3_5` según tags; arquitectura base no detallada en la información disponible) |
| Parametros totales | 27B (según nombre del checkpoint; recuento no verificado) |
| Parametros activos | no disponible (no hay indicios de MoE en la información disponible) |
| Longitud de contexto | 32 768 tokens en la configuración de arranque de vLLM recomendada por el autor; contexto máximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (`compressed-tensors`, formato `nvfp4-pack-quantized`), modos W4A16 y W4A4; pesos en 4 bits con escalas, mezcla parcial en BF16 |
| Idiomas soportados | no disponible (no se especifican en la ficha ni en los tags) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards, 19,74 GB en total), compatible con `transformers` y vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint OpenMOSS-Team/ETA0-27B (revisión `00420b36a47d131968c417be0df5f04728a23fd5`) realizada por Xylolabs mediante cuantización OBS/GPTQ aplicada sobre las 64 capas del decodificador. Los pesos se almacenan en NVFP4 con el formato `nvfp4-pack-quantized` de `compressed-tensors`, lo que permite dos modos de inferencia: W4A16 (activaciones en BF16) y W4A4 (activaciones en 4 bits). Para preservar la calidad se mantienen en BF16 los embeddings, la cabeza de salida `lm_head`, las proyecciones `linear_attn.in_proj_a` y `linear_attn.in_proj_b`, las capas de normalización y todo el codificador visual (`model.visual.*`).

No se detallan en la información disponible los datos de entrenamiento del modelo base (número de tokens, composición del dataset, técnicas de alineación como RLHF/DPO) ni innovaciones de arquitectura más allá de la propia cuantización. La ficha citada incluye la referencia al modelo original, donde presumiblemente se documentan estos extremos, pero su contenido no forma parte de la información proporcionada. El 23 de diciembre de 2026 se reemplazaron ambos shards para unificar las escalas de las capas que vLLM fusiona, de modo que descargas anteriores a esa fecha deben repetirse.

## Capacidades

- Generación de texto y conversación multi-turno, con `pipeline_tag` de tipo image-text-to-text.
- Procesamiento de imágenes junto con texto: el codificador visual se conserva en BF16, por lo que la entrada multimodal se mantiene operativa en la versión cuantizada.
- Razonamiento y respuesta en modo chat/agente (validado con 39 ventanas de chat y 40 ventanas de evaluación en las pruebas de fidelidad del autor).
- Compatible con `endpoints_compatible` y con el servidor vLLM, lo que habilita su uso como endpoint OpenAI-compatible.
- Funciones de tool calling y multi-step reasoning: no disponibles de forma explícita en la documentación del checkpoint cuantizado; no se confirman en la información disponible.
- Idiomas: no disponible.
- Capacidades especiales (modo razonamiento explícito, audio, etc.): no disponibles.

## Casos de uso

- Asistente conversacional multimodal en producción: servir el checkpoint con vLLM (`--quantization compressed-tensors --max-model-len 32768`) para atender conversaciones de chat con imagen y texto en una única GPU o nodo pequeño.
- Análisis de documentos con imágenes: extraer información de capturas, diagramas o páginas escaneadas combinando texto e imagen, usando el codificador visual en BF16 para no perder calidad de percepción.
- Despliegue en hardware de memoria limitada o unificado (por ejemplo, NVIDIA DGX Spark): el tamaño de 19,74 GB permite cargar el modelo con `--gpu-memory-utilization 0.8` dejando margen para KV cache, lo que hace viable ejecutar un 27B en un sistema con memoria compartida CPU/GPU.
- Servidores de inferencia con throughput elevado: NVFP4 reduce el ancho de banda necesario frente a BF16, adecuado para servicios donde el coste por token y la memoria por instancia son críticos.
- Evaluación y prototipado de pipelines de razonamiento multimodal: el acuerdo top-1 del 93,92 % (W4A16) frente a BF16 permite usarlo como sustituto práctico en prototipos sin alquilar GPUs con capacidad BF16 completa.
- Integración en agentes con endpoints compatibles con OpenAI: el tag `endpoints_compatible` y el servidor de vLLM facilitan conectarlo a frameworks de agentes existentes que solo consumen la API HTTP.
- Referencia para cuantización de otros modelos de la familia Qwen 3.5: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, útiles como guía metodológica para calibrar y validar cuantizaciones propias.

## Benchmarks y rendimiento

Los datos publicados corresponden a la fidelidad de la cuantización frente al modelo base en BF16, medidos sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas que aplica vLLM.

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 | Respuestas (sobre 7) |
|---|---:|---:|---:|---:|---:|---:|---:|
| NVFP4 (W4A16) | 19,74 GB | 0,01782 | 0,05266 | 0,03015 | 0,03354 | 93,92 % | 7/7 (BF16 7/7) |
| NVFP4 (W4A4) | 19,74 GB | 0,04713 | 0,08973 | 0,06766 | 0,06817 | 90,42 % | 7/7 (BF16 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| NVFP4, NVIDIA DGX Spark | pesos y activaciones | 10,3 | 12,8 |
| BF16, NVIDIA DGX Spark | — | 10,0 | 12,5 |

No hay resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 19,74 GB de pesos en NVFP4, más la memoria de activaciones, escalas y KV cache. Con `--max-model-len 32768` y `--gpu-memory-utilization 0.8` el autor lo ejecuta en un NVIDIA DGX Spark (memoria unificada), lo que implica reservas en el entorno de 24-25 GB para el conjunto.
- GPU recomendadas: NVIDIA DGX Spark (validado); cualquier GPU Blackwell o Hopper con soporte de NVFP4 en vLLM (vLLM 0.35.0rc1.dev1031 como versión mínima probada por el autor).
- Cabe en consumer GPU: no disponible como validación; por tamaño de pesos en torno a 20 GB podría ajustarse en GPUs de 24 GB o más con cuantización parcial del KV cache, pero no se confirma en la información disponible.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (ruta probada); `transformers` como librería de carga; no se documentan soporte de llama.cpp, Ollama ni TGI para este formato NVFP4.
- Latencia y throughput estimados: no disponibles; no se publican cifras de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-NVFP4 | 27B | 32 768 (config. vLLM) | safetensors, NVFP4 (W4A16/W4A4), 19,74 GB | Apache-2.0 | Hugging Face (275 descargas, 0 likes) |
| OpenMOSS-Team/ETA0-27B | 27B | no disponible | BF16 (upstream) | Apache-2.0 | Hugging Face (modelo base) |
| Otros modelos de 27B de la familia Qwen 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible en la información proporcionada |

Solo se dispone de comparación directa con el checkpoint BF16 del que deriva; no se han identificado alternativas equivalentes en cuantización NVFP4 en la información disponible.

## Limitaciones y advertencias

- La cuantización introduce divergencia respecto al BF16: KL media de 0,03354 en W4A16 y 0,06817 en W4A4, con perplejidad de 10,3 frente a 10,0 en WikiText-2. El modo W4A4 es sensiblemente menos fiel y no debería usarse si se necesita máxima precisión numérica.
- Los pesos se reemplazaron el 23 de diciembre de 2026 para unificar escalas en capas que vLLM fusiona; descargas anteriores a esa fecha producen resultados distintos y deben repetirse.
- La cuantización se aplica sobre el decodificador; las proyecciones `linear_attn.in_proj_a/b` y el codificador visual permanecen en BF16, por lo que las ganancias de memoria se limitan a los bloques cuantizados.
- Riesgo de alucinación: no cuantificado en la información disponible, pero es inherente a un modelo conversacional multimodal sin datos de alineación publicados en esta ficha.
- Idiomas soportados no documentados; no se garantiza cobertura multilingüe más allá de lo que ofrezca el modelo base.
- La licencia Apache-2.0 permite uso comercial, pero debe respetarse el archivo NOTICE incluido en el repositorio.
- El recuento de parámetros (27B) procede del nombre del checkpoint y no está verificado; no debe usarse para inferir VRAM adicional distinta de la apuntada por el tamaño real del repositorio (19,8 GB).
- El soporte de tool calling, modos de razonamiento explícito y ventanas de contexto mayores de 32 768 tokens no están confirmados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/eta0-27b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de la herramienta de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks adicionales del propio repositorio: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/accuracy-by-size.csv
