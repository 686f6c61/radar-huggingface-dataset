# Zaokaa/minimax-h3-singularity-v3-ref2va-tela-nvfp4

## Resumen

MiniMax-H3 Singularity V3 Ref2VA (NVFP4, "tela") es una cuantizacion nativa en NVFP4 del checkpoint comunitario `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors`, publicado por el usuario Zaokaa. El modelo base pertenece a la familia MiniMax-H3 de MiniMaxAI y ha sido adaptado por DataifyResearch (linea Singularity V3) para generacion conjunta de video y audio con condicionamiento por referencia (Ref2VA). Esta ficha describe unicamente la variante cuantizada, no el modelo original.

La relevancia de esta publicacion es fundamentalmente tecnica: es una cuantizacion de 4 bits (NVFP4, bloques de 16 con escalas `F8_E4M3`, SVD de rango 32 y GPTQ con Hessian) que reduce el checkpoint de ~20,97 GB en INT8 a ~12,99 GB, permitiendo su ejecucion en GPUs de consumo de 16 GB como la RTX 5070 Ti. El modelo esta calibrado sobre el conjunto publico `tela-calibration-suite` (64 clips audiovisuales) y esta pensado para usarse con el motor `tela` 0.6.3, no con los cargadores nativos de ComfyUI.

Se trata de un modelo de generacion de video con audio (no de un LLM), por lo que las especificaciones de parametros, contexto e idiomas no estan disponibles en la informacion proporcionada. La licencia es la `minimax-h3-community-license`, con restricciones que deben revisarse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de generacion de video y audio, familia MiniMax-H3; detalles de arquitectura no publicados en la ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (grupo de 16, escalas `F8_E4M3`, SVD rango 32, Hessian-GPTQ); 49 bloques NVFP4 + 1 bloque INT8 (bloque 40) |
| Idiomas soportados | no disponible |
| Licencia | `minimax-h3-community-license` (etiqueta `other`) |
| Formato de pesos | safetensors autocontenido para el motor `tela` (no GGUF, no compatible con cargadores nativos de ComfyUI) |
| Tamano del checkpoint | 12.990.180.148 bytes (~12,99 GB) |
| Modelo base | `DataifyResearch/Minimax-h3_Singularity_V3` (checkpoint INT8 pruned de 20.967.647.456 bytes) y `MiniMaxAI/MiniMax-H3` |
| Motor requerido | `tela` 0.6.3 (abi v5) |
| Resolucion de ejemplo medida | 1312x736, 362 frames, 24 fps |
| SHA-256 del peso | `f9c6c6843fe1369150766588322094ae6fe0f8dea34fdf225956f5d9a0891d40` |

## Arquitectura y entrenamiento

La ficha no documenta la arquitectura interna del modelo base (tipo de transformer, numero de capas, atencion, VAE, codificador de texto o modulo de audio). Lo que si se detalla es el proceso de cuantizacion: se parte del checkpoint INT8 podado `Minimax-h3_Singularity_ref2va_v3_pruned_int8.safetensors` (20,97 GB) y se aplica la receta `tela quantize --format nvfp4 --av-lambda 0.35 --keep-int8-blocks 40`, con captura de Hessians sobre los 64 clips del `tela-calibration-suite` (mezcla de modos: `t2va` 22, `ref2va` 15, `ref2va_guide` 12, `fl2va` 6, `ref2va_audio` 5, `i2va` 4). La calibracion se realizo con el LoRA `pika_h3_flex_ref2va_v1_bf16.safetensors` adjunto, de forma deliberada, porque el checkpoint esta pensado para usarse en la ruta Ref2VA con ese LoRA.

