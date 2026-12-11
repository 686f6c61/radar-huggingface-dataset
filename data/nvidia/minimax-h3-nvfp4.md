# nvidia/MiniMax-H3-NVFP4

## Resumen

NVIDIA MiniMax-H3 NVFP4 es la version cuantizada en formato NVFP4 del modelo MiniMax-H3 de MiniMax, un sistema generativo omni-modal que produce video con audio estéreo nativo a partir de una descripcion textual. El modelo original lo desarrolla MiniMax; NVIDIA se limita a aplicar su herramienta Model Optimizer para reducir la precision de los pesos del transformer principal (H3-Omni-Transformer) y facilitar el despliegue en hardware Blackwell.

Este repositorio contiene unicamente la pipeline text-to-video-and-audio (T2VA) en formato Diffusers, con el transformer cuantizado a NVFP4. Los componentes auxiliares (text encoder, VAE de video, VAE de audio y schedulers) son identicos a los del repositorio original. Las variantes FL2VA y Ref2VA no estan incluidas.

La relevancia actual del modelo radica en que permite ejecutar un generador de video con audio de 33.000 millones de parametros en GPUs NVIDIA Blackwell (B300, GB300) con pesos de 4 bits, manteniendo la fidelidad respecto al modelo BF16 de referencia. La salida por defecto es video de 4 a 15 segundos a 24 FPS con lado corto de 768 pixeles y audio estéreo a 32 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (H3-Omni-Transformer); text encoder basado en Qwen3-VL-32B |
| Parametros totales | 33B en el H3-Omni-Transformer (unos 13B en ramas AdaLN); 26.025.296.640 parametros reales en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos de 4 bits en formato NVIDIA FP4) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model Agreement; licencia adicional MiniMax H3 Community License |
| Formato de pesos | safetensors (formato Diffusers) |
| Version de cuantizacion | NVFP4 1.0, generada con nvidia-modelopt v0.49.0rc0 |
| Entrada | texto (prompt estructurado) |
| Salida | video MP4 (4-15 s, 24 FPS, lado corto 768 px) y audio WAV estéreo 32 kHz |
| Runtime | TensorRT-LLM |
| Hardware compatible | NVIDIA Blackwell (B300, GB300) |
| Sistema operativo | Linux |
| Tamano del repositorio | 163,8 GB |

## Arquitectura y entrenamiento

El modelo se apoya en el H3-Omni-Transformer, un transformer de 33.000 millones de parametros del que aproximadamente 13.000 millones corresponden a ramas AdaLN (Adaptive Layer Normalization). El text encoder reutiliza los pesos preentrenados de Qwen3-VL-32B. La pipeline completa combina este transformer con un VAE de video, un VAE de audio y los schedulers del modelo original, todos ellos sin cuantizar en este repositorio.

No se dispone de informacion sobre los datos de entrenamiento del modelo base: la model card declara que la modalidad, el metodo de recogida, el etiquetado y el tamano de los conjuntos de texto, imagen, video y audio son "undisclosed". Tampoco se documenta si hubo RLHF o DPO. La innovacion tecnica de esta version es la cuantizacion NVFP4 del transformer mediante NVIDIA Model Optimizer, calibrada con trayectorias de muestreo del propio modelo BF16: se usaron 64 captions del dataset VideoUFO reescritos al formato de prompt estructurado de MiniMax-H3, se generaron clips de 5 segundos con el modelo BF16 y se tomaron las entradas del transformer en 8 puntos distribuidos a lo largo del schedule de 50 pasos (512 pasadas del transformer en total).

## Capacidades

- Generacion de video a partir de texto con audio estéreo nativo sincronizado (pipeline T2VA).
- Generacion de audio asociado a la escena, incluida musica y efectos de sonido descritos en el prompt.
- Salida de video de 4 a 15 segundos a 24 FPS, con lado corto de 768 pixeles por defecto (por ejemplo, 1344x768).
- Audio de salida a 32 kHz en estéreo.
- Acepta prompts estructurados que describen escena, sonido y musica; la guia de redaccion de prompts esta en el directorio `docs/` del repositorio.
- Capacidades multimodales heredadas del encoder Qwen3-VL-32B (procesamiento de texto; el alcance multimodal exacto en esta pipeline no esta detallado).
- No incluye las variantes FL2VA (first-last frame to video-audio) ni Ref2VA (reference to video-audio).
- No se documenta soporte de tool calling, function calling ni comportamiento agentico.

## Casos de uso

