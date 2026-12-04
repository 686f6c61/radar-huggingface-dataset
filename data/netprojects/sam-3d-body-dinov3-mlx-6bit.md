# netprojects/SAM-3D-Body-DINOv3-MLX-6bit

## Resumen

SAM 3D Body DINOv3 MLX 6bit es una conversión cuantizada y no oficial del modelo facebook/sam-3d-body-dinov3 de Meta, publicada por el usuario netprojects. El modelo original resuelve la reconstrucción de cuerpo humano en 3D a partir de una imagen y una caja delimitadora de la persona: estima vértices de malla corporal, keypoints 3D y parámetros de cámara. Esta versión adapta los pesos al ecosistema MLX para ejecución en Apple Silicon, con cuantización uniforme de 6 bits aplicada exclusivamente a las capas lineales elegibles del backbone DINOv3.

La relevancia de esta ficha es práctica: permite ejecutar un pipeline de image-to-3D de cuerpo humano en hardware de Apple sin GPU dedicada, con un peso de 1,80 GB en safetensors y 465.118.226 parámetros totales. La cuantización respeta el rig, el decodificador y las cabezas del modelo original, de modo que la salida conserva la estructura de 18.439 vértices de malla, 70 keypoints 3D y parámetros de cámara.

Se trata de un derivado cuantizado, no de un modelo nuevo: la arquitectura subyacente es la del SAM 3D Body de Meta con backbone DINOv3, y la licencia aplicable es la SAM License de Meta, no Apache-2.0. El repositorio incluye un runner propio (`run_mesh.py`) y no soporta la carga empaquetada estándar de MLX en esta versión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone DINOv3 y cabezas de reconstruccion de cuerpo (rig, decoder y heads preservados) |
| Parametros totales | 465.118.226 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision image-to-3D, no aplica contexto de texto) |
| Tipos de cuantizacion | 6 bits uniforme (affine, group size 64) en capas lineales elegibles del backbone DINOv3; LayerFit 3/5 bits documentado como alternativa |
| Idiomas soportados | no disponible |
| Licencia | SAM License (sam-license), no Apache-2.0 |
| Formato de pesos | safetensors (MLX), 1,80 GB |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del SAM 3D Body de Meta con backbone DINOv3, orientado a la estimacion de cuerpo humano en 3D desde una unica imagen. La cuantizacion se limita a las capas lineales elegibles del backbone DINOv3 mediante cuantizacion afina con group size 64; el rig, el decodificador y las cabezas se mantienen en su precision original para preservar la calidad de la reconstruccion geometrica. El autor menciona ademas una variante LayerFit que asigna 3 y 5 bits segun la sensibilidad geometrica de cada capa, dentro del mismo presupuesto de tamano que la version uniforme de 4 bits.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original dentro de la informacion proporcionada. El proceso de cuantizacion parte de la conversion BF16 de MLX Community (`mlx-community/sam-3d-body-dinov3-bf16`) y se valido comparando contra esa build BF16 en la foto de ejemplo de Meta y tres transformaciones, no contra escaneos 3D de referencia ni sujetos de test independientes. La validacion reporta que la cuantizacion uniforme de 6 bits sigue mas de cerca al BF16, y que LayerFit 4 bits redujo la deriva media de vertices de 0,006880 a 0,005602 unidades de modelo frente a la uniforme de 4 bits en esas tres transformaciones, al mismo tamano de pesos.

## Capacidades

- Estimacion de malla corporal 3D: genera 18.439 vertices de malla a partir de una imagen y una caja de persona.
- Keypoints 3D: emite 70 keypoints tridimensionales del cuerpo.
- Parametros de camara: incluye parametros de camara en la salida (NPZ).
- Entrada image-to-3D: pipeline `image-to-3d` con soporte de recorte de una sola persona o bounds en pixeles (`--bbox X1 Y1 X2 Y2`).
- Ejecucion en Apple Silicon mediante MLX (probado con Python 3.12, `mlx==0.32.4` y `mlx-vlm==0.7.11`).
- No soporta carga empaquetada estandar de MLX en esta version; requiere el runner incluido.
- No emite malla texturizada, no ejecuta deteccion de personas ni verifica el refinamiento de manos.
- No dispone de tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de vision, no un LLM.
- Capacidades multilingues: no aplica / no disponible.

## Casos de uso

