# OzzyGT/gemx_soma_custom_blocks

## Resumen

GEM-X SOMA Custom Blocks es un conjunto de bloques modulares para la librería diffusers que adapta el modelo nvidia/GEM-X a la reconstrucción de movimiento 3D de una persona a partir de un vídeo. El modelo original GEM-X, desarrollado por NVIDIA, resuelve el problema de captura de movimiento (motion capture) y estimación de pose en vídeo; estos bloques, publicados por el usuario OzzyGT, convierten su salida a un formato de movimiento concreto, el SOMA77, sobre el esqueleto neutro de Kimodo. El resultado se entrega como arrays numéricos (rotaciones, articulaciones posadas, posiciones de la raíz y contactos de pies) a 30 FPS, en metros y con el eje +Y hacia arriba.

La relevancia de esta ficha es doble: por un lado, documenta una adaptación práctica de un modelo de visión de NVIDIA dentro del ecosistema diffusers modular; por otro, aclara que el repositorio no contiene pesos, sino únicamente código de bloques bajo licencia Apache-2.0, mientras que los pesos reales de GEM-X quedan sujetos a la NVIDIA Open Model License. Esto es crítico para cualquier evaluación de uso comercial.

La información disponible es escasa en cuanto a arquitectura interna, número de parámetros y benchmarks: la model card se centra en el uso, el formato de entrada/salida y las dependencias. Todo dato no confirmado se marca como no disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base nvidia/GEM-X es un modelo de vídeo/pose; los bloques son adaptadores modulares de diffusers) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible (procesa listas de fotogramas de vídeo, no texto) |
| Tipos de cuantización | float32 recomendado; bfloat16 ahorra memoria pero altera el movimiento de forma perceptible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 para los bloques; los pesos de GEM-X usan NVIDIA Open Model License |
| Formato de pesos | El repositorio no contiene pesos; el código se carga vía `trust_remote_code` y los pesos desde `OzzyGT/gemx_soma_diffusers` |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de GEM-X ni sobre su proceso de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada. Lo que sí se detalla es la capa de adaptación: bloques `ModularPipelineBlocks` de diffusers (requiere `diffusers>=0.41.0` y `transformers>=5.3.0`) que envuelven el modelo base y transforman su predicción en un movimiento SOMA77 sobre el esqueleto neutro de Kimodo. El pipeline funciona a 30 FPS, por lo que el vídeo de entrada debe remuestrearse previamente con ffmpeg.

Como innovaciones técnicas destacables de la adaptación: se asume cámara fija por defecto, pero se pueden pasar `camera_rotations` (matrices de rotación mundo-a-cámara de forma `(frames, 3, 3)`) para vídeos con paneo o cámara en mano, e `intrinsics` (matriz de cámara `(3, 3)` en píxeles) si se conoce. Se aplica un bloqueo de pies (`foot_lock`) que fija los pies al suelo mientras hay contacto, con la opción de desactivarlo para obtener la predicción cruda de GEM-X. Las rotaciones de los dedos provienen del modelo de cuerpo, no del modelo de manos de GEM-X.

## Capacidades

- Reconstrucción de movimiento 3D de una persona a partir de vídeo, con salida en formato SOMA77.
- Estimación de pose 2D y esqueleto en espacio de cámara, además del movimiento en espacio de mundo.
- Seguimiento de la persona más grande del clip como sujeto principal.
- Salida de parámetros de cuerpo SOMA, incluida la forma corporal estimada, en espacio de mundo y de cámara (solicitando `soma_params` y `soma_params_camera`).
- Soporte de cámara fija por defecto y de cámara en movimiento mediante rotaciones e intrínsecos externos.
- Bloqueo de pies configurable para mejorar el realismo del contacto con el suelo.
- Salida como arrays NumPy (`local_rot_mats`, `global_rot_mats`, `posed_joints`, `root_positions`, `foot_contacts`) a 30 FPS, en metros y +Y arriba.
- No se documentan capacidades de texto, código, matemáticas, tool calling ni agentes; el modelo es puramente de visión/movimiento.

## Casos de uso

