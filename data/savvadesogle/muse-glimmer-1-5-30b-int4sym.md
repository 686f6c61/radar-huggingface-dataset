# savvadesogle/Muse-Glimmer-1.5-30B-INT4Sym

## Resumen

`Muse-Glimmer-1.5-30B-INT4Sym` es una cuantización a 4 bits en formato `aila_int4sym` del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario `savvadesogle`. El modelo base es un image-text-to-text de 30.000 millones de parámetros con 52 capas de lenguaje, torre de visión y una ventana de contexto máxima de 1.048.576 posiciones. Esta versión reduce los pesos de MLP y atención del bloque de lenguaje a INT4 empaquetado (dos valores por byte `uint8`) con escalas `bfloat16` por grupo de 64 canales de entrada.

La relevancia de esta ficha es doble: por un lado, permite ejecutar un modelo de 30B en hardware más modesto que la versión BF16, con un repositorio de 22,6 GB (21,04 GiB en 6 shards safetensors). Por otro, conviene advertir de que el formato `aila_int4sym` no se corresponde con el `fractional_q4` QAT de la versión INT4 oficial de Meta: hace falta un runtime específico que implemente la desquantización, porque `transformers` no lo soporta de forma nativa. No se han publicado números de evaluación de esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con ventana deslizante y capas globales NoPE; torre de visión con adapter y proyección |
| Parametros totales | 30B (según nomenclatura del modelo base; sin verificar de forma independiente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 (`max_position_embeddings`), ventana deslizante de 2.048 en 39 de las 52 capas de lenguaje |
| Tipos de cuantizacion | INT4 simétrico empaquetado (`aila_int4sym`), 4 bits, `group_size` 64, escalas `bfloat16`, sin zero-points, `mse_clip: false`, `mlp_only: false` |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 (heredada del modelo base, con `USAGE_POLICY.md` incluido) |
| Formato de pesos | safetensors (6 shards, `uint8` empaquetado + `.scales` en BF16); resto de tensores en BF16 |

Detalle de la configuración cuantizada:

| Campo | Valor |
|---|---|
| `quant_method` | `aila_int4sym` |
| Módulos cuantizados | 416 módulos: `mlp.{gate,up,down}_proj` y `self_attn.{q,k,v,o,gate}_proj` en las 52 capas de lenguaje |
| Módulos en BF16 | `lm_head`, `embed_tokens`, torre de visión, adapter, proyección, normas y sesgos |
| `pack_order` | `high_even_low_odd_plus8` |
| `skip_modules` | `lm_head`, `model.language_model.embed_tokens`, `model.vision_tower`, `model.vision_adapter`, `model.vision_projection` |
| Forma del modelo | 52 capas, hidden size 6656, 32 cabezas de atención, 2 KV, head_dim 128, vocabulario 202.048, `final_logit_softcapping` 20, `patch_size` 14 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida de atención: 39 de las 52 capas de lenguaje usan ventana deslizante de 2.048 tokens y 13 capas globales con RoPE desactivada (`rope_theta = 0`, es decir, NoPE). La dimensión oculta es 6656, con 32 cabezas de consulta y 2 cabezas KV (GQA), `head_dim` 128 y vocabulario de 202.048 tokens. Se aplica `final_logit_softcapping` de 20, un truco de estabilidad numérica en la salida. La parte multimodal reside en una torre de visión en BF16 con parches de 14 píxeles, un adapter y una proyección, todos ellos excluidos de la cuantización.

Sobre el entrenamiento del modelo base, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF o DPO: todo ello figura como no disponible. Lo que sí documenta esta publicación es el proceso de cuantización: se partió del checkpoint `meta-models/Muse-Glimmer-1.5-30B` (Apache-2.0), se aplicó cuantización simétrica a INT4 con grupos de 64 canales de entrada y escalas `bfloat16`, y se empaquetaron dos valores por byte `uint8` en 416 módulos de proyecciones lineales del bloque de lenguaje. La configuración registra que no se usó conjunto de calibración, `mse_clip: false` y `mlp_only: false`. No se publican métricas de calidad (accuracy, divergencia KL frente a BF16, throughput).

## Capacidades

- Generación de texto y comprensión de imágenes: el pipeline declarado es `image-text-to-text`, con torre de visión integrada para entrada visual.
- Conversación: la model card indica pipeline conversacional y los archivos de tokenizador y plantilla de chat (`chat_template.jinja`) son idénticos al modelo base.
- Contexto muy largo: hasta 1.048.576 posiciones, combinando ventana deslizante de 2.048 en la mayoría de capas con capas globales NoPE.
- Multimodalidad con resolución basada en parches: `patch_size` 14, con adapter y proyección a espacio de lenguaje.
- Control de estabilidad mediante softcapping de logits.
- No hay evidencia disponible sobre capacidades de tool calling, function calling o agentes: no disponible.
- No se declara lista de idiomas soportados: no disponible.

## Casos de uso

- Atención al cliente con historial largo: el modelo puede atender conversaciones multi-turno con documentos extensos de referencia gracias a su contexto de hasta 1M de posiciones y su ventana deslizante, útil para consultas sobre manuales o contratos.
- Búsqueda y resumen sobre documentos y capturas: al aceptar entrada de imagen y texto, sirve para extraer información de PDFs escaneados, facturas o recortes de pantalla en flujos de back office.
- Asistente multimodal en agentes de accesibilidad: descripción de imágenes al vuelo y respuesta en lenguaje natural, con coste de inferencia inferior al de la versión BF16.
- Prototipado en una sola GPU: con 21,04 GiB de pesos safetensors, permite probar un modelo de 30B multimodal en hardware con 24-48 GB de VRAM, sin necesidad de infraestructura de múltiples nodos.
- Análisis de documentos con contexto extendido: contratos de más de cien mil palabras o expedientes completos, aprovechando que las 13 capas globales NoPE atienden a toda la secuencia.
- Entrenamiento o ajuste fino ligero con LoRA sobre la versión cuantizada: los módulos lineales están cuantizados y los pesos base en BF16 quedan en `lm_head` y `embed_tokens`, de modo que se puede alinear el adaptador sobre la base reducida.
- Evaluación interna de formatos de cuantización: este pack sirve como referencia para comparar `aila_int4sym` frente al `fractional_q4` oficial de Meta en condiciones reales de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma explícitamente que no hay números de evaluación (accuracy, KL frente a BF16, throughput) publicados con este pack.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: los pesos del repositorio suman 21,04 GiB en safetensors; con caché KV y overhead de runtime, una tubería típica necesitaría del orden de 24-30 GB de VRAM. La estimación exacta no está publicada.
- GPU recomendadas: A100 40 GB, H100 80 GB o A6000/L40S 48 GB para inferencia cómoda; en 24 GB (RTX 4090) la carga completa es ajustada y dependerá de la longitud de contexto.
- ¿Cabe en GPU de consumo? Con 24 GB, sí en condiciones controladas (contexto corto, batch pequeño); con 16 GB, no de forma completa.
- Opciones de despliegue: el autor indica que `AutoModelForImageTextToText.from_pretrained` de `transformers` no desquantiza estos pesos y que hay que usar el runtime que implemente `aila_int4sym`. La model card deja un TODO sin enlace al loader, por lo que el soporte en vLLM, llama.cpp, Ollama o TGI no está documentado: no disponible.
- Latencia y throughput estimados: no disponible. Existen además `generation_config.json` y `processor_config.json` idénticos al base, lo que facilita el uso de los parámetros de generación de referencia una vez cargado el modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `savvadesogle/Muse-Glimmer-1.5-30B-INT4Sym` | 30B (sin verificar) | 1.048.576 | `aila_int4sym`, INT4 simétrico grupo 64 | Apache-2.0 | Publicado en HF, 0 descargas |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | 30B (sin verificar) | 1.048.576 | BF16 safetensors | Apache-2.0 | Modelo base oficial |
| `meta-models/Muse-Glimmer-1.5-30B-INT4` (oficial Meta) | 30B (sin verificar) | 1.048.576 | QAT `fractional_q4` | Apache-2.0 | Publicado en HF por Meta |

La diferencia clave entre esta versión y la INT4 oficial de Meta es el formato: `aila_int4sym` frente a `fractional_q4`. El primero no está integrado en `transformers`, lo que reduce la portabilidad pero puede interesar a pipelines propios de cuantización. La versión INT4Sym conserva en BF16 `lm_head`, `embed_tokens` y toda la rama de visión, a costa de mayor tamaño que una cuantización completa.

## Limitaciones y advertencias

- Compatibilidad: `quant_method: aila_int4sym` no es un método soportado por `transformers`; `AutoModelForImageTextToText.from_pretrained` no desquantiza los pesos. Sin el runtime adecuado el modelo es inutilizable.
- Sin métricas de calidad publicadas: no hay accuracy ni divergencia KL frente al BF16, por lo que no se puede cuantificar la pérdida de calidad de la cuantización.
- Cuantización sin calibración: la configuración registra que no hay dataset de calibración y que `mse_clip` es falso, lo que puede afectar la estabilidad en activaciones atípicas.
- Riesgo de alucinación: como todo modelo de lenguaje multimodal de 30B, puede inventar contenido sobre imágenes o documentos; no se proporcionan datos de evaluación que lo acoten.
- Idiomas no declarados: la model card no especifica la cobertura lingüística, por lo que no se garantiza un rendimiento sólido en castellano u otros idiomas.
- Licencia y política de uso: Apache-2.0 con `USAGE_POLICY.md` heredado del modelo base; conviene revisar la política de uso antes de desplegar en producción.
- Repositorio sin adopción: 0 descargas y 0 likes, publicado el 2026-12-27, sin validación de la comunidad.
- Sin verificación de parámetros: la información de Hugging Face indica que el recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/savvadesogle/Muse-Glimmer-1.5-30B-INT4Sym
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión INT4 oficial de Meta (referenciada en la model card): `meta-models/Muse-Glimmer-1.5-30B-INT4`
- No se encontraron otros enlaces (papers, blogs, repositorios ni demos) en la información disponible.
