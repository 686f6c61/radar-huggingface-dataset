# skad32/Tomos-4B

## Resumen

Tomos-4B es un modelo vision-language biomedical denso de 4,54 mil millones de parametros desarrollado por ADIA Lab y publicado bajo el identificador `skad32/Tomos-4B`. Se construye como un finetune multimodal de `Qwen/Qwen3.5-4B` y esta disenado para interpretar imagenes biomedicas de 11 modalidades, incluyendo radiografia, tomografia computarizada, resonancia magnetica, ecografia, patologia, microscopia, endoscopia, oftalmologia y dermatologia.

El modelo ocupa la posicion intermedia de la familia Tomos, entre Tomos-0.8B (639,7 M de parametros) y Tomos-9B (9,41 B), ofreciendo un equilibrio entre huella de memoria y cobertura visual amplia. Su relevancia actual radica en que permite realizar tareas de clasificacion, conteo, deteccion de objetos con coordenadas en pixeles y percepcion estructurada de metadatos visuales con menos de la mitad del peso de la variante insignia.

Los pesos ocupan 9,1 GB en el repositorio y estan en formato BF16 (8,46 GiB en disco), con licencia Apache-2.0, aunque el autor restringe explicitamente su uso a investigacion y prohibe cualquier aplicacion clinica de diagnostico, pronostico o tratamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (base Qwen3.5-4B, vision-language) |
| Parametros totales | 4.539.265.536 (4,54 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (uso restringido a investigacion segun la model card) |
| Formato de pesos | safetensors (BF16, 8,46 GiB en disco; repo de 9,1 GB) |

## Arquitectura y entrenamiento

Tomos-4B es un modelo denso de arquitectura transformer multimodal derivado de `Qwen/Qwen3.5-4B` mediante post-entrenamiento por parte de ADIA Lab. El pipeline de post-entrenamiento es multi-etapa y se aplica sobre conjuntos de datos biomedicos publicos curados y deduplicados que abarcan 11 modalidades de imagen. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion tecnica destacable es el wrapper de procesador (`processing_mmbu.py` y `image_size.py`) que subclasifica `Qwen3VLProcessor` para anadir las dimensiones originales de la imagen en texto (`Image size: <W> x <H> pixels (width x height).`) antes del redimensionado visual. Esto mantiene la calibracion de la localizacion en espacio de pixeles respecto a la geometria de la imagen de entrada, algo critico para tareas de deteccion con coordenadas. Los pesos se cargan con `AutoModelForImageTextToText` estandar; solo el procesador requiere `trust_remote_code=True`. El metodo completo y las ablaciones se publicaran en un informe tecnico futuro, y la procedencia de datos, particiones y controles de contaminacion se documentan en `DATA_SPLITS.md`.

## Capacidades

- Comprension visual multimodal en 11 modalidades biomedicas: radiografia, CT, MRI, ecografia, patologia, microscopia (luz, fluorescencia, electronica), endoscopia, oftalmologia y dermatologia.
- Clasificacion de hallazgos y diagnosticos a partir de imagenes medicas.
- Conteo de estructuras u objetos en imagenes biomedicas.
- Deteccion de objetos con coordenadas en pixeles, calibrada respecto a la geometria original de la imagen.
- Percepcion estructurada de metadatos visuales.
- Generacion de texto conversacional guiada por plantilla de chat (`apply_chat_template`).
- Salida en formatos estructurados solicitados en el prompt, como JSON (`{\"answer\": ...}`).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, modo de razonamiento extendido ni procesamiento de audio.

## Casos de uso

- Triaje de radiografias en investigacion: clasificar hallazgos primarios en conjuntos de rayos X con prompts de formato JSON, aprovechando la deteccion en coordenadas de pixeles para localizar la region de interes.
- Analisis de patologia digital en estudios academicos: contar y localizar celulas u estructuras en imagenes de microscopia de luz o fluorescencia usando las capacidades de conteo y deteccion del modelo.
- Anotacion asistida de datasets biomedicos: generar metadatos estructurados y coordenadas de objetos sobre imagenes de CT, MRI o ecografia para acelerar el etiquetado manual en pipelines de investigacion.
- Revision de imagenes dermatologicas en entornos de investigacion: clasificacion de lesiones y generacion de descripciones estructuradas sobre fotografias clinicas, siempre fuera de uso diagnostico.
- Procesamiento de imagenes endoscopicas y oftalmologicas en proyectos de analisis retrospectivo: extraccion de hallazgos y metadatos visuales sobre grandes volumenes de capturas.
- Investigacion sobre percepcion visual multimodal: servir como linea base de 4,54 B parametros para comparar con Tomos-0.8B y Tomos-9B en experimentos de ablacion de escala.
- Generacion de informes estructurados sobre imagenes medicas en entornos academicos: el modelo responde a plantillas de chat con formatos de salida definidos por el usuario, util para construir conjuntos de datos de texto-imagen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 9-10 GB en BF16 para los pesos (8,46 GiB en disco mas overhead de activaciones y cache), dependiendo de la longitud de contexto y la resolucion de imagen.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para inferencia en BF16 con margen amplio; GPUs de 12-16 GB pueden requerir cuantizacion, que no esta publicada en el repositorio.
- Cabe en GPU de consumo: si en RTX 4090 (24 GB) y RTX 3090 (24 GB) en BF16; en GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) previsiblemente con cuantizacion, aunque no hay pesos cuantizados oficiales en la informacion disponible.
- Opciones de despliegue: `transformers==5.17.0` con `AutoModelForImageTextToText` y `AutoProcessor` (con `trust_remote_code=True` para el procesador). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Base | Perfil | Licencia |
|---|---:|---|---|---|
| Tomos-0.8B | 0,64 B (639,7 M, vocab 40k) | Qwen/Qwen3.5-0.8B | VLM biomedical ultra-compacto para edge y alta eficiencia | Apache-2.0 (segun model card) |
| **Tomos-4B** | 4,54 B (4.539,3 M) | Qwen/Qwen3.5-4B | VLM biomedical de escala media equilibrada | Apache-2.0 (segun model card) |
| Tomos-9B | 9,41 B (9.409,8 M) | Qwen/Qwen3.5-9B | VLM biomedical insignia de alta precision | Apache-2.0 (segun model card) |

