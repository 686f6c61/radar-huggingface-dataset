# Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend

## Resumen

MiniMax-H3 PE (Prompt Enhancement) es una serie de modelos de mejora de prompts desarrollada por Wuli-art mediante ajuste fino sobre la familia Gemma 4 de Google. Su funcion es reescribir y estructurar instrucciones de usuario en descripciones audiovisuales detalladas que alimentan el generador de video y audio MiniMax-H3, cubriendo los formatos de entrada FL2VA (texto a video, imagen a video, primer/ultimo fotograma) y Ref2VA (generacion condicionada por referencias).

El repositorio agrupa cuatro variantes entrenadas conjuntamente con el mismo dataset: Gemma-4-12B-IT, Gemma-4-12B-it-Abliterated, Gemma-4-E4B-IT y Gemma-4-E4B-it-Abliterated. Cada variante se distribuye en precision estandar BF16 y cuantizada FP8/Int8, y se acompania de dos flujos de trabajo independientes para ComfyUI (uno por formato de entrada). El modelo base es un transformer de 12B parametros (o 4B en la variante E4B), con licencia Apache 2.0 y soporte para chino e ingles.

Su relevancia actual radica en que la calidad de los videos generados depende criticamente de la calidad del prompt; un rewriter especializado reduce la brecha entre la intencion del usuario y la representacion que espera el modelo de generacion, sin requerir que el usuario aprenda la sintaxis interna de MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, ajuste fino) |
| Parametros totales | 12B (variantes 12B) / 4B (variantes E4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, FP8, Int8 |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 179,9 GB con variantes BF16/FP8/Int8) |

## Arquitectura y entrenamiento

El modelo parte de los checkpoints instruct de Gemma 4 (google/gemma-4-12B-it y google/gemma-4-E4B-it) y de sus versiones "Abliterated", que son variantes sin las capas de rechazo del modelo original. Sobre esos cuatro puntos de partida se realizo un ajuste fino supervisado con un unico dataset compartido, entrenando de forma conjunta la mejora de prompts para los formatos FL2VA y Ref2VA dentro del mismo conjunto de pesos.

