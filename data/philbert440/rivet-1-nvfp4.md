# philbert440/rivet-1-NVFP4

## Resumen

`rivet-1-NVFP4` es una cuantización estándar de NVIDIA ModelOpt en precisión mixta W4A4 NVFP4 (con la tabla PLE en FP8-E4M3) del modelo `philbert440/rivet-1`, un transformer multimodal de tipo MoE (mezcla de expertos) con arquitectura híbrida que combina atención QSA y GDN, capas de memoria N-Gram (PLE) y una cabeza de decisión JEV para enrutamiento de un solo token. Lo publica el propio autor del modelo base, philbert440, con licencia Apache 2.0 y un único idioma declarado: inglés.

El objetivo de esta variante es reducir el peso del modelo base (56.823.261.843 parámetros totales, 46,9 GB de repositorio) para poder servirlo en GPUs NVIDIA Blackwell (B200, GB200/GB300, RTX 5090, DGX Spark) mediante SGLang, vLLM o TensorRT-LLM, manteniendo una paridad verificada frente al oráculo BF16. La cuantización protege en precisión nativa las proyecciones de atención, los routers, los expertos compartidos, las hiperconexiones, el `lm_head`, las capas de borrador especulativo MTP/NextN y la torre de visión completa.

Es relevante ahora porque demuestra un flujo de cuantización NVFP4 reproducible (receta ModelOpt, calibración sobre activaciones post-entrenamiento y verificación con KLD y acuerdos top-k) aplicado a un modelo MoE multimodal con decodificación especulativa integrada, un caso poco frecuente en el ecosistema abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (atención QSA + GDN, tabla PLE N-Gram, hiperconexiones, capa MTP/NextN especulativa, torre de visión) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible |
| Longitud de contexto | 65.536 tokens (según el ejemplo de `--max-model-len` en la model card; no se declara un máximo oficial distinto) |
| Tipos de cuantizacion | W4A4 NVFP4 (E2M1, `group_size=16`) en expertos MoE enrutados; FP8-E4M3 en tabla PLE; BF16 nativo en 1.258 tensores protegidos |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards, 124.267 tensores, 46,86 GB), con `hf_quant_config.json`, `config.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base `rivet-1` es un MoE multimodal con 40 capas y 256 expertos por capa (30.720 lineales enrutados en total), atención híbrida QSA y GDN, hiperconexiones, una tabla PLE N-Gram de 128 shards y una capa de borrador especulativo MTP/NextN. Incluye además una cabeza de decisión JEV (`decision_head.json`, `calibration.json`, `verbalizer.json`) orientada a enrutamiento de un solo token mediante el endpoint `/v1/decide`, y una torre de visión con 333 tensores.

La cuantización aplica la receta estándar `MIXED_PRECISION` de NVIDIA ModelOpt: pesos NVFP4 E2M1 con `group_size=16` y optimización de escala por bloque de 7 puntos (escala FP8-E4M3 más `weight_scale_2` en F32), y activaciones calibradas sobre 233 secuencias empaquetadas de 2.048 tokens (477k tokens en total, mezclando WikiText-2, GSM8K, código y prompts de memory-worker y `/v1/decide`), cubriendo el 99,63% de los 10.240 expertos. La tabla PLE se cuantiza a FP8-E4M3 con escala escalar F32. Se preservan en BF16 nativo las proyecciones de atención QSA y GDN, los routers, los expertos compartidos, las hiperconexiones, `embed_tokens`, `lm_head`, todos los tensores `mtp.*` y la torre de visión completa. No se detallan en la información disponible los datos de preentrenamiento, el volumen de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y respuesta con modo de pensamiento configurable (etiquetas think, desactivables vía `enable_thinking`).
- Procesamiento multimodal imagen-texto (`image-text-to-text`).
- Soporte de memoria de agente: componentes `agent-memory`, `memory-worker` y `decision-index`.
- Enrutamiento de decisión de un solo token mediante la cabeza JEV y el endpoint `/v1/decide`.
- Decodificación especulativa NextN/MTP integrada para acelerar la inferencia.
- Salida de logprobs hasta 256 (`--max-logprobs 256`).
- Soporte de caché de prefijos (`--enable-prefix-caching`).
- Capacidades multilingües limitadas al inglés según la model card.

## Casos de uso

- Enrutamiento de decisiones en agentes: la cabeza JEV y el endpoint `/v1/decide` permiten clasificar en un solo token qué acción o herramienta debe ejecutar un agente, con paridad del 91,67% frente al modelo BF16 en las 48 pruebas de 264 slots.
- Memoria de agente estructurada: los componentes memory-worker generan JSON válido para almacenar y recuperar contexto entre sesiones, con higiene de canarios verificada (6/6 JSON válidos, 0 fugas).
- Asistentes conversacionales con contexto largo: la ventana de 65.536 tokens y la caché de prefijos permiten mantener conversaciones multi-turno extensas con documentos adjuntos.
- Análisis de documentos e imágenes: la torre de visión preservada bit a bit permite extraer información de capturas, formularios o gráficos dentro de un pipeline imagen-texto.
- Despliegue de alto rendimiento en Blackwell: con W4A4 NVFP4 y decodificación especulativa NextN, el modelo cabe en GPUs como RTX 5090 o DGX Spark para servir cargas interactivas con baja latencia.
- Generación de código y razonamiento en pipelines de CI/CD: la calibración incluye datos de código y GSM8K, y el soporte de vLLM/SGLang facilita integrarlo como servicio interno.
- Investigación en cuantización: sirve como referencia reproducible de receta ModelOpt NVFP4 sobre un MoE multimodal, con métricas de KLD y acuerdos top-k publicadas.

## Benchmarks y rendimiento

| Metrica | rivet-1-NVFP4 (W4A4) | Referencia BF16 |
|---|---|---|
| KLD media / mediana (8.160 tokens fijos) | 0,077466 / 0,025409 | oráculo |
| Acuerdo top-1 | 89,081% | — |
| Ref-top-1 dentro de top-5 | 99,412% | — |
| Paridad `/v1/decide` (264 slots) | 44/48 (91,67%) | — |
| KL de slot | 0,052512 | — |
| Masa en slot | 49,19% | — |
| Memory Worker JSON / canarios | 6/6 válidos, 0 fugas | 6/6, 0 fugas |
| Integridad torre de visión | 333/333 bit-exactos | idéntico |
| Capa MTP/NextN | BF16 preservado | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,86 GB en pesos NVFP4; se necesita al menos esa cifra más overhead de KV cache y activaciones, por lo que en la práctica conviene contar con 48-80 GB según longitud de contexto y lote.
- GPU recomendadas: NVIDIA Blackwell, es decir, B200, GB200/GB300, RTX 5090 y DGX Spark. La model card está específicamente construida para esta generación.
- Cabe en GPU consumer: sí, en RTX 5090 (32 GB) solo con contextos y lotes reducidos o técnicas adicionales; el tamaño de pesos supera la VRAM de una sola 5090, por lo que se requiere offload o múltiples GPUs.
- Opciones de despliegue: SGLang (con `--qsa-indexer-dtype fp8_e4m3`, backends FlashInfer y `--speculative-algorithm NEXTN`), vLLM (`--max-model-len 65536`, `--enable-prefix-caching`) y TensorRT-LLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| rivet-1-NVFP4 | 56,8B | 65.536 | W4A4 NVFP4 + FP8 PLE | Apache 2.0 | Solo Blackwell, multimodal, MTP |
| rivet-1 (BF16) | 56,8B | no disponible | BF16 | Apache 2.0 | Oráculo de referencia |
| rivet-1-GGUF | 56,8B | no disponible | IQ4_XS–Q8_0 | Apache 2.0 | Para llama.cpp, incluye mmproj y MTP |
| rivet-1-AWQ | 56,8B | no disponible | W4A16 | Apache 2.0 | Compatible con GPUs no Blackwell |
| rivet-1-MLX-4bit / 6bit | 56,8B | no disponible | 4/6 bits | Apache 2.0 | Apple Silicon |

No se dispone de comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés según la model card; el rendimiento en otros idiomas no está garantizado.
- Requiere hardware NVIDIA Blackwell; no funcionará en GPUs Ampere o Hopper sin recurrir a otras variantes (AWQ, GGUF).
- La cuantización introduce degradación medible: KLD media de 0,077466 y acuerdo top-1 del 89,081% frente al BF16, lo que puede afectar a tareas sensibles a la distribución de probabilidad.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan mitigaciones específicas.
- No se detallan sesgos conocidos en la información disponible.
- El uso comercial está permitido por la licencia Apache 2.0, pero conviene verificar las condiciones del modelo base y de los componentes de terceros.
- La paridad del endpoint `/v1/decide` es del 91,67%, no del 100%, por lo que enrutamientos críticos deberían validarse.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay evidencia de uso en producción.

## Enlaces

- [Hugging Face: philbert440/rivet-1-NVFP4](https://huggingface.co/philbert440/rivet-1-NVFP4)
- [Modelo base: philbert440/rivet-1](https://huggingface.co/philbert440/rivet-1)
- [GGUF: philbert440/rivet-1-GGUF](https://huggingface.co/philbert440/rivet-1-GGUF)
- [AWQ: philbert440/rivet-1-AWQ](https://huggingface.co/philbert440/rivet-1-AWQ)
- [MLX 4-bit: philbert440/rivet-1-MLX-4bit](https://huggingface.co/philbert440/rivet-1-MLX-4bit)
- [MLX 6-bit: philbert440/rivet-1-MLX-6bit](https://huggingface.co/philbert440/rivet-1-MLX-6bit)
- [Embedder complementario: philbert440/rh-embed-1](https://huggingface.co/philbert440/rh-embed-1)
- [Página del proyecto: rivethub.ai/rivet-1.html](https://rivethub.ai/rivet-1.html)
