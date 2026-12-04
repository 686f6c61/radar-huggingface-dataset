# tencent/WeMM-Video-4B-AWQ

## Resumen

WeMM-Video-4B-AWQ es la variante cuantizada en AWQ W4A16 del modelo WeMM-Video-4B, desarrollado por Tencent. Se trata de un modelo multimodal bilingue chino-ingles disenado para comprension y razonamiento conjunto de audio y video: acepta texto, imagenes, audio y video (tanto fotogramas como pista de sonido original) y genera respuestas en texto en chino o ingles. La arquitectura combina codificadores de vision y audio que convierten los medios en tokens que el modelo de lenguaje procesa junto al texto, y los fotogramas de video llevan marcas de tiempo.

El modelo resuelve el problema de la comprension audiovisual unificada, permitiendo tareas como describir eventos combinando lo visto y lo oido, transcribir voz o razonar sobre escenas con sonido. La familia fue preentrenada con aproximadamente 1,2 billones de tokens multimodales y posteriormente ajustada con multi-teacher OPD, MrDPO (anti-repeticion) y aprendizaje por refuerzo especializado. Esta variante AWQ reduce el peso de los pesos a 7,32 GiB, lo que facilita su despliegue en hardware mas modesto que el modelo base en BF16.

La relevancia actual radica en que ofrece capacidades audiovisuales conjuntas en un tamano contenido (5.611.749.896 parametros totales segun safetensors) y con licencia Apache 2.0, lo que la hace atractiva para integracion en produccion. El checkpoint esta pensado para ejecutarse con vLLM 0.18.0 parcheado o con Transformers 5.2.0, y la cuantizacion se aplica solo a los pesos feed-forward del modelo de lenguaje (INT4 grupo 128), manteniendo activaciones y pesos de atencion en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con codificadores de vision y audio separados que alimentan tokens al modelo de lenguaje (familia qwen3_5) |
| Parametros totales | 5.611.749.896 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | AWQ W4A16 (INT4 grupo 128 en pesos feed-forward del LM; activaciones y atencion en BF16; formato compressed-tensors) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

WeMM-Video emplea una arquitectura multimodal en la que codificadores de vision y audio independientes transforman imagenes, fotogramas de video y audio en tokens que el modelo de lenguaje procesa junto a los tokens de texto. Los fotogramas de video incorporan marcas de tiempo, lo que permite razonar sobre la secuencia temporal de los eventos. El modelo base pertenece a la familia qwen3_5 y esta disenado para comprension y razonamiento audiovisual conjunto.

El entrenamiento consta de un preentrenamiento con aproximadamente 1,2 billones de tokens multimodales, seguido de un post-entrenamiento que incluye multi-teacher OPD, MrDPO (orientado a evitar repeticiones) y aprendizaje por refuerzo con especialistas. Esta variante AWQ cuantiza unicamente los pesos feed-forward del modelo de lenguaje en INT4 con grupo 128, manteniendo en BF16 las activaciones y los pesos de atencion; el cargador descomprime los tensores empaquetados a BF16 en memoria, por lo que hay que presupuestar memoria para los pesos descomprimidos.

## Capacidades

- Comprension audiovisual conjunta: combina fotogramas de video con la banda sonora original para describir eventos, transcribir habla y razonar sobre lo visto y lo oido.
- Procesamiento de video silencioso, audio independiente, imagenes y texto como entradas individuales.
- Generacion de respuestas en chino e ingles.
- Razonamiento multimodal de varios pasos sobre contenido audiovisual.
- Modo de pensamiento configurable (etiquetas think) segun la plantilla de chat del procesador.
- Extraccion de caracteristicas (pipeline feature-extraction) y generacion video-text-to-text.
- No se documenta en la informacion disponible soporte explicito de tool calling ni function calling.

## Casos de uso

- Descripcion automatica de videos con audio: el modelo puede generar resumenes de eventos combinando lo que se ve en los fotogramas (con marcas de tiempo) y lo que se escucha en la banda sonora, util para catalogacion de archivos audiovisuales.
- Transcripcion y analisis de reuniones o clases grabadas: al aceptar video con su pista de audio, puede transcribir el habla y ademas referenciar elementos visuales (presentaciones, pizarras) en la misma respuesta.
- Moderacion de contenido audiovisual: analisis conjunto de imagen y sonido para detectar contenido inapropiado que un analisis solo de texto o solo de imagen no captaria.
- Accesibilidad: generacion de descripciones enriquecidas de videos para personas con discapacidad auditiva o visual, integrando dialogo y escena.
- Analisis de contenido en redes sociales: procesamiento de clips cortos con musica y habla para clasificacion tematica, extraccion de temas o generacion de subtitulos contextualizados.
- Asistentes bilingues chino-ingles para medios: atencion de consultas sobre archivos de video o audio en ambos idiomas, con respuestas en el idioma del usuario.
- Investigacion en comprension multimodal: punto de partida cuantizado y ligero para experimentar con razonamiento audio-visual sin requerir el modelo completo en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos cuantizados ocupan 7,32 GiB; al descomprimirse a BF16 en memoria para la carga con Transformers hay que presupuestar mas, del orden de los 11-12 GB solo para pesos, mas cache KV y activaciones.
- GPU recomendadas: el checkpoint fue validado en una NVIDIA L20 con Transformers 5.2.0 y PyTorch 2.10.0+cu129; tambien es adecuado en A100, H100 y GPUs con al menos 24 GB para margen comodo.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 3090/4090) usando vLLM parcheado o Transformers con presupuesto de memoria ajustado.
- Opciones de despliegue: vLLM 0.18.0 con el parche de runtime de WeMM, Transformers 5.2.0 con compressed-tensors 0.13.0, y las imagenes Docker y perfiles de dependencias de la guia de serving del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Video-4B-AWQ | 5.611.749.896 | no disponible | texto, imagen, audio, video | apache-2.0 | Hugging Face, ModelScope |
| WeMM-Video-4B (base) | no disponible en la informacion | no disponible | texto, imagen, audio, video | apache-2.0 | Hugging Face, ModelScope |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de otros autores, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no se documentan otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos multimodales, especialmente al describir audio o video ambiguo.
- La cuantizacion AWQ puede degradar ligeramente la calidad respecto al modelo base en BF16; no se aportan metricas de esa perdida.
- El despliegue con Transformers requiere descomprimir los pesos a BF16 en memoria, lo que aumenta el consumo de VRAM respecto al tamano del archivo.
- vLLM requiere una version parcheada (0.18.0) y la configuracion compressed-tensors del checkpoint; no funciona con vLLM estandar sin el parche.
- La longitud de contexto no esta documentada en la informacion disponible, lo que limita la planificacion de cargas con videos largos.
- No se documenta soporte de tool calling, lo que restringe su uso en pipelines de agentes que dependan de function calling.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del runtime parcheado y las condiciones de los codificadores de vision y audio.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Video-4B-AWQ
- Modelo base: https://huggingface.co/tencent/WeMM-Video-4B
- Coleccion en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe tecnico (arXiv): https://arxiv.org/abs/2611.26409
- Pagina del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Guia de serving: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalacion del parche: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
- ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
