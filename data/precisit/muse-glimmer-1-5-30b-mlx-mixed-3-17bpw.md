# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw es una cuantizacion de precision mixta del modelo multimodal meta-models/Muse-Glimmer-1.5-30B (29,78B parametros densos en BF16, contexto de 1M tokens y encoder de vision ViT-G/14 de 50 capas), realizada por el usuario precisit para Apple Silicon usando la libreria MLX. El objetivo es permitir la ejecucion de un modelo de 30B con capacidades de razonamiento, tool calling y vision en equipos con 16 GB de memoria unificada, como un MacBook Air, algo inviable con los pesos originales en BF16.

La cuantizacion emplea la tecnica SegKGB v2.5, que combina escalado de canales AWQ absorbido sin sobrecoste, calibracion por token Winsorized-VJP en cuatro ejes y precision mixta guiada por sensibilidad con cuantizacion afin hibrida y MXFP4. El resultado ocupa 11,00 GiB en disco con una media de 3,17 bits por peso (3,08 bpw en el modelo de lenguaje) y mantiene el pipeline image-text-to-text.

Su relevancia actual radica en que demuestra que un modelo denso de casi 30B con ventana de 1M tokens y torre de vision puede servir sesiones agenticas de codigo de 64K de contexto en hardware de consumo Apple con 0 OOM y 0 swap, usando tecnicas complementarias como omitir la torre de vision (--no-vision) y una cache de prompt en SSD (APC). El repositorio tiene 130 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo de lenguaje + encoder de vision ViT-G/14 de 50 capas), segun la model card del modelo base |
| Parametros totales | 29,78B (modelo base en BF16); el recuento de parametros del repo cuantizado no esta verificado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 1M tokens en el modelo base; la receta verificada en 16 GB Mac limita a 64K tokens |
| Tipos de cuantizacion | Precision mixta 3,17 bpw total (3,08 bpw LM), "4-bit" en tags, afin hibrida + MXFP4, AWQ, etiqueta mxfp4 |
| Idiomas soportados | Ingles y multilingue (segun tags de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria mlx / mlx-vlm) |
| Tamano en disco | 11,00 GiB (repo: 11,8 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (BF16) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78B parametros en BF16 con encoder de vision ViT-G/14 de 50 capas, ventana de contexto de 1M tokens y capacidades multimodales image-text-to-text. La model card no proporciona detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF o DPO; esos datos estan marcados como no disponibles.

La innovacion destacable de esta version es el proceso de cuantizacion SegKGB v2.5 aplicado sobre Apple Silicon MLX: escalado de canales AWQ absorbido de forma que no anade sobrecoste computacional, calibracion por token con Winsorized-VJP en cuatro ejes, y asignacion de bits guiada por sensibilidad que combina cuantizacion afin hibrida con bloques MXFP4. La model card tambien documenta una receta de despliegue con cache de prompt en SSD (APC) de 52/52 capas y decodificacion especulativa DFlash-2 mediante un drafter complementario de 1,59 GiB (precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit). No se indica si el modelo base recibio entrenamiento de refuerzo ni el regimen de alineamiento.

## Capacidades

- Generacion de texto conversacional y razonamiento (tags reasoning en la model card).
- Capacidad multimodal image-text-to-text mediante encoder ViT-G/14 de 50 capas, desactivable con --no-vision.
- Tool calling y function calling (tag tool-calling).
- Uso en agentes con razonamiento multi-paso: la receta verificada soporta 76 turnos autonomos consecutivos hasta 51,1K tokens de prompt.
- Contexto largo de 1M tokens en el modelo base; 64K tokens verificados en la configuracion de 16 GB con KV cache Q8.
- Soporte multilingue segun los tags de la model card (el ingles es el idioma principal documentado).
- Decodificacion especulativa DFlash-2 opcional con drafter companion (draft-block-size 8 en M4/M5 base, 16 en M6 o Pro/Max).

## Casos de uso

- Agentes de codigo locales en MacBook Air de 16 GB: con --no-vision, KV Q8 y APC en SSD, la receta verificada ejecuta sesiones de agente con OpenCode/Claude Code de hasta 64K tokens de contexto y 0 OOM, 0 errores de servidor y 0 MiB de swap.
- Asistente de programacion con contexto largo: la ventana de 1M tokens del modelo base y el cache de prompt de 52/52 capas permiten reutilizar prefijos de repositorios completos con hasta 19.820 tok/s de prefill (99,4% de cache hit).
- Automatizacion de tareas con herramientas: el soporte de tool calling y function calling permite integrar el modelo en pipelines que llanen APIs, ejecutan comandos o consultan bases de datos locales.
- Analisis de imagenes y documentos escaneados: con la torre de vision activada (sin --no-vision), el pipeline image-text-to-text procesa capturas, diagramas y paginas para extraer texto o responder preguntas, siempre que quepa en la memoria disponible.
- Chat conversacional multilingue en local: el modelo soporta idiomas multilingues y puede usarse como backend OpenAI-compatible (mlx_vlm.server en /v1) en aplicaciones de escritorio.
- Prototipado de investigacion en Apple Silicon: permite evaluar modelos de 30B con contexto de 1M tokens y vision en hardware de consumo, sin GPU dedicada, gracias a la cuantizacion 3,17 bpw.
- Generacion asistida de codigo con aceleracion especulativa: el drafter DFlash-2 opcional acelera chats cortos y tareas de codigo en chips M6 o Pro/Max con block-size 16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica de rendimiento documentada es operativa, no de calidad: en la receta de 16 GB Mac con --no-vision y APC en SSD, el prefill multi-turno alcanza hasta 19.820 tok/s con 99,4% de cache hit, y la sesion agentica verificada completo 76 turnos consecutivos y 53.630 tokens generados sin OOM ni swap. No hay datos de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM/memoria unificada en inferencia: 11,00 GiB en disco; la carga completa con torre de vision conecta 11,01 GiB (11.272 MiB) de memoria Metal cableada. Con --no-vision se recuperan 1.043,3 MiB (1,02 GiB), quedando en 10.229 MiB.
- GPU recomendadas: Apple Silicon; la receta verificada usa MacBook Air de 16 GB con limite GPU cableado de 14.336 MiB (14,00 GiB) via sysctl iogpu.wired_limit_mb=14336. Chips M4/M5 base de 10 nucleos para draft-block-size 8; M6 o Pro/Max para draft-block-size 16.
- Cabe en GPU de consumo: si, en Macs con 16 GB o mas de memoria unificada. No se documenta compatibilidad con GPUs NVIDIA ni AMD (solo MLX).
- Opciones de despliegue: mlx-vlm (servidor OpenAI-compatible via python -m mlx_vlm.server), con soporte de --no-vision del PR #3045 de Neywa-Labs/mlx-vlm, KV cache Q8 con --kv-bits 8 --kv-group-size 64, --prefill-step-size 256 y --max-num-seqs 1 para evitar picos de memoria. DFlash-2 opcional con --draft-model.
- Latencia y throughput: prefill multi-turno hasta 19.820 tok/s con APC SSD (99,4% cache hit). No se publican cifras de decodificacion por token ni latencia de extremo a extremo.
- Con DFlash-2 activado, el consumo sube a 13,53 GiB con 1K de contexto y 14,17 GiB con 8K, por lo que la model card recomienda la receta sin vision para sesiones largas en 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw (este) | 29,78B base (denso), 3,17 bpw | 1M base; 64K verificado en 16 GB | Si (ViT-G/14, 50 capas; desactivable) | Apache-2.0 | Hugging Face (MLX) |
| meta-models/Muse-Glimmer-1.5-30B (base) | 29,78B denso BF16 | 1M | Si | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-assistant-MLX-4bit (drafter) | no disponible (1,59 GiB en disco) | no disponible | no disponible | Apache-2.0 | Hugging Face (companion) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a otros modelos de la misma categoria; la unica comparativa posible con la informacion proporcionada es frente al modelo base en BF16 (mismo modelo, pesos mas grandes y sin cuantizar) y frente a su drafter companion.

## Limitaciones y advertencias

- La cuantizacion a 3,17 bpw con precision mixta puede degradar la calidad frente al modelo base BF16; no se publican benchmarks que cuantifiquen esa perdida.
- La receta verificada en 16 GB Mac sacrifica la vision (--no-vision) y limita la concurrencia a --max-num-seqs 1; es un compromiso para caber en memoria, no el modo completo.
- El modelo base tiene ventana de 1M tokens, pero la configuracion de 16 GB solo se ha verificado hasta 64K tokens; usar mas contexto en ese hardware no esta documentado.
- Riesgo de alucinacion inherente a modelos de lenguaje y a capacidades de razonamiento; no hay datos de evaluacion de fidelidad en la informacion disponible.
- Los sesgos conocidos del modelo base no estan documentados en la model card; se desconoce la composicion del entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero no se documentan posibles restricciones adicionales de los datos de entrenamiento del modelo base.
- Dependencia de Apple Silicon: los pesos estan en formato MLX safetensors y la libreria es mlx/mlx-vlm, por lo que no son directamente utilizables en GPUs NVIDIA/AMD con vLLM o llama.cpp.
- La receta de despliegue requiere cambios de configuracion del sistema (sysctl iogpu.wired_limit_mb=14336) y la version de mlx-vlm con soporte --no-vision del PR #3045; la model card indica que hasta su merge hay que instalar desde una rama concreta.
- DFlash-2 especulativo es compatible solo con la torre de vision activada segun la model card ("omitir --no-vision y anadir --draft-model"); combinar ambos en 16 GB no esta recomendado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter companion: precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit (referenciado en la model card)
- PR de mlx-vlm con --no-vision: https://github.com/Neywa-Labs/mlx-vlm/pull/3045
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Imagen de asignacion de bits (TensorLens): https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Papers referenciados en los tags: arxiv:2504.13181 y arxiv:2609.19969 (enlaces no incluidos en la model card; se citan solo los identificadores)
