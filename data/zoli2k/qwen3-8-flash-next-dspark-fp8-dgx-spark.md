# Zoli2k/Qwen3.8-Flash-Next-DSpark-FP8-DGX-Spark

## Resumen

Qwen3.8-Flash-Next-DSpark-FP8-DGX-Spark es un paquete de cuantizacion y optimizacion publicado por Zoli2k sobre el draft model `shadowpa0327/Qwen3.8-Flash-Next-DSpark`, derivado a su vez de la familia Qwen3.8. El artefacto principal son los pesos de un modelo borrador (draft model) cuantizados en FP8 por bloques de 128x128 (formato E4M3FN), acompanados de recetas de despliegue para `sparkrun`, mods de runtime para vLLM (`vllm-node-b12x`) y kernels Triton que implementan decodificacion especulativa de tipo DSpark con suffix-decoding en GPU.

El objetivo declarado es superar el cuello de botella de ancho de banda de memoria LPDDR5X de un NVIDIA DGX Spark (GB10, ~273 GB/s, 121 GiB de RAM unificada) al servir modelos Qwen3.8-Flash-Next-125B-A5B cuantizados en INT4-AutoRound junto a este borrador. El autor reporta una reduccion de la latencia por paso de decodificacion de 62,0 ms a 53,0-54,4 ms (~14%), ampliacion del ancho de especulacion de K=5 a K=7, liberacion de 6 GiB de RAM unificada y un rendimiento de 98-133 tok/s en flujo unico, con picos de 211-224 tok/s bajo concurrencia, manteniendo verificacion probabilistica sin perdida.

El modelo pesa 664.569.857 parametros segun los metadatos del Hub, con un repo de 0,9 GB y un unico `model.safetensors` de 870,5 MB. La licencia se declara como `other`, con avisos de Apache-2.0 y de pesos heredados del modelo base. Tiene 90 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 5 capas densas con atencion completa (Qwen3DSparkModel) como draft model para speculation; se ejecuta en una pasada paralela de 5 capas mas proyeccion Markov W2 (dspark_draft_topk=64) |
| Parametros totales | 664.569.857 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No fijada por el borrador; el pack se disena para contextos de 4K a 262K en el modelo objetivo, con un barrido de suffix-decoding sobre los ultimos 8.192 tokens |
| Tipos de cuantizacion | FP8 blockwise 128x128 E4M3FN en 21 proyecciones densas del backbone; qkv_proj, markov_head, confidence_head y pesos RMSNorm en BF16; KV cache FP8 |
| Idiomas soportados | no disponible |
| Licencia | other (avisos de Apache-2.0 y de pesos del modelo base) |
| Formato de pesos | safetensors (un unico archivo de 870,5 MB); config.json compatible con vLLM; scripts de cuantizacion en Python/NumPy |

## Arquitectura y entrenamiento

El modelo es un draft model de arquitectura Qwen3DSparkModel compuesto por 5 capas densas con atencion completa y un cabezal Markov (`markov_head`) mas un cabezal de confianza (`confidence_head`). En lugar del esquema secuencial es-basado en MTP de 5 pasos y top-10 en BF16 del modelo base (~3,05 GB por paso de trafico y ~5,03 GB residentes), este pack ejecuta una unica pasada paralela de 5 capas y una proyeccion Markov W2 con `dspark_draft_topk=64`, reduciendo el trafico por paso a ~224 KB frente a ~890 MB.

La cuantizacion FP8 por bloques de 128x128 (E4M3FN) cubre 21 proyecciones densas del backbone (`fc`, `layers.0..4.self_attn.o_proj`, `layers.0..4.mlp.{gate,up,down}_proj`), que pasan de 917,5 MB en BF16 a 458,9 MB en FP8 por bloques (2,00x de reduccion) con SQNR >= 31,54 dB y similitud coseno >= 0,99965 por tensor, ejecutando sobre `B12xFp8BlockScaledMMKernel` de Blackwell. Se preservan en BF16 `qkv_proj` (con prefijo `start_layer_id=48` en `model.layers.48..52.self_attn.qkv_proj`), `markov_head`, `confidence_head` y las normalizaciones RMSNorm para mantener la fidelidad del borrador.

