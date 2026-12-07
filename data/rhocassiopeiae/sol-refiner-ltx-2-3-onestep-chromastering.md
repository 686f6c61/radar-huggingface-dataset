# RhoCassiopeiae/SoL-Refiner-LTX-2.3-OneStep-Chromastering

## Resumen

SoL-Refiner LTX-2.3 One-Step es un modelo de difusion para refinado de video (video-to-video) derivado de NVIDIA SoL-Refiner LTX-2.3 One-Step, que a su vez se construye sobre Lightricks LTX-2.3. Este repositorio concreto, publicado por el usuario RhoCassiopeiae, no contiene los pesos originales en precision completa, sino una cuantizacion comunitaria en formato GGUF (Q4_K, Q6_K y Q8_0) junto con variantes "video-only" que eliminan los tensores de audio para reducir el peso en disco y la VRAM necesaria.

El modelo resuelve el problema de aplicar refinado perceptual y "chromastering" (mejora de color y calidad) a secuencias de video existentes en una sola pasada (one-step), sin necesidad de un pipeline de difusion iterativo largo. Con 13.850.422.513 parametros en el checkpoint safetensors original, el interes practico de esta publicacion es que permite ejecutar el refinador en GPUs de consumo y estaciones de trabajo con 8-24 GB de VRAM, algo inviable con los pesos sin cuantizar.

Es relevante ahora porque el ecosistema de herramientas de postproduccion de video esta incorporando refinadores neuronales como paso previo a la codificacion, y disponer de variantes GGUF ligeras (desde 8,46 GB en Q4_K video-only) baja la barrera de entrada. La licencia es la LTX-2 Community License Agreement, no una licencia open source permisiva, lo que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion audio-video (derivado de Lightricks LTX-2.3); variantes video-only con tensores de audio eliminados |
| Parametros totales | 13.850.422.513 (checkpoint safetensors de referencia) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K, Q6_K, Q8_0 (variantes full audio+video y video-only) |
| Idiomas soportados | no disponible (modelo de video, no de texto) |
| Licencia | LTX-2 Community License Agreement (license_name: ltx-2-community-license-agreement); posibles terminos adicionales de Gemma si el checkpoint incluye pesos de Gemma 3 |
| Formato de pesos | GGUF (repo tambien incluye safetensors del modelo base); tamano del repo 117,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de difusion de LTX-2.3 orientado a generacion y refinado conjunto de audio y video. La variante One-Step de SoL-Refiner de NVIDIA esta disenada para producir el resultado refinado en un unico paso de difusion, lo que reduce drasticamente el coste computacional frente a los pipelines de decodificacion iterativa tipicos de los modelos de video. El checkpoint incluye componentes de atencion cruzada audio-video que en las variantes video-only de esta publicacion se eliminan por completo.

Sobre el entrenamiento no se aportan en la informacion disponible detalles sobre volumen de tokens, composicion del dataset ni si se empleo RLHF o DPO; el modelo original procede de NVIDIA Labs (proyecto SoL-Refiner, dentro de la familia Sana) y de Lightricks LTX-2.3. La innovacion tecnica destacable de esta publicacion es la cuantizacion GGUF de un modelo de difusion de video de ~13,85 mil millones de parametros, junto con la poda de tensores de audio que reduce el tamano de 12,4 GB a 8,46 GB en Q4_K y de 21,6 GB a 14,3 GB en Q8_0, sin perdida de cuantizacion adicional segun el autor (la equivalencia numerica depende de la implementacion de inferencia).

## Capacidades

- Refinado de video (video-to-video): mejora de calidad perceptual, color y detalle sobre secuencias existentes en un solo paso.
- Procesamiento audio-video en las variantes full: conserva los tensores de audio y la atencion cruzada audio-video originales.
- Modo video-only: refinado exclusivo de video con menor huella de memoria, sin generacion ni procesamiento de audio.
- Integracion en flujos de postproduccion y codificacion (el autor lo vincula a la aplicacion Chromastering).
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente; es un modelo puramente generativo de video.
- Capacidades multilingues: no aplicables (no procesa lenguaje natural).
- No dispone de modo "thinking" ni etiquetas think; no es un modelo de lenguaje.

## Casos de uso

