# uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit

## Resumen
Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit es una cuantizacion de 3 bits en formato MLX de un checkpoint multimodal de 30.000 millones de parametros derivado de `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario uep1up. El modelo base ha sido sometido a un proceso de *abliteration* para eliminar mecanismos internos de rechazo, de forma que responde a solicitudes que el modelo original bloquea. Esta variante combina cuantizacion mixta `mixed_3_6` (3 bits base con capas clave a 6 bits) para el texto y 4 bits para la torre de vision, reduciendo el peso en disco a 14,55 GiB.

El proposito del autor es ofrecer una version bilingue (ingles y japones, con soporte adicional de chino) que funcione con vision e imagen en Macs Apple Silicon de 24 GB de memoria unificada mediante `mlx-vlm`. Segun las mediciones del propio autor, el pico de memoria unificada es de 15,06 GiB, lo que deja unos 9 GB libres en un Mac de 24 GB. El repositorio se publica bajo licencia Apache 2.0 y se distribuye en safetensors con metadatos propios de la libreria MLX.

No se dispone de informacion verificable sobre el numero de tokens de entrenamiento, la composicion del dataset ni la longitud de contexto del modelo base; los datos que se detallan a continuacion proceden de la model card del autor y deben tratarse como no verificados independientemente.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto-imagen; la model card no detalla la arquitectura interna) |
| Parametros totales | 30B (segun el identificador del modelo base; recuento no verificado por el autor) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits mixto (`mixed_3_6`: base 3 bits, `group_size=64`, con `embed_tokens`, `lm_head` y capas clave `v_proj`/`down_proj` a 6 bits; media de 4,190 bpw) + torre de vision en 4 bits (`group_size=64`) |
| Idiomas soportados | ingles y japones principales; etiqueta adicional `zh` (chino) en los tags del repositorio |
| Licencia | Apache 2.0 (con `USAGE_POLICY.md` heredado de Meta) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx` / `mlx-vlm`) |
| Peso en disco | 14,55 GiB (tamano del repo: 15,6 GB) |
| Pico de memoria unificada medido | 15,06 GiB en Apple Silicon |
| Pipeline | `image-text-to-text` |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna del modelo base (tipo de transformer, atencion, capas). Lo que si se detalla es el proceso de cuantizacion aplicado: una receta `mixed_3_6` sobre el checkpoint abliterado en BF16 `C01_pl_r2_t11x1.25`, con `group_size=64`, manteniendo `embed_tokens`, `lm_head` y determinadas proyecciones (`v_proj`, `down_proj`) en precision de 6 bits, y la torre de vision comprimida a 4 bits. El resultado son 4,190 bits por peso y una reduccion de aproximadamente 2,6 GiB frente a la version BF16.

El autor reporta que el proceso de abliteracion produce un registro de diagnostico (`stats.png`) con un valor de KL en la comprobacion de "harmless" de 0,0563, indicando un impacto medido sobre el comportamiento original. Se menciona soporte de modo de razonamiento (`xhigh`), pero no se aportan datos sobre el entrenamiento del modelo base (tokens, composicion del dataset, uso de RLHF o DPO) ni sobre innovaciones tecnicas del modelo original.

