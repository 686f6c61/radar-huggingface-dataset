# sawara-dev/turntable-models

## Resumen

Turntable es un LoRA para FramePack, el modelo de generación de vídeo imagen-a-vídeo desarrollado por lllyasviel sobre la arquitectura HunyuanVideo. Lo publica el desarrollador sawara-dev y resuelve un problema muy concreto: convertir una única imagen de un personaje en un vídeo de rotación de 360 grados, el clásico efecto "turntable" que se usa para presentar modelos 3D, fichas de personaje o material de previsualización. El LoRA fue el motor detrás de la aplicación web Turntable, activa entre junio de 2025 y noviembre de 2026; ahora que el servicio ha cerrado, los pesos se liberan para que cualquiera pueda ejecutarlos por su cuenta.

Técnicamente es un adaptador de bajo rango (rank 8, alpha 8) entrenado sobre el DiT estándar de FramePack (FramePackI2V_HY), no sobre la variante F1. El repositorio ocupa 1,0 GB e incluye el checkpoint de producción (`turntable-fp-v18-000038.safetensors`) junto con cuatro versiones anteriores conservadas como registro histórico. La inferencia se realiza con musubi-tuner, la herramienta de kohya-ss, y requiere además el VAE y los codificadores de texto de HunyuanVideo y el codificador de imagen de FLUX Redux.

La relevancia actual es doble: por un lado, documenta con detalle poco habitual las decisiones de entrenamiento y los hiperparámetros exactos de producción (prompt fijo, fuerza de LoRA 1,5, 15 pasos, 81 frames); por otro, su licencia heredada de HunyuanVideo excluye explícitamente la Unión Europea, el Reino Unido y Corea del Sur, lo que condiciona por completo su uso comercial en España.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT de FramePack (FramePackI2V_HY), basado en HunyuanVideo |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no se detalla en la información) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana latente de 5 frames por sección; 4 secciones = 81 frames) |
| Tipos de cuantizacion | fp8 escalado para el DiT (`--fp8_scaled`); entrenado en bf16 con base fp8 |
| Idiomas soportados | No disponible (el prompt de producción es fijo en inglés: "rotating 360 degrees") |
| Licencia | Tencent Hunyuan Community License (excluye UE, Reino Unido y Corea del Sur) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El LoRA se aplica sobre el transformer de difusión (DiT) de FramePack, un modelo de generación de vídeo por difusión que procesa la imagen de entrada como condición y genera frames sucesivos mediante una ventana latente deslizante. FramePack hereda de HunyuanVideo el VAE, los dos codificadores de texto y el esquema de atención, y añade el codificador de imagen de FLUX Redux para la condición visual. El adaptador en sí es un LoRA de rank 8 y alpha 8, es decir, una intervención de muy baja capacidad sobre las capas del DiT.

El entrenamiento se realizó con musubi-tuner (`networks.lora_framepack`) sobre 160 clips cortos de rotación de 544×960 en orientación vertical, con optimizador RAdamScheduleFree, learning rate constante de 1e-3 y precisión bf16 sobre base fp8. Se completaron 38 épocas de las 64 planificadas. Las versiones previas del repositorio documentan la evolución: la v1 (18 de mayo de 2025) se entrenó sobre FramePack-F1 con solo 8 clips y rank 32; la v7 fue la primera sobre el FramePack estándar; la v12 amplió el dataset de unos 40 a 126 clips; y la v15 redujo el rank de 32 a 8, dejando el archivo en una cuarta parte de su tamaño. La versión final conserva ese rank 8.

## Capacidades

- Generación de vídeo imagen-a-vídeo: transforma una sola imagen de personaje en una secuencia de rotación de 360 grados.
- Control de duración mediante secciones: 4 secciones con ventana latente de 5 producen 81 frames, aproximadamente 2,7 segundos a 30 fps.
- Resolución configurable con preservación de aspecto: el pipeline redimensiona la entrada al bucket más cercano a 640 píxeles (608×640 para imágenes casi cuadradas).
- Funciona con fondos lisos, transparentes o con fondo: la model card indica que los fondos simples dan mejores resultados, pero no son obligatorios.
- Entrada de un único personaje: el caso de uso previsto es una figura aislada en el encuadre, en pose simple (de pie, por ejemplo).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo generativo de vídeo, no un LLM.
- No dispone de capacidades multilingües documentadas; el prompt de producción es una cadena fija en inglés.

## Casos de uso

