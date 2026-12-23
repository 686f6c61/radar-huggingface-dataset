# scasella91/NemoChonk-Nano-95B-A7B-Preview-mlx-paged-mxfp4

## Resumen

NemoChonk-Nano-95B-A7B-Preview-mlx-paged-mxfp4 es un checkpoint preempaquetado del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un Mixture-of-Experts de 95,2B de parámetros totales con 6,7B activos por token, adaptado por el usuario scasella91 para el runtime `mlx-paged-moe` en Apple Silicon. Su propósito es permitir la ejecución local de un MoE de gran tamaño en un Mac con 24 GB de memoria unificada sin recuantizar los expertos enrutados a 2 bits, algo que sí ocurre en las aproximaciones basadas en GGUF de baja precisión.

El empaquetado conserva los 28 capas MoE y sus 512 expertos enrutados por capa en el formato nativo MXFP4 de Mistral, byte a byte, mientras que el tronco denso (atención, Gated DeltaProduct, expertos compartidos y normas) se empaqueta en MLX affine `q6`, con `embed_tokens` y `lm_head` en `q8` y routers/normas en BF16 nativo. Se trata de un checkpoint solo de texto: se omiten el codificador de visión y la cabeza MTP.

Es relevante porque demuestra una vía práctica para servir modelos MoE de casi 100B en hardware de consumo Apple con paginación por NVMe, manteniendo la fidelidad numérica de los expertos y ofreciendo un rendimiento medido en un M4 Pro de 24 GB. El formato de slabs paginados es propio de `mlx-paged-moe` y no carga directamente en `mlx-lm` estándar ni en `llama.cpp`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con tronco denso que incluye atención y Gated DeltaProduct |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados en MXFP4 nativo; tronco denso en MLX affine q6 (group_size=64); embed_tokens y lm_head en q8; routers y normas en BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or (50 idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (pesos); runtime mlx-paged-moe con licencia MIT |
| Formato de pesos | Slabs paginados `mlx_paged_moe_mxfp4_v1` (`slabs/layer_*.slab`) + `trunk.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95,2B de parámetros con 6,7B activos, con 28 capas MoE y 512 expertos enrutados por capa. El tronco denso combina capas de atención con Gated DeltaProduct, expertos compartidos y normas. El checkpoint empaquetado no modifica los pesos de los expertos: cada experto ocupa exactamente 3.342.336 bytes (204 páginas de 16 KiB de Apple Silicon, sin relleno), lo que facilita la paginación por NVMe y el mapeo directo a memoria.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La innovación técnica destacable de este checkpoint es el formato de slabs paginados con caché SLRU en memoria, que permite que un Mac de 24 GB mantenga en RAM una fracción de los expertos y pagine el resto desde SSD sin recuantizar. El runtime `mlx-paged-moe` escala automáticamente a cachés en memoria mayores en Macs de 32, 64 y 128 GB.

## Capacidades

- Generación de texto en 50 idiomas, incluidos español, inglés, francés, alemán, portugués, italiano, japonés, coreano, ruso, chino, árabe, hindi, tailandés y hebreo, entre otros.
- Razonamiento en modo extendido mediante etiquetas think, activable con la opción `--think` del runtime.
- Razonamiento matemático y resolución de problemas de varios pasos (se han medido 18/20 aciertos en GSM8K con límite de 384 tokens).
- Generación de código y tareas de lenguaje general (capacidades heredadas del modelo base; no se detallan en la información disponible).
- Servidor local compatible con la API de OpenAI mediante `mlx-paged-moe serve`, lo que facilita la integración con clientes existentes.
- Interfaz de chat en terminal mediante `mlx-paged-moe chat`.
- No incluye capacidades de visión ni de audio: el codificador de visión y la cabeza MTP se omiten en este empaquetado.

## Casos de uso

- Inferencia local en Mac de 24 GB: ejecutar un MoE de 95,2B en un M4 Pro con 24 GB de memoria unificada gracias a la paginación por NVMe, sin recuantizar los expertos a 2 bits y manteniendo la precisión nativa MXFP4.
- Asistente de razonamiento en escritorio: usar el modo `--think` para tareas de matemáticas y lógica multi-paso, con 18/20 aciertos medidos en GSM8K sobre 20 problemas.
- Servidor local compatible con OpenAI: desplegar `mlx-paged-moe serve` en `127.0.0.1:8000` para integrar el modelo en herramientas que ya hablan el protocolo OpenAI, como clientes de chat o pipelines de agentes.
- Procesamiento de prompts largos en local: con 300,5 tok/s de prefill a 16k tokens medidos en M4 Pro, es adecuado para resumir o analizar documentos extensos en un equipo de sobremesa.
- Evaluación e investigación de MoE en Apple Silicon: comparar el comportamiento de expertos en MXFP4 nativo frente a cuantizaciones GGUF de 2 bits en tareas de razonamiento, usando los artefactos de benchmark del repositorio.
- Generación multilingüe en local: atender consultas en cualquiera de los 50 idiomas soportados sin depender de servicios en la nube.
- Prototipado de pipelines de CI/CD con modelos grandes: validar prompts y flujos de agentes contra un modelo de 95B antes de desplegar en infraestructura GPU, aprovechando el servidor compatible con OpenAI.

## Benchmarks y rendimiento

Resultados medidos en un Apple M4 Pro de 24 GB (escritorio limpio, modo `--think`), según los artefactos del repositorio `mlx-paged-moe/results`:

| Carga de trabajo | mlx-paged-moe (expertos MXFP4 nativos) | llama.cpp --cpu-moe (GGUF UD-IQ2_XXS 2 bits) |
|---|---|---|
| Prefill / decode con prompt de 4k | 214,2 tok/s (19,0 s) · 8,12 tok/s | 17,7 tok/s (3,8 min) · 6,39 tok/s |
| Prefill / decode con prompt de 8k | 260,2 tok/s (31,3 s) · 6,60 tok/s | 18,0 tok/s (7,5 min) · 7,80 tok/s |
| Prefill / decode con prompt de 16k | 300,5 tok/s (54,4 s) · 7,44 tok/s | no disponible |
| 20 problemas GSM8K | 18/20 (2 alcanzaron el límite de 384 tokens) | 18/20 (5 alcanzaron el límite de 384 tokens) |
| GSM8K tokens totales / tiempo de decode | 3.077 tokens / 521,2 s (1,67× menos tiempo) | 5.502 tokens / 870,3 s |
| Huella en disco | 48,84 GiB de pesos (48,88 GiB total) | 24,92 GiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) del modelo base en la información disponible.

## Requisitos de hardware

- Memoria unificada: Mac con Apple Silicon y 24 GB o más; verificado en un M4 Pro de 24 GB. Los Macs de 32, 64 y 128 GB escalan automáticamente a cachés SLRU en memoria mayores.
- Los Macs de 16 GB requieren un ajuste manual de `--slots` y no han sido verificados en benchmark.
- Espacio en disco: aproximadamente 49 GiB libres en SSD para la descarga directa con `hf download`, sin paso de reempaquetado.
- GPU recomendadas: Apple Silicon (M4 Pro verificado); no aplica a GPUs NVIDIA o AMD, ya que el formato de slabs paginados y el runtime son específicos de MLX.
- Despliegue: exclusivamente mediante `mlx-paged-moe` (chat en terminal o servidor compatible con OpenAI); no carga en `mlx-lm` estándar ni en `llama.cpp`.
- Rendimiento medido: prefill de 214,2 a 300,5 tok/s según longitud de prompt (4k a 16k) y decode de 6,60 a 8,12 tok/s en M4 Pro de 24 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-mlx-paged-mxfp4 | 95,2B totales / 6,7B activos | no disponible | 214-300 tok/s prefill, 6,6-8,1 tok/s decode en M4 Pro 24 GB | mistral-5-ecosystem-open-weight-license | Hugging Face, runtime mlx-paged-moe |
| NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B totales / 6,7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (mistralai) |
| Mismo modelo en llama.cpp --cpu-moe (UD-IQ2_XXS) | 95,2B totales / 6,7B activos (2 bits) | no disponible | 17,7-18,0 tok/s prefill, 6,39-7,80 tok/s decode en M4 Pro 24 GB | según GGUF derivado | llama.cpp |

La ventaja principal del empaquetado paginado es el prefill (hasta 12× más rápido a 4k) y una menor huella de tiempo en GSM8K, a costa de ocupar el doble de disco (48,88 GiB frente a 24,92 GiB).

## Limitaciones y advertencias

- El formato de slabs paginados es propio de `mlx-paged-moe`; no es compatible con `mlx-lm` estándar, `llama.cpp`, vLLM ni TGI.
- Solo texto: no incluye codificador de visión ni cabeza MTP, por lo que no admite entradas multimodales.
- Requiere aproximadamente 49 GiB de SSD libre, el doble que una cuantización GGUF de 2 bits.
- El decode en M4 Pro de 24 GB se sitúa entre 6,60 y 8,12 tok/s, inferior al de modelos densos pequeños; en prompts de 8k, llama.cpp con 2 bits alcanza un decode ligeramente superior (7,80 frente a 6,60 tok/s).
- Los Macs de 16 GB no están verificados y necesitan ajuste manual de `--slots`.
- Los pesos están sujetos a la Mistral 5 Ecosystem Open-Weight License; es necesario revisar sus términos antes de uso comercial.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible; son heredados del modelo base.
- La longitud de contexto no está indicada en la información disponible.
- El checkpoint fue creado y actualizado en diciembre de 2026 y tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su adopción y validación comunitaria son limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/scasella91/NemoChonk-Nano-95B-A7B-Preview-mlx-paged-mxfp4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime mlx-paged-moe: https://github.com/scasella/mlx-paged-moe
- Resultados de benchmark: https://github.com/scasella/mlx-paged-moe/tree/main/results
- Licencia: LICENSE.md en el repositorio de Hugging Face
