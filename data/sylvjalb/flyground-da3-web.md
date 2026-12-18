# SylvJalb/flyground-da3-web

## Resumen

FlyGround four-view depth models es un repositorio de exportaciones ONNX derivadas de Depth Anything 3 (DA3), el modelo de estimacion de profundidad y reconstruccion multi-vista desarrollado por ByteDance. El repositorio, publicado por el usuario SylvJalb, contiene dos variantes exportadas: DA3-SMALL (entrada de 392 x 392) y DA3-BASE (entrada de 504 x 504), ambas optimizadas para ejecucion web mediante ONNX Runtime.

El modelo resuelve la estimacion de profundidad relativa y la recuperacion de parametros de camara a partir de cuatro vistas RGB de una misma escena. La primera vista actua como referencia y el modelo predice mapas de profundidad, mapas de confianza y parametros de camara (traslacion, cuaternion XYZW y campos de vision horizontal y vertical) para cada una de las cuatro vistas. Es relevante para aplicaciones de reconstruccion 3D ligera en navegador, donde no se dispone de GPU dedicada y se requiere un formato portable.

La arquitectura subyacente se basa en el backbone DINOv2 de Meta, con atencion por slices de query de 256, pesos en media precision con activaciones en float32 y rejilla UV en float32. El tamano del repositorio es de 0,3 GB y los pesos ONNX individuales ocupan aproximadamente 53 MB (Small) y 207 MB (Base).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en DINOv2 (Depth Anything 3), atencion multi-vista con query slices de 256 |
| Parametros totales | no disponible (pesos ONNX: 53.099.278 bytes para Small, 206.987.871 bytes para Base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija de 4 vistas: [1, 4, 3, H, W]) |
| Tipos de cuantizacion | pesos en media precision (half) con activaciones float32; rejilla UV en float32 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo deriva de Depth Anything 3 de ByteDance, que emplea un backbone DINOv2 (copyright de Meta Platforms) adaptado para estimacion de profundidad multi-vista. La entrada es un tensor RGB float32 de forma [1, 4, 3, H, W] normalizado con media y desviacion estandar de ImageNet. La primera vista se utiliza como referencia y la atencion opera con slices de query de 256. Las salidas son profundidad relativa y confianza con forma [1, 4, H, W], y parametros de camara con forma [1, 4, 9] que incluyen traslacion, cuaternion XYZW y campos de vision horizontal y vertical en radianes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las exportaciones ONNX han sido validadas frente a PyTorch con una entrada sintetica con semilla, obteniendo errores L2 relativos de 0,000138 (profundidad), 0,001227 (confianza) y 0,000586 (camara) para Small, y de 0,000116, 0,000588 y 0,000166 para Base. El autor advierte explicitamente que estos errores no miden la calidad de escena.

## Capacidades

- Estimacion de profundidad relativa multi-vista a partir de cuatro imagenes RGB.
- Recuperacion de parametros de camara por vista: traslacion, cuaternion XYZW y campos de vision horizontal y vertical en radianes.
- Prediccion de mapas de confianza asociados a la profundidad estimada.
- Ejecucion en navegador mediante ONNX Runtime, con pesos en media precision y activaciones float32.
- Procesamiento de escenas con cuatro vistas simultaneas, usando la primera como referencia.
- No soporta generacion de texto, codigo, tool calling, agentes ni capacidades linguisticas.

## Casos de uso

- Reconstruccion 3D ligera en navegador: el modelo puede ejecutarse via ONNX Runtime Web para estimar profundidad y poses de camara a partir de cuatro fotos de un objeto, habilitando visores 3D sin backend GPU.
- Escaneo de objetos con movil: capturando cuatro vistas alrededor de un objeto, el modelo devuelve profundidad relativa y parametros de camara que alimentan un pipeline de texturizado o mallado.
- Realidad aumentada web: la profundidad relativa y los campos de vision permiten anclar elementos virtuales en escenas capturadas por la camara del navegador.
- Prototipado de fotogrametria: como paso previo a un pipeline completo de Structure from Motion, el modelo ofrece una inicializacion rapida de poses y profundidad para cuatro vistas.
- Demos educativas de vision por computador: el formato ONNX y el tamano reducido (53 MB en Small) facilitan su uso en entornos docentes sin infraestructura GPU.
- Validacion de pipelines de exportacion: los errores L2 reportados frente a PyTorch sirven como referencia para verificar la fidelidad de la exportacion ONNX en entornos de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta errores L2 relativos frente a PyTorch sobre una entrada sintetica con semilla, que no constituyen una medida de calidad de escena:

| Variante | Resolucion | Error L2 profundidad | Error L2 confianza | Error L2 camara |
|---|---|---|---|---|
| DA3-SMALL | 392 x 392 | 0,000138 | 0,001227 | 0,000586 |
| DA3-BASE | 504 x 504 | 0,000116 | 0,000588 | 0,000166 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ONNX ocupan 53 MB (Small) y 207 MB (Base), por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; el formato ONNX permite ejecucion en CPU y en GPUs consumer mediante ONNX Runtime.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1 GB de VRAM, aunque no se proporcionan cifras oficiales.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web para navegador); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| FlyGround DA3-SMALL (este repo) | no disponible (53 MB ONNX) | 4 vistas, 392 x 392 | Apache 2.0 | ONNX | Hugging Face |
| FlyGround DA3-BASE (este repo) | no disponible (207 MB ONNX) | 4 vistas, 504 x 504 | Apache 2.0 | ONNX | Hugging Face |
| Depth Anything 3 (DA3-SMALL / DA3-BASE) | no disponible | multi-vista | Apache 2.0 | safetensors | Hugging Face (depth-anything) |
| Depth Anything V2 | no disponible | monocular | Apache 2.0 / otras segun variante | safetensors, ONNX | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No proporciona escala absoluta: la profundidad es relativa y los parametros de camara no incluyen metricas absolutas.
- No ofrece garantias de seguridad; el autor lo indica explicitamente.
- Las oclusiones, el movimiento y los reflejos pueden romper la reconstruccion.
- Los errores L2 reportados se calculan sobre una entrada sintetica con semilla y no miden la calidad de escena real.
- El modelo no es linguistico: no soporta texto, codigo ni idiomas.
- La licencia Apache 2.0 permite uso comercial, pero se mantienen los avisos de copyright de ByteDance Ltd. y Meta Platforms, Inc. (DINOv2).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no cuenta con validacion comunitaria.
- La fecha de creacion indicada (2026-12-18) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SylvJalb/flyground-da3-web
- Repositorio Depth Anything 3: https://github.com/ByteDance-Seed/Depth-Anything-3/tree/3d835ec1a5802d64a8b8b15f817a1ab54809bfe4
- Checkpoint DA3-SMALL: https://huggingface.co/depth-anything/DA3-SMALL/resolve/e08cab65ca0ec38e7826075418411ab90cab4da3/model.safetensors
- Checkpoint DA3-BASE: https://huggingface.co/depth-anything/DA3-BASE/resolve/f4a6c9b3c95e41c82048423d3493a81ec3fa810e/model.safetensors
- Modelo ONNX Small: ./9b46879982d843177664d4d8fa089cc88cd92e586e870144a87f0830a371ab5b.onnx (SHA-256: 9b46879982d843177664d4d8fa089cc88cd92e586e870144a87f0830a371ab5b)
- Modelo ONNX Base: ./e68592d2e7583e2f1382f9df83d5eb42a397e40d076bf12e58b72ea4ffee1d3c.onnx (SHA-256: e68592d2e7583e2f1382f9df83d5eb42a397e40d076bf12e58b72ea4ffee1d3c)
