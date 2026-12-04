# tencent/WeMM-Video-4B-FP8

## Resumen

WeMM-Video-4B-FP8 es la variante cuantizada en FP8 del modelo multimodal WeMM-Video-4B, desarrollado por Tencent. Se trata de un modelo bilingüe chino-inglés diseñado para la comprensión y el razonamiento conjuntos de audio y vídeo: acepta texto, imágenes, audio y vídeo como entrada y genera respuestas en texto. A diferencia de los modelos puramente visuales, WeMM-Video combina los fotogramas de vídeo con su banda sonora original, lo que le permite describir eventos, transcribir voz y razonar sobre lo que se ve y se oye de forma simultánea.

La arquitectura sigue un esquema de codificadores separados de visión y audio que convierten los medios en tokens que el modelo de lenguaje procesa junto al texto; los fotogramas de vídeo incorporan marcas temporales. La familia se preentrenó con aproximadamente 1,2 billones de tokens multimodales y se postentrenó con técnicas de multi-teacher OPD, anti-repetición MrDPO y aprendizaje por refuerzo especializado.

Esta versión FP8 aplica cuantización E4M3FN en bloques de 128×128 sobre determinados pesos lineales del modelo de lenguaje, con escalado dinámico de activaciones por token en grupos de 128, mientras que los codificadores de medios y los tensores protegidos conservan su precisión original. El resultado es un checkpoint de unos 7,13 GiB de pesos que mantiene los pesos FP8 en las capas cuantizadas y está pensado para servirse con una versión parcheada de vLLM 0.18.0 sobre GPU con soporte FP8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal con codificadores separados de visión y audio que alimentan tokens de medios a un modelo de lenguaje (base qwen3_5) |
| Parametros totales | 5.611.749.896 (aproximadamente 5,6 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | FP8 E4M3FN en bloques 128×128 con escalado dinámico de activaciones por token en grupos de 128; codificadores y tensores protegidos en precisión original |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

WeMM-Video emplea una arquitectura multimodal en la que codificadores de visión y audio independientes transforman los medios de entrada en tokens que el modelo de lenguaje procesa junto con el texto. Los fotogramas de vídeo llevan asociadas marcas temporales, lo que permite al modelo razonar sobre la secuencia temporal de los eventos. El modelo base declarado es qwen3_5, lo que sitúa el componente de lenguaje dentro de esa familia.

El entrenamiento se realizó en dos fases: un preentrenamiento con aproximadamente 1,2 billones de tokens multimodales y un postentrenamiento que combina multi-teacher OPD, anti-repetición MrDPO y aprendizaje por refuerzo especializado. La variante FP8 cuantiza selectivamente los pesos lineales del modelo de lenguaje en bloques de 128×128 con E4M3FN, aplicando escalado dinámico por token a las activaciones, y preserva la precisión de los codificadores de medios y de los tensores protegidos. El manifiesto de cuantización (`quantization_manifest.json`) documenta el alcance de los tensores y las comprobaciones de exportación.

## Capacidades

- Comprensión conjunta de audio y vídeo: combina fotogramas con la banda sonora para describir eventos y razonar sobre lo visto y lo oído.
- Transcripción de voz integrada en el análisis de vídeo.
- Procesamiento de vídeo silencioso, audio independiente, imágenes y texto como entradas individuales.
- Generación de respuestas en chino e inglés.
- Razonamiento multimodal de varios pasos sobre contenido audiovisual.
- Soporte de modo thinking (etiquetas think) controlable mediante `enable_thinking` en la plantilla de chat.
- Extracción de características (`feature-extraction`) además de generación video-texto-a-texto.
- Entrada de vídeo con control de muestreo: fps, número mínimo y máximo de fotogramas y píxeles totales configurables en el servicio.

## Casos de uso

- Análisis de reuniones y videoconferencias: el modelo puede procesar la pista de vídeo junto con el audio para transcribir intervenciones y resumir lo discutido, aprovechando su capacidad de combinar voz y fotogramas con marcas temporales.
- Moderación de contenido audiovisual: permite detectar y describir eventos en vídeos con sonido, útil para revisar material subido por usuarios y clasificar escenas por lo que se ve y se escucha.
- Accesibilidad y subtitulado enriquecido: generación de descripciones de vídeo que integran diálogo y acción visual, adecuado para producir pistas descriptivas en inglés o chino.
- Indexación y búsqueda de archivos multimedia: al aceptar audio, imagen y vídeo por separado, puede generar metadatos y descripciones que alimenten motores de búsqueda sobre grandes videotecas.
- Asistencia en análisis de contenido deportivo o de vigilancia: el razonamiento temporal sobre fotogramas con audio permite describir secuencias de eventos y correlacionarlos con sonidos relevantes.
- Automatización de documentación de vídeo corporativo: extracción de resúmenes y transcripciones de material audiovisual interno para su publicación o archivo.
- Evaluación de calidad de producciones audiovisuales: análisis de clips con banda sonora para verificar sincronía, contenido hablado y eventos visuales en pipelines de control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Pesos: aproximadamente 7,13 GiB en formato FP8, lo que reduce los requisitos de memoria frente al checkpoint en bf16 del modelo base.
- Inferencia con Transformers: validada en una única NVIDIA L20 con Transformers 5.2.0 y PyTorch 2.10.0+cu129, cubriendo texto, imagen, audio, vídeo y vídeo con banda sonora.
- Servicio con vLLM: requiere vLLM 0.18.0 parcheado y una GPU con soporte de FP8.
- GPU recomendadas: L20 (validada por el autor); para FP8 en general se requieren GPU con soporte nativo de FP8, como las de las familias Hopper o Ada en adelante.
- Cabe en GPU de consumo: no confirmado en la información disponible; dependerá del soporte FP8 de la GPU concreta.
- Opciones de despliegue: Transformers (con `trust_remote_code`) y vLLM parcheado 0.18.0; el repositorio incluye guía de servicio con perfiles de dependencias e imágenes Docker.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. El modelo se posiciona como un multimodal audiovisual bilingüe de aproximadamente 5,6 mil millones de parámetros con licencia Apache 2.0.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en otros idiomas no está documentado.
- La cuantización FP8 puede introducir degradaciones de precisión respecto al modelo base en bf16; el autor no publica métricas comparativas de calidad.
- El servicio con vLLM exige una versión parcheada específica (0.18.0) y una GPU con soporte FP8, lo que restringe el despliegue en infraestructura más antigua.
- El ejemplo de servicio limita el contexto a 8192 tokens (`--max-model-len 8192`); la longitud máxima real no se especifica en la información disponible.
- Riesgo de alucinación inherente a los modelos generativos multimodales, especialmente en transcripción de audio con ruido o vídeos de baja calidad.
- No se documentan sesgos específicos del modelo en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las dependencias del runtime parcheado y los términos de los codificadores de medios incluidos.
- El ejemplo de carga usa `trust_remote_code=True`, lo que implica ejecutar código del repositorio; debe auditarse en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/WeMM-Video-4B-FP8
- Modelo base: https://huggingface.co/tencent/WeMM-Video-4B
- Colección en Hugging Face: https://huggingface.co/collections/tencent/wemm-video
- Informe técnico (arXiv): https://arxiv.org/abs/2611.26409
- Página del paper en Hugging Face: https://huggingface.co/papers/2611.26409
- Repositorio GitHub: https://github.com/Tencent/WeMM-Video
- Colección en ModelScope: https://modelscope.cn/collections/WeChat-Vision/WeMM-Video
- Guía de servicio: https://github.com/Tencent/WeMM-Video/blob/main/docs/serving.md
- Instalación del parche de runtime: https://github.com/Tencent/WeMM-Video/blob/main/patch/README.md
