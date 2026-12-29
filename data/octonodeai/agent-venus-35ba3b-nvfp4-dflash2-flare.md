# OctoNodeAI/Agent-Venus-35BA3B-NVFP4-DFlash2-FLARE

## Resumen

Agent-Venus-35BA3B-NVFP4-DFlash2-FLARE es un núcleo de motor nativo "Flare" firmado por OctoNodeAI, construido sobre NVIDIA HyperFlare v0.8.0, para el modelo multimodal `IteraCompute/Agent-Venus-35BA3B-NVFP4`. Empaqueta un modelo MoE de ~35B de parámetros totales con ~3B activos (herencia de `Qwen/Qwen4-35B-A3B`) en cuantizaciones NVFP4/MXFP8, optimizado específicamente para NVIDIA GB10 (SM121, DGX Spark, 128 GB de memoria unificada, TP1).

El objetivo es ofrecer el mayor rendimiento posible en una única tarjeta GB10 con decodificación especulativa por difusión de bloques paralela (DFlash-2, `block_size=8`) y cuantización online MXFP8. El autor declara 112,1 tok/s en C1 (código, pico 122,2) y 309,1 tok/s agregados en C6, además de soporte de contexto de 1.048.576 tokens con 6 sesiones concurrentes compartiendo caché KV.

Su relevancia radica en combinar una ventana de contexto de 1M, visión, control de razonamiento y cuantización FP4/FP8 en un formato desplegable en hardware de escritorio con endpoints compatibles con agentes. Es un artefacto muy reciente (creado el 29 de diciembre de 2026) y con nulas descargas registradas, por lo que debe tratarse como una integración experimental verificada por firma pero con poca evidencia externa.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (herencia Qwen4-35B-A3B), con decodificación especulativa DFlash-2 |
| Parámetros totales | No verificado (denominación 35BA3B; el autor advierte que el conteo de parámetros no está verificado) |
| Parámetros activos | ~3B según la denominación 35B-A3B (no verificado) |
| Longitud de contexto | 1.048.576 tokens (1M); 6 sessions × 1M con KV compartida FP8 |
| Tipos de cuantización | NVFP4 (pesos), MXFP8 online (scope all), draft-head quantization NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería hyperflare) |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un MoE multimodal de la familia Qwen4 con torre de visión; sobre él se construyen `inclusionAI/Agent-Venus-35BA3B` y su cuantización `IteraCompute/Agent-Venus-35BA3B-NVFP4`. Esta ficha introduce una conversión específica para NVIDIA HyperFlare con decodificación especulativa `RadixArk/Qwen4-35B-A3B-Dflash2` (block diffusion paralela, `block_size=8`), cuantización online MXFP8 con `--online-mxfp8-scope all` y cabezal de borrador en NVFP4.

Destaca una normalización offline "bit-exact FC1 scale equalization": los stacks 3D `FusedMoE` de `compressed-tensors` se convierten en tensores 2D por experto (93.547 tensores en 40 capas) igualando las escalas globales de `gate_proj` y `up_proj` ($g_{\text{shared}} = \min(g_{\text{gate}}, g_{\text{up}})$), con 0 underflows no nulos en 667.025.408 bloques FP8 E4M3, manteniendo los nibbles FP4 y `down_proj` bit-exactos. La tabla PLE FP8 de 20 GiB se descarga a SSD NVMe con prefetch lookahead, con latencia de decodificación equivalente a PLE en RAM (32,23 ms/rd frente a 32,30 ms/rd) y ~18 GiB liberados.

No se dispone en la información proporcionada de número de tokens de entrenamiento, composición del dataset ni detalles de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto multilingüe en inglés y chino.
- Entrada multimodal imagen-texto (`pipeline_tag: image-text-to-text`), con torre de visión retenida (hasta 4 imágenes concurrentes).
- Razonamiento configurable mediante `reasoning_effort` con valores `off`, `low`, `high` y `xhigh` (`medium` no es aceptado por la plantilla).
- Desactivación total de razonamiento mediante `chat_template_kwargs: {"enable_thinking": false}`.
- Contexto largo de hasta 1.048.576 tokens, adecuado para sesiones agénticas de 512K–1M.
- Capacidades de agente y código orientadas a decodificación de alta tasa con decodificación especulativa DFlash-2.
- Soporte de tool calling / function calling: no se detalla de forma explícita en la información proporcionada.
- No se mencionan capacidades de audio.

## Casos de uso

