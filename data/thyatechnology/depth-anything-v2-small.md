# ThyaTechnology/depth-anything-v2-small

## Resumen

Depth Anything V2 Small es un modelo de estimacion de profundidad monocular basado en la arquitectura Depth Anything V2, desarrollado originalmente por Lihe Yang y colaboradores. Esta ficha corresponde a una exportacion ONNX cuantizada a uint8 realizada por el usuario ThyaTechnology, que redistribuye el artefacto `model_uint8.onnx` de la organizacion onnx-community, byte a byte identico al original, renombrado para mayor claridad.

El modelo estima profundidad relativa a partir de una unica imagen RGB: los valores mayores indican superficies mas cercanas a la camara, sin unidades fisicas intrinsecas ni escala absoluta compartida entre imagenes. La version Small esta pensada para inferencia en dispositivos con recursos limitados, y la cuantizacion uint8 reduce el peso del fichero a unos 27,3 MB, lo que facilita el despliegue en navegador o movil.

Su relevancia practica radica en que permite ejecutar estimacion de profundidad en local sin depender de servicios en la nube, con un formato ONNX estandar compatible con ONNX Runtime y con el demo movil de Thya Technology.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depth Anything V2 (encoder tipo ViT-S y decoder de profundidad, segun el modelo upstream) |
| Parametros totales | no disponible (el fichero uint8 ocupa 27.258.801 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | uint8 (ONNX cuantizado) |
| Idiomas soportados | no aplica (entrada de imagen, sin salida de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`depth_anything_v2_small_uint8.onnx`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Depth Anything V2, un estimador de profundidad monocular que combina un backbone tipo Vision Transformer con un decoder de profundidad que predice un mapa de profundidad relativa a la resolucion de entrada. La variante Small corresponde al modelo mas pequeno de la familia V2, disenada para un equilibrio entre calidad y coste computacional.

Los detalles concretos de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de datos sinteticos o pseudoetiquetados, y si hubo tecnicas de destilacion) no estan disponibles en la informacion proporcionada. La model card indica que el fichero ONNX es identico byte a byte al `model_uint8.onnx` del repositorio upstream de onnx-community, por lo que el proceso de cuantizacion corresponde a esa exportacion comunitaria y no se detalla aqui.

El preprocesado documentado por Thya es el siguiente: entrada RGB normalizada en float32 con orden NCHW como `pixel_values`; las dimensiones se redondean a multiplos de 14 manteniendo el aspect ratio, con el lado mayor limitado a 336 pixeles para fotos y 196 para fotogramas en vivo; las medias por canal son 0,485, 0,456 y 0,406, y las desviaciones estandar 0,229, 0,224 y 0,225 tras escalar RGB a [0, 1]. La salida es `predicted_depth`.

## Capacidades

- Estimacion de profundidad relativa monocular a partir de una imagen RGB.
- Comparacion de puntos dentro de una misma escena: valores mayores indican superficies mas cercanas.
- Inferencia en dispositivo (on-device), sin envio de datos a servidor segun la model card.
- Compatibilidad con ONNX Runtime al estar exportado en formato ONNX uint8.
- Procesado de fotogramas en vivo con limite de lado mayor de 196 pixeles.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo exclusivamente de vision para profundidad.

## Casos de uso

- Realidad aumentada en movil: superponer objetos virtuales sobre la camara usando el mapa de profundidad relativa para ocluir correctamente elementos cercanos y lejanos; el modelo cabe en 27,3 MB y se ejecuta en dispositivo.
- Segmentacion guiada por profundidad: usar `predicted_depth` como pista adicional para separar primer plano y fondo en tareas de edicion fotografica o recorte automatico.
- Efecto bokeh o desenfoque sintetico: generar una mascara de desenfoque a partir de la profundidad relativa para simular apertura de lente en fotografias, con resolucion de entrada limitada a 336 pixeles en el lado mayor.
- Navegacion asistida en interiores: estimar distancias relativas a obstaculos en fotogramas de camara para prototipos de asistencia a personas con discapacidad visual, aceptando que no hay unidades fisicas.
- Control de calidad en captura de imagen: detectar si el sujeto principal esta a una profundidad relativa coherente respecto al fondo en pipelines de fotografia automatizada.
- Prototipado rapido en navegador: integrar el ONNX con ONNX Runtime Web para demos de profundidad sin backend, aprovechando el formato estandar y la licencia Apache 2.0.
- Analisis de escenas en edge computing: procesar imagenes en dispositivos con poca memoria (Raspberry Pi, moviles) donde un modelo de profundidad de mayor tamano no cabria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 27.258.801 bytes (aproximadamente 26 MiB) en uint8, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible; al ser un modelo ONNX uint8 de bajo peso, es apto para ejecucion en CPU y en GPUs consumer, aunque no se especifican modelos concretos.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU consumer moderna e incluso en CPU, dado el tamano del artefacto; no se aportan cifras de latencia.
- Opciones de despliegue: ONNX Runtime (incluido ONNX Runtime Web o movil), y el demo movil de Thya Technology; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Depth Anything V2 Small (esta ficha, uint8 ONNX) | no disponible (26 MiB en uint8) | no aplica | no disponible | Apache 2.0 | Hugging Face, ONNX |
| Depth Anything V2 Small (upstream onnx-community) | no disponible | no aplica | no disponible | Apache 2.0 | Hugging Face |
| Depth Anything V2 Small (original PyTorch, DepthAnything) | no disponible | no aplica | no disponible | Apache 2.0 | GitHub, Hugging Face |

La diferencia principal entre esta ficha y el artefacto upstream de onnx-community es unicamente el renombrado del fichero; el contenido es identico byte a byte. No se dispone de datos de benchmarks ni de comparativas con otros estimadores de profundidad (como MiDaS o ZoeDepth) en la informacion proporcionada.

## Limitaciones y advertencias

- La salida es profundidad relativa sin unidades fisicas: no se pueden obtener distancias en metros ni comparar escalas entre imagenes distintas.
- Cada mapa de profundidad usa su propia escala de color; no hay una escala absoluta comun.
- La resolucion de entrada esta limitada por el uso documentado (lado mayor de 336 pixeles en fotos y 196 en vivo), lo que puede perder detalle en escenas complejas.
- Al estar cuantizado a uint8, puede existir una perdida de precision frente al modelo en float32; no se documenta el impacto cuantitativo.
- No se especifican sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion al proyecto Depth Anything V2 y a onnx-community.
- El repositorio aparece con 0 descargas y 0 likes y con fecha de creacion en 2026, lo que sugiere que es una redistribucion reciente sin validacion comunitaria; conviene verificar la integridad mediante el SHA-256 proporcionado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/depth-anything-v2-small
- Repositorio upstream ONNX Community: https://huggingface.co/onnx-community/depth-anything-v2-small
- Artefacto upstream en revision original: https://huggingface.co/onnx-community/depth-anything-v2-small/blob/4472b7362082ad9968fee890ca0f1e5aca36b93d/onnx/model_uint8.onnx
- Proyecto Depth Anything V2 (GitHub): https://github.com/DepthAnything/Depth-Anything-V2
- Demo movil de Thya: https://demo.thya-technology.com/mobile/
