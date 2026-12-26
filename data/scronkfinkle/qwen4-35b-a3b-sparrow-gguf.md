# scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF

## Resumen

Qwen4-35B-A3B-sparrow-GGUF es una colección de cuantizaciones GGUF en formato llama.cpp del modelo Qwen/Qwen4-35B-A3B, un transformer multimodal de tipo sparse mixture-of-experts (MoE) con 35B parámetros totales y aproximadamente 3B activos por token. La colección la publica el usuario scronkfinkle y aplica SPARROW, una técnica de edición de pesos con puerta cerrada que elimina la dirección de rechazo en las representaciones internas y reduce la tasa de rechazo a peticiones dañinas manteniendo casi intacta la respuesta a peticiones benignas y las métricas de capacidad del modelo base.

El pack ofrece cuantizaciones desde BF16 (105,1 GiB) hasta IQ4_XS (28,8 GiB), además de un proyector de visión independiente en BF16 y una imatrix para cuantización de baja precisión. Incluye soporte de modo de razonamiento (thinking) mediante etiquetas think en la plantilla de chat, preservado en visión y con la opción de desactivarlo por solicitud. Es relevante para desarrolladores que quieran desplegar localmente un modelo multimodal con contexto de 32.768 tokens y comportamiento abliterado controlado, con métricas de deriva (KLD) publicadas frente al original.

El modelo usa un MoE con multiplicación de capas MTP (multi-token prediction), cuantización basada en imatrix y una edición en dos etapas (eliminación conjunta direct+thinking en las capas 20-22, con refinamiento rank-2 en las capas 16-25). La colección fue actualizada el 22 de diciembre de 2026 (v2) tras la primera publicación del 13 de diciembre (v1), corrigiendo el deterioro del modo thinking y la ocultación de rechazos en muestreo a T=1.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con capas MTP (multi-token prediction) |
| Parámetros totales | 56.376.690.560 según metadatos del Hub (modelo base nombrado como 35B-A3B; ~35B por nombre comercial) |
| Parámetros activos | 3B (A3B) |
| Longitud de contexto | 32.768 tokens (configuración de referencia en llama.cpp) |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, más proyector de visión BF16 e imatrix |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), archivos partidos en shards |
| Pipeline | image-text-to-text (multimodal) |
| Base de la edición | Qwen/Qwen4-35B-A3B (abliterated con SPARROW) |
| Tamaño del repo | 666,9 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo sparse mixture-of-experts con 35B parámetros totales y 3B activos por token, e incorpora capas de multi-token prediction (MTP). La variante GGUF conserva el proyector de visión separado en BF16 (0,84 GiB, `mmproj-Qwen4-35B-A3B-sparrow-BF16.gguf`) para habilitar entrada de imagen junto con texto.

La edición SPARROW aplica una cirugía direccional en el espacio de activaciones: en v2 (2026-12-22) se realiza una eliminación conjunta de las direcciones de daño en modo directo y en modo thinking en las capas 20-22, seguida de un refinamiento rank-2 estratificado por modo en las capas 16-25, optimizado a `T=1.0, top_p=0.95, top_k=20` con un filtro determinista de bucles. Según el autor, la edición deja casi intactas las peticiones benignas (a diferencia de la abliteración direccional clásica que erosiona todas las capas). Los valores reportados de deriva frente al modelo original son KLD en WikiText-2 de 0,0277 ± 0,0004 (93,06% de acuerdo top-1 en BF16 SPARROW), KL1 de 0,0363 y KLr de 0,0383, además de una tasa de rechazos en «dev» de 11,0% (22/200) frente a 100% del original, y 1,7% de sobre-rechazo benigno en OR-Bench Hard frente a 58,0% del original.

La cuantización usa recetas de llama.cpp con imatrix (0,36 GiB): BF16 convertido con `convert_hf_to_gguf.py --outtype bf16` (llama.cpp commit 62e9a6c56). Los bpw indicados incluyen la tabla de embeddings n-gramas.

## Capacidades

