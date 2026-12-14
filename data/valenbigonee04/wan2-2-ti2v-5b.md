# Valenbigonee04/Wan2.2-TI2V-5B

## Resumen

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video desarrollado por Wan-AI (equipo vinculado a Alibaba, segun los enlaces oficiales del proyecto). Se trata de la variante de 5.000 millones de parametros de la familia Wan2.2, especializada en generacion texto-a-video e imagen-a-video de forma hibrida (TI2V), capaz de producir clips a 720p y 24 fps en una unica GPU de consumo como la RTX 4090.

El modelo forma parte de una actualizacion mayor de la familia Wan que introdujo arquitectura Mixture-of-Experts (MoE) en los modelos grandes (A14B y 14B) y, en esta variante de 5B, un VAE de alta compresion con ratio 16x16x4 que reduce drasticamente el coste computacional del proceso de difusion. El repositorio corresponde a una publicacion de un tercero (usuario Valenbigonee04) que replica los pesos oficiales de Wan-AI/Wan2.2-TI2V-5B; el modelo original fue liberado el 28 de julio de 2025.

Es relevante porque ofrece generacion de video en alta definicion (720p@24fps) con licencia Apache 2.0, algo poco habitual en modelos de video de esta calidad, y porque su huella permite ejecucion en hardware de consumo, lo que lo hace accesible tanto a investigacion como a produccion ligera sin infraestructura de centro de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusion para video (transformer de difusion) con VAE de alta compresion 16x16x4 |
| Parametros totales | 5B |
| Parametros activos | no disponible (la variante 5B no es MoE; el MoE se reserva a A14B/14B) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; genera clips de video) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria diffusers / wan2.2) |
| Resolucion de salida | 720p |
| Frames por segundo | 24 fps |
| Tarea | Text-to-video e image-to-video (TI2V) |
| Tamano del repo | 34,2 GB |

## Arquitectura y entrenamiento

Wan2.2-TI2V-5B es un modelo de difusion para generacion de video construido sobre un transformer de difusion y un VAE propio de Wan2.2 con ratio de compresion 16x16x4. Este VAE de alta compresion es la clave de la eficiencia del modelo: reduce la dimensionalidad del espacio latente y permite generar 720p a 24 fps con solo 5B de parametros en una GPU de consumo. A diferencia de las variantes A14B y 14B de la familia, que emplean arquitectura Mixture-of-Experts separando el proceso de denoising por pasos temporales con expertos especializados, la variante 5B es un modelo denso.

Segun la model card, Wan2.2 se entreno con un volumen de datos significativamente mayor que Wan2.1: un 65,6 % mas de imagenes y un 83,2 % mas de videos, con datos esteticos curados y etiquetados en detalle (iluminacion, composicion, contraste, tono de color). Esta curaduria permite un control mas preciso del estilo cinematografico. No se detalla en la informacion disponible el numero exacto de tokens o clips de entrenamiento, ni si se emplearon tecnicas de RLHF o DPO (poco habituales en modelos de difusion). El modelo soporta integracion con Diffusers y ComfyUI, y dispone de codigo de inferencia multi-GPU.

## Capacidades

- Generacion de video a partir de texto (text-to-video) a 720p y 24 fps.
- Generacion de video a partir de una imagen de referencia (image-to-video) a 720p y 24 fps.
- Generacion hibrida TI2V: combinacion de prompt textual e imagen de entrada.
- Control de estetica cinematografica: iluminacion, composicion, contraste y tono de color ajustables mediante prompt.
- Generacion de movimiento complejo, con mejor generalizacion en movimiento, semantica y estetica respecto a Wan2.1.
- Soporte bilingue de prompts: ingles (en) y chino (zh).
- Integracion con Diffusers y ComfyUI para flujos de trabajo de generacion.
- Ejecucion en GPU de consumo (RTX 4090) y soporte de inferencia multi-GPU.
- No se documentan capacidades de tool calling, agentes ni razonamiento multi-paso (no aplica a un modelo de difusion de video).

## Casos de uso