- Generacion de clips para redes sociales: el modelo produce videos de 4 a 15 segundos a 24 FPS con audio incorporado, adecuados para formatos verticales u horizontales de plataformas de contenido breve, a partir de un prompt textual.
- Previsualizacion de storyboards en produccion audiovisual: un equipo de guion puede generar clips de 5 segundos con sonido para validar escenas antes del rodaje, usando el formato de prompt estructurado documentado.
- Creacion de contenido publicitario: generacion de piezas de video con musica y efectos descritos en el prompt, reduciendo la dependencia de bibliotecas de stock.
- Prototipado de videojuegos y experiencias interactivas: generacion de cinemáticas cortas o material de ambiente con audio para maquetas jugables.
- Generacion de material educativo: clips breves con narracion sonora o ambiente descrito para ilustrar conceptos en cursos online.
- Investigacion en generacion audiovisual: el modelo sirve como referencia cuantizada para estudiar el impacto de NVFP4 frente a BF16 en calidad visual y sonora, dado que la evaluacion se hizo con metricas de referencia contra las salidas del modelo BF16.
- Despliegue en infraestructura Blackwell para pipelines multimedia: al estar pre-cuantizado y pensado para TensorRT-LLM, encaja en entornos de produccion que ya operan GPUs B300 o GB300 y necesitan reducir el coste de memoria frente a BF16.

## Benchmarks y rendimiento

La model card describe una evaluacion con 48 prompts de text-to-video-and-audio (24 centrados en calidad visual y 24 en calidad de audio) procedentes del conjunto de prompts de H3 acceleration arena. Cada prompt se genero una vez con el modelo BF16 y otra con este modelo NVFP4, con la misma semilla (42), a 1344x768, 124 fotogramas (unos 5 segundos) a 24 FPS, 50 pasos de muestreo y con audio. Sin embargo, en la informacion disponible no se incluyen los valores numericos de esas metricas de referencia.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 163,8 GB en safetensors, lo que da una orientacion del espacio en disco necesario; la VRAM real dependera de los componentes no cuantizados (text encoder Qwen3-VL-32B, VAE de video y VAE de audio) y de la resolucion y duracion del clip.
- GPU recomendadas: NVIDIA Blackwell B300 y GB300, unicas microarquitecturas declaradas compatibles.
- Cabe en GPU de consumo: no disponible; la model card no menciona compatibilidad con RTX 4090 ni otras GPUs consumer.
- Opciones de despliegue: TensorRT-LLM como runtime declarado; el repositorio esta en formato Diffusers, por lo que se integra en flujos basados en la libreria diffusers.
- Sistema operativo: Linux.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Hardware |
|---|---|---|---|---|---|
| NVIDIA MiniMax-H3 NVFP4 | 33B (transformer) | no disponible | Video + audio estéreo | NVIDIA Open Model Agreement + MiniMax H3 Community License | Blackwell B300/GB300 |
| MiniMaxAI/MiniMax-H3 (BF16) | 33B (transformer) | no disponible | Video + audio estéreo | MiniMax H3 Community License | no disponible |
| Otros modelos text-to-video con audio | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa mas relevante es frente al modelo base BF16 del que deriva: misma arquitectura y mismos componentes auxiliares, con el transformer en NVFP4 en lugar de BF16. No se dispone de datos de benchmarks de terceros para establecer comparaciones cuantitativas con otras familias de generacion de video.

## Limitaciones y advertencias

- Solo se incluye la pipeline T2VA; las variantes FL2VA y Ref2VA del modelo original no estan disponibles en este repositorio.
- La cuantizacion NVFP4 puede introducir degradaciones en calidad visual o de audio frente al BF16; la model card no publica los valores numericos de la evaluacion comparativa.
- Compatibilidad de hardware muy restringida: unicamente NVIDIA Blackwell (B300, GB300) y Linux, lo que excluye GPUs Ampere, Hopper y consumer.
- Dependencia de TensorRT-LLM como runtime, lo que limita alternativas de despliegue como llama.cpp u Ollama.
- El modelo base declara los datos de entrenamiento como no divulgados, lo que impide evaluar sesgos de composicion del dataset.
- Riesgo de alucinacion visual y sonora: el modelo puede generar contenido incoherente con el prompt o audio desincronizado, especialmente en escenas complejas.
- Idiomas soportados no disponibles; el rendimiento multilingue no esta documentado.
- Restricciones de licencia: el uso se rige por el NVIDIA Open Model Agreement, con la licencia adicional MiniMax H3 Community License; es necesario revisar ambas para uso comercial.
- El modelo no es propiedad de NVIDIA y se distribuye para cumplir requisitos de terceros; la responsabilidad sobre el modelo base recae en MiniMax.
- Se recomienda validacion especifica por caso de uso siguiendo la metodologia V-model antes de desplegar en produccion.
- El numero de descargas registrado es muy bajo (1), lo que sugiere poca validacion externa de la comunidad hasta la fecha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nvidia/MiniMax-H3-NVFP4
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Licencia MiniMax H3 Community License: https://huggingface.co/MiniMaxAI/MiniMax-H3/blob/main/LICENSE
- NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- TensorRT-LLM: https://github.com/NVIDIA/TensorRT-LLM
- Dataset de calibracion VideoUFO: https://huggingface.co/datasets/WenhaoWang/VideoUFO
- Conjunto de prompts H3 acceleration arena: https://huggingface.co/spaces/multimodalart/h3-acceleration-arena/blob/main/prompts/prompts.json