- Restauracion y mejora de metraje de archivo: aplicar el refinador one-step sobre video antiguo o comprimido para recuperar detalle y corregir color antes de un remaster, usando la variante Q8_0 video-only en una GPU de 24 GB.
- Preprocesado antes de codificacion: insertar el refinado como paso previo a un encoder (H.264/H.265/AV1) para mejorar la calidad perceptual por bit, aprovechando que el modelo opera en una sola pasada.
- Correccion de color asistida ("chromastering"): normalizar y realzar la paleta de secuencias con dominantes o balance de blancos incorrecto, tal como propone la aplicacion Chromastering del autor.
- Limpieza de artefactos de compresion: reducir banding, blocking y ruido de codificacion en material de baja tasa de bits antes de reescalar.
- Prototipado en estaciones de trabajo con GPU de consumo: la variante Q4_K video-only (8,46 GB) cabe en GPUs de 12 GB, permitiendo probar pipelines de refinado sin hardware de datacenter.
- Investigacion sobre cuantizacion de modelos de difusion de video: comparar fidelidad Q4_K frente a Q8_0 y full frente a video-only para medir el impacto de la poda de tensores de audio.
- Integracion en herramientas de analisis de calidad: combinar el refinado con metricas perceptuales dentro de una aplicacion de escritorio de evaluacion de video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (solo pesos, sin overhead de activaciones ni buffers de inferencia): Q4_K full 12,4 GB; Q6_K full 17,2 GB; Q8_0 full 21,6 GB; Q4_K video-only 8,46 GB; Q6_K video-only 11,5 GB; Q8_0 video-only 14,3 GB.
- La VRAM real de inferencia sera superior a la del archivo de pesos, ya que un modelo de difusion de video necesita almacenar latentes y activaciones de la secuencia; no se dispone de cifras medidas.
- GPU recomendadas: para Q4_K video-only, GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090 con margen); para Q8_0 full, GPUs de 24 GB o mas (RTX 4090, RTX 5090, A100 40 GB, H100).
- Cabe en GPU de consumo en las variantes video-only Q4_K y Q6_K; las variantes full Q8_0 quedan al limite de 24 GB.
- Opciones de despliegue: motores de inferencia compatibles con GGUF y con el conjunto reducido de tensores en las variantes video-only; el autor advierte que las variantes video-only requieren un motor capaz de cargar el set de tensores reducido. No se especifican motores concretos (llama.cpp, vLLM, TGI, ComfyUI) en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modalidad | Formato y cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SoL-Refiner LTX-2.3 One-Step (NVIDIA, original) | 13,85 B | Video (audio+video) | Safetensors en precision original | LTX-2 Community License | Hugging Face (Efficient-Large-Model) |
| Esta publicacion (RhoCassiopeiae) | 13,85 B | Video (full y video-only) | GGUF Q4_K/Q6_K/Q8_0 | LTX-2 Community License | Hugging Face, 3.633 descargas |
| Lightricks LTX-2.3 | no disponible | Video (audio+video) | Safetensors | LTX-2 Community License | Hugging Face (Lightricks) |

No se dispone de datos de rendimiento comparado (metricas de calidad de video, FVD, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Son modificaciones comunitarias, no releases oficiales de NVIDIA ni de Lightricks; no hay garantia de soporte ni de paridad numerica con el original.
- La cuantizacion puede alterar la precision numerica y la calidad de salida; el grado de degradacion no esta cuantificado en la informacion disponible.
- Las variantes video-only no pueden generar ni procesar audio y exigen un motor de inferencia que no dependa de los tensores eliminados.
- Licencia LTX-2 Community License Agreement con restricciones de uso y redistribucion; no es una licencia open source permisiva. Si el checkpoint incluye pesos de Gemma 3, se aplican ademas los Gemma Terms of Use y la Gemma Prohibited Use Policy.
- Los redistribuidores deben conservar los textos de licencia, la atribucion y los avisos de modificacion.
- Riesgo de artefactos propios de modelos de difusion de video (parpadeo temporal, deriva de color, alucinacion de detalles) no documentado en la informacion disponible.
- No hay informacion sobre sesgos, idiomas soportados ni limites de duracion o resolucion de video.
- El repositorio no incluye la implementacion de cuantizacion ni su flujo de trabajo, solo los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-OneStep-Chromastering
- Modelo base NVIDIA SoL-Refiner LTX-2.3 One-Step: https://huggingface.co/Efficient-Large-Model/SoL-Refiner-LTX-2.3-One-Step
- Proyecto NVIDIA SoL-Refiner: https://nvlabs.github.io/Sana/Sol-Refiner/
- Lightricks LTX-2.3: https://huggingface.co/Lightricks/LTX-2.3
- Licencia LTX-2: https://github.com/Lightricks/LTX-2/blob/main/LICENSE-2
- Aplicacion Chromastering: https://www.chromastering.app
- Repositorio GGUF referenciado en la model card: https://huggingface.co/RhoCassiopeiae/SoL-Refiner-LTX-2.3-GGUF
