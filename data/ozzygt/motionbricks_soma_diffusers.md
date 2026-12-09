# OzzyGT/motionbricks_soma_diffusers

## Resumen

MotionBricks SOMA es el modelo de generación de movimiento (motion in-betweening) de NVIDIA, empaquetado en formato Diffusers por el usuario OzzyGT. Concretamente, es un repack en float32 del modelo SOMA de `nvidia/MotionBricks`, adaptado para ejecutarse como pipeline de Modular Diffusers junto con los bloques personalizados `motionbricks_soma_custom_blocks`. El modelo genera la transición entre las últimas poses de un movimiento de origen y unas poses objetivo, decidiendo por sí mismo la longitud de la transición en una sola pasada forward.

El sistema se compone de tres submodelos: un `root_model` de 40M de parámetros que elige la duración y predice la trayectoria de la raíz, un `pose_model` de 137M de parámetros que predice los códigos de pose de cada token de cuatro frames, y un `pose_decoder` de 12M de parámetros que decodifica esos códigos a frames. En total, unos 189M de parámetros. Acepta poses SOMA30 o SOMA77 a 30 FPS y devuelve movimiento SOMA30.

Es relevante para investigadores y desarrolladores de animación procedural, videojuegos y robótica que necesiten sintetizar transiciones de movimiento coherentes entre clips existentes sin animación manual. El modelo se distribuye bajo la NVIDIA Open Model Agreement (los pesos) y Apache-2.0 (el código del repositorio).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline modular de difusión con tres submodelos (root_model, pose_model, pose_decoder) sobre representación de poses SOMA |
| Parametros totales | ~189M (40M root_model + 137M pose_model + 12M pose_decoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (opera sobre ventanas de 4 frames por token; duración de transición elegida por el modelo) |
| Tipos de cuantizacion | float32 (recomendado), float16 (mitad de memoria con pequeña deriva), bfloat16 (altera el movimiento de forma notable) |
| Idiomas soportados | en (inglés; el modelo no procesa texto, la etiqueta se refiere a la documentación) |
| Licencia | Pesos: NVIDIA Open Model Agreement; código: Apache-2.0 |
| Formato de pesos | safetensors (repo Diffusers de 0.8 GB) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión modular dividido en tres etapas encadenadas. El `root_model` (40M) decide la longitud de la transición y genera la trayectoria de la raíz del esqueleto; el `pose_model` (137M) predice, token a token, los códigos de pose correspondientes a cada grupo de cuatro frames; y el `pose_decoder` (12M) convierte esos códigos latentes en frames de movimiento. La generación se completa en una única pasada forward, sin bucle iterativo de muestreo explícito en la interfaz de usuario.

El repack está en float32 para reproducir con precisión el grafo ONNX original de NVIDIA usando los ajustes por defecto de PyTorch. El modelo trabaja con representaciones SOMA30 y SOMA77 a 30 FPS y produce salida SOMA30. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de movimiento de transición (motion in-betweening) entre poses de origen y poses objetivo.
- Elección autónoma de la duración de la transición en función del contexto y el objetivo.
- Predicción de trayectoria de la raíz del esqueleto (root motion) con desplazamiento configurable mediante `target_offset`.
- Soporte de entrada en dos representaciones de pose: SOMA30 y SOMA77, a 30 FPS.
- Salida de movimiento en SOMA30 lista para guardar en `.npz`.
- Control del número de poses objetivo mediante `num_target_poses`.
- Reproducción fiel del grafo ONNX original de NVIDIA en float32.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (no es un modelo de lenguaje).
- Capacidades multilingües: no aplica (modelo de movimiento, no de texto).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Animación de transiciones en videojuegos: generar el paso de una animación de carrera a una pose de parada (como el ejemplo de la model card, que detiene una carrera en 30 frames) sin keyframing manual, aprovechando que el modelo elige la duración óptima.
- Post-producción de captura de movimiento: empalmar dos tomas de mocap con un desplazamiento espacial definido (`target_offset`), rellenando el hueco entre la última pose de una toma y la primera de la siguiente.
- Previsualización rápida en pipelines de animación: producir transiciones provisionales en float16 para iterar en diseño antes de la animación final, con la opción de regenerar en float32 para la versión definitiva.
- Generación de secuencias para entrenamiento de políticas en robótica o agentes virtuales: sintetizar transiciones entre estados de movimiento para aumentar datasets de locomoción.
- Herramientas de creación de contenido para motores como Unity o Unreal: integrar el pipeline vía Diffusers en un servicio que reciba clips `.npz` y devuelva la transición, con el modelo en una GPU de consumo.
- Investigación en síntesis de movimiento: usar el repack en float32 como referencia reproducible del grafo ONNX de NVIDIA para comparar variantes de precisión (float32, float16, bfloat16) y estudiar la deriva numérica.
- Edición de animaciones existentes: dado un clip de origen y una pose objetivo desplazada, generar la interpolación respetando la trayectoria de la raíz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 0.8 GB en float32; en float16 se reduce aproximadamente a la mitad. Con overhead de runtime, cabe holgadamente en GPUs de 8 GB o menos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; una RTX 4090 o A100 es sobredimensionada para 189M de parámetros, pero acelera la inferencia. Una RTX 3060 de 12 GB o una RTX 4060 de 8 GB son suficientes.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer NVIDIA modernas.
- Opciones de despliegue: Diffusers >= 0.41.0 con ModularPipelineBlocks y los bloques personalizados `OzzyGT/motionbricks_soma_custom_blocks`; requiere `trust_remote_code=True` y `trust_components_code=True`. No se documentan opciones para llama.cpp, Ollama, vLLM ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MotionBricks SOMA (este repack) | ~189M | Difusión modular de movimiento | Poses SOMA30/SOMA77 a 30 FPS | NVIDIA Open Model Agreement (pesos), Apache-2.0 (código) | Hugging Face, formato Diffusers |
| nvidia/MotionBricks (original) | ~189M | Difusión modular de movimiento | Poses SOMA30/SOMA77 | NVIDIA Open Model Agreement | Hugging Face, grafo ONNX |
| Kimodo SOMA Modular | no disponible | Pipeline de movimiento SOMA | Poses SOMA | no disponible | Hugging Face (OzzyGT/Kimodo_SOMA_Modular) |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo procesa movimiento en representación SOMA; no acepta texto, imágenes ni audio.
- Requiere ejecutar código remoto del Hub (`trust_remote_code=True` y `trust_components_code=True`), lo que implica un riesgo de seguridad si no se revisan los repositorios de origen.
- La documentación advierte de que bfloat16 altera el movimiento de forma notable; para producción se recomienda float32, y float16 solo si se acepta una pequeña deriva.
- Dependencia estricta de `diffusers>=0.41.0`; versiones anteriores no funcionan.
- Solo se ha validado con poses a 30 FPS y salida SOMA30; no se documenta soporte para otras frecuencias.
- La licencia NVIDIA Open Model Agreement puede imponer restricciones al uso comercial; es necesario revisar el texto completo antes de desplegar en producción.
- El modelo está orientado a transiciones entre clips existentes, no a generación de movimiento desde cero a partir de descripciones.
- No hay información publicada sobre sesgos, tasas de alucinación o robustez ante poses de entrada atípicas.
- El repo tiene un uso muy bajo (25 descargas, 1 like) y fue creado en noviembre de 2026; no hay evidencia de validación comunitaria extensa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/OzzyGT/motionbricks_soma_diffusers
- Modelo original de NVIDIA: https://huggingface.co/nvidia/MotionBricks
- Bloques personalizados: https://huggingface.co/OzzyGT/motionbricks_soma_custom_blocks
- Clips de ejemplo (dataset): https://huggingface.co/datasets/OzzyGT/diffusers-examples
- Kimodo SOMA Modular: https://huggingface.co/OzzyGT/Kimodo_SOMA_Modular
- Licencia (NVIDIA Open Model Agreement): https://huggingface.co/OzzyGT/motionbricks_soma_diffusers/blob/main/LICENSE
- NOTICE con los cambios realizados: https://huggingface.co/OzzyGT/motionbricks_soma_diffusers/blob/main/NOTICE
