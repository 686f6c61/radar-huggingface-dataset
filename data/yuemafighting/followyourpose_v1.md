# YueMafighting/FollowYourPose_v1

## Resumen

FollowYourPose_v1 es un modelo de generacion texto-a-video (text-to-video) desarrollado por Yue Ma, Yingqing He, Xintao Wang, Ying Shan, Xiu Li y Qifeng Chen, y publicado en Hugging Face bajo el identificador `YueMafighting/FollowYourPose_v1`. Se trata de un modelo de difusion derivado de Stable Diffusion (texto-a-imagen) y ajustado para generar videos de personajes controlables mediante secuencias de pose, es decir, permite condicionar tanto el movimiento del personaje (a traves de esqueletos humanos) como el contenido semantico del texto.

La propuesta tecnica se describe en el articulo "Pose-Guided Text-to-Video Generation" (arXiv:2304.01186). El modelo emplea un esquema de entrenamiento en dos etapas: primero aprende generacion texto-a-imagen controlada por pose sobre un subconjunto de LAION filtrado con deteccion de poses (LAION-Pose), y despues se ajusta sobre videos sin pose (HDVLIA) anadiendo mecanismos de atencion temporal para mantener la coherencia entre fotogramas. El resultado son videos de alta definicion alineados con las poses y el texto.

El modelo es relevante en el contexto de la generacion de video controlable, donde la mayoria de alternativas (como los modelos texto-a-video puros) no ofrecen control explicito del movimiento del personaje. Su licencia MIT y su integracion en `diffusers` facilitan su uso experimental, aunque el numero de descargas (18) y likes (19) indica una adopcion muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (derivado de Stable Diffusion texto-a-imagen) con atencion temporal y codificador convolucional de pose |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (no aplica a modelos de difusion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Pesos de `diffusers` (repo de 10.5 GB); formatos concretos no disponibles |

## Arquitectura y entrenamiento

FollowYourPose_v1 parte de Stable Diffusion (texto-a-imagen) y le anade dos componentes clave: un codificador convolucional con inicializacion a cero para codificar la informacion de pose, y bloques de atencion temporal (self-attention temporal y cross-frame self-attention) para modelar la coherencia entre fotogramas. El entrenamiento se divide en dos fases. La primera (Stage 1) entrena la generacion texto-a-imagen controlada por pose sobre LAION-Pose, un conjunto construido filtrando imagenes de LAION con deteccion de esqueletos mediante Mpose, conservando solo aquellas con mas del 50 % de puntos clave detectados. La segunda (Stage 2) ajusta el modelo sobre HDVLIA, un dataset de videos sin pose con pares video-texto, para dotar al modelo de capacidad de generacion de video manteniendo la coherencia temporal.

La innovacion principal es el esquema de entrenamiento eficiente que permite reutilizar un modelo texto-a-imagen preentrenado para generar video controlable por pose con requisitos de datos minimos. No se especifican en la informacion disponible los hiperparametros de entrenamiento, el numero de tokens o fotogramas de entrenamiento, ni si se emplearon tecnicas de alineacion como RLHF o DPO (no aplicables en este tipo de modelo).

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Control explicito del movimiento del personaje mediante secuencias de pose (esqueletos humanos).
- Generacion de videos de alta definicion alineados con la semantica del texto y la secuencia de pose.
- Aplicaciones derivadas indicadas por los autores: reemplazo de personajes, cambio de fondo, transferencia de estilo y generacion de multiples personajes.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso (no aplica a este tipo de modelo).
- Capacidades multilingues: no disponibles (el prompt de texto depende del codificador de texto de Stable Diffusion).
- No se documenta modo de razonamiento (thinking mode), vision, audio ni otras capacidades especiales.

## Casos de uso

- Generacion de videos de personajes con movimiento controlado: el modelo permite especificar una secuencia de pose (esqueleto) y un prompt de texto para producir un video donde el personaje ejecuta exactamente ese movimiento, util en animacion y previsualizacion.
- Reemplazo de personajes en video: segun los autores, el modelo soporta "character replacement", lo que permite sustituir el personaje de un video existente manteniendo la pose y el fondo.
- Cambio de fondo en videos generados: el modelo puede generar el mismo personaje y movimiento con distintos entornos descritos en el prompt, util para prototipado de escenas.
- Transferencia de estilo: aplicar un estilo visual concreto (por ejemplo, animacion o ilustracion) a un video controlado por pose, indicado como uso downstream por los autores.
- Generacion de multiples personajes: el modelo contempla la generacion de escenas con varios personajes controlados por pose, relevante para narrativa visual y storyboarding.
- Prototipado rapido en produccion audiovisual: gracias a la integracion en `diffusers` (pipeline `FollowYourPosePipeline`), se puede invocar en scripts de Python para generar clips de prueba antes de una produccion final.
- Investigacion en generacion de video controlable: el modelo sirve como base para experimentos academicos sobre control de movimiento en difusion, al estar disponible con licencia MIT y codigo en GitHub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 10.5 GB en disco, lo que sugiere que la inferencia en precision completa requiere al menos esa cantidad de memoria, y previsiblemente mas para los tensores intermedios de difusion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por el tamano del modelo (derivado de Stable Diffusion) es probable que requiera GPU con al menos 8-12 GB de VRAM, pero no hay datos confirmados.
- Opciones de despliegue: `diffusers` (pipeline `DiffusionPipeline` / `FollowYourPosePipeline`), segun el codigo de ejemplo de la model card. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI (no aplicables a modelos de difusion).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia cualitativa, el modelo se posiciona frente a otros modelos texto-a-video de la misma epoca (2023) derivados de Stable Diffusion, pero no se dispone de parametros, contexto ni rendimiento de esos modelos en la informacion disponible para establecer una comparativa numerica.

## Limitaciones y advertencias

- El modelo no fue entrenado para representar de forma factual o veraz a personas o eventos; usarlo para generar ese tipo de contenido queda fuera de su alcance.
- Riesgo de sesgos: la model card advierte explicitamente de que no debe usarse para crear o difundir videos que generen entornos hostiles o alienantes, contenido perturbador u ofensivo, o que propaguen estereotipos historicos o actuales.
- Riesgo de alucinacion: no documentado de forma especifica, pero al ser un modelo generativo de difusion puede producir contenido visual incoherente o no fiel al prompt.
- Limitaciones de contexto o idioma: no disponibles; el soporte multilingue depende del codificador de texto heredado de Stable Diffusion.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y distribucion, siempre que se incluya el aviso de copyright y la licencia. No obstante, al derivar de Stable Diffusion, deben tenerse en cuenta las condiciones de la licencia original de Stable Diffusion (CreativeML OpenRAIL-M), no detalladas en la informacion disponible.
- Caveat para produccion: el modelo tiene muy poca adopcion (18 descargas, 19 likes) y la model card contiene numerosos campos sin completar ("More Information Needed"), lo que limita la confianza para uso en produccion sin validacion propia.
- No se documentan hiperparametros de entrenamiento, datos de evaluacion ni metricas, lo que dificulta reproducir o auditar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/YueMafighting/FollowYourPose_v1
- Paper: https://arxiv.org/abs/2304.01186
- Repositorio GitHub: https://github.com/mayuelala/FollowYourPose
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/YueMafighting/FollowYourPose
- Modelo base (Stable Diffusion T2I): https://huggingface.co/CompVis/stable-diffusion-v1-4
- Perfil del autor principal: https://mayuelala.github.io/