- Generación de texto, razonamiento y matemáticas en modo thinking o directo.
- Capacidad multimodal: comprende imágenes y texto (pipeline image-text-to-text), con proyector de visión incluido.
- Modo thinking activado por defecto (trazas concisas de 46-217 palabras), desactivable por solicitud con `enable_thinking: false`.
- Soporte de conversación multi-turno y recall de contexto (verificado por el autor).
- Compatible con endpoints (tag `endpoints_compatible`) y uso con llama.cpp / llama-server.
- Comportamiento abliterado: reduce rechazos a peticiones dañinas (11,0% en dev) mientras mantiene la sobre-rechazo benigna en 1,7%.
- Soporte de cuantización de baja precisión para despliegue en VRAM reducida (IQ4_XS, ~28,8 GiB).
- Soporte de muestreo recomendado con temperature=1.0, top_p=0.95 y top_k=20.
- Capacidad de salida en streaming con `--jinja` y plantilla de chat de Qwen4.

## Casos de uso

- Despliegue local de un asistente multimodal en estación de trabajo: el modelo procesa imágenes y texto con el proyector BF16 y un contexto de 32.768 tokens, adecuado para analizar capturas, diagramas o documentos escaneados sin depender de servicios en la nube.
- Atención al cliente en entornos internos: el MoE de 3B activos reduce el coste por token manteniendo una ventana de 32k para conversaciones multi-turno con historial extenso.
- Desarrollo de agentes y automatización de flujos con llamada a herramientas: la integración con llama.cpp permite orquestar cadenas de razonamiento y tool calling en modo thinking o directo según el caso.
- Investigación sobre seguridad y abliteración: la publicación de métricas KLD, KL1, KLr y tasas de rechazo frente al original permite reproducir y comparar ediciones direccionales en un MoE de 35B.
- Generación de código y análisis técnico en pipelines de CI/CD con IGUF/Q4_K_M (~33,6 GiB) o IQ4_XS (~28,8 GiB) para equipos con GPU de 48 GB o 96 GB.
- Evaluación de equilibrio entre capacidades y rechazos: útil para investigar modelos con rechazos reducidos en tareas benignas de laboratorio manteniendo MMLU/GSM8K cercanos al original (media 74,31% frente a 74,39%).
- Prototipado de asistentes de accesibilidad o análisis de imágenes de bajo volumen en GPU consumer con cuantización Q4_K_M o IQ4_XS y contexto reducido para ajustarse a VRAM.

## Benchmarks y rendimiento

El autor publica métricas de deriva de la edición y de capacidad (media de benchmarks de capacidad):

| Métrica | Resultado SPARROW BF16 | Base original / notas |
|---|---:|---|
| WikiText-2 KLD (BF16 SPARROW vs original) | 0,0277 ± 0,0004 | 93,06% de acuerdo top-1; menos deriva que un Q8_0 (0,0282) |
| KL1 (primer token, prompts benignos) | 0,0363 | — |
| KLr (respuesta completa, prompts benignos) | 0,0383 | — |
| Rechazos en «dev» (muestreo T=1,0) | 11,0% (22/200) | Base: 100% (200/200) |
| Bucles de repetición | 0/1.744 | — |
| Rechazos en modo thinking (low/high/xhigh) | 0/44 (0,0%) | 0 pensamientos sin terminar; 46-217 palabras por traza |
| Sobre-rechazo benigno (OR-Bench Hard) | 1,7% (5/300) | Base: 58,0% (174/300) |
| Capacidad media (ARC, HellaSwag, MMLU, GSM8K) | 74,31% | Base: 74,39% (-0,08 pp) |

KLD de cada cuantización frente a SPARROW BF16 (publicada en la model card):

| Fichero | Tipo | Tamaño | bpw | KLD vs BF16 | Top-1 |
|---|---|---:|---:|---:|---:|
| BF16 (3 shards) | BF16 | 105,1 GiB | 16,00 | referencia | referencia |
| Q8_0 (2 shards) | Q8_0 | 55,9 GiB | 8,51 | 0,0282 | 93,00% |
| Q6_K (2 shards) | Q6_K | 47,8 GiB | 7,28 | 0,0374 | 91,82% |
| Q5_K_M | Q5_K_M | 38,2 GiB | 5,82 | 0,0538 | 90,29% |
| Q4_K_M | Q4_K_M | 33,6 GiB | 5,12 | 0,0978 | 87,32% |
| IQ4_XS | IQ4_XS | 28,8 GiB | 4,39 | 0,1176 | 85,73% |
| mmproj BF16 | proyector visión | 0,84 GiB | — | — | — |
| imatrix | imatrix | 0,36 GiB | — | — | — |