El detalle tecnico mas relevante es que el bloque 40 se mantiene en INT8 porque su Hessian empirico resulto no definido positivo bajo `--av-lambda 0.35`, y `tela` se niega a factorizarlo. El autor construyo tambien una variante totalmente NVFP4 con `--av-lambda 0.05` y comparo ambas: no se aprecian diferencias perceptibles en audio ni en imagen, salvo un desplazamiento reproducible de 2,2 LU en sonoridad (−16,5 LUFS frente a −18,7 LUFS). Se conserva la variante con un bloque INT8 por ser numericamente mas conservadora, con un coste de +163 MB (1,3 %). No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de video a partir de texto y audio (modo `t2va`), con resolucion de hasta 1312x736 y 362 frames a 24 fps en las pruebas del autor.
- Generacion condicionada por referencia de video y audio (modos `ref2va`, `ref2va_guide`, `ref2va_audio`), es decir, usar clips de referencia para guiar la generacion.
- Generacion de video a partir de imagen inicial (`i2va`) y de primer/ultimo frame (`fl2va`).
- Generacion de audio sincronizado con el video (`--audio generate`), con medicion de sonoridad integrada y true peak.
- Soporte de LoRA en la ruta Ref2VA, obligatoriamente con `:branch` (el modo `:fold` se rechaza en checkpoints NVFP4).
- Control de muestreo mediante escalera de knots (`--knots`, 6 pasos en la configuracion de produccion) o `--steps`, mutuamente excluyentes.
- Control de cuantizacion en tiempo de inferencia para texto y decodificador de video (`--quant text=int8 --quant vae-video-dec=int8`).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues: no aplican a este tipo de modelo o no estan disponibles.

## Casos de uso

- Generacion de clips publicitarios con dialogo y audio sincronizado: el modelo produce video y audio en una sola pasada (`--audio generate`), lo que permite crear escenas de 15 s con dos hablantes en chino, como la escena de prueba del autor, sin pipeline separado de TTS.
- Prototipado de escenas Ref2VA en estudio: usar un clip de referencia para fijar identidad, estilo o camara y generar variaciones con el LoRA `pika_h3_flex_ref2va_v1_bf16` a fuerza 0,6, que es el valor de produccion del autor.
- Postproduccion de video a partir de imagen fija: los modos `i2va` y `fl2va` permiten animar una imagen inicial o interpolar entre primer y ultimo frame, util para teasers y animaticos.
- Evaluacion de cuantizaciones en GPUs de consumo: con 14,82 GiB de pico en una RTX 5070 Ti de 16 GB a 1312x736 y 362 frames, este checkpoint sirve como banco de pruebas para medir el impacto de NVFP4 frente a INT8 en calidad audiovisual.
- Generacion de video con referencia de audio (`ref2va_audio`): permite condicionar el resultado a una pista de audio de referencia, util para doblaje o para mantener coherencia de voz entre clips.
- Investigacion sobre cuantizacion de modelos audiovisuales: la ficha documenta la receta completa, el corpus de calibracion publico y el A/B entre variantes, lo que facilita reproducir el experimento y comparar metodos (SVD, Hadamard, GPTQ con Hessian).
- Renderizado por lotes en entornos con VRAM limitada: el modo `dit_stream` con 20/50 bloques residentes y 30 en streaming permite ejecutar el modelo en 16 GB, a costa de un tiempo de pared de 347 s por clip de 6 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, VBench, etc.) en la informacion disponible. El autor si publica mediciones internas del A/B entre las dos variantes de cuantizacion sobre una escena de dialogo chino de 15 s a 1312x736, 362 frames y 24 fps, con seed 20261231:

| Metrica | keep-INT8 (esta build) | all-NVFP4 (lambda=0,05) |
|---|---|---|
| Sonoridad integrada | -16,5 LUFS | -18,7 LUFS |
| True peak | -0,8 dBTP | -1,7 dBTP |
| Nitidez (mediana Laplaciana, rejilla 480x270) | 280,6 | 271,6 |
| Parpadeo temporal | 2,445 | 2,349 |
| VRAM pico | 14,82 GiB (residente 20/50) | 14,93 GiB (residente 22/50) |
| Tiempo de pared | 347 s | 296 s |

Conclusion del autor: las dos variantes no son distinguibles ni por oido ni por vista en esa muestra; la unica diferencia reproducible es el desplazamiento de 2,2 LU en sonoridad.

## Requisitos de hardware

