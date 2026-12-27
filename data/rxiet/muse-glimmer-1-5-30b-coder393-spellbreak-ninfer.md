# RXieT/Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer

## Resumen

Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer es un artefacto de inferencia empaquetado por el usuario RXieT que combina el modelo base meta-models/Muse-Glimmer-1.5-30B (Meta, Apache-2.0) con el post-entrenamiento Coder393-EfficientThink de nerkyor y un LoRA de atencion de spellbreak orientado a eliminar restricciones de contenido. El resultado se distribuye en dos ficheros unicos en formato NInfer v4, orientados a reducir el consumo de VRAM manteniendo capacidad de codificacion y vision.

La propuesta tecnica se apoya en cuantizacion NVFP4 calibrada con Cholesky-Hessian para las MLP, un tronco MLP en Q3_LynnStyle para entornos de 16-24 GB, vision en MXFP8/NVFP4 y un drafter DFlash-2 en Q4_K_M para decodificacion especulativa. El objetivo declarado es ejecutar un modelo de 30B en GPUs como la NVIDIA L4 (22,5 GB) o tarjetas de consumo, con ventana de contexto de hasta 262.144 tokens configurada en el script de arranque.

Es relevante ahora porque demuestra una receta completa de descomposicion y reempaquetado de un modelo multimodal grande (fusion de LoRA en FP32, calibracion por capas, cuantizacion mixta y decodificacion especulativa) publicada bajo licencia Apache-2.0 el 24 de diciembre de 2026, con 3.483 descargas en sus primeros dias y un repositorio de 39,8 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 52 capas (deducido del LoRA: 208 matrices q/k/v/o_proj en todas las capas); multimodal image-text-to-text |
| Parametros totales | 30B (segun nombre del modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 262.144 tokens en la configuracion de ejemplo (`--max-context 262144`) |
| Tipos de cuantizacion | NVFP4 (MLP calibradas, atencion fusionada), MXFP8/NVFP4 (vision), Q3_LynnStyle (variante compacta), Q4_K_M (drafter DFlash-2), gguf_q8_0 (atencion en la variante Q3_LynnStyle), KV cache INT8 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.ninfer` (NInfer v4, fichero unico) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Muse-Glimmer-1.5-30B de Meta, un transformer de 52 capas con capacidad multimodal (procesa imagen y texto como entrada y genera texto). Sobre ese base se aplican dos capas de post-entrenamiento: primero el pipeline Coder393-EfficientThink de nerkyor, que incluye el modo think de razonamiento eficiente y las recetas de calibracion Cholesky-Hessian para NVFP4; despues se fusiona un LoRA de spellbreak con 208 matrices de autoatencion en todas las capas mediante `zerosft_ipo`, integrado en FP32 desde BF16 sin perdida antes de cuantizar a NVFP4.

El empaquetado NInfer v4 usa cuantizacion mixta diferenciada por componente: MLP en NVFP4 calibrada, atencion fusionada en NVFP4 (variante principal) o gguf_q8_0 (variante compacta Q3_LynnStyle), torre de vision en MXFP8/NVFP4 y un modelo auxiliar DFlash-2 de decodificacion especulativa en Q4_K_M con hasta 15 tokens de borrador y umbral `draft-min-joint-p` de 0,2. El script de arranque habilita kernels `--fast-prefill` (tensor cores INT8 en Ada sm_89), CUDA graphs, KV cache INT8, residencia de embeddings en host, vision en modo overlay y muestreo Gumbel combinado con lookup de n-gramas (8 de ventana, 31 tokens de borrador). No se especifica el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en modo think eficiente (heredado de Coder393-EfficientThink).
- Generacion y asistencia de codigo como especialidad declarada (tags `coding`, `coder393`).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), con la torre de vision activada via `--vision --vision-residency overlay`.
- Decodificacion especulativa integrada con drafter DFlash-2 y decodificacion lookup por n-gramas para reducir latencia.
- Conversaciones de contexto largo: el ejemplo arranca con 262.144 tokens de ventana y KV cache en INT8.
- Modo "uncensored" por fusion del LoRA de spellbreak, sin restricciones de contenido impuestas por el post-entrenamiento del autor del LoRA.
- Capacidades de tool calling y uso como agente: no detalladas en la informacion disponible.

## Casos de uso

- Autocompletado y asistencia de codigo integrada en IDE: el modelo se sirve con `ninfer-serve` en puerto 8080 y responde a peticiones de chat; su especializacion en codigo procede de Coder393 y su baja huella VRAM permite tenerlo en la misma maquina del desarrollador.
- Atender repositorios grandes: la ventana de 262.144 tokens con KV cache INT8 permite cargar ficheros y contexto de proyecto extenso en una sola peticion.
- Analisis de capturas o diagramas de arquitectura: la torre de vision permite pasar imagenes junto con prompts de texto, util para depurar errores de UI o revisar diagramas.
- Agente de ejecucion de codigo multi-paso: la combinacion de contexto largo y muestreo Gumbel con lookup n-gramas en servidores L4 ofrece latencia baja con `--max-concurrency 1`, adecuado para tareas en serie.
- Despliegue en hardware restringido de servidor L4 (22,5 GB): el fichero NVFP4 esta pensado para esta GPU, por lo que es una opcion viable para un servicio interno de codigo en un solo equipo.
- Entornos donde no se quiere cuantizacion agresiva pero el presupuesto es 16-24 GB: la variante Q3_LynnStyle con atencion q8_0 y vision integrada permite correr el modelo en GPUs de consumo a cambio de menor precision en el tronco MLP.
- Generacion de codigo sin filtros de contenido del post-entrenamiento, en laboratorios de investigacion sobre evaluacion de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio marca como objetivo 22,5 GB (L4) en la variante NVFP4, y 16-24 GB en la variante Q3_LynnStyle.
- GPUs recomendadas: NVIDIA L4, RTX 4090, A100 y RTX 5090 para NVFP4, segun el autor; Ada `sm_89` (L4, 4090, 6000 Ada) desbloquea el prefill rapido con tensor cores INT8.
- Cabe en GPU de consumo: si, RTX 4090 (24 GB) con la variante NVFP4 y, con Q3_LynnStyle, en GPUs de 16 y 24 GB.
- Opciones de despliegue: `ninfer-serve` sobre el formato `.ninfer` con kernels CUDA (CUDA graph, `--fast-prefill`), KV cache INT8, residencia de embeddings y vision en host o overlay, drafter DFlash-2. No se mencionan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se han publicado valores concretos; solo el ejemplo de configuracion con concurrencia 1, KV cache INT8, draft tokens 15 y prefill rapido en L4.
- Tamanos de repositorio: 39,8 GB totales, tipicamente dos ficheros `.ninfer` (no se detalla el peso exacto de cada uno).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento benchmark |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer | 30B | 262.144 (config.) | Apache-2.0 | Hugging Face (NInfer) | No disponible |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | Apache-2.0 | Hugging Face | No disponible |
| nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink | 30B | No disponible | Apache-2.0 | Hugging Face | No disponible |
| spellbreak/Muse-Glimmer-1.5-30B-uncensored | 30B (LoRA) | No disponible | Apache-2.0 | Hugging Face | No disponible |

Los tres modelos de referencia son los componentes del presente empaquetado, no alternativas independientes. No se han encontrado otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- El modelo hereda la "desinhibicion" del LoRA de spellbreak: puede generar contenido sensible que no estaria permitido en usos comerciales regulados y debe evaluarse por seguridad antes de exponerlo a usuarios finales.
- El resultado depende de la combinacion de un LoRA de atencion fusionado sobre un checkpoint de codigo: no hay evaluacion publicada que verifique la perdida de capacidades tras esa fusion.
- No se documentan idiomas soportados; no se puede asumir castellano u otra lengua distinta del ingles con calidad.
- La etiqueta `uncensored` implica menor adherencia a instrucciones de rechazo, algo a tener en cuenta en agentes autonomos con acceso a herramientas.
- La cuantizacion NVFP4 y Q3_LynnStyle introducen perdida de precision en las MLP; el autor indica que la variante Q3_LynnStyle es un "fallback" compacto, sugiriendo menor fidelidad que NVFP4.
- El motor NInfer v4 es especifico de este formato y esta orientado a CUDA (sm_89); no hay confirmacion de portabilidad a otras plataformas o backends.
- El ejemplo de arranque usa `--embedding-residency host`, por lo que parte de la memoria recae en RAM del host, que debe estar dimensionada en consecuencia.
- La licencia Apache-2.0 es permisiva, pero el uso comercial debe ponderarse con las implicaciones de un modelo marcado como uncensored.
- No hay datos de sesgos, alucinacion ni evaluations de seguridad en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RXieT/Muse-Glimmer-1.5-30B-Coder393-Spellbreak-NInfer
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Post-entrenamiento Coder393-EfficientThink: https://huggingface.co/nerkyor/Muse-Glimmer-1.5-30B-Coder393-EfficientThink
- LoRA uncensored de spellbreak: https://huggingface.co/spellbreak/Muse-Glimmer-1.5-30B-uncensored
- Motor de inferencia y conversor NInfer: https://github.com/iamwavecut/ninfer-all
