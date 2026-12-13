# RhoCassiopeiae/SoL-Refiner-LTX-2.3-OneStep-Chromastering

## Resumen

SoL-Refiner LTX-2.3 OneStep Chromastering es una cuantizacion comunitaria de los pesos de NVIDIA SoL-Refiner LTX-2.3 One-Step, un modelo de refinamiento de video (video-to-video) derivado a su vez de Lightricks LTX-2.3. El autor del repositorio, RhoCassiopeiae, publica los pesos en formato GGUF en tres niveles de cuantizacion (Q4_K, Q6_K y Q8_0) y en dos variantes: una completa que conserva la arquitectura audio-video original y otra "video-only" que elimina los tensores de audio y las atenciones cruzadas audio-video no utilizadas.

El modelo resuelve una tarea concreta: la restauracion y el refinamiento generativo de video, es decir, tomar un video de entrada y mejorarlo en calidad perceptiva (reduccion de artefactos de compresion, ruido, banding, etc.) en un unico paso de inferencia. La variante One-Step esta disenada para producir el refinamiento sin necesidad de un bucle de difusion multi-paso, lo que reduce la latencia frente a esquemas iterativos.

La relevancia practica de este repositorio es la accesibilidad: los pesos originales suman unos 19.700 millones de parametros y el repo completo ocupa 207 GB, mientras que la variante video-only en Q4_K baja a 9,16 GB, lo que la hace viable en GPUs de consumo. La licencia es la LTX-2 Community License Agreement, no una licencia open source permisiva, y los pesos son modificaciones comunitarias no oficiales de NVIDIA ni de Lightricks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video (base LTX-2.3); variante video-only sin tensores de audio |
| Parametros totales | 19.714.944.369 (pesos safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible (modelo de video, no de texto) |
| Licencia | LTX-2 Community License Agreement (license: other) |
| Formato de pesos | GGUF (pesos originales en safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es SoL-Refiner LTX-2.3 One-Step, desarrollado por NVIDIA (proyecto SoL-Refiner, vinculado a la linea Sana) sobre la arquitectura LTX-2.3 de Lightricks. Se trata de un transformer de difusion para video con componentes de audio y atenciones cruzadas audio-video, segun se deduce de la descripcion de las variantes publicadas. La variante One-Step esta entrenada para realizar el refinamiento en un unico paso de muestreo, lo que la diferencia de los pipelines de difusion convencionales de decenas de pasos.

Sobre el entrenamiento no se proporciona informacion en la model card: no hay datos sobre numero de tokens, composicion del dataset, resoluciones de entrenamiento ni si se emplearon tecnicas de RLHF, DPO o destilacion para lograr el comportamiento de un solo paso. La model card del repositorio cuantizado no documenta el proceso de cuantizacion mas alla de indicar que se aplico cuantizacion a los parametros y que las variantes video-only se obtuvieron eliminando tensores de audio sin perdida adicional de cuantizacion. El autor declara explicitamente que no distribuye la implementacion privada de cuantizacion ni su flujo de trabajo.

## Capacidades

- Refinamiento y restauracion generativa de video (video-to-video) en un unico paso de inferencia.
- Mejora de calidad perceptiva: reduccion de artefactos de compresion, ruido y banding en material de entrada.
- Procesamiento de video con soporte de audio en la variante completa (audio-video transformer).
- Modo video-only en las variantes reducidas, exclusivamente para flujos de refinamiento sin audio.
- Integracion en aplicaciones de codificacion y analisis de calidad de video, como demuestra la app Chromastering del propio autor.
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues: no aplicables (modelo de video).

## Casos de uso

- Restauracion de archivo audiovisual: aplicar el refinamiento a metraje antiguo o comprimido para reducir artefactos de bloque y banding antes de un remaster, usando la variante Q8_0 cuando se prioriza fidelidad.
- Preprocesado en pipelines de transcodificacion: insertar el modelo como etapa previa a la codificacion final para mejorar la calidad perceptiva de la fuente y reducir el bitrate necesario para un mismo nivel de calidad subjetiva.
- Limpieza de video de baja calidad para plataformas: procesar contenido subido por usuarios con compresion agresiva antes de su publicacion, con la variante video-only Q4_K en GPUs de consumo.
- Analisis de calidad de video: usar el refinamiento como referencia para comparar metricas perceptuales antes y despues, tal como propone la aplicacion Chromastering del autor.
- Prototipado e investigacion en restauracion generativa: la disponibilidad en GGUF permite experimentar con cuantizaciones en entornos de recursos limitados sin descargar los 207 GB del repo original.
- Despliegue en estaciones de trabajo con una sola GPU: la variante video-only Q4_K (9,16 GB) permite ejecutar refinamiento de video en hardware de gama alta de consumo, algo inviable con los pesos completos.
- Flujos de postproduccion sin audio: cuando el audio se gestiona por separado, la variante video-only elimina la asignacion de memoria de los parametros de audio y acelera la carga del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la variante. Los pesos van de 9,16 GB (video-only Q4_K) a 22,0 GB (completo Q8_0); a ello hay que sumar la memoria de activaciones y del decodificador VAE de video, no cuantificado, que puede anadir varios GB segun resolucion y duracion.
- Variante video-only Q4_K (9,16 GB): viable en GPUs de consumo con 12-16 GB de VRAM, como RTX 4070 Ti Super o RTX 4080.
- Variante video-only Q8_0 (15,6 GB): requiere 24 GB de VRAM, como RTX 3090, RTX 4090 o RTX 5090.
- Variante completa Q8_0 (22,0 GB): al limite de 24 GB en consumer; mas comoda en A100 40 GB, L40S o H100.
- Despliegue: al estar en formato GGUF, el motor de inferencia debe soportar este tipo de pesos y la carga del conjunto reducido de tensores en las variantes video-only; la model card advierte que estas ultimas requieren un motor que no dependa de los tensores de audio eliminados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoL-Refiner LTX-2.3 OneStep Chromastering (este repo) | 19.714.944.369 (base) | no disponible | Video-to-video, refinamiento en un paso | LTX-2 Community License | GGUF Q4_K/Q6_K/Q8_0, variantes con y sin audio |
| Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step | 19.714.944.369 | no disponible | Video-to-video, refinamiento en un paso | LTX-2 Community License | Pesos originales safetensors |
| Lightricks LTX-2.3 | no disponible | no disponible | Generacion y edicion de video | LTX-2 Community License | Pesos originales |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion puede alterar la precision numerica y la calidad de salida; la equivalencia con los pesos originales depende de la implementacion de inferencia.
- Las variantes video-only no pueden generar ni procesar audio y requieren un motor de inferencia adaptado al conjunto reducido de tensores.
- Son modificaciones comunitarias, no releases oficiales de NVIDIA ni de Lightricks; no hay soporte oficial asociado.
- La licencia LTX-2 Community License Agreement no es open source permisiva e incluye restricciones de uso y redistribucion; es obligatorio revisar sus terminos antes de un uso comercial.
- No se documentan sesgos, comportamiento en dominios especificos ni tasas de fallo del modelo base en la model card.
- No hay informacion sobre resoluciones maximas, duracion de clip soportada ni limites de contexto temporal.
- El repositorio no incluye la implementacion de cuantizacion ni el flujo de trabajo empleado, lo que dificulta reproducir los pesos.
- El modelo no es apto para tareas de texto, codigo o razonamiento; su unico pipeline es video-to-video.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-OneStep-Chromastering
- Repositorio de pesos GGUF del autor: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
- Modelo base NVIDIA SoL-Refiner LTX-2.3 One-Step: https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto SoL-Refiner (NVIDIA): https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2 Community License Agreement: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicacion Chromastering: https://www.chromastering.app