El entrenamiento ensena al modelo a organizar descripciones audiovisuales: escenas, acciones, movimiento de camara, evolucion temporal y descripcion de sonido en FL2VA; definiciones de sujeto, relaciones de referencia, retencion de contenido, acciones, camara y sonido en Ref2VA. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a la reescritura y expansion de prompts audiovisuales.
- Mejora de prompts para cuatro modos de MiniMax-H3: T2VA (solo texto), I2VA (primer fotograma), L2VA (ultimo fotograma) y FL2VA (primer y ultimo fotograma).
- Mejora de prompts para generacion condicionada por referencias (Ref2VA): definicion de sujetos, relaciones entre referencias y retencion de contenido.
- Organizacion estructurada de descripciones de escena, accion, camara, cambios temporales y audio.
- Integracion con ComfyUI mediante dos workflows independientes (FL2VA y Ref2VA).
- Soporte multilingue limitado a chino e ingles.
- Capacidad de "abliteration": las variantes Abliterated eliminan las capas de rechazo del modelo base, lo que permite que el rewriter procese instrucciones sin filtros de contenido.
- No se documentan capacidades de tool calling, function calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Generacion de video texto-a-video en ComfyUI: el usuario escribe una idea breve y el modelo la expande en un prompt estructurado con escena, accion, camara y audio; el flujo FL2VA lo envia a MiniMax-H3 para producir el video.
- Image-to-video con primer fotograma: el modelo incorpora restricciones derivadas del fotograma de entrada al prompt enriquecido, manteniendo coherencia entre la imagen inicial y la descripcion generada.
- Generacion con primer y ultimo fotograma (FL2VA): el rewriter organiza la evolucion temporal entre ambos fotogramas, describiendo acciones intermedias y transiciones.
- Generacion condicionada por referencias (Ref2VA): en flujos de creacion de personajes o productos, el modelo define cada sujeto, sus relaciones y que contenido debe conservarse, facilitando consistencia entre generaciones.
- Produccion de video con audio sincronizado: el modelo incluye descripciones de sonido en el prompt enriquecido, lo que permite a MiniMax-H3 generar audio alineado con la escena descrita.
- Automatizacion de pipelines de generacion por lotes: al usar la variante E4B cuantizada en Int8 o FP8, se puede desplegar el rewriter en GPUs de gama media y procesar lotes de prompts antes de enviarlos al generador.
- Comparacion y evaluacion de prompts: el demo interactivo compara el prompt original, el de Gemma 4 base, el PE oficial de MiniMax-H3, el de lightx2v Rewriter y el de este modelo, util para decidir que rewriter adoptar en un flujo concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor proporciona un demo interactivo con 9 casos y 45 videos comparando cinco enfoques (sin PE, Gemma 4 base, PE oficial de MiniMax-H3, lightx2v Rewriter y este modelo), pero no se incluyen metricas numericas en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia por tamano, las variantes de 12B en BF16 requieren del orden de 24 GB de VRAM; en FP8 aproximadamente 12-13 GB; en Int8 un rango similar. Las variantes E4B (4B) reducen estas cifras a aproximadamente 8-9 GB en BF16 y 4-5 GB en cuantizacion de 8 bits. Estas cifras son estimaciones orientativas y no proceden de la documentacion del modelo.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: las variantes E4B cuantizadas son las candidatas razonables para GPUs de consumo; las variantes 12B en BF16 no caben en GPUs de consumo tipicas.
- Opciones de despliegue: ComfyUI con los workflows FL2VA y Ref2VA proporcionados; no se documentan otros motores (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax-H3 PE (este modelo) | 12B / 4B | no disponible | Rewriter para FL2VA y Ref2VA | Apache 2.0 | Hugging Face, ModelScope |
| MiniMax-H3 Official PE | no disponible | no disponible | Rewriter oficial de MiniMax | no disponible | referenciado en el demo |
| lightx2v Rewriter | no disponible | no disponible | Rewriter alternativo | no disponible | referenciado en el demo |
| Gemma 4 base (12B-IT / E4B-IT) | 12B / 4B | no disponible | Modelo generalista sin ajuste para PE | Apache 2.0 (segun modelo base) | Hugging Face |

La comparativa de calidad entre estos enfoques solo esta documentada cualitativamente en el demo interactivo del autor, sin metricas numericas publicadas.

## Limitaciones y advertencias

- Riesgo de alucinacion: al ser un rewriter generativo, puede introducir detalles no presentes en la instruccion original; conviene revisar los prompts enriquecidos en flujos sensibles.
- Idiomas: solo chino e ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Las variantes Abliterated eliminan los mecanismos de rechazo del modelo base, por lo que no aplican filtros de contenido; su uso en produccion exige controles propios.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de los modelos base de Google.
- El repositorio ocupa 179,9 GB porque agrupa cuatro variantes en tres precisiones; descargar solo los archivos del workflow elegido.
- No hay informacion sobre longitud de contexto, datos de entrenamiento ni benchmarks; la evaluacion debe hacerse con el demo interactivo o con pruebas propias.
- El modelo esta especializado en prompts para MiniMax-H3; su uso fuera de ese generador no esta documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend
- ModelScope: https://modelscope.cn/models/Wuli-Art/Gemma4-for-Minimax-h3-Prompt-Extend
- Workflow FL2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/resolve/main/minimax_h3_gemma4_pe_fl2va.json
- Workflow Ref2VA: https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend/resolve/main/minimax_h3_gemma4_pe_ref2va.json
- Demo interactivo: https://shark-console.oss-cn-shanghai.aliyuncs.com/wuli%2Fpublic%2Fopen_bench_20261109_fiveway_pick8_showcase.html
- Modelo base Gemma-4-12B-IT: https://huggingface.co/google/gemma-4-12B-it
- Modelo base Gemma-4-E4B-IT: https://huggingface.co/google/gemma-4-E4B-it
- MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