El pack anade tres optimizaciones de runtime: KV cache FP8 con `TRITON_ATTN` y `block_size=4080` (que reporta 446K -> 837,7K tokens de KV y 3,20x de concurrencia a 262K), speculation adaptativa por tamano de batch (`[[1,2,7],[3,5,4],[6,12,3]]`, con 30/30 graficas CUDA completas) y una cascada Triton de SuffixDecoding en L2 (`VLLM_SUFFIX_CASCADE=1`) que escanea los ultimos 8.192 tokens en GPU y parchea `draft_logits` one-hot en coincidencias de sufijo (match_len >= 6 en prompt o salida, o >= 5 dentro de la salida generada), manteniendo la verificacion probabilistica sin perdida. Para la variante Orca se incluye una proyeccion Triton fusionada (`orca_triton.py`) que reduce el coste de 2,28 ms a 0,61 ms por paso.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva como modelo borrador para decodificacion especulativa en vLLM.
- Aceleracion de decodificacion en cargas de codigo, matematicas, JSON estructurado y edicion de archivos por agentes.
- Speculation adaptativa por tamano de batch: K=7 en batches de 1-2, K=4 en 3-5 y K=3 en 6-12.
- SuffixDecoding en GPU con coincidencia exacta de sufijos en prompt y salida generada, sin sincronizacion con CPU.
- Integracion con vLLM V2 mediante graficas CUDA completas (30/30 capturadas para objetivo y DSpark).
- Compatibilidad con KV cache FP8 en `b12x_qsa` y `TRITON_ATTN` sobre GB10 (SM121).
- Captura de estados ocultos auxiliares de `Qwen4Exp` mediante implementacion de `SupportsEagle3` / `EagleModelMixin` sobre `Qwen4ExpModel`, `Qwen4ExpForCausalLM` y `Qwen4ExpForConditionalGeneration`, con media de hyper-connections de 4 ramas antes de las capas (2, 13, 24, 35, 46).
- Soporte de variante base (`ORCA=0`) y variante Orca (`ORCA=1`) con kernel Triton fusionado.
- No incluye: vision, audio, tool calling propio ni modo thinking documentados para este draft model.

## Casos de uso

- Servicio de alta concurrencia en un DGX Spark: el pack ofrece speculation adaptativa (K=7/K=4/K=3) y KV cache FP8 con `block_size=4080`, lo que permite servir varios streams simultaneos sobre un unico GB10 con el objetivo INT4-AutoRound y alcanzar picos de 211-224 tok/s.
- Generacion de codigo en produccion sobre hardware de borde: el borrador acelera modelos de 125B-A5B en tareas de codigo a 98-133 tok/s en un solo stream, adecuado para asistentes locales en entornos sin GPU de datacenter.
- Edicion de archivos por agentes: la cascada de SuffixDecoding con coincidencia de sufijos (match_len >= 6) reduce pasos en bucles agenticos que reutilizan prefijos de prompt y fragmentos de salida previos.
- Salida de JSON estructurado: el autor reporta ganancias medidas especificamente en cargas de JSON estructurado, utiles para APIs internas que requieren respuestas parseables a baja latencia.
- Entornos con restricciones de memoria unificada: libera 6 GiB frente al MTP BF16 de serie y permite `28g` de KV cache FP8, facilitando contextos de hasta 262K en 121 GiB de RAM.
- Despliegue de modelos abliterated (Orca): los scripts y recetas Orca incluyen el kernel Triton fusionado que reduce el coste de la proyeccion de direccion de rechazo de 2,28 ms a 0,61 ms por paso.
- Evaluacion e investigacion de decodificacion especulativa: la reproducibilidad mediante `quantize_dspark_fp8.py` en Python/NumPy permite auditar la cuantizacion FP8 por bloques y medir SQNR y similitud coseno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K ni equivalentes) en la informacion disponible. Los unicos datos de rendimiento son de inferencia del pack:

| Metrica | Valor reportado |
|---|---|
| Latencia por paso de decodificacion | 53,0-54,4 ms (frente a 62,0 ms de partida, -14%) |
| Ancho de especulacion | K=7 a batch 1-2, K=4 a batch 3-5, K=3 a batch 6-12 |
| Throughput de un solo stream | 98-133 tok/s |
| Throughput pico en concurrencia | 211-224 tok/s |
| Trafico por paso del borrador | ~224 KB frente a ~890 MB del MTP BF16 secuencial |
| RAM unificada liberada | +6 GiB frente a MTP BF16 de serie |
| Tokens de KV reportados | 446K -> 837,7K con `block_size=4080` y KV FP8 |
| SQNR de cuantizacion | >= 31,54 dB |
| Similitud coseno por tensor | >= 0,99965 |
| Kernel Orca fusionado | 2,28 ms -> 0,61 ms por paso |

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GB10 (SM121), ~273 GB/s de ancho de banda y 121 GiB de RAM unificada; el pack asume arquitectura Blackwell por el uso de `B12xFp8BlockScaledMMKernel`.
- VRAM del borrador: 870,5 MB en safetensors FP8-block (frente a 1.329,4 MB del borrador BF16 original); el pack reporta ~5,03 GB residentes para el borrador BF16 de serie y reduce el tráfico de memoria de forma sustancial.
- Requisitos del modelo objetivo: el ejemplo del autor usa `azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound` en variante base u Orca, con KV cache `28g` FP8 y `block_size=4080`; no se especifica VRAM total minima para el objetivo en la informacion disponible.
- Cabe en GPU consumer: no disponible (el pack esta disenado para GB10, no se reportan pruebas en RTX 4090 u otras consumer GPU).
- Despliegue: vLLM (`vllm-node-b12x`) con graficas CUDA completas, mods de runtime `flashnext-int4-b12x-dspark` (base) y `flashnext-int4-b12x-orca-dspark` (Orca), recetas `sparkrun` en YAML y kernels Triton propios; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 53,0-54,4 ms por paso, 98-133 tok/s en un stream, 211-224 tok/s pico en concurrencia, 6 GiB de RAM unificada liberados y ~2x de capacidad de KV efectiva.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos en la informacion proporcionada. Comparacion cualitativa basada en los artefactos mencionados en la propia model card:

| Aspecto | Este modelo (FP8-block DSpark) | DSpark BF16 (`shadowpa0327/Qwen3.8-Flash-Next-DSpark`) | Qwen3.8-Flash-Next-125B-A5B-Orca-UltraMTP (base MTP INT4-g32) |
|---|---|---|---|
| Tipo | Draft model FP8-block | Draft model BF16 | Stack alternativo con MTP nativo y capa lateral INT4-g32 |
| Tamano de pesos | 870,5 MB | 1.329,4 MB | no disponible |
| Latencia de paso | 53,0-54,4 ms | 62,0 ms (referencia del autor) | no disponible |
| Ancho de especulacion | Hasta K=7 con escalado por batch | K=5 | no disponible |
| KV cache | FP8, `block_size=4080`, 837,7K tokens | no disponible | no disponible |
| Suffix-decoding | Si, cascada Triton en GPU | No documentado | No documentado |
| Licencia | other (avisos Apache-2.0) | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `other` con avisos separados de Apache-2.0 y de pesos del modelo base: antes de uso comercial es necesario revisar el archivo NOTICE y los terminos del modelo base `shadowpa0327/Qwen3.8-Flash-Next-DSpark` y de la familia Qwen3.8.
- Es un modelo borrador de 664 millones de parametros, no un generador autonomo: no debe usarse para generar respuestas por si solo ni para tareas fuera de la decodificacion especulativa.
- Requiere el modelo objetivo y los mods de vLLM especificos (`patch_b12x.py`, `Qwen4Exp` con `SupportsEagle3`); no es un paquete portable a vLLM de serie ni a otros motores.
- Las optimizaciones reportadas (rendimiento, latencia, ahorro de memoria) son cifras del autor y no han sido verificadas de forma independiente; no hay benchmarks publicados.
- Orientado a GB10/Blackwell (SM121): el uso de `B12xFp8BlockScaledMMKernel` y kernels Triton especificos implica que otros GPUs pueden no aplicar o no estar soportados.
- Riesgo de alucinacion, sesgos y calidad linguistica del borrador no evaluados en la informacion disponible; el modelo limita los idiomas soportados a "no disponibles".
- La cuantizacion FP8 afecta a 21 proyecciones densas; `qkv_proj`, cabezales y RMSNorm permanecen en BF16, por lo que el ahorro de memoria no es total.
- La cascada de SuffixDecoding parchea logits solo en coincidencias exactas de sufijo; su beneficio depende de que el prompt o la salida reutilicen fragmentos, y no aporta mejoras en texto novedoso.
- El paquete incluye codigo de runtime (`mods/`, `scripts/`) que se ejecuta junto a vLLM; conviene auditar los mods antes de desplegarlos en entornos compartidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zoli2k/Qwen3.8-Flash-Next-DSpark-FP8-DGX-Spark
- Modelo base (DSpark): https://huggingface.co/shadowpa0327/Qwen3.8-Flash-Next-DSpark
- Stack alternativo Orca UltraMTP mencionado: https://huggingface.co/Zoli2k/Qwen3.8-Flash-Next-125B-A5B-Orca-UltraMTP-DGX-Spark
- Modelo objetivo en las recetas: `azampatti/Qwen3.8-Flash-Next-125B-A5B-INT4-AutoRound` (no se incluye URL en la informacion proporcionada)
- Paper referenciado por el tag arXiv: https://arxiv.org/abs/2411.04975
- Repositorios y demos: no disponibles en la informacion proporcionada.