No se dispone en la informacion proporcionada de datos de benchmarks comparativos entre las tres variantes ni con otros modelos biomedicos externos, por lo que la comparativa se limita a parametros, arquitectura base y perfil declarado.

## Limitaciones y advertencias

- Uso estrictamente investigador: la model card prohibe explicitamente su uso para diagnostico clinico, pronostico o decisiones de tratamiento. No es un dispositivo medico.
- Sesgos conocidos: no se documentan en la informacion disponible; al entrenarse con datos publicos curados, puede heredar sesgos de representacion demografica e institucional de dichos datasets.
- Riesgo de alucinacion: como todo VLM generativo, puede producir hallazgos o coordenadas plausibles pero incorrectas; no se han publicado tasas de alucinacion ni evaluaciones de calibracion.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan publicados en la informacion disponible.
- Restricciones de licencia: aunque el fichero de licencia es Apache-2.0, la model card anade una restriccion adicional de uso solo para investigacion que puede entrar en tension con los terminos de la licencia; conviene revisar el fichero LICENSE antes de cualquier uso comercial.
- Requiere `transformers==5.17.0` y `trust_remote_code=True` para el procesador, lo que implica ejecutar codigo del autor y revisar su contenido en entornos de produccion.
- No hay informacion sobre soporte de tool calling ni capas de integracion para despliegue con vLLM, TGI o llama.cpp.
- El modelo es una primera publicacion (0 descargas, 0 likes en el momento de la consulta) sin informe tecnico publicado todavia; las ablaciones y metodologia completa estan pendientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/skad32/Tomos-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Tomos-0.8B: https://huggingface.co/skad32/Tomos-0.8B
- Tomos-9B: https://huggingface.co/skad32/Tomos-9B
