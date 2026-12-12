# Richard-ZZZZZ/Robin-World

## Resumen

Robin-World es un modelo multimodal de gran escala orientado a la simulacion de mundos y al razonamiento espacial 3D, publicado por el autor Richard-ZZZZZ bajo el identificador `robin_world_v1_20261206`. El modelo unifica dos ramas funcionales: una rama de generacion construida sobre un backbone DiT H3 de 33B parametros con un VAE temporal-espacial de factor 24x, y una rama de comprension que fusiona capas de Qwen3-VL con DINOv3 y DA3 para tareas de percepcion de camara y QA espacial. El pipeline declarado en Hugging Face es `image-text-to-video`.

El modelo aborda un problema doble: por un lado, generar video y campos geometricos (profundidad, normales de superficie, nubes de puntos) coherentes con la fisica y la geometria de la escena; por otro, razonar sobre esa misma escena en terminos espaciales y de calibracion de camara. Para ello combina modulos discretos de mundo basados en V-JEPA 2.1 (predictor de trayectorias, puentes de estado y de nube de puntos) con slots LoRA enrutados de rango 64 que actuan sobre el backbone congelado.

Es relevante ahora porque propone una arquitectura hibrida poco habitual (DiT de generacion + LLM multimodal de comprension + modulos de mundo latentes) con licencia Apache 2.0 y pesos publicos de aproximadamente 153 GB, lo que permite reproducir y auditar el pipeline completo. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre resultados de benchmarks en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: DiT H3 (rama de generacion) + Qwen3-VL fusionado con DINOv3 y DA3 (rama de comprension) + modulos de mundo V-JEPA 2.1 |
| Parametros totales | 33B (backbone H3) + ~68 GB de pesos de comprension + 333,31M por slot LoRA de geometria + ~2,0 GB de modulos de mundo; total exacto no disponible |
| Parametros activos | No es MoE; usa LoRA enrutados de rango 64 sobre backbone congelado |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en BF16 para el backbone; no se documentan variantes GGUF, INT8 ni INT4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone, slots de geometria, cache de latentes) y `.pt` (modulos de mundo y comprension, este ultimo dividido en 4 partes) |

## Arquitectura y entrenamiento

La rama de generacion se apoya en un backbone DiT H3 de 33B parametros en BF16 (aproximadamente 73 GB) que permanece congelado, sin LoRA en el backbone, y se especializa mediante slots LoRA enrutados de rango 64 aplicados sobre 50 bloques. Se distinguen dos slots de geometria: uno de 1-NFE (evaluacion de funcion en un solo paso) para estimacion end-to-end de profundidad, normales y puntos 3D a resolucion 640x864, y otro de flow matching con `shift=3.0` y 10 pasos por defecto para video de T=8 fotogramas y campos de perspectiva. El VAE es temporal-espacial con factor de compresion 24x e incluye un codificador de texto y una cache de latentes de audio de silencio estéreo precalculada.

La rama de comprension fusiona las capas 50 a 63 de Qwen3-VL con caracteristicas de DINOv3 y DA3, anadiendo expertos enrutados de rango 64 sobre los bloques 0 a 49 y sobre el modulo de vision. Los modulos discretos de mundo (predictor de trayectorias, puentes de estado y puente de condicionamiento por nube de puntos) se basan en pesos congelados de V-JEPA 2.1. No se documenta el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es la integracion de generacion y comprension sobre una representacion latente compartida con modulos de mundo explicitos.

## Capacidades

- Generacion de video condicionada por imagen y texto (pipeline `image-text-to-video`).
- Estimacion de profundidad, normales de superficie y nubes de puntos 3D en un solo paso (1-NFE) a 640x864.
- Generacion de campos de perspectiva y flujo optico sobre secuencias de 8 fotogramas mediante flow matching.
- Razonamiento espacial 3D y QA sobre escenas, apoyado en la rama de comprension fusionada.
- Calibracion y estimacion de parametros de camara (CoGT, camera estimation).
- Prediccion de trayectorias y transiciones de estado mediante el `TrajectoryPredictor` y los `StateBridges` de V-JEPA 2.1.
- Condicionamiento por nube de puntos a traves del `PointCloudConditionBridge`.
- Soporte multimodal imagen-texto; no se documenta soporte de tool calling, function calling ni modo de agente multi-paso.
- No se documentan capacidades multilingues explicitas ni un modo de razonamiento con etiquetas think.

## Casos de uso

- Reconstruccion 3D de escenas a partir de una sola imagen: el slot de geometria 1-NFE permite obtener profundidad, normales y puntos 3D en una sola evaluacion, adecuado para pipelines de fotogrametria ligera o previsualizacion de assets.
- Simulacion de trayectorias en entornos fisicos: el `TrajectoryPredictor` de V-JEPA 2.1 permite predecir la evolucion de estados en un mundo latente, util para planificacion en robotica o videojuegos.
- Generacion de video de corta duracion condicionada por texto e imagen: el slot de flow matching con 10 pasos genera secuencias de 8 fotogramas para prototipado de storyboards o efectos.
- Calibracion de camara automatica: la rama de comprension estima parametros intrinsecos y extrinsecos, aplicable en pipelines de captura multi-camara o realidad aumentada.
- QA espacial sobre imagenes: el modelo fusionado responde preguntas sobre relaciones espaciales y geometria de la escena, util en asistentes de inspeccion tecnica.
- Condicionamiento por nube de puntos para edicion 3D: el `PointCloudConditionBridge` permite guiar la generacion con geometria explicita, adecuado en diseno industrial o arquitectura.
- Preentrenamiento de world models para RL: los modulos de mundo congelados y los puentes de estado sirven como base para entrenar politicas en entornos simulados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el backbone H3 en BF16 ocupa aproximadamente 73 GB; la rama de comprension suma unos 68 GB; los slots de geometria anaden 636 MB cada uno y los modulos de mundo unos 2,0 GB. El total combinado supera con holgura los 140 GB en BF16.
- GPU recomendadas: para el backbone completo se requiere al menos una H100 de 80 GB o A100 de 80 GB; para ejecutar ambas ramas simultaneamente se necesitan varias GPU de 80 GB o configuraciones multi-nodo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, RTX 3090 de 24 GB) en BF16 sin cuantizacion, y no se documentan variantes cuantizadas.
- Opciones de despliegue: el repositorio oficial usa `diffusers` y scripts propios (`scripts/verify_gates_1_to_3.py`, `load_qwen_for_generation`, `load_understanding_cogt`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Robin-World | 33B (backbone) + ~68 GB comprension | No disponible | World model + razonamiento 3D | Apache 2.0 | Pesos publicos en HF |
| Modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos directamente comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de sesgo.
- Riesgo de alucinacion no cuantificado; al ser un modelo generativo de video y geometria, puede producir reconstrucciones fisicamente inconsistentes.
- No se especifican idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere ausencia de validacion externa.
- La rama de comprension se distribuye en 4 partes `.pt` que deben concatenarse manualmente o mediante el loader oficial; un error en el ensamblado invalida la carga.
- Los pesos estan en BF16 sin variantes cuantizadas documentadas, lo que limita el despliegue a infraestructura de gama alta.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan las licencias de los componentes subyacentes (Qwen3-VL, DINOv3, DA3, V-JEPA 2.1), que deben verificarse por separado.
- No se documentan garantias de reproducibilidad ni resultados de benchmarks, por lo que la evaluacion en produccion requerira validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Richard-ZZZZZ/Robin-World
- Repositorio de codigo: https://github.com/Richard-Zhang-AI/Robin-World
- Pagina del proyecto: https://robin-world-model.github.io
