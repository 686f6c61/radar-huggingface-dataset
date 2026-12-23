# tomfl/obscura-models

## Resumen

Obscura models es un repositorio de modelos ONNX preentrenados y convertidos por el desarrollador tomfl, pensado para ser descargado bajo demanda por la aplicacion Obscura (https://obscura.tomfl.dev). No es un modelo de lenguaje ni un modelo fundacional propio: es una coleccion de pesos de terceros convertidos a ONNX (opset 17) para tareas de restauracion y segmentacion de imagen y video, empaquetados con metadatos de precision, tamano y hash SHA-256.

El repositorio agrupa tres familias: NAFNet-SIDD-width32 para eliminacion de ruido en imagenes (117 MB en FP32, 59 MB en FP16), los predictores de video de SAM 2.1 de Meta en cuatro tamanos (tiny, small, base_plus y large) para rotoscopia, y SAM 3 de Meta para seguimiento y deteccion de instancias guiada por texto. Los pesos se convierten sin modificar respecto a los originales de Megvii y Meta, y la exportacion se realiza con scripts incluidos en el repositorio de Obscura.

Su relevancia practica es de despliegue: ofrece grafos ONNX listos para ejecucion en runtime local, con separacion encoder/tracker y banco de memoria como entrada y salida, lo que permite integrar segmentacion de video y denoising en aplicaciones de escritorio o web sin depender de PyTorch. El tamano total del repositorio es de 15,4 GB y los metadatos del Hub indican 1.881.825.088 parametros de pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NAFNet (restauracion de imagen) y SAM 2.1 / SAM 3 (segmentacion y tracking de video, Hiera backbone) |
| Parametros totales | 1.881.825.088 (metadatos del Hub, agregado del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelos de vision) |
| Tipos de cuantizacion | FP32 y FP16 (NAFNet); FP32 con pesos almacenados en FP16 y casteados a FP32 en carga (SAM 3) |
| Idiomas soportados | no disponible (SAM 3 usa un codificador de texto CLIP BPE para frases en ingles) |
| Licencia | MIT (NAFNet); Apache 2.0 (SAM 2.1); SAM License (SAM 3) |
| Formato de pesos | ONNX (opset 17); el repo tambien incluye la etiqueta gguf e imatrix en metadatos |

## Arquitectura y entrenamiento

NAFNet (Nonlinear Activation Free Network) es una red de restauracion de imagen presentada en "Simple Baselines for Image Restoration" (Chen, Chu, Zhang, Sun, ECCV 2022). La variante incluida es NAFNet-SIDD-width32, entrenada por Megvii sobre el dataset SIDD de eliminacion de ruido. La exportacion a ONNX mantiene los pesos sin cambios y deja el padding de la red fuera del grafo: la entrada es float32 NCHW RGB en rango 0..1 con altura y anchura multiplos de 16, y el llamador debe trocear la imagen.

SAM 2.1 (Meta) se exporta en dos grafos por tamano: un encoder que se ejecuta una vez por fotograma y un paso de tracking cuyo banco de memoria es a la vez entrada y salida, de modo que la aplicacion conserva el estado. La exportacion escribe RoPE con cos y sin y proyecta las claves de memoria en dos partes para mantener dinamico el numero de memorias. La verificacion frente a `SAM2VideoPredictor` en un clip de DAVIS reporta las mismas mascaras (IoU 1.0000) y logits de borde con diferencia inferior a 0.002.

SAM 3 se exporta con la misma separacion encoder/tracker, con fotogramas de 1008 x 1008, caracteristicas de 72 x 72 y mascaras de 288 x 288. El backbone se almacena en float16 y se castea a float32 al cargar (desplazamiento medio de caracteristicas de 0.0003). El detector (`sam3_find.onnx`) parte del output `trunk` del encoder y el codificador de texto (`sam3_text.onnx`) recibe 32 ids CLIP BPE y devuelve las caracteristicas de la frase. La comparacion con PyTorch da grafos con diferencia inferior a 4e-4 (0.014 en el encoder con pesos float16). No se documentan datos de entrenamiento propios ni procesos de RLHF/DPO: los pesos son los oficiales de Megvii y Meta.

## Capacidades

- Eliminacion de ruido en imagenes RGB mediante NAFNet-SIDD-width32, con entrada float32 NCHW en 0..1 y dimensiones multiplos de 16.
- Segmentacion y rotoscopia de video con SAM 2.1 en cuatro tamanos (tiny, small, base_plus, large), con banco de memoria persistente entre fotogramas.
- Seguimiento de video con SAM 3, con resolucion de trabajo de 1008 x 1008 y mascaras de 288 x 288.
- Deteccion de instancias guiada por texto con SAM 3 (`sam3_find.onnx` + `sam3_text.onnx`): localiza todas las apariciones de una frase corta como "the dog" o "wheel".
- Ejecucion en runtime ONNX sin dependencia de PyTorch.
- No dispone de generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.

## Casos de uso

- Limpieza de fotografia en aplicaciones de escritorio: NAFNet-SIDD-width32 en FP16 (59 MB) procesa imagenes troceadas por el llamador, adecuado para un pipeline de revelado o retoque que necesite denoising de alta calidad sin GPU dedicada.
- Rotoscopia asistida en edicion de video: SAM 2.1 con encoder por fotograma y tracker con banco de memoria permite mantener mascaras coherentes a lo largo de un plano, con la aplicacion gestionando el estado entre fotogramas.
- Segmentacion interactiva en herramientas de recorte: los grafos de SAM 2.1 aceptan prompts y devuelven mascaras, lo que encaja en un editor que permita seleccionar un objeto y propagarlo en el tiempo.
- Deteccion por texto en catalogos de imagen: SAM 3 con `sam3_find.onnx` y `sam3_text.onnx` localiza instancias de una frase corta en una imagen, util para etiquetado o busqueda visual sin entrenar un detector especifico.
- Efectos de video con mascaras por objeto: el tracker de SAM 3 a 1008 x 1008 permite aplicar color, desenfoque o sustitucion de fondo sobre la mascara devuelta por el paso de tracking.
- Prototipado en navegador o en cliente ligero: al ser ONNX opset 17, los grafos pueden ejecutarse con ONNX Runtime Web o con runtimes nativos, lo que facilita demos y validaciones sin infraestructura de servidor.
- Verificacion de integridad en produccion: cada archivo publica su SHA-256 y su tamano exacto, lo que permite comprobar descargas bajo demanda antes de cargar el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta verificaciones de equivalencia frente a las implementaciones de referencia: IoU 1.0000 y logits de borde con diferencia inferior a 0.002 para SAM 2.1 frente a `SAM2VideoPredictor` en un clip de DAVIS, y diferencias de grafo inferiores a 4e-4 (0.014 en el encoder con pesos float16) para SAM 3 frente a PyTorch.

## Requisitos de hardware

- NAFNet-SIDD-width32: 117 MB en FP32 y 59 MB en FP16; cabe con holgura en cualquier GPU consumer y puede ejecutarse en CPU con ONNX Runtime.
- SAM 2.1: los grafos de encoder van de 109 MB (tiny) a 852 MB (large); los de tracking rondan los 57 MB en todos los tamanos. La variante tiny y la small son aptas para GPU consumer de 8 GB; base_plus y large requieren mas VRAM en funcion de la resolucion de fotograma y del numero de memorias del banco.
- SAM 3: encoder de 921 MB, tracker de 59 MB, detector de 96 MB y codificador de texto de 707 MB. El codificador de texto es la pieza mas pesada y condiciona el presupuesto de VRAM.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, Web), con ejecucion por grafo separado encoder/tracker; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Obscura models (NAFNet-SIDD-width32) | 117 MB (FP32) | no aplica | no disponible | MIT | ONNX en este repo |
| NAFNet oficial (Megvii) | mismo peso | no aplica | referencia del repo | MIT | PyTorch en GitHub |
| Obscura models (SAM 2.1) | 109 MB a 852 MB por encoder | no aplica | IoU 1.0000 frente a referencia | Apache 2.0 | ONNX en este repo |
| SAM 2.1 oficial (Meta) | misma familia | no aplica | referencia | Apache 2.0 | PyTorch en GitHub |
| Obscura models (SAM 3) | 921 MB encoder + 707 MB texto | no aplica | diferencia < 4e-4 frente a PyTorch | SAM License | ONNX en este repo |
| SAM 3 oficial (Meta) | misma familia | no aplica | referencia | SAM License | PyTorch en GitHub |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- NAFNet requiere que el llamador trocee la imagen en bloques de dimensiones multiplos de 16; la red no aplica padding propio.
- SAM 3 usa un codificador de texto CLIP BPE orientado a frases cortas en ingles; no se documenta soporte multilingue.
- La licencia de SAM 3 es la SAM License (actualizada el 19 de noviembre de 2025), con limites de uso: prohibicion de usos militares, de guerra, nucleares, espionaje o armas, y controles de comercio. Los archivos de SAM 3 son obras derivadas de los SAM Materials y su uso implica aceptar ese acuerdo.
- La licencia MIT del repositorio no cubre por si sola los pesos de SAM 2.1 (Apache 2.0) ni de SAM 3 (SAM License); hay que respetar la licencia de cada familia.
- Los pesos de SAM 3 se almacenan en float16 y se castean a float32 al cargar, lo que introduce un desplazamiento medio de caracteristicas de 0.0003 y diferencias de hasta 0.014 en el encoder.
- Riesgo de alucinacion no aplica; en su lugar, la deteccion por texto de SAM 3 puede fallar en frases ambiguas o en objetos poco representados, y no se publican metricas de precision.
- El repositorio no documenta sesgos, idiomas soportados ni latencias; cualquier evaluacion en produccion debe medirse localmente.
- El tamano total del repo (15,4 GB) y la descarga bajo demanda implican gestionar cache y verificacion SHA-256 en el cliente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tomfl/obscura-models
- Aplicacion Obscura: https://obscura.tomfl.dev
- NAFNet (Megvii): https://github.com/megvii-research/NAFNet
- Licencia MIT de NAFNet: https://github.com/megvii-research/NAFNet/blob/main/LICENSE
- SAM 2 (Meta): https://github.com/facebookresearch/sam2
- Licencia Apache 2.0 de SAM 2: https://github.com/facebookresearch/sam2/blob/main/LICENSE
- SAM 3 (Meta): https://github.com/facebookresearch/sam3
- Licencia SAM 3 en el repositorio: SAM-LICENSE.txt
