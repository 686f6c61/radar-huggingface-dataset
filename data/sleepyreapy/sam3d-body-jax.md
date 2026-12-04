# sleepyreapy/sam3d-body-jax

## Resumen

sam3d-body-jax es un port a JAX/Flax del modelo SAM 3D Body de Meta, desarrollado por el usuario independiente sleepyreapy. El modelo original (facebook/sam-3d-body-dinov3) resuelve la recuperacion de malla corporal humana (human mesh recovery) en 3D a partir de una sola imagen, combinando un backbone DINOv3 ViT-H+/16 con decodificadores especificos de cuerpo y manos y el rig MHR (Meta Human Rig). Este port reescribe toda la inferencia en JAX para ejecucion batcheada sobre TPUs de Google Cloud y entornos Colab TPU.

La relevancia de este port es de infraestructura: convierte un pipeline de inferencia con control de flujo dependiente de datos en un unico grafo estatico XLA por tamano de batch, lo que elimina recompilaciones entre frames y permite procesar video de forma sostenida en aceleradores TPU. Los pesos se distribuyen en safetensors (2,08 GB) y no se reentrena nada: el autor mantiene un registro de conversion (conversion_ledger.json) que da cuenta de los 1.127 tensores del checkpoint original.

El modelo tiene 941.516.618 parametros totales y un tamano de repositorio de 2,8 GB. Es un modelo de vision 3D, no un modelo de lenguaje: no procesa texto ni genera lenguaje natural. Su salida son parametros MHR, articulaciones y 70 keypoints en 3D (y opcionalmente la malla completa de 18.439 vertices).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ViT-H+/16 (backbone DINOv3) + decodificadores de cuerpo (6 capas) y manos + rig MHR |
| Parametros totales | 941.516.618 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 512x512 por persona) |
| Tipos de cuantizacion | bf16 en matmuls del transformer; fp32 en LayerNorm, RoPE, cabezas de regresion, geometria de camara y rig MHR; fp32 de referencia para paridad |
| Idiomas soportados | no aplica (modelo de vision, sin capacidades linguisticas) |
| Licencia | SAM License (other, con enlace a LICENSE en el repo) |
| Formato de pesos | safetensors + config.json; mhr_keypoints.safetensors (27 MB) y mhr_mesh.safetensors (706 MB) |
| Libreria | flax |
| Pipeline | image-to-3d |
| Modelo base | facebook/sam-3d-body-dinov3 |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo no se ha entrenado en este port: es una conversion de pesos del checkpoint original de Meta (facebook/sam-3d-body-dinov3) a formato safetensors, sin reentrenamiento. La arquitectura subyacente consta de un backbone ViT-H+/16 DINOv3 que procesa cada persona recortada a 512x512, generando 1.024 tokens de parche de anchura 1.280. Sobre esa representacion actua un decodificador de cuerpo de 6 capas que combina un token de pose, un token de prompt y 70 tokens de keypoints, reproyectando en cada capa los keypoints intermedios sobre el mapa de caracteristicas.

El pipeline completo encadena cuerpo, manos y fusion: tras la estimacion corporal se leen las cajas de las manos, se recortan ambas (la izquierda espejada) y se ejecutan backbone y decodificador de manos sobre cada una; despues se decide por mano si se confia en la estimacion (mediante pruebas de angulo de muneca, tamano de caja y concordancia de keypoints 2D) y se sustituyen pose, muneca y escala del cuerpo por las del decodificador de manos cuando corresponde.

La innovacion tecnica del port es la compilacion estatica: todo el pipeline (cuerpo, manos, fusion y refinamiento con prompt de keypoints) es un unico programa XLA por tamano de batch, con los recortes de manos como tensor acolchado [B, 2, H, W, 3] con mascara de validez y sin flujo de control Python dependiente de datos. Se mantiene una ruta rapida solo de parametros que devuelve parametros MHR, articulaciones y 70 keypoints (que solo requieren 468 de los 18.439 vertices); la malla completa es opcional. El autor verifica paridad etapa por etapa contra PyTorch en float32 con error relativo entre 1e-6 y 3e-4 en CPU y en TPU.

## Capacidades

