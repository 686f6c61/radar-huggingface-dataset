# pei2333/SuperGlance-9B-Stage2

## Resumen

SuperGlance-9B-Stage2 es un modelo multimodal de tipo image-text-to-text desarrollado por el autor pei2333 (GuobaPei) y publicado en Hugging Face. Se trata de un ajuste fino del modelo base Qwen3.5-9B (Apache-2.0) al que se le han fusionado dos etapas de LoRA, dando como resultado un modelo de aproximadamente 9.650 millones de parametros orientado a tareas de razonamiento visual y respuesta a preguntas sobre imagenes.

El modelo es la segunda etapa de un pipeline de entrenamiento mas amplio: la etapa 1 selecciono 500.000 preguntas de un pool de 1.158.150 preguntas de opcion multiple (SAT, GQA, TallyQA, ChartQA, AI2D, TextVQA, OpenImages, SpatialSense y 13 datasets de QA textual), y la etapa 2 selecciono 192.000 preguntas de un pool de 1.240.040, incorporando ademas 124.378 preguntas de DriveLM-nuScenes. Este Stage2 sirve como punto de partida para las etapas posteriores de entrenamiento supervisado y RL que dan lugar al modelo final SuperGlance-9B.

Su relevancia actual reside en que forma parte de una linea de investigacion publicada (arXiv:2611.19138) que combina ajuste fino por LoRA fusionado sobre un modelo base potente con un curioso protocolo de seleccion de datos de opcion multiple (cada pregunta se presenta en su orden de opciones original y en uno desplazado). La licencia esta pendiente de decision, lo que limita su uso comercial inmediato.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5-9B base) con dos etapas LoRA fusionadas |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; el modelo base Qwen3.5-9B admite cuantizaciones estandar) |
| Idiomas soportados | No disponible |
| Licencia | superglance-pending (terminos de publicacion sin decidir); el modelo base Qwen3.5-9B es Apache-2.0 |
| Formato de pesos | safetensors (bf16, 4 shards) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de aproximadamente 9.650 millones de parametros. Sobre el se aplicaron dos etapas de LoRA cuyos pesos se fusionaron directamente en los tensores del modelo base mediante la formula W′ = round_bf16(W + 2.0 · B·A); el resto de tensores permanece sin cambios. El resultado se carga con `AutoModelForImageTextToText` de la libreria transformers, igual que el modelo base.

El entrenamiento se articula en dos etapas de seleccion de datos de opcion multiple. La etapa 1 extrajo 500.000 preguntas de un pool de 1.158.150, con fuentes que incluyen SAT, GQA, TallyQA, ChartQA, AI2D, TextVQA, OpenImages (seleccion de cajas) y SpatialSense, ademas de 13 datasets de QA textual. La etapa 2 extrajo 192.000 preguntas de un pool de 1.240.040: basicamente las preguntas de la etapa 1 salvo las categorias `text_nota` y `openimages_vertical` (1.115.662), mas 124.378 preguntas de DriveLM-nuScenes. En ambas etapas cada pregunta se presenta en su orden de opciones almacenado y en uno desplazado, lo que constituye una innovacion en el formato de entrenamiento para robustecer la comprension de opciones. No se especifica en la informacion disponible el numero total de tokens de entrenamiento ni si hubo RLHF o DPO en estas etapas (el RL se reserva para fases posteriores del pipeline).

## Capacidades

- Generacion de texto y razonamiento multimodal: responde preguntas sobre imagenes en formato de opcion multiple y conversacional.
- Comprension visual: entrenado con GQA, AI2D, ChartQA, TextVQA, TallyQA y SpatialSense, lo que cubre escenas, diagramas, graficos, texto en imagen y conteo.
- Razonamiento espacial y seleccion de regiones: incorpora datos de OpenImages (seleccion de cajas) y SpatialSense.
- Conduccion autonoma: incluye 124.378 preguntas de DriveLM-nuScenes para razonamiento sobre escenas de conduccion.
- QA textual: 13 datasets de QA textual integrados en la etapa 1.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): vision confirmada por el pipeline image-text-to-text; no se documentan otras.

## Casos de uso

