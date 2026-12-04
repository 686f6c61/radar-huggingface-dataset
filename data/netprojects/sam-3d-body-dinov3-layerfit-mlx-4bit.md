# netprojects/SAM-3D-Body-DINOv3-LayerFit-MLX-4bit

## Resumen

SAM 3D Body DINOv3 LayerFit MLX 4-bit es una cuantización no oficial del modelo facebook/sam-3d-body-dinov3 de Meta, publicada por el usuario netprojects. El modelo original resuelve la reconstrucción de cuerpo humano en 3D a partir de una imagen y una caja delimitadora de la persona, estimando vértices de malla corporal, keypoints 3D y parámetros de cámara. Esta versión está pensada específicamente para Apple Silicon mediante la librería MLX.

La relevancia de esta build radica en su tamaño reducido: 412,7 millones de parámetros en 1,6 GB de safetensors, lo que permite ejecutar reconstrucción de cuerpo 3D en hardware de consumo de Apple. La cuantización se limita a las capas lineales elegibles del backbone DINOv3 con precisión afín y tamaño de grupo 64, mientras que el rig, el decodificador y las cabezas se preservan en mayor precisión. La técnica LayerFit asigna 3 y 5 bits según la sensibilidad geométrica dentro de un presupuesto uniforme de 4 bits.

El modelo se distribuye bajo la licencia SAM de Meta, no Apache-2.0, y es un derivado no oficial que parte de la conversión BF16 de MLX Community. No soporta carga empaquetada estándar: requiere el runner incluido `run_mesh.py` y versiones fijadas de dependencias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv3 y cabezas de reconstruccion de cuerpo (rig y decodificador preservados) |
| Parametros totales | 412.689.426 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | 4 bits con asignacion mixta LayerFit (3 y 5 bits en capas lineales del backbone DINOv3, afin, group size 64) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | sam-license (SAM License de Meta); Momentum Human Rig bajo Apache-2.0 por separado |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es SAM 3D Body DINOv3 de Meta, que combina un backbone de vision DINOv3 con un rig humano (Momentum Human Rig) y un decodificador que produce 18.439 vertices de malla, 70 keypoints 3D y parametros de camara a partir de una imagen y una caja de persona. Esta version cuantizada no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre las capas lineales elegibles del backbone, manteniendo intactos el rig, el decodificador y las cabezas para preservar la precision geometrica.

La innovacion tecnica es LayerFit, un esquema de asignacion de bits basado en sensibilidad geometrica que distribuye 3 y 5 bits dentro del mismo presupuesto de tamano que una cuantizacion uniforme de 4 bits. Segun la model card, en tres transformaciones de la foto de ejemplo de Meta, LayerFit 4-bit redujo la deriva media de vertices de 0,006880 a 0,005602 unidades de modelo frente a la cuantizacion uniforme de 4 bits. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre procesos de RLHF o DPO, ya que esta build no modifica el entrenamiento del modelo base.

## Capacidades

- Reconstruccion de cuerpo humano en 3D a partir de una imagen y una caja delimitadora de persona.
- Estimacion de 18.439 vertices de malla corporal.
- Prediccion de 70 keypoints 3D.
- Estimacion de parametros de camara.
- Ejecucion local en Apple Silicon mediante MLX.
- Entrada opcional de bounds en pixeles mediante `--bbox X1 Y1 X2 Y2`.
- No realiza deteccion de personas: requiere recorte de una sola persona o caja proporcionada.
- No genera malla texturizada.
- No verifica refinamiento de manos.
- Soporte de tool calling, agentes, razonamiento multi-paso y capacidades multilingues: no disponible (no es un modelo de lenguaje).

## Casos de uso