- Sesiones agénticas de larga duración: el contexto de 1M y la caché de prefijos en disco (`--prefix-cache-disk-limit 64G`) permiten mantener historiales extensos de herramientas y documentos sin eviction por bloques "oversize", algo validado en pruebas de 10 h+.
- Asistente de programación en escritorio: la decodificación especulativa DFlash-2 con cuantización NVFP4 alcanza 112,1 tok/s (pico 122,2) en código, suficiente para autocompletado y explicación de código interactivos en una única GB10.
- Servicio multi-usuario de bajo coste: 6 sesiones concurrentes de 1M cada una sobre una DGX Spark con 128 GB de memoria unificada, usando KV compartida FP8 de ~64 GiB.
- Análisis de documentos con imágenes: la torre de visión permite procesar hasta 4 imágenes concurrentes junto con texto largo, útil para extracción de información de facturas, capturas o informes.
- Pipelines de razonamiento con control de coste: `reasoning_effort` permite elegir entre `off`, `low`, `high` y `xhigh` según el presupuesto de latencia, desactivando el razonamiento en tareas simples.
- Despliegue aislado en DGX Spark / GB10: el servicio se ejecuta con `flare run` y endpoint HTTP local (`127.0.0.1:8006`), adecuado para entornos sin acceso a la nube o con requisitos de soberanía del dato.
- Prototipado de agentes multimodales: la combinación de visión, contexto de 1M y razonamiento configurable permite experimentar con agentes que leen documentación visual y la mantienen en memoria de trabajo.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son de decodificación en GB10 (TP1), no de evaluación de calidad (MMLU, HumanEval, GSM8K, etc.):

| Métrica | Valor |
|---|---|
| C1 Code (débito) | 112,09 tok/s (pico 122,20) |
| C6 Code (agregado) | 309,14 tok/s |
| C6 Math (agregado) | 277,56 tok/s |
| Mejora frente a MTP-7 | +59,4 % |
| Mejora frente a vLLM Nightly | +86,4 % |
| Latencia de decodificación con PLE en disco | 32,23 ms/rd (vs 32,30 ms/rd en RAM) |
| Concurrencia | 6 sesiones × 1M |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA GB10 (SM121, DGX Spark), 128 GB de memoria unificada, TP1. El artefacto está optimizado y firmado para esta plataforma; no se declara soporte para otras.
- Pesos en GPU: ~24,7 GiB, con PLE FP8 de 20 GiB descargada a SSD NVMe (`--embedding-table-storage disk --embedding-table-cache-size 2G`).
- Disco total: 42,55 GiB para el núcleo GB10; tamaño del repo en Hugging Face: 45,7 GB.
- Caché KV: ~64 GiB para 6 × 1M compartidas en FP8, con límite sugerido `--kv-cache-limit 6291456`.
- Caché de prefijos en disco: recomendado 64G o superior para sesiones de 512K–1M.
- Opciones de despliegue: motor `flake-inference >= 0.8.0` (comando `flare run`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Cabe en GPU de consumo: no disponible; el formato NVFP4/MXFP8 y la firma del núcleo están orientados a GB10/SM121.
- Rendimiento declarado: 112,1 tok/s (C1 código) y 309,1 tok/s agregados (C6), cubierto en la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-NVFP4-DFlash2-FLARE | 35B-A3B (denominación, no verificado) | 1M (6 concurrentes) | 112,1 tok/s C1; 309,1 tok/s C6 en GB10 | Apache 2.0 | Hugging Face, librería hyperflare |
| IteraCompute/Agent-Venus-35BA3B-NVFP4 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| inclusionAI/Agent-Venus-35BA3B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B-A3B (denominación) | No disponible | No disponible | No disponible | Hugging Face |

Los datos de rendimiento de los tres modelos de referencia no se han publicado en la información disponible; solo esta ficha proporciona tasas de tokens por segundo sobre GB10.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado: el propio autor indica que no se debe inferir el tamaño de los pesos ni la VRAM a partir de él. La denominación 35BA3B debe tratarse como indicativa.
- Repositorio muy reciente (creado el 29 de diciembre de 2026) y con 0 descargas y 0 likes registrados: escasa validación externa.
- Hardware muy específico: requiere NVIDIA GB10 (SM121); no es un formato portable a GPUs convencionales de consumo.
- La licencia Apache 2.0 no exime de cumplir las condiciones de las licencias del modelo base (`Qwen/Qwen4-35B-A3B`, `Agent-Venus-35BA3B`), cuyos términos no se detallan en la información proporcionada.
- El modelo generativo puede alucinar; con contexto de 1M es especialmente importante validar citas y datos externos en flujos de producción.
- Idiomas soportados limitados a inglés y chino; el castellano no figura como idioma declarado.
- Limitación de la plantilla de razonamiento: `reasoning_effort` no acepta `medium`; usar envío de `medium` provoca rechazo de la plantilla.
- Comportamiento de muestreo: la receta upstream `qwen4-35b-a3b` fuerza `temperature` al rango [0.7, 1.0], por lo que `temperature=0.0` se muestrea a 0.7; en tareas que requieran salidas deterministas hay que tenerlo en cuenta.
- La caché de prefijos con límite bajo (por ejemplo, 4G) provoca descartes de bloques "oversize" en sesiones muy largas; se recomienda 64G para uso agéntico.
- No se dispone de datos de sesgos conocidos, evaluación de seguridad ni composición del dataset de entrenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OctoNodeAI/Agent-Venus-35BA3B-NVFP4-DFlash2-FLARE
- Motor HyperFlare (NVIDIA): https://github.com/NVIDIA/hyperflare-inference
- Scripts de construcción y parche GB10: https://github.com/OctoNodeAI/agent-venus-35ba3b-hyperflare-gb10
- Cuantización base: https://huggingface.co/IteraCompute/Agent-Venus-35BA3B-NVFP4
- Modelo Agent-Venus: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo Qwen4 base: https://huggingface.co/Qwen/Qwen4-35B-A3B