- VRAM pico medida: 14,82 GiB en una RTX 5070 Ti de 16 GB, con `dit_stream resident=20/50 streamed=30`, sin windowing a 1312x736 y 362 frames.
- El checkpoint de 13 GB no cabe completamente residente en una GPU de 16 GB; se requiere streaming de bloques (30 de 50 en streaming en la configuracion medida).
- Con residencia completa (GPUs de 24 GB o mas, como RTX 4090, A100 o H100) desaparece la recarga de bloques en streaming, aunque el autor no publica tiempos para esos casos.
- Tiempo de pared medido: 347 s por clip de 6 pasos en RTX 5070 Ti, incluyendo 47 s de codificacion de texto en frio.
- Opciones de despliegue: exclusivamente el motor `tela` 0.6.3 (abi v5) mediante `tela render`; no es compatible con vLLM, llama.cpp, Ollama, TGI ni los cargadores nativos de ComfyUI.
- Cuantizacion adicional en inferencia: `--quant text=int8 --quant vae-video-dec=int8` para reducir aun mas el uso de memoria.
- Latencia y throughput para otras GPUs: no disponibles.

## Comparativa con modelos similares

| Modelo | Formato | Tamano | Licencia | Motor | Notas |
|---|---|---|---|---|---|
| Zaokaa/minimax-h3-singularity-v3-ref2va-tela-nvfp4 (este) | NVFP4 autocontenido (49 bloques NVFP4 + 1 INT8) | ~12,99 GB | minimax-h3-community-license | tela 0.6.3 | Re-cuantizacion independiente de la linea V3, calibrada con LoRA Pika Ref2VA |
| DataifyResearch/Minimax-h3_Singularity_V3 (base INT8 pruned) | safetensors INT8 | ~20,97 GB | no disponible en la ficha | no disponible | Checkpoint del que deriva este; verificado byte a byte por SHA-256 |
| sfumato-ai/MiniMax-H3-Singularity | no disponible en la ficha | no disponible | no disponible | tela | Cuantizacion oficial de la linea Singularity v1.3, no de la V3 |
| MiniMaxAI/MiniMax-H3 | no disponible en la ficha | no disponible | minimax-h3-community-license (segun este repo) | no disponible | Modelo original de MiniMaxAI |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, tamano, licencia y motor.

## Limitaciones y advertencias

- Especificidad de motor: los pesos son autocontenidos para `tela` y no cargan en los loaders nativos de ComfyUI ni en formatos GGUF; intentar usarlos fuera de `tela` 0.6.3 fallara.
- Requiere adjuntar el LoRA con `:branch` en checkpoints NVFP4; `:fold` se rechaza. La fuerza de LoRA de produccion del autor es 0,6, no 1,0.
- La calibracion se hizo con el LoRA Pika Ref2VA adjunto y con `--av-lambda 0.35`; usos fuera de esa ruta (por ejemplo, sin LoRA o con otros modos) pueden degradar la calidad de forma no medida.
- El bloque 40 permanece en INT8 por un Hessian no definido positivo; no es un fallo, pero implica que la cuantizacion no es homogenea en todos los bloques.
- En GPUs de 16 GB el checkpoint no permanece residente y se recurre a streaming de bloques, con el coste de tiempo asociado.
- No hay datos publicados de sesgos, tasas de alucinacion visual, fidelidad de audio ni evaluaciones estandar; las unicas metricas disponibles son las del A/B interno del autor.
- La licencia `minimax-h3-community-license` es de tipo `other`; deben revisarse sus terminos antes de cualquier uso comercial o redistribucion.
- El modelo es una re-cuantizacion independiente de la linea V3, no una build oficial de upstream; para la cuantizacion oficial de la linea Singularity debe consultarse el repositorio de sfumato-ai.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-31; no hay validacion comunitaria independiente.
- Los clips de ejemplo y las pruebas del autor usan dialogo en chino; no hay informacion sobre el comportamiento en otros idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Zaokaa/minimax-h3-singularity-v3-ref2va-tela-nvfp4
- Modelo base (DataifyResearch): https://huggingface.co/DataifyResearch/Minimax-h3_Singularity_V3
- Modelo original: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Cuantizacion oficial de la linea Singularity: https://huggingface.co/sfumato-ai/MiniMax-H3-Singularity
- Suite de calibracion publica: https://huggingface.co/datasets/sfumato-ai/tela-calibration-suite
- Motor tela: https://github.com/sfumato-ai/tela
