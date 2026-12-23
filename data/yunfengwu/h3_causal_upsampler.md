# yunfengWu/H3_Causal_Upsampler

## Resumen

H3_Causal_Upsampler es un modelo de superresolucion de video en espacio latente desarrollado por el usuario yunfengWu, presentado como un upsampler generativo plug-and-play para los latentes de video de MiniMax H3. Su funcion es duplicar la anchura y la altura de los latentes de video a medida que llegan, anadiendo detalle fino para un refinador posterior, preservando el numero de fotogramas y utilizando unicamente los fotogramas actuales y pasados.

El modelo se apoya en una arquitectura causal y de streaming, con dos modos de procesamiento: frame streaming (chunk_size=1), orientado a previsualizaciones de baja latencia, y chunk streaming (chunk_size=5), que reduce el overhead procesando hasta cinco fotogramas latentes nuevos por llamada. Cada sitio de convolucion temporal cachea cuatro fotogramas de caracteristicas pasados, lo que permite el procesamiento continuo de video sin necesidad de reprocesar el historial completo.

Con 182.140.312 parametros y un repositorio de 0,9 GB en formato safetensors, el modelo esta pensado para integrarse en pipelines de generacion de video basados en MiniMax H3. Su relevancia radica en que ofrece un aumento de resolucion de 2x en latente con un coste de memoria muy contenido (1,37 GiB de pico en modo frame), lo que lo hace apto para despliegues en hardware de gama alta pero no excesivamente costoso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (upsampler generativo causal con convoluciones temporales y cache de 4 fotogramas) |
| Parametros totales | 182.140.312 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por ventana de chunk_size=1 o 5 fotogramas latentes) |
| Tipos de cuantizacion | No disponible (entrenado/inferido en BF16 con autocast) |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La informacion disponible describe un upsampler generativo causal que opera sobre latentes de video de MiniMax H3. El modelo duplica la resolucion espacial (anchura y altura) de los latentes de entrada y preserva el numero de fotogramas. La naturaleza causal se materializa en que solo utiliza el fotograma actual y los pasados, con una cache de cuatro fotogramas de caracteristicas en cada sitio de convolucion temporal. El modelo se presenta como un finetune del modelo base LBH-123-AI/Minimax_h3_latent_Upscaler.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se emplearon tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla del streaming causal con cache temporal y los dos modos de chunking (frame y chunk). El modelo se distribuye en formato safetensors con libreria pytorch y pipeline video-to-video.

## Capacidades

- Superresolucion de video en espacio latente: duplica anchura y altura de los latentes de video de MiniMax H3 (por ejemplo, 672x384 a 1344x768).
- Procesamiento causal y en streaming: solo emplea fotogramas actuales y pasados, lo que permite procesar video de forma continua sin reprocesar el historial.
- Dos modos de streaming: frame streaming (chunk_size=1) para baja latencia y chunk streaming (chunk_size=5) para mayor throughput, con soporte de chunks finales mas cortos sin padding.
- Cache temporal configurable: cuatro fotogramas de caracteristicas por sitio de convolucion temporal, con reinicio de cache al iniciar un nuevo video.
- Preservacion del numero de fotogramas: no altera la longitud temporal del video.
- Integracion plug-and-play: pensado para encadenarse antes de un refinador posterior en pipelines de generacion de video.
- No se han documentado capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes, multilingue, thinking mode, audio ni otras modalidades fuera del video.

## Casos de uso

- Pipeline de generacion de video con MiniMax H3: el modelo se inserta entre el generador de latentes y el refinador para duplicar la resolucion espacial de los latentes antes del refinado, mejorando el detalle fino sin cambiar el numero de fotogramas.
- Previsualizacion de baja latencia en produccion: con chunk_size=1 el modelo procesa cada fotograma latente al llegar, lo que permite mostrar una vista previa ampliada mientras el video se sigue generando.
- Procesamiento por lotes de video de alta resolucion: con chunk_size=5 se alcanzan 306,4 FPS en el clip de prueba (672x384 a 1344x768), reduciendo el overhead por llamada en tareas de renderizado offline.
- Restauracion y mejora de video generado: al anadir detalle fino (pelo, bigotes, ojos en los ejemplos de la model card) sobre latentes de baja resolucion, sirve para mejorar la calidad percibida de videos sinteticos.
- Integracion en servicios de streaming de video: la naturaleza causal y la cache de cuatro fotogramas permiten procesar flujos de video continuos sin almacenar el historial completo, util en aplicaciones de difusion en directo.
- Escalado a resoluciones muy altas: el modelo soporta salidas de 2688x1536 con un pico de memoria extra de 2,70 GiB en modo frame y 3,32 GiB en modo chunk, lo que permite generar videos de alta resolucion en una sola GPU de gama alta.
- Investigacion en upsampling latente causal: como finetune de un upsampler base, sirve de punto de partida para experimentar con tecnicas de superresolucion temporal y espacial en espacio latente.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y se midieron en un clip de guitarra a 672x384 -> 1344x768 sobre una Ascend 910B3 con BF16 autocast. Ambos modos de streaming produjeron latentes de salida identicos en este clip.