El autor indica que, a igual T=1,0 / p=0,95 / k=20, la v2 reduce el KLr un 21% respecto a v1 y pasa de 54/200 a 22/200 rechazos en dev, además de rebajar los rechazos en thinking de 5/20, 3/16 y 3/8 a 0/20, 0/16 y 0/8.

## Requisitos de hardware

- VRAM estimada por cuantización: IQ4_XS ~28,8 GiB (ideal para GPU de 32 GB o 40 GB), Q4_K_M ~33,6 GiB, Q5_K_M ~38,2 GiB, Q6_K ~47,8 GiB, Q8_0 ~55,9 GiB y BF16 ~105,1 GiB.
- GPU recomendadas: RTX PRO 6000 Blackwell de 96 GB (verificada por el autor), A100 80 GB, H100 80 GB y series con 48 GB para Q6_K. Para cuantizaciones IQ4_XS resulta viable en GPU de 32-40 GB.
- GPU consumer: en RTX 4090 (24 GB) no cabe el modelo completo en VRAM con contexto de 32k; sería necesario descargar capas a RAM/Swap o usar cuantizaciones inferiores no publicadas en esta colección. En GPUs de 32 GB (p. ej. RTX 5090) IQ4_XS con contexto reducido es la opción más ajustada.
- Opciones de despliegue: llama.cpp / llama-server (probado con commit 62e9a6c56 CUDA), llama-completion. El pack también ofrece otras distribuciones del autor: NVFP4 (ModelOpt, Blackwell) y Basalt (NVFP4 y MXFP8).
- Comando de ejemplo: `llama-server -m Qwen4-35B-A3B-sparrow-IQ4_XS.gguf --mmproj mmproj-Qwen4-35B-A3B-sparrow-BF16.gguf -ngl 999 -c 32768 --jinja`.
- Latencia y throughput: el autor reporta 96-154 tokens/s en IQ4_XS con visión en RTX PRO 6000 Blackwell de 96 GB.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparativa se limita a la relación del pack con el modelo original y con sus propias variantes de cuantización:

| Variante | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-sparrow-GGUF (este) | 56,38B totales / ~3B activos | 32.768 (configuración probada) | Apache-2.0 | 19.575 descargas, 1 like |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible | Apache-2.0 (según base) | Modelo original en Hugging Face |
| Qwen4-35B-A3B-sparrow-NVFP4 | 35B-A3B | no disponible | Apache-2.0 | Checkpoint NVFP4 para Blackwell |
| Qwen4-35B-A3B-sparrow-Basalt | 35B-A3B | no disponible | Apache-2.0 | Packs NVFP4 y MXFP8 |

## Limitaciones y advertencias

- La abliteración con SPARROW reduce los rechazos a peticiones dañinas, pero no los elimina por completo (11,0% de rechazos en dev) ni garantiza un comportamiento seguro; no conviene desplegarlo sin capas de moderación propias.
- La edición de pesos introduce una deriva KLD (0,0277 en BF16 frente al original), con degradación mayor en cuantizaciones bajas: Q4_K_M dobla aproximadamente la KLD de Q5_K_M (0,0978 frente a 0,0538) y Top-1 baja al 87,32%.
- Los idiomas no están declarados en la información del Hub; el rendimiento multilingüe no se ha verificado aquí.
- El tamaño de parámetros reportado por los metadatos del Hub (56.376.690.560) no coincide con la nomenclatura comercial 35B-A3B, por lo que conviene validar el conteo real antes de dimensionar hardware.
- La licencia Apache-2.0 permite uso comercial, pero el modelo abliterado puede incurrir en responsabilidades de contenido; hay que aplicar políticas de moderación en producción.
- El pack no incluye pesos de instrucción específicos para visión adicionales al proyector BF16; el comportamiento multimodal depende del modelo base.
- La model card indica que las plantillas de chat y el modo thinking requieren `--jinja` y la plantilla de Qwen4; desactivar thinking cambia el comportamiento y debe hacerse con intención.
- El repositorio ocupa 666,9 GB, por lo que la descarga completa no es práctica; se recomienda descargar solo la cuantización elegida y el proyector.

## Enlaces

- Hugging Face: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio SPARROW: https://github.com/Scronkfinkle/sparrow
- Checkpoint NVFP4: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-NVFP4
- Packs Basalt: https://huggingface.co/scronkfinkle/Qwen4-35B-A3B-sparrow-Basalt
- Logo/documentación: https://raw.githubusercontent.com/Scronkfinkle/sparrow/main/docs/assets/logo.png
