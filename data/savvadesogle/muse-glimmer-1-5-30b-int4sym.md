# savvadesogle/Muse-Glimmer-1.5-30B-INT4Sym

## Resumen

Muse-Glimmer-1.5-30B-INT4Sym es un checkpoint cuantizado a 4 bits del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario savvadesogle. La cuantización emplea el formato propietario `aila_int4sym`: INT4 simétrico con una escala `bfloat16` por grupo de 64 canales de entrada y sin puntos cero. No debe confundirse con la versión INT4 oficial de Meta, que usa QAT `fractional_q4`; este paquete requiere un loader compatible con `aila_int4sym`.

El modelo base es un transformer multimodal de 52 capas de lenguaje con atención híbrida: 39 capas de ventana deslizante de 2048 tokens y 13 capas globales NoPE, con un tamaño oculto de 6656 y 32 cabezas de atención (2 KV). El contexto máximo declarado es de 1.048.576 posiciones. La cuantización reduce el repo a 22,6 GB (21,04 GiB en 6 shards safetensors) manteniendo en BF16 el `lm_head`, los embeddings, el vision tower y las normas.

Su relevancia práctica es limitada pero específica: está pensado para el motor de inferencia Aila, basado en SYCL para Intel Arc (Xe-HPG/DG2), con soporte de pipeline parallelism entre dos GPUs. No es un checkpoint utilizable directamente con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención híbrida (sliding-window + global NoPE) |
| Parametros totales | 30B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | INT4 simétrico, group size 64, escalas BF16, sin zero-points (`aila_int4sym`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (heredada del modelo base; incluye `USAGE_POLICY.md`) |
| Formato de pesos | safetensors (6 shards, 21,04 GiB, 1.852 tensores) |

Detalles adicionales de configuración: `hidden_size` 6656, 32 attention heads, 2 KV heads, `head_dim` 128, vocabulario 202048, `final_logit_softcapping` 20, vision tower BF16 con `patch_size` 14, `rope_theta = 0` en las capas globales.

## Arquitectura y entrenamiento

El modelo base combina 52 capas de lenguaje con un esquema de atención mixto: 39 capas aplican ventana deslizante de 2048 tokens y 13 capas son globales sin RoPE (NoPE), lo que permite extender el contexto efectivo hasta 1.048.576 posiciones con un coste cuadrático contenido. El vocabulario es de 202.048 tokens y la salida aplica un softcapping de logits de 20. El componente de visión es un tower ViT con parches de 14 píxeles, adaptador y proyección, todo en BF16.

La cuantización `aila_int4sym` afecta a 416 módulos: `mlp.{gate,up,down}_proj` y `self_attn.{q,k,v,o,gate}_proj` en las 52 capas de lenguaje. Cada peso se empaqueta en `uint8` (dos valores INT4 por byte) con un tensor `.scales` en BF16 por cada grupo de 64 canales de entrada. Quedan sin cuantizar `lm_head`, `embed_tokens`, el vision tower, el adaptador, la proyección, normas y sesgos. El orden de empaquetado es `high_even_low_odd_plus8` y `mse_clip` está desactivado.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si el modelo base usó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (la model card menciona un modo de razonamiento con niveles `low`, `minimal`, `max`, `xhigh` gestionados por el template ATEM).
- Procesamiento de imagen y texto en el modelo base (pipeline `image-text-to-text`), aunque el backend Aila descrito es solo texto y libera los pesos de visión tras la carga.
- Capacidad de contexto muy largo (hasta 1.048.576 posiciones declaradas), útil para documentos extensos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible explícitamente; el modo de razonamiento configurable sugiere uso en tareas multi-paso.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Cuantización opcional adicional del `lm_head` a INT4Sym g64 mediante `AILA_MUSE_LM_HEAD_INT4SYM=1` (681,3 MiB).

## Casos de uso

- Inferencia local en hardware Intel Arc: el caso principal es desplegar el modelo en dos Intel Arc A770 (16 GB cada una) mediante pipeline parallelism con `--pp-devices 0,1 --pp-split 26,26`, aprovechando los kernels SYCL de Aila y Aurex.
- Procesamiento de documentos largos: el contexto de hasta 1.048.576 tokens permite analizar libros completos, expedientes o bases de código extensas en una sola pasada, con prefill por chunks de 16384 tokens.
- Razonamiento con esfuerzo configurable: el servidor Aila permite ajustar el nivel de razonamiento (`low`, `minimal`, `max`, `xhigh`) según la tarea, lo que resulta útil para alternar entre respuestas rápidas y análisis profundos.
- Asistente conversacional de una sola sesión: con `--sessions 1 --reuse-sessions 0` y `--decode-batch-size 1`, el modelo sirve como chatbot interactivo con contexto de 32768 tokens en el preset publicado.
- Investigación en cuantización INT4: el checkpoint sirve como referencia reproducible para evaluar el formato `aila_int4sym` (group 64, escalas BF16) frente a QAT `fractional_q4` de Meta.
- Integración en pipelines de prefill acelerado con oneDNN: las variantes `AILA_MUSE_ONEDNN_W4A8` y el repack in-place a `s4 format_tag::ba` permiten experimentar con combinaciones W4A8 para reducir latencia de prefill.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 21,04 GiB en 6 shards; el stack de 30B no cabe en una tarjeta de 16 GB según la propia model card, por lo que se recomienda repartir entre dos GPUs.
- GPU recomendadas: dos Intel Arc A770 (16 GB cada una) con pipeline parallelism `--pp-split 26,26`; el motor Aila está diseñado para Intel Arc Xe-HPG/DG2 vía SYCL y Level Zero (`level_zero:0,1`).
- Cabe en GPU consumer: sí, en el par de Arc A770 mencionado; no se documenta compatibilidad con NVIDIA ni AMD en la información disponible.
- Opciones de despliegue: Aila (fork `savvadesogle/Aila`, rama `feat/muse-glimmer-15-pp3200`) junto con Aurex (rama `feat/int4sym-kernels`) para los kernels INT4Sym. No es compatible con `transformers` (`AutoModelForImageTextToText` no dequantiza `aila_int4sym`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que el prefill usa chunks de 16384 tokens con micro-chunks automáticos (`<1024 -> 0`, `<=3072 -> 512`, `<6144 -> 768`, en otro caso `1024`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4Sym (este) | 30B | 1.048.576 | INT4 simétrico g64 (`aila_int4sym`) | apache-2.0 | Hugging Face, requiere Aila |
| meta-models/Muse-Glimmer-1.5-30B | 30B | 1.048.576 | BF16 | apache-2.0 | Hugging Face |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 30B | 1.048.576 | QAT `fractional_q4` | apache-2.0 | Hugging Face |

La diferencia clave entre las tres variantes es el formato de cuantización y el loader compatible: la versión de Meta usa `fractional_q4` (QAT) y este paquete usa `aila_int4sym`, por lo que no son intercambiables. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- El formato `aila_int4sym` no es un método de cuantización de `transformers`; cargarlo con `AutoModelForImageTextToText.from_pretrained` fallará al no poder dequantizar los pesos.
- El backend Muse-Glimmer de Aila es solo texto: libera los pesos de visión tras la carga y no sirve entradas de imagen o vídeo, pese a que el pipeline declarado sea `image-text-to-text`.
- `--lora` se rechaza en checkpoints `aila_int4sym`.
- El caché de prefijos por defecto cuelga peticiones repetidas (0 tokens hasta timeout); hay que pasar `--reuse-sessions 0`.
- El template de chat ATEM no tiene puerta `enable_thinking` y por defecto usa `xhigh` (fuerza 512); el servidor impone `low` (8) salvo override con `AILA_DEFAULT_REASONING_EFFORT`.
- Los idiomas soportados no están declarados, lo que impide garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- La licencia apache-2.0 se hereda del modelo base, pero se incluye un `USAGE_POLICY.md` cuyas restricciones concretas no se detallan en la información proporcionada.
- El recuento de parámetros (30B) procede del nombre del modelo y no está verificado; no debe inferirse VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-INT4Sym
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fork de Aila: https://github.com/savvadesogle/Aila/tree/feat/muse-glimmer-15-pp3200
- Fork de Aurex: https://github.com/savvadesogle/Aurex/tree/feat/int4sym-kernels
- Documentación de build y ejecución: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/README_BUILD_AND_RUN.en.md
- Documentación en ruso: https://github.com/savvadesogle/Aila/blob/feat/muse-glimmer-15-pp3200/docs/muse_glimmer/README_BUILD_AND_RUN.md