| Upsampler | Video FPS | Memoria pico |
|---|---:|---:|
| LBH 3D · clip completo | 287,1 | 4,21 GiB |
| Ours · 1 fotograma latente | 130,6 | 1,37 GiB |
| Ours · hasta 5 fotogramas latentes | 306,4 | 1,52 GiB |

Memoria extra de dispositivo en pico (por encima de la linea base con modelo y entrada ya cargados):

| Modo de streaming | Salida 1344 x 768 | Salida 2688 x 1536 |
|---|---:|---:|
| Frame | 0,69 GiB | 2,70 GiB |
| Chunk | 0,84 GiB | 3,32 GiB |

Notas metodologicas de la model card: se dividen 345 fotogramas de video (102 fotogramas latentes) entre el tiempo mediano de upsampling de tres ejecuciones tras el warm-up; el tiempo excluye la codificacion y decodificacion VAE y la E/S de ficheros; la memoria pico se midio con cada modelo cargado por separado, incluyendo modelo, entrada, tensores intermedios y salida; los valores de memoria extra son medianas de tres ejecuciones tras warm-up con batch size 1. La demo y las mediciones usan una version anterior de la misma arquitectura.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, dado que el modelo es de video y no de texto.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,37 GiB de pico en modo frame (1 fotograma latente) y 1,52 GiB en modo chunk (hasta 5 fotogramas latentes) para salida 1344x768, segun mediciones en Ascend 910B3 con BF16. Para salida 2688x1536, la memoria extra es de 2,70 GiB (frame) y 3,32 GiB (chunk) sobre la linea base.
- GPU recomendadas: la medicion oficial se realizo en Ascend 910B3. No se especifican GPU NVIDIA recomendadas en la informacion disponible; por el perfil de memoria, una GPU con 8-16 GB de VRAM deberia ser suficiente para las resoluciones medidas.
- Cabe en GPU de consumo: si, dado que el pico de memoria medido (1,37-1,52 GiB para 1344x768) es bajo; no se especifican modelos concretos de GPU de consumo en la informacion disponible.
- Opciones de despliegue: no se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI, etc.) en la informacion disponible; el modelo se distribuye como checkpoint pytorch/safetensors y se integra en pipelines de MiniMax H3.
- Latencia y throughput estimados: 130,6 FPS en modo frame y 306,4 FPS en modo chunk para el clip de prueba a 672x384 -> 1344x768 en Ascend 910B3 con BF16, excluyendo VAE y E/S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento (FPS, 672x384 -> 1344x768) | Memoria pico | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| H3_Causal_Upsampler (este) | 182.140.312 | chunk_size=1 o 5 fotogramas latentes | 130,6 (frame) / 306,4 (chunk) | 1,37 / 1,52 GiB | Apache 2.0 | Hugging Face, GitHub, ModelScope |
| LBH 3D (referencia en la model card) | No disponible | clip completo | 287,1 | 4,21 GiB | No disponible | No disponible |
| LBH-123-AI/Minimax_h3_latent_Upscaler (modelo base) | No disponible | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de informacion sobre otros upsamplers de latentes de video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de superresolucion de video, puede heredar sesgos del modelo base y de los datos de entrenamiento no detallados.
- Riesgo de alucinacion: al ser un modelo generativo de upsampling, puede inventar detalle fino no presente en el latente de entrada; la model card no cuantifica este riesgo.
- Limitaciones de contexto o idioma: no aplica el concepto de idioma; la ventana de procesamiento esta limitada a chunk_size=1 o 5 fotogramas latentes, con cache de cuatro fotogramas de caracteristicas que debe reiniciarse al iniciar un nuevo video.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para produccion: las mediciones se realizaron en Ascend 910B3 con BF16 y excluyen VAE y E/S; el rendimiento en otras GPU puede variar. La demo y las mediciones usan una version anterior de la misma arquitectura. El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validacion comunitaria muy limitada. No se documentan opciones de cuantizacion ni soporte para frameworks de despliegue estandar.
- Dependencia del ecosistema MiniMax H3: el modelo opera sobre latentes de MiniMax H3 y esta pensado para encadenarse con un refinador posterior; su utilidad fuera de ese pipeline no esta documentada.

## Enlaces

- Hugging Face: https://huggingface.co/yunfengWu/H3_Causal_Upsampler
- GitHub: https://github.com/WillWu111/H3-Causal-Upsampler
- ModelScope: https://www.modelscope.cn/models/WillWu111/H3_Causal_Upsampler
- Video completo (demo): https://huggingface.co/yunfengWu/H3_Causal_Upsampler/resolve/main/assets/long.mp4
- Comparativa de detalle (guitarra): https://huggingface.co/yunfengWu/H3_Causal_Upsampler/resolve/main/assets/guitar-face.png
- Comparativa de detalle (trompeta): https://huggingface.co/yunfengWu/H3_Causal_Upsampler/resolve/main/assets/face.png
- Modelo base: https://huggingface.co/LBH-123-AI/Minimax_h3_latent_Upscaler