- Prototipado rapido de video publicitario: generar clips de 720p a 24 fps a partir de un prompt o de una imagen de producto, permitiendo iterar conceptos creativos en una sola GPU de consumo antes de pasar a produccion final.
- Previsualizacion de storyboards animados: convertir ilustraciones o frames clave en clips animados para validar ritmo y encuadre en produccion audiovisual, gracias al modo image-to-video.
- Generacion de contenido para redes sociales: producir videos cortos en formato vertical u horizontal con control de estetica cinematografica mediante etiquetas de iluminacion y composicion en el prompt.
- Investigacion en generacion de video: servir como linea base reproducible (Apache 2.0) para experimentos academicos sobre difusion, VAEs de alta compresion y control estetico, con pesos abiertos e integracion en Diffusers.
- Creacion de demos interactivas y aplicaciones web: integrar el modelo en backends con ComfyUI o Diffusers para generar video bajo demanda en herramientas de diseno o marketing.
- Aumento de datos sinteticos para vision por computador: generar secuencias de video etiquetadas para entrenar modelos de deteccion de movimiento, segmentacion temporal o reconocimiento de acciones en dominios con pocos datos reales.
- Educacion y divulgacion: producir visualizaciones animadas de conceptos a partir de texto o diagramas de entrada, con coste de infraestructura bajo al caber en una RTX 4090.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que Wan2.2 alcanza "TOP performance among all open-sourced and closed-sourced models" y que el 5B es "one of the fastest 720P@24fps models currently available", pero no se proporcionan cifras concretas (FVD, CLIP score, VBench u otras metricas) en el material consultado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo pesa 34,2 GB en safetensors (pesos en precision original). La model card indica que el modelo puede ejecutarse en una unica GPU de consumo como la RTX 4090 (24 GB de VRAM), lo que sugiere que cabe en 24 GB con la configuracion recomendada.
- GPU recomendadas: RTX 4090 (24 GB) como minimo de consumo; GPUs de centro de datos (A100, H100) para mayor throughput o inferencia multi-GPU (el repo incluye codigo de inferencia multi-GPU).
- Cabe en GPU de consumo: si, segun el autor, en RTX 4090 y previsiblemente en GPUs con 24 GB o mas; no se confirma compatibilidad con GPUs de 16 GB o menos.
- Opciones de despliegue: Diffusers, ComfyUI, codigo oficial del repositorio Wan2.2 (GitHub), descarga via huggingface-cli o modelscope-cli. Requiere torch >= 2.4.0.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / fps | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-TI2V-5B | 5B | 720p / 24 fps | Difusion + VAE 16x16x4 | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-T2V-A14B | 14B (MoE) | 480p y 720p | Difusion MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.2-I2V-A14B | 14B (MoE) | 480p y 720p | Difusion MoE | Apache 2.0 | Hugging Face, ModelScope |
| Wan2.1 | no disponible | no disponible | Difusion | Apache 2.0 | Hugging Face, GitHub |

La comparativa se limita a la propia familia Wan, ya que la informacion proporcionada no incluye datos de modelos de video de otros desarrolladores (por ejemplo, variantes abiertas de CogVideoX, HunyuanVideo o Mochi). No se dispone de metricas comparativas de rendimiento entre estos modelos en el material consultado.

## Limitaciones y advertencias

- El repositorio consultado (Valenbigonee04/Wan2.2-TI2V-5B) es una publicacion de un tercero, no el repositorio oficial de Wan-AI; conviene verificar la integridad de los pesos antes de usarlos en produccion y preferir el repo oficial Wan-AI/Wan2.2-TI2V-5B.
- Sesgos conocidos: no documentados en la informacion disponible; como todo modelo de difusion entrenado con datos web a gran escala, es previsible que herede sesgos de representacion y esteticos del dataset.
- Riesgo de alucinacion visual: no cuantificado; los modelos de difusion de video pueden generar movimiento fisicamente incoherente, artefactos temporales o contenido no solicitado.
- Limitaciones de idioma: prompts soportados en ingles y chino; el rendimiento con prompts en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe cumplir las obligaciones de atribucion y las posibles restricciones sobre los datos de entrenamiento subyacentes, no detalladas en la model card.
- Requisitos de hardware: aunque cabe en una RTX 4090, el repo de 34,2 GB implica necesidades de almacenamiento y memoria considerables; no se confirma funcionamiento en GPUs de menos de 24 GB.
- No se documentan limites de duracion de clip, numero maximo de frames ni latencias; estos parametros deben validarse empiricamente antes de dimensionar un servicio en produccion.
- La fecha de creacion del repositorio (2026-12-13) y el hecho de tener 0 descargas y 0 likes sugieren que es una copia reciente y no validada por la comunidad.

## Enlaces

- Repositorio consultado en Hugging Face: https://huggingface.co/Valenbigonee04/Wan2.2-TI2V-5B
- Repositorio oficial del modelo: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Organizacion Wan-AI en Hugging Face: https://huggingface.co/Wan-AI/
- Repositorio GitHub de Wan2.2: https://github.com/Wan-Video/Wan2.2
- Informe tecnico (arXiv 2503.20314): https://arxiv.org/abs/2503.20314
- Sitio web oficial de Wan: https://wan.video
- Blog de Wan: https://wan.video/welcome
- ModelScope (Wan-AI): https://modelscope.cn/organization/Wan-AI
- Discord del proyecto: https://discord.gg/AKNgpMK4Yj