- Captura de movimiento desde video o fotografia: procesando fotogramas con recortes de persona, el modelo extrae keypoints 3D y malla corporal para animacion o analisis biomecanico, aprovechando su tamano reducido para ejecucion en un Mac.
- Prototipado de avatares 3D: a partir de una imagen de cuerpo completo, se obtiene una malla de 18.439 vertices utilizable como base para rigging y animacion en pipelines de produccion de videojuegos o realidad aumentada.
- Analisis ergonomico y de postura: la estimacion de keypoints 3D y parametros de camara permite medir angulos articulares y posturas en entornos de oficina o industriales, con la ventaja de correr localmente sin enviar imagenes a la nube.
- Investigacion en vision por computador: como baseline cuantizado para comparar tecnicas de cuantizacion (LayerFit frente a uniforme) en tareas de reconstruccion geometrica sobre Apple Silicon.
- Aplicaciones de fitness y rehabilitacion: el modelo puede estimar la pose 3D del usuario desde una camara domestica para evaluar la ejecucion de ejercicios, siempre que se proporcione una caja de persona y se acepte la aproximacion en anatomia ocluida.
- Demos y herramientas educativas en macOS: integracion en aplicaciones de escritorio o notebooks que requieran reconstruccion 3D de cuerpo sin GPU dedicada, usando el runner incluido y versiones fijadas de mlx y mlx-vlm.
- Previsualizacion de assets para artistas 3D: generacion rapida de mallas corporales aproximadas a partir de referencias fotograficas, que luego se refinan manualmente en Blender u otro software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no es un modelo de lenguaje. La unica validacion reportada es la comparacion de deriva de vertices frente a la build BF16 de la comunidad y frente a cuantizacion uniforme:

| Configuracion | Deriva media de vertices (unidades de modelo) |
|---|---|
| LayerFit 4-bit | 0,005602 |
| Uniforme 4-bit | 0,006880 |
| Uniforme 6-bit | mas cercana a BF16 (sin cifra exacta) |

La validacion se realizo sobre la foto de ejemplo de Meta y tres transformaciones, no sobre escaneos 3D de referencia ni sujetos de test independientes.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB de pesos en safetensors, mas overhead de activaciones y del runner; cabe holgadamente en memoria unificada de Apple Silicon.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 en adelante) con memoria unificada suficiente; no se especifican modelos concretos en la model card.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no esta pensado para GPU NVIDIA ni CUDA.
- Opciones de despliegue: MLX con `run_mesh.py` incluido y versiones fijadas (Python 3.12, mlx==0.32.4, mlx-vlm==0.7.11). No soporta carga empaquetada estandar; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/SAM-3D-Body-DINOv3-LayerFit-MLX-4bit | 412,7 M | no aplica | safetensors MLX 4-bit | sam-license | Hugging Face, 21 descargas |
| mlx-community/sam-3d-body-dinov3-bf16 | no disponible | no aplica | MLX BF16 | sam-license | Hugging Face |
| facebook/sam-3d-body-dinov3 | no disponible | no aplica | safetensors | sam-license | Hugging Face (modelo base) |

La comparativa se limita al ecosistema del propio modelo base y su conversion BF16, ya que no se dispone de datos de otros modelos de reconstruccion de cuerpo 3D en la informacion proporcionada.

## Limitaciones y advertencias

- Validacion limitada: la comparacion se hizo sobre una sola foto de ejemplo y tres transformaciones, no sobre escaneos 3D reales ni sujetos independientes; no mide precision absoluta de reconstruccion.
- Anatomia ocluida: las estimaciones de partes ocultas del cuerpo deben tratarse como aproximadas.
- Requiere recorte de una sola persona o caja delimitadora; no incluye deteccion de personas.
- No genera malla texturizada ni verifica el refinamiento de manos.
- No soporta carga empaquetada estandar: hay que usar el runner incluido y versiones fijadas de dependencias.
- Licencia SAM de Meta, no Apache-2.0: el uso comercial esta sujeto a los terminos de la SAM License; el Momentum Human Rig se distribuye aparte bajo Apache-2.0.
- Derivado no oficial: no esta respaldado por Meta ni por MLX Community; posibles sesgos del modelo base no documentados en esta build.
- Riesgo de alucinacion geometrica: al ser un modelo de reconstruccion, puede producir mallas plausibles pero incorrectas en poses o iluminaciones atipicas.
- Solo Apple Silicon: no utilizable en CUDA ni en CPU generica sin conversion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/SAM-3D-Body-DINOv3-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/facebook/sam-3d-body-dinov3
- Conversion BF16 de MLX Community: https://huggingface.co/mlx-community/sam-3d-body-dinov3-bf16/tree/6d8a283b84c5569c088109589bdf938decf8ad48
- Licencia SAM: LICENSE en el repositorio del modelo
- Licencia Apache-2.0 del Momentum Human Rig: LICENSE-APACHE en el repositorio del modelo
- Atribuciones y modificaciones: NOTICE en el repositorio del modelo