- Recuperacion de malla corporal humana 3D a partir de una imagen y cajas de persona (formato xyxy).
- Estimacion de pose corporal completa y de manos (decodificadores separados con fusion por mano).
- Salida de keypoints 3D en metros relativos a camara: (N, 70, 3).
- Salida de keypoints 2D en pixeles sobre el frame de entrada: (N, 70, 2).
- Parametros MHR de pose e identidad (mhr_model_params, shape).
- Mascara de validez de manos fusionadas (hand_valid_mask) por lado izquierdo y derecho.
- Reconstruccion opcional de malla completa de 18.439 vertices y exportacion a OBJ.
- Inferencia batcheada de video con una sola llamada por batch, sin recompilacion entre frames.
- Ejecucion en TPU (Google Cloud, Colab TPU) y en CUDA/CPU mediante JAX.
- No soporta tool calling, agentes, texto ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Captura de movimiento sin marcadores: procesar secuencias de video con cajas de persona de cualquier detector y obtener keypoints 3D por frame en metros, util para animacion y biomecanica.
- Animacion de avatares: usar los parametros MHR de pose e identidad para retargetear movimiento humano sobre rigs digitales en produccion de videojuegos o contenido.
- Analisis ergonomico y deportivo: estimar poses corporales y de manos en video de entrenamiento para calcular angulos articulares y detectar posturas de riesgo.
- Realidad aumentada y virtual: superponer mallas corporales completas (18.439 vertices) sobre el video de entrada usando los keypoints 2D y 3D alineados con la camara.
- Procesamiento masivo en TPU: el grafo estatico por batch permite ingerir lotes fijos de frames en Google Cloud TPU sin recompilaciones, adecuado para pipelines de video a gran escala.
- Generacion de datasets 3D: extraer parametros MHR y mallas de imagenes existentes para construir corpus de pose anotados automaticamente.
- Investigacion en vision 3D: usar la paridad float32 verificada contra PyTorch para validar nuevos metodos de recuperacion de malla sin depender del stack de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (tipo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que no son aplicables a un modelo de vision 3D. La model card reporta unicamente verificacion de paridad numerica contra PyTorch: error relativo en float32 entre 1e-6 y 3e-4 por etapa (peor tensor de cada etapa), en CPU y en TPU. Los informes crudos de paridad y rendimiento estan en los directorios parity/ y bench/ del repositorio, y el benchmark de throughput se ejecuta con tools/bench_tpu.py, pero las cifras concretas no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 2,08 GB en safetensors (backbone en bf16, cabezas en fp32); el rig completo de malla anade 706 MB y el de keypoints 27 MB. La memoria de activaciones depende del tamano de batch.
- GPU recomendadas: no especificadas en la model card; al ser JAX, funciona con jax[cuda12] en GPUs NVIDIA (A100, H100, RTX 4090 son opciones plausibles, aunque el autor no las valida explicitamente).
- TPU: objetivo principal del port; probado en Google Cloud TPU y Colab TPU, con runner para TPU VM Spot incluido (tools/tpu_vm.ps1, tools/tpu_startup.sh).
- CPU: soportado mediante jax estandar, con precision de referencia fp32.
- Opciones de despliegue: JAX/Flax directamente (jax[tpu], jax[cuda12] o jax), con pipeline Sam3dBodyPipeline; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor remite a tools/bench_tpu.py y al notebook de Colab para medirlos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Salida | Framework | Licencia |
|---|---|---|---|---|---|
| sam3d-body-jax (este) | 941,5 M | imagen + cajas | keypoints 3D, parametros MHR, malla | JAX/Flax | SAM License |
| facebook/sam-3d-body-dinov3 | no disponible | imagen + cajas | keypoints 3D, parametros MHR, malla | PyTorch | SAM License |
| Otros modelos de human mesh recovery (p. ej. SMPL-based) | no disponible | imagen | malla SMPL | PyTorch | variable |

La comparativa se limita al modelo original de Meta, del que este port deriva directamente y con el que mantiene paridad numerica verificada. No se dispone de datos de benchmarks comparativos frente a otras familias de recuperacion de malla en la informacion proporcionada.

## Limitaciones y advertencias

- Es un port independiente: no esta afiliado ni respaldado por Meta; los pesos siguen bajo la SAM License, que debe revisarse antes de cualquier uso comercial.
- Requiere cajas de persona como entrada; no incluye deteccion de personas, por lo que necesita un detector externo.
- El pipeline asume un tamano de batch fijo: cambiar el batch implica un nuevo programa XLA y recompilacion, lo que penaliza cargas variables.
- La ruta rapida devuelve solo parametros y keypoints; la malla completa requiere cargar el rig de 706 MB y anadir coste de reconstruccion.
- Riesgo de estimaciones incorrectas en oclusiones severas, poses extremas o manos fuera de encuadre; la fusion por mano incluye pruebas de validez, pero no garantiza correccion.
- No procesa texto ni lenguaje: no es adecuado para tareas de NLP, tool calling ni agentes.
- Posibles sesgos heredados del dataset de entrenamiento original de Meta (no documentados en la informacion disponible), que pueden afectar a la precision segun demografia, vestimenta o iluminacion.
- No se han publicado cifras de benchmarks de precision ni de latencia en la informacion disponible; conviene medirlas con las herramientas del repositorio antes de llevar el modelo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sleepyreapy/sam3d-body-jax
- Modelo base: https://huggingface.co/facebook/sam-3d-body-dinov3
- Repositorio oficial de SAM 3D Body: https://github.com/facebookresearch/sam-3d-body
- Paper (referencia arXiv): arxiv:2602.15989
- Notebook de demo en Colab TPU: notebooks/sam3d_body_tpu_demo.ipynb (incluido en el repositorio de Hugging Face)
- Benchmark TPU: tools/bench_tpu.py (incluido en el repositorio de Hugging Face)
