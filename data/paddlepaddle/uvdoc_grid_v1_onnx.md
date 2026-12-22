# PaddlePaddle/UVDoc_grid_v1_onnx

## Resumen

UVDoc Grid v1 (ONNX) es un modelo de correccion geometrica de imagenes de documentos desarrollado por PaddlePaddle dentro del ecosistema PaddleOCR. Su funcion no es reconocer texto, sino enderezar imagenes de paginas capturadas con camara o escaner: corrige inclinacion (skew), curvatura de pagina y distorsion de perspectiva antes de pasar la imagen a un motor de OCR. El pipeline declarado en Hugging Face es `image-to-text`, aunque tecnicamente el modelo produce una rejilla de deformacion (correction grid) que PaddleX aplica a la imagen original.

La version Grid v1 reutiliza los mismos pesos entrenados que el UVDoc original, pero cambia la interfaz de salida: en lugar de devolver una imagen corregida completa, devuelve una rejilla de correccion pequena a partir de una entrada de tamano fijo. PaddleX aplica despues esa rejilla sobre la imagen original por franjas (strips), lo que reduce el uso pico de memoria en paginas grandes. La imagen corregida conserva sus dimensiones originales.

El modelo se distribuye en formato ONNX (repo de 0,1 GB) y se invoca a traves de PaddleOCR con `model_name="UVDoc"` y `engine="onnxruntime"`. Esta pensado para integrarse como etapa de preprocesado en pipelines de digitalizacion documental donde la calidad de captura es heterogenea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de prediccion de rejilla de deformacion (correction grid) para unwarping documental; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; distribucion en ONNX (precision concreta no indicada) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (paquete `.tar` de inferencia: `UVDoc_grid_v1_onnx_infer.tar`) |

## Arquitectura y entrenamiento

La informacion disponible indica que UVDoc corrige skew, curvatura de pagina y distorsion de perspectiva en imagenes de documentos para mejorar el reconocimiento de texto. Grid v1 emplea los mismos pesos entrenados que el UVDoc original; el cambio es de interfaz: el modelo devuelve una rejilla de correccion pequena calculada sobre una entrada de tamano fijo, y PaddleX aplica esa rejilla a la imagen original en franjas para limitar el consumo pico de memoria.

No se detallan en la informacion proporcionada el tipo de red (CNN, transformer o hibrida), el numero de parametros, el volumen de datos de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de ajuste fino como RLHF o DPO. El unico dato de evaluacion mencionado es el CER de 0,179 reportado para el modelo UVDoc original sobre el benchmark DocUNet.

## Capacidades

- Correccion de inclinacion (skew) en imagenes de documentos.
- Correccion de curvatura de pagina, tipica de libros y paginas fotografiadas.
- Correccion de distorsion de perspectiva en capturas con camara.
- Generacion de una rejilla de correccion de baja resolucion a partir de una entrada de tamano fijo.
- Aplicacion por franjas de la rejilla sobre la imagen original, con menor pico de memoria en paginas grandes.
- Conservacion de las dimensiones originales de la imagen corregida.
- Integracion con PaddleOCR y PaddleX mediante `TextImageUnwarping` y el motor `onnxruntime`.
- No es un modelo de generacion de texto ni de reconocimiento de caracteres: es una etapa de preprocesado geometrico previa al OCR.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Digitalizacion de libros y archivisticos: el modelo endereza paginas curvadas cerca del lomo antes de pasarlas a un OCR, lo que reduce errores de reconocimiento en margenes y lineas deformadas.
- Escaneo movil de documentos: fotografias tomadas con movil presentan perspectiva e inclinacion; UVDoc las normaliza geometricamente antes de extraer texto, sin necesidad de un escaner plano.
- Pipelines de facturas y formularios: en la fase de preprocesado, la correccion geometrica mejora la alineacion de campos y facilita el posterior recorte y reconocimiento de regiones.
- Procesado por lotes de paginas grandes: la salida en rejilla y la aplicacion por franjas reducen el pico de memoria, lo que permite procesar paginas de alta resolucion en entornos con VRAM o RAM limitadas.
- Integracion en servidores ONNX: al distribuirse en ONNX y ejecutarse con `onnxruntime-gpu`, puede desplegarse en infraestructura con GPU o CPU sin depender del framework de entrenamiento.
- Preprocesado en sistemas de OCR multilingue (en, zh): sirve como etapa previa comun para motores de reconocimiento en ingles y chino.
- Mejora de datasets para entrenamiento de OCR: normalizar geometricamente imagenes antes de anotarlas reduce la variabilidad y facilita la generacion de ground truth alineado.

## Benchmarks y rendimiento

| Modelo | Benchmark | Metrica | Valor |
|---|---|---|---|
| UVDoc (modelo original) | DocUNet | CER | 0,179 |

La model card indica que esta puntuacion corresponde al modelo UVDoc original y no se aportan resultados propios de la variante Grid v1. No se han publicado en la informacion disponible resultados de benchmarks adicionales (latencia, throughput, comparativas con otros modelos de unwarping).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repo ocupa 0,1 GB, lo que sugiere un modelo ligero, pero no se indica el consumo real.
- GPU recomendadas: no disponible. El uso de `onnxruntime-gpu` permite ejecucion en GPU, pero no se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; por el tamano del paquete es plausible, pero no hay dato que lo verifique.
- Opciones de despliegue: PaddleOCR (CLI y API Python `TextImageUnwarping`) con motor `onnxruntime`; PaddleX para la aplicacion de la rejilla por franjas. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| UVDoc Grid v1 (ONNX) | Unwarping documental (rejilla) | no disponible | no aplica | CER 0,179 en DocUNet (heredado del UVDoc original) | Apache 2.0 | Hugging Face, PaddleOCR/PaddleX |
| UVDoc (ONNX) | Unwarping documental (imagen corregida) | no disponible | no aplica | CER 0,179 en DocUNet | Apache 2.0 | Hugging Face |
| Otros modelos de unwarping documental | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica alternativa documentada en la informacion es el UVDoc original, del que Grid v1 hereda pesos y metrica; la diferencia es la interfaz de salida (rejilla frente a imagen corregida) y el menor pico de memoria al aplicar la correccion por franjas.

## Limitaciones y advertencias

- No es un modelo de OCR: no extrae texto, solo corrige la geometria de la imagen. Requiere un motor de reconocimiento posterior.
- Los idiomas declarados (en, zh) se refieren al contexto de uso del pipeline de OCR, no a una capacidad linguistica propia del modelo de unwarping.
- El unico dato de calidad disponible (CER 0,179) corresponde al modelo original sobre DocUNet; no hay evaluacion publicada de Grid v1 en la informacion proporcionada.
- No se documentan sesgos, comportamiento ante tipos de documento no vistos (mapas, planos, imagenes no documentales) ni tasas de fallo.
- Riesgo de alucinacion no aplica en el sentido habitual (no genera texto), pero si existe riesgo de correccion geometrica erronea en imagenes con poco contenido textual o con patrones que confundan la estimacion de la rejilla.
- Requiere una version de PaddleX que soporte Grid v1; con versiones anteriores la integracion puede no funcionar.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo se distribuye como paquete `.tar` de inferencia ONNX, no como pesos safetensors; no se indica la precision numerica de los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/PaddlePaddle/UVDoc_grid_v1_onnx
- Descarga del modelo (.tar): https://huggingface.co/PaddlePaddle/UVDoc_grid_v1_onnx/resolve/archives/UVDoc_grid_v1_onnx_infer.tar
- Modelo UVDoc original: https://huggingface.co/PaddlePaddle/UVDoc_onnx