- Fichas de personaje para videojuegos: a partir de un render o ilustración del personaje se genera un giro completo de 360 grados que sirve como referencia visual para modeladores, animadores o documentación de diseño. El LoRA está entrenado específicamente para esta tarea, por lo que el resultado es más consistente que el del modelo base sin adaptador.
- Previsualización de assets 3D: para validar la silueta y la legibilidad de un modelo antes de texturizarlo, el vídeo de rotación permite revisar el diseño desde todos los ángulos con una sola imagen de partida.
- Material promocional para comercio electrónico: presentar productos o figuras coleccionables con un vídeo de giro generado desde una foto, sin necesidad de montar un plató con plato giratorio.
- Contenido para redes sociales: clips verticales de 2,7 segundos a 30 fps y 608×640 encajan directamente en formatos de story o reel, y el prompt fijo reduce la variabilidad entre generaciones.
- Ilustración de personajes para narrativa o cómic: generar vistas de rotación que ayuden a mantener la coherencia de un personaje entre viñetas o escenas.
- Investigación sobre adaptadores de bajo rango: el repositorio documenta con precisión el dataset, el rank, el optimizador y la evolución entre versiones, lo que lo convierte en un caso de estudio reproducible para quienes trabajan con LoRA sobre modelos de difusión de vídeo.
- Reconstrucción de un servicio retirado: al liberarse los pesos de producción, cualquier equipo puede replicar la funcionalidad de la antigua web Turntable de forma local con los mismos hiperparámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente aporta datos operativos de producción: sobre una sola H100, cada petición tardaba entre 6 y 7 minutos, la mayor parte del tiempo consumida en el arranque de la máquina y la carga de los modelos. La generación usa 15 pasos de inferencia, elegidos para ahorrar tiempo de GPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El pipeline carga simultáneamente el DiT de FramePack, el VAE y dos codificadores de texto de HunyuanVideo, el codificador de imagen de FLUX Redux y el LoRA, lo que exige una GPU de gama alta.
- GPU de referencia: el servicio en producción se ejecutó en una única H100.
- GPU consumer: no hay confirmación de que quepa en tarjetas de consumo; la combinación de DiT, VAE y tres codificadores hace poco probable su ejecución en GPUs de 24 GB sin cuantización adicional no documentada.
- Despliegue: musubi-tuner (probado con el commit `e65a51d`), mediante el script `fpack_generate_video.py`. No se documentan integraciones con vLLM, TGI, Ollama ni llama.cpp, que además no aplican a este tipo de modelo.
- Opciones de rendimiento documentadas: `--fp8_scaled`, `--attn_mode sdpa`, `--vae_chunk_size 32`, `--vae_spatial_tile_sample_min_size 128` y `--embedded_cfg_scale 10.0`.
- Latencia: 6-7 minutos por petición en H100, incluyendo arranque y carga de modelos. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Base | Entrada | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Turntable LoRA (este) | LoRA de vídeo | FramePackI2V_HY | 1 imagen | Rotación 360° (81 frames) | Hunyuan Community (sin UE/UK/KR) | Hugging Face, 1,0 GB |
| FramePackI2V_HY | Modelo completo | HunyuanVideo | Imagen + prompt | Vídeo imagen-a-vídeo general | Hunyuan Community | Hugging Face |
| FramePack-F1 | Modelo completo | HunyuanVideo | Imagen + prompt | Vídeo imagen-a-vídeo (variante F1) | Hunyuan Community | Hugging Face |

La comparación relevante es contra el propio modelo base: Turntable no añade capacidades nuevas, sino que especializa FramePack en una tarea concreta (rotación de personajes) mediante un adaptador de 1,0 GB que se aplica con multiplicador 1,5. Frente al FramePack sin adaptador, la ventaja es la consistencia del giro; la desventaja es la pérdida de generalidad, ya que el LoRA está entrenado para un prompt y un tipo de entrada muy específicos. No se dispone de datos de benchmarks que permitan comparar calidad objetiva con otras alternativas de rotación de personajes.

## Limitaciones y advertencias

- Restricción de licencia crítica: la Tencent Hunyuan Community License no cubre la Unión Europea, el Reino Unido ni Corea del Sur. Esto afecta directamente a cualquier uso en España, incluido el uso personal o de investigación, y debe revisarse con detalle antes de desplegar el modelo.
- El LoRA está especializado en un único prompt ("rotating 360 degrees") y en un tipo de entrada concreto: un personaje aislado, en pose simple. Otros prompts o composiciones pueden degradar el resultado.
- Los fondos complejos o las escenas con varios sujetos no forman parte del caso de uso previsto y pueden producir artefactos.
- Riesgo de inconsistencias en la identidad del personaje a lo largo de la rotación, especialmente en detalles finos como rostro, manos o ropa; no hay métricas publicadas que cuantifiquen este extremo.
- No es un modelo de lenguaje: no admite instrucciones en lenguaje natural más allá del prompt de condicionamiento, ni tool calling, ni razonamiento multi-paso.
- Dependencia de un stack concreto: musubi-tuner con un commit específico (`e65a51d`), más cuatro modelos base descargados por separado (DiT, VAE, dos codificadores de texto y codificador de imagen). Las versiones posteriores de musubi-tuner no fueron probadas según el autor.
- Coste computacional elevado: 6-7 minutos por petición en H100 y necesidad de cargar varios modelos grandes, lo que limita su uso a entornos con GPU de gama alta.
- Las versiones históricas del repositorio (`past-versions/`) no están recomendadas para uso; solo se conservan como registro.
- No hay información sobre sesgos del modelo más allá de los heredados del dataset de entrenamiento (160 clips de rotación), ni sobre su comportamiento con personajes de distintos fenotipos, edades o complexiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sawara-dev/turntable-models
- Modelo base DiT: https://huggingface.co/lllyasviel/FramePackI2V_HY
- VAE y codificadores de texto: https://huggingface.co/hunyuanvideo-community/HunyuanVideo
- Codificador de imagen: https://huggingface.co/lllyasviel/flux_redux_bfl
- Repositorio FramePack: https://github.com/lllyasviel/FramePack
- Herramienta de inferencia musubi-tuner: https://github.com/kohya-ss/musubi-tuner
- Guía de FramePack en musubi-tuner: https://github.com/kohya-ss/musubi-tuner/blob/main/docs/framepack.md
- Licencia Tencent Hunyuan Community: https://huggingface.co/tencent/HunyuanVideo/blob/main/LICENSE
- Demo en vídeo: https://youtu.be/vlRNFZuo0LU
- Aplicación original (servicio finalizado): https://turntable.sawara.dev