- Captura de movimiento para animación: a partir de un vídeo de una persona actuando, el pipeline genera rotaciones y posiciones articulares listas para retargeting en un motor de animación, gracias a la salida SOMA77 con convención de rotaciones definida.
- Análisis deportivo: procesar clips de karate, danza o gimnasia a 30 FPS para extraer trayectorias de articulaciones y contactos de pies, lo que permite estudiar la técnica y el apoyo en el suelo con datos cuantitativos en metros.
- Reconstrucción de escenas con cámara en movimiento: usando `camera_rotations` e `intrinsics` de un tracker, se puede recuperar el movimiento de la persona en coordenadas de mundo en grabaciones handheld o con paneo.
- Generación de datasets de movimiento sintético: los clips generados por IA (como el ejemplo de la model card, creado con MiniMax-H3) pueden convertirse en datos de movimiento etiquetados para entrenar otros modelos.
- Previsualización de animación en pipelines de VFX: integrar los bloques en un pipeline de diffusers para obtener movimiento preliminar antes de un refinado manual, aprovechando la salida en arrays comprimibles con `np.savez_compressed`.
- Investigación en visión por computador: servir como referencia reproducible para comparar estimadores de pose y movimiento, dado que el formato de salida y el esqueleto están estandarizados.
- Teleoperación o robótica blanda: el movimiento reconstruido con posiciones de raíz y contactos de pies puede alimentar controladores de personajes virtuales o robots humanoides en simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; depende del modelo base GEM-X, cuyos pesos no se detallan. Se recomienda float32 para preservar la calidad del movimiento.
- GPU recomendadas: no disponible de forma explícita; el ejemplo usa `pipe.to("cuda")`, por lo que se requiere una GPU compatible con CUDA.
- ¿Cabe en GPU de consumo? No disponible; no se indica el tamaño de los pesos.
- Opciones de despliegue: pipeline de diffusers (`ModularPipelineBlocks` + `init_pipeline`), con `trust_remote_code=True` y `trust_components_code=True`; requiere PyTorch, torchvision, opencv-python-headless, scipy y, para el ejemplo, imageio e imageio-ffmpeg.
- Latencia y throughput: no disponibles; el modelo opera a 30 FPS sobre el vídeo de entrada, pero no se indica el coste computacional por fotograma.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (reconstrucción de movimiento 3D desde vídeo) con parámetros, contexto o rendimiento verificables.

## Limitaciones y advertencias

- El repositorio no contiene pesos: solo bloques de código; los pesos de GEM-X se rigen por la NVIDIA Open Model License, que puede imponer restricciones distintas a Apache-2.0 para uso comercial.
- `trust_remote_code=True` y `trust_components_code=True` ejecutan código Python descargado del Hub; solo deben usarse con repositorios de confianza y revisando el código antes.
- El modelo asume cámara fija por defecto; en vídeos con paneo o cámara en mano hay que aportar `camera_rotations` o la calidad del movimiento se degrada.
- Solo se rastrea a la persona más grande del clip; escenas con varias personas o sujetos pequeños pueden dar resultados incorrectos.
- El vídeo debe remuestrearse a 30 FPS antes de la inferencia.
- Usar bfloat16 ahorra memoria pero cambia el movimiento de forma perceptible; para producción se recomienda float32.
- Las rotaciones de los dedos provienen del modelo de cuerpo, no del modelo de manos de GEM-X, por lo que la articulación fina de la mano puede ser menos precisa.
- Idioma soportado: solo inglés en los metadatos; no se documenta soporte multilingüe.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo de visión, los errores se manifiestan como movimientos físicamente implausibles o deriva de la pose.
- Sin benchmarks publicados, no es posible validar su precisión frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/gemx_soma_custom_blocks
- Modelo base: https://huggingface.co/nvidia/GEM-X
- Pesos y código convertidos: https://huggingface.co/OzzyGT/gemx_soma_diffusers
- Esqueleto de referencia Kimodo SOMA Modular: https://huggingface.co/OzzyGT/Kimodo_SOMA_Modular
- Repositorio original NVlabs/GEM-X: https://github.com/NVlabs/GEM-X
- Licencia Apache-2.0 de los bloques: https://huggingface.co/OzzyGT/gemx_soma_custom_blocks/blob/main/LICENSE
- Aviso NOTICE: https://huggingface.co/OzzyGT/gemx_soma_custom_blocks/blob/main/NOTICE
- NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Vídeo de ejemplo: https://huggingface.co/datasets/OzzyGT/diffusers-examples/resolve/main/gem-x/gemx_soma_karate_foot_lock_v2.mp4