- Respuesta a preguntas sobre documentos y graficos: el modelo puede procesar imagenes de ChartQA y AI2D para extraer valores y responder preguntas de opcion multiple sobre diagramas y graficos, gracias al entrenamiento especifico en estas fuentes.
- Analisis de escenas de conduccion: con las 124.378 preguntas de DriveLM-nuScenes, es adecuado para prototipos de asistencia a la conduccion que requieran razonamiento sobre objetos y relaciones espaciales en imagenes de camara.
- Accesibilidad visual: descripcion y respuesta a preguntas sobre imagenes de escenas cotidianas (GQA, TextVQA) para aplicaciones de asistencia a personas con discapacidad visual.
- Verificacion de contenido visual en entornos educativos: el entrenamiento con SAT y AI2D permite responder preguntas tipo examen sobre figuras cientificas y matematicas.
- Deteccion y seleccion de regiones de interes: los datos de OpenImages box choice permiten tareas de localizacion y eleccion de regiones en imagenes.
- Base para ajuste fino posterior: al ser el punto de partida de las etapas de entrenamiento supervisado y RL del pipeline SuperGlance, es util como modelo inicial para investigadores que quieran reproducir o extender el pipeline.
- Procesamiento de texto en imagenes: TextVQA habilita casos como extraccion de informacion de carteles, tickets o capturas de pantalla en flujos de digitalizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19,3 GB solo para pesos (9.653 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB.
- Cuantizacion a 8 bits: alrededor de 10-11 GB de pesos; a 4 bits: alrededor de 5-6 GB, aunque no se documentan cuantizaciones oficiales para este modelo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16; RTX 3090/4090 o GPUs con 16 GB para cuantizacion a 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con margen ajustado, y en GPUs de 16 GB con cuantizacion.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (soporte nativo declarado); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible, aunque al derivar de Qwen3.5-9B es probable la compatibilidad con las herramientas que soporten dicho modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SuperGlance-9B-Stage2 | 9,65 B | No disponible | superglance-pending | Etapa 2 del pipeline SuperGlance; base Qwen3.5-9B con LoRA fusionado |
| Qwen3.5-9B (base) | ~9 B | No disponible | Apache-2.0 | Modelo base multimodal; licencia permisiva y ecosistema amplio |
| SuperGlance-9B (final) | No disponible | No disponible | No disponible | Modelo final del pipeline tras etapas supervisadas y RL; no disponible en la informacion |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Licencia pendiente: la licencia `superglance-pending` no permite determinar aun las condiciones de uso comercial; el autor indica que los terminos de publicacion no estan decididos.
- Restricciones de datos: los terminos de los datos de entrenamiento se listan por fuente en SuperGlance-QA e incluyen DriveLM-nuScenes, que es CC BY-NC-SA 4.0 mas los terminos de uso de nuScenes (uso no comercial), lo que puede condicionar la licencia final.
- Riesgo de alucinacion: como todo modelo generativo multimodal, puede producir respuestas incorrectas o inventadas, especialmente en preguntas abiertas fuera del formato de opcion multiple con el que fue entrenado.
- Formato de entrenamiento especifico: el ajuste se realizo sobre preguntas de opcion multiple con orden de opciones original y desplazado; el rendimiento en formato abierto o conversacional libre puede degradarse respecto al base.
- Idiomas: no se documentan los idiomas soportados; el entrenamiento se centra en datasets mayoritariamente en ingles.
- Contexto: no se especifica la longitud de contexto efectiva del modelo.
- Sesgos: no se documentan evaluaciones de sesgo; los datasets de origen (GQA, TextVQA, etc.) pueden introducir sesgos de dominio y geograficos.
- Uso en produccion: al ser una etapa intermedia de un pipeline de investigacion, no se recomienda su despliegue en produccion sin una evaluacion propia; el modelo final SuperGlance-9B es el destinado a uso practico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pei2333/SuperGlance-9B-Stage1 (modelo base) y https://huggingface.co/pei2333/SuperGlance-9B-Stage2
- Paper: https://arxiv.org/abs/2611.19138
- PDF: https://guobapei.github.io/SuperGlance/SuperGlance.pdf
- Pagina del proyecto: https://guobapei.github.io/SuperGlance/
- Codigo: https://github.com/GuobaPei/SuperGlance
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
