# tsolful/Qwen4-35B-A3B-INT4GPTQ-test

## Resumen
`tsolful/Qwen4-35B-A3B-INT4GPTQ-test` es una cuantización W4A8 GPTQ por experto del modelo Qwen/Qwen4-35B-A3B, un transformer MoE de 35B parámetros totales y 3B activos, complementado con 20B parámetros de embeddings n-gram (PLE) y una torre de visión. La publica el usuario tsolful y está empaquetada específicamente para ComfyUI mediante la extensión ComfyUI-INT8-Fast, con el objetivo de servir como text encoder y prompt enhancer dentro de flujos de generación de imagen y vídeo.

La cuantización reduce el peso de 105,8 GiB (bf16) a 41,4 GiB (39 % del tamaño original) manteniendo una perplejidad held-out de 7,069 frente a 6,989 en bf16 (+1,15 %). Los expertos enrutados se almacenan en W4A8 con codebook Lloyd-Max de 16 niveles y escalas fp8 por grupo de 16, mientras que las capas densas, atención lineal y expertos compartidos usan int8 ConvRot. La torre de visión, los routers y los embeddings de tokens permanecen en bf16.

El modelo es experimental: el loader de Qwen4 en ComfyUI es una implementación independiente nueva, ya que ComfyUI core todavía no soporta Qwen4. Es relevante ahora porque permite ejecutar un modelo MoE de 35B con visión en hardware de consumo con cuantización agresiva y calidad cercana a bf16 en la ruta de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (Gated DeltaNet), atención dispersa, hyper-connections, MTP head y torre de visión |
| Parametros totales | 35B (MoE) + 20B de embeddings n-gram (PLE) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 GPTQ (expertos), int8 ConvRot (capas densas, atención, expertos compartidos), W6A8 (lm_head), int8 (tabla n-gram), bf16 (torre de visión, routers, embeddings) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (41,4 GiB) con metadatos `comfy_quant` por capa |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas y 256 expertos por capa enrutados mediante un router, con 3B parámetros activos por token. Combina atención lineal Gated DeltaNet con atención dispersa, hyper-connections para las conexiones residuales, un MTP head (multi-token prediction) y una torre de visión que permite entrada image-text-to-text. Además, incorpora una tabla de embeddings n-gram (PLE) de 20B parámetros que se consulta por fila.

La cuantización se realizó con ComfyUI-INT8-Fast. Los expertos enrutados usan W4A8 con codebook Lloyd-Max de 16 niveles, escalas fp8 por grupo de 16 y rotación ConvRot de 256, calibrados con GPTQ por experto (cada experto resuelto contra el Hessian de los tokens que el router le envió realmente). Los ajustes de GPTQ son damp 0,01, act-order, Hessians en la base rotada por ConvRot, hasta 8192 tokens por capa densa y hasta 4096 por experto; los expertos con menos de 64 tokens de calibración se dejaron en RTN. Los datos de calibración fueron 124 textos por pasada (~140k tokens): 96 fragmentos de WikiText-103 (train), un corpus multidominio interno y 16 prompts de estilo imagen/vídeo e instrucciones, todos envueltos en la plantilla de chat.

## Capacidades
- Generación de texto y razonamiento dentro de un pipeline multimodal image-text-to-text.
- Descripción de imágenes y prompts: la torre de visión se mantiene en bf16, por lo que las imágenes se codifican sin pérdida de cuantización.
- Prompt enhancer para modelos de difusión: pensado como text encoder en ComfyUI.
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base (no documentadas en la model card de esta cuantización).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de pensamiento (etiquetas think): no disponible en la información proporcionada.

## Casos de uso
- Prompt enhancer en ComfyUI: el modelo actúa como text encoder de un modelo de difusión, ampliando y refinando prompts de texto; su perplejidad held-out de 7,069 frente a 6,989 en bf16 indica que la calidad de generación de texto es prácticamente equivalente.
- Descripción de imágenes para pipelines de generación: al recibir una imagen, la torre de visión en bf16 codifica la entrada y el LLM cuantizado genera una descripción o prompt que alimenta el siguiente nodo del grafo.
- Generación de prompts de vídeo: la model card incluye 16 prompts de estilo imagen/vídeo en la calibración, lo que indica que el modelo está pensado para generar y refinar prompts de vídeo en ComfyUI.
- Reducción de huella en hardware de consumo: con 41,4 GiB en lugar de 105,8 GiB, el modelo cabe en GPUs de 48 GB (A6000, L40S) y en configuraciones multi-GPU de consumo, permitiendo ejecutar un MoE de 35B con visión localmente.
- Evaluación de calidad de cuantización: el repo incluye `qwen4_35b_a3b_w4a8_gptq_quant_report.json` con error por capa y estadísticas GPTQ, útil como referencia para desarrolladores que comparen recetas de cuantización.
- Prototipado de agentes multimodales: aunque la model card no documenta tool calling, el modelo base Qwen4 puede usarse para razonamiento multi-paso en entornos de prueba antes de pasar a bf16 en producción.