- Captura de movimiento desde video o imagen: procesar fotogramas con el runner y extraer keypoints 3D y malla para animacion o análisis biomecanico, aprovechando los 70 keypoints y 18.439 vertices por sujeto.
- Realidad aumentada y prueba virtual de ropa: obtener la malla corporal y los parametros de camara para alinear prendas o avatares sobre la persona en una imagen, usando el recorte de una sola persona como entrada.
- Antropometria aproximada en investigación: estimar proporciones corporales a partir de fotografias con bounds conocidos, asumiendo que las zonas ocluidas son aproximadas.
- Prototipado en portatiles Apple: desarrollar y validar pipelines de image-to-3D en un Mac con MLX sin depender de GPU NVIDIA, con un peso de 1,80 GB y el runner incluido.
- Generacion de avatares para motores de juego: exportar la malla y los keypoints a NPZ para su conversion posterior a formatos de esqueleto en herramientas de animacion.
- Evaluacion comparativa de cuantizaciones: usar la build de 6 bits como referencia practica frente a BF16 o LayerFit 4 bits en experimentos de sensibilidad geometrica, tal como hizo el autor en su validacion.
- Preprocesado para reconstruccion multi-vista: obtener poses y camaras por vista para inicializar un pipeline de fotogrametria o NeRF centrado en personas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es comparativa interna contra la build BF16 en la foto de ejemplo de Meta y tres transformaciones:

| Comparacion | Deriva media de vertices (unidades de modelo) |
|---|---|
| Uniform 4-bit | 0,006880 |
| LayerFit 4-bit | 0,005602 |
| Uniform 6-bit | sigue mas de cerca al BF16 (sin cifra publicada) |

El autor indica explicitamente que esta validacion no mide precision absoluta de reconstruccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso en safetensors es de 1,80 GB, por lo que la memoria unificada necesaria para cargar los pesos ronda ese orden de magnitud, mas overhead de activaciones.
- Hardware objetivo: Apple Silicon (MLX). Probado con Python 3.12, `mlx==0.32.4` y `mlx-vlm==0.7.11`.
- GPU NVIDIA (A100, H100, RTX 4090): no es el objetivo de esta build; requeriria otra conversion (por ejemplo, la BF16 de MLX Community o los pesos originales de Meta).
- Cabe en consumer GPU: no aplica a esta build MLX; en Apple Silicon, el tamano de pesos de 1,80 GB es compatible con equipos de memoria unificada moderada.
- Opciones de despliegue: runner incluido `run_mesh.py` con MLX. No soporta carga empaquetada estandar de MLX en esta version; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este pipeline de vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/SAM-3D-Body-DINOv3-MLX-6bit | 465.118.226 | no aplica | malla 18.439 vertices, 70 keypoints, camara | SAM License | MLX, 1,80 GB |
| mlx-community/sam-3d-body-dinov3-bf16 | no disponible | no aplica | misma salida (BF16) | SAM License | MLX, BF16 |
| facebook/sam-3d-body-dinov3 | no disponible | no aplica | misma salida (original) | SAM License | pesos originales de Meta |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la deriva de vertices reportada por el autor.

## Limitaciones y advertencias

- Modelo derivado no oficial: no esta publicado por Meta; el autor declara que es un derivado cuantizado no oficial.
- Licencia SAM License: los materiales SAM y sus derivados se distribuyen bajo la SAM License de Meta, no Apache-2.0. El Momentum Human Rig de Meta se ofrece aparte bajo Apache-2.0 (`LICENSE-APACHE`). Revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Validacion limitada: la comparacion se hizo contra la build BF16 en la foto de ejemplo de Meta y tres transformaciones, no contra escaneos 3D de referencia ni sujetos de test independientes; no mide precision absoluta.
- Anatomia ocluida aproximada: el autor advierte que las estimaciones de anatomia ocluida deben tratarse como aproximadas.
- Sin malla texturizada: el runner no emite textura.
- Sin deteccion de personas: hay que proporcionar un recorte de una sola persona o bounds en pixeles.
- Refinamiento de manos no verificado.
- Carga empaquetada estandar de MLX no soportada: usar el runner incluido y versiones fijadas de dependencias.
- Riesgo de alucinacion geometrica: al ser un modelo de reconstruccion, puede generar geometria plausible pero incorrecta en poses extremas u oclusiones severas.
- Sesgos: no disponibles en la informacion proporcionada.
- Idiomas: no aplica a un modelo de vision; no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/SAM-3D-Body-DINOv3-MLX-6bit
- Modelo base: https://huggingface.co/facebook/sam-3d-body-dinov3
- Conversion BF16 de MLX Community: https://huggingface.co/mlx-community/sam-3d-body-dinov3-bf16/tree/6d8a283b84c5569c088109589bdf938decf8ad48
- Model card de Meta (metodo upstream, paper y notebook enlazados desde alli): https://huggingface.co/facebook/sam-3d-body-dinov3