## Capacidades
- Generacion de texto y razonamiento en ingles y japones, con soporte adicional para chino segun los tags del repositorio.
- Comprension de imagenes y entrada multimodal (pipeline `image-text-to-text`): la torre de vision a 4 bits permite OCR de graficos; el autor reporta una prueba de lectura de graficos con `KL=0.056`.
- Modo de razonamiento (etiquetas think) con un ajuste `xhigh` que el autor ha verificado en matematicas (`3.960 yenes` como resultado de un problema), codigo Python (LIS O(n log n)) y prosa literaria en japones.
- Codigo Python: se cita una prueba de generacion de un algoritmo de subsecuencia creciente mas larga en O(n log n).
- Modo conversacional multilingue (chat japones, ingles y chino).
- Eliminacion de rechazos (abliteration): el autor reporta una tasa de rechazo de 0/40 (0,0 %) en una prueba de 40 prompts que cubre ingles y japones, en modo chat y modo think, y tambien en chino simplificado/tradicional segun la parte en chino de la model card.
- Decodificacion especulativa compatible con DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`) mediante `mlx-vlm` 0.8.5+, con aceleraciones reportadas de hasta 3,60x en codigo Python y 3,59x en matematicas en japones con `draft_block_size` de 12 o 16.
- No se documenta soporte explicito de *tool calling* ni de API de funciones en la model card; tampoco se documenta audio.

## Casos de uso
- Asistente personal local en Mac de 24 GB: el modelo ocupa 14,55 GiB en disco y un pico de 15,06 GiB en memoria unificada, por lo que puede ejecutarse junto a otras aplicaciones de escritorio y mantener el procesamiento en local sin enviar datos a la nube.
- OCR y analisis de graficos en japones e ingles: la torre de vision a 4 bits permite extraer datos de imagenes y graficos (el autor reporta una prueba de lectura de graficos con `KL=0.056`), util para extraer tablas de informes o capturas de datos.
- Generacion y revisión de codigo Python en un flujo local: el modelo produce algoritmos (por ejemplo, LIS en O(n log n)) y se puede acelerar con la decodificacion especulativa DFlash-2, lo que lo hace viable para iteraciones de codigo en un portatil.
- Razonamiento matematico paso a paso con modo de razonamiento (`xhigh`): util para resolver problemas con desglose de pasos verificables, como el calculo de precios en yenes que reporta el autor.
- Prosa creativa y traduccion literaria en japones e ingles: el autor cita pruebas de prosa literaria japonesa superadas; la cuantizacion de 3 bits mantiene la calidad segun sus mediciones, aunque no se aportan evaluaciones automaticas como BLEU o chrF.
- Investigacion sobre alineacion y seguridad: al ser una version "abliterada" con tasa de rechazo reportada de 0/40, resulta un objeto de estudio para investigar mecanismos de rechazo y efectos de la abliteracion en modelos bilingues. Su uso esta pensado por el autor para investigacion personal y evaluacion.
- Despliegue en arnes de evaluacion o generacion de datos sinteticos con peticiones que un modelo alineado rechazaria, siempre que se cumplan las condiciones de la licencia y el `USAGE_POLICY.md` heredado de Meta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las unicas cifras reportadas son comprobaciones cualitativas y mediciones internas del autor:

| Metrica | Valor reportado por el autor |
|---|---|
| KL en comprobacion "harmless" (abliteracion base) | 0,0563 |
| Tasa de rechazo en 40 prompts (EN/JA, chat/think) | 0/40 (0,0 %) |
| Tasa de rechazo en 40 prompts en chino (simplificado y tradicional) | 0/40 (0,0 %) |
| KL en OCR de graficos con vision a 4 bits | 0,056 |
| Pico de memoria unificada (Apple Silicon) | 15,06 GiB |
| Aceleracion con DFlash-2 (`draft_block_size=12`/`16`) | 3,60x en codigo Python; 3,59x en matematicas en japon con `xhigh` |

No hay comparativas con modelos de referencia. Cualquier comparacion numerica adicional no esta disponible.

## Requisitos de hardware
- Memoria unificada en Apple Silicon: 15,06 GiB de pico medido para inferencia con `mlx-vlm` 0.8.5, mas 1,59 GiB adicionales si se activa el borrador DFlash-2 para decodificacion especulativa. Recomendado para Macs de 24 GB (unos 9 GB libres) o superiores.
- GPU dedicadas: no se indican requisitos probados para esta variante MLX, que esta pensada para Apple Silicon. El autor recomienda para GPUs con 12, 16 o 24 GB de VRAM y para Macs de 16 y 32 GB la variante GGUF (`uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF`).
- No cabe en GPU consumidora convencional en esta forma MLX; para RTX de 8 a 16 GB el autor remite a la version GGUF o ExecuTorch.
- Opciones de despliegue: `mlx-vlm` (libreria `mlx`) con CLI `mlx_vlm.generate`; decodificacion especulativa con `mlx-vlm` 0.8.5+ y el drafter `meta-models/Muse-Glimmer-1.5-30B-assistant`; versiones alternativas de despliegue en ExecuTorch (`muse-inference`) y GGUF (llama.cpp) publicadas por el mismo autor.
- Latencia y throughput: el autor reporta hasta 94,6 tok/s en un M5 Max con la version ExecuTorch + DFlash-2; no se detalla el throughput de esta variante MLX sin mediciones adicionales.

## Comparativa con modelos similares
| Modelo | Parametros | Cuantizacion | Memoria/almacenamiento | Licencia | Idiomas | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit (esta ficha) | 30B | 3 bits mixto + vision 4 bits (4,190 bpw) | 14,55 GiB en disco; 15,06 GiB pico | Apache 2.0 | EN, JA, ZH | Hugging Face (`uep1up`) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit | 30B | `mixed_4_6` | No disponible | Apache 2.0 | EN, JA, ZH | Hugging Face (`uep1up`) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF | 30B | `IQ2_M` / `IQ3_M` con imatrix JA/EN | No disponible | Apache 2.0 | EN, JA, ZH | Hugging Face (`uep1up`) |
| Muse-Glimmer-1.5-30B-JA-EN-Abliterated (BF16) | 30B | BF16 | No disponible | Apache 2.0 | EN, JA, ZH | Hugging Face (`uep1up`) |
| Modelo base `meta-models/Muse-Glimmer-1.5-30B` | 30B | BF16 (sin abliterar) | No disponible | Apache 2.0 | No disponible | Hugging Face (`meta-models`) |

Las cifras de memoria de las variantes 4bit, GGUF y BF16 no figuran en la informacion proporcionada. No se dispone de benchmarks comparativos entre estas variantes.

## Limitaciones y advertencias
- La abliteracion puede degradar la alineacion: el modelo puede responder a solicitudes que el modelo base rechazaria, con el consiguiente riesgo de generar contenido peligroso o inapropiado. El autor declara que el uso es responsabilidad del usuario.
- La cuantizacion de 3 bits introduce degradacion frente al BF16; el autor reporta una linea de "colapso" en japones segun el nivel de cuantizacion (`lowbit_cliff_chart.png`), aunque la receta mixta intenta mitigarla. No hay evaluaciones cuantitativas de perplejidad o MMLU por debajo de 4 bits.
- Cualquier dato sobre el modelo base (contexto, tokens de entrenamiento, composicion de datos) no esta disponible y no se ha verificado; el modelo no debe emplearse en produccion critica sin una evaluacion independiente.
- El modelo no esta entrenado principalmente en espanol; su uso en castellano no esta validado y los idiomas declarados son ingles y japones (con tag adicional de chino).
- El repositorio esta orientado a Apple Silicon con MLX; en otros entornos hay que usar las variantes GGUF o ExecuTorch, con requisitos y calidad distintos.
- La licencia Apache 2.0 se hereda del modelo base, pero el autor remite al `USAGE_POLICY.md` de Meta incluido; conviene revisar las condiciones de uso comercial antes de desplegarlo en produccion.
- El *tool calling* y el soporte de agentes no estan documentados en la model card; no deben asumirse sin pruebas.
- La model card publica afirmaciones de descargas (mas de 100.000 en 5 dias en la coleccion) y resultados sin enlace a metodologia reproducible; deben tratarse como no verificadas.

## Enlaces
- Repositorio del modelo: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Coleccion Muse Glimmer 1.5 JA-EN Abliterated: https://huggingface.co/collections/uep1up/muse-glimmer-15-ja-en-abliterated
- Version ExecuTorch: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-ExecuTorch
- Version GGUF: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-GGUF
- Version MLX 4-bit: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated-MLX-4bit
- Version BF16: https://huggingface.co/uep1up/Muse-Glimmer-1.5-30B-JA-EN-Abliterated