## Benchmarks y rendimiento

Resultados end-to-end frente a bf16 en WikiText-103 held-out (validation split, 4 fragmentos de ~1,4k tokens, 5.569 tokens predichos, teacher-forced):

| Metrica | bf16 | W4A8 GPTQ |
|---|---|---|
| Perplejidad | 6,989 | 7,069 (+1,15 %) |
| KL(bf16 ‖ quant) por token | — | 0,051 nats |
| Acuerdo top-1 next-token | — | 90,5 % |
| Hidden state final vs bf16 | — | coseno 0,978, relL2 0,20 |

| Fragmento | Tokens | PPL bf16 | PPL W4A8 | KL | Top-1 |
|---|---|---|---|---|---|
| 1 | 1466 | 3,635 | 3,690 | 0,043 | 92,0 % |
| 2 | 1418 | 9,355 | 9,354 | 0,053 | 90,4 % |
| 3 | 1414 | 11,740 | 11,921 | 0,062 | 88,9 % |
| 4 | 1275 | 6,029 | 6,125 | 0,047 | 90,7 % |

Error de proxy de salida por capa (menor es mejor, bf16 = 0):

| Grupo | RTN | GPTQ | Reduccion |
|---|---|---|---|
| Capas densas (250) | 0,0067 | 0,0037 | −45,5 % |
| Expertos con GPTQ (17.504 de 20.480) | 0,0663 | 0,0373 | −43,8 % |
| Todos los expertos incl. 15 % RTN | 0,0663 | ≈ 0,042 | ≈ −37 % |

Error de peso (RMSE relativo vs bf16):

| Grupo | rel |
|---|---|
| Expertos W4A8 (GPTQ) | 0,089 – 0,094 |
| lm_head W6A8 | 0,021 |
| Capas densas int8 | 0,008 – 0,014 |
| Tabla n-gram int8 | 0,0065 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: ~41,4 GiB solo para los pesos en este formato; con overhead de activaciones y contexto se recomienda al menos 48 GB de VRAM.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), A100 (80 GB), H100 (80 GB). En GPUs de consumo, solo configuraciones multi-GPU (por ejemplo, 2× RTX 4090 de 24 GB con offload) o con descarga parcial a RAM.
- No cabe en una única GPU de consumo de 24 GB sin offload.
- Opciones de despliegue: ComfyUI con la extensión ComfyUI-INT8-Fast (loader de Qwen4 experimental). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-103 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tsolful/Qwen4-35B-A3B-INT4GPTQ-test | 35B MoE (3B activos) + 20B PLE | no disponible | 7,069 | apache-2.0 | Hugging Face (ComfyUI) |
| Qwen/Qwen4-35B-A3B (bf16) | 35B MoE (3B activos) + 20B PLE | no disponible | 6,989 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo modelo base | 35B MoE | no disponible | no disponible | apache-2.0 | no disponible |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias
- Estado experimental: el loader de Qwen4 en ComfyUI es una implementación nueva e independiente; ComfyUI core aún no soporta Qwen4. Los autores recomiendan tratar las salidas como calidad de vista previa y comparar con bf16 para cualquier uso importante.
- Como text encoder para modelos de difusión, el hidden state final diverge más que en generación de texto (coseno 0,978), por lo que conviene comparar imágenes generadas frente a bf16 antes de confiar en él.
- Las métricas de perplejidad y KL provienen de la ruta de codificación (pesos de-cuantizados, matmul en precisión completa); la generación real usa kernels de activación int8, que añaden un pequeño error de cuantización de activaciones.
- Con muestreo activado, aproximadamente 1 de cada 10 elecciones de token difiere de bf16, por lo que el texto diverge en respuestas largas aunque el contenido sea comparable.
- El 15 % de los expertos (los que el router eligió poco durante la calibración, sobre todo en capas profundas 36–39) se quedó en RTN, no en GPTQ.
- El MTP head se cuantizó con RTN porque no se ejecutó durante la calibración.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada.
- Idiomas soportados: no disponibles.
- Licencia apache-2.0: permite uso comercial, pero el estado experimental del loader y la ausencia de soporte en frameworks de producción son un caveat importante.
- Tamaño del repo: 44,4 GB, lo que exige almacenamiento y ancho de banda considerables.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tsolful/Qwen4-35B-A3B-INT4GPTQ-test
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio ComfyUI-INT8-Fast: https://github.com/tsolful/ComfyUI-INT8-Fast/tree/testing
- Paper GPTQ (arxiv:2210.17323): https://arxiv.org/abs/2210.17323
