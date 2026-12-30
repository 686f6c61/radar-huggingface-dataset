# RhizomeResearch/libreyolo26-s-seg

## Resumen

`libreyolo26-s-seg` es una conversión a JAX/Equinox del modelo de segmentación de instancias `LibreYOLO26s-seg` de LibreYOLO, publicada por RhizomeResearch dentro de su librería Meristax. Se trata de un modelo de visión por computador para segmentación de instancias sobre imágenes RGB de 640 × 640 píxeles, con 9.824.807 parámetros y pesos en formato safetensors (39,4 MB). No es un modelo de lenguaje: no genera texto ni razona, sino que produce máscaras y cajas por clase sobre una imagen de entrada.

La relevancia de esta ficha radica en que permite ejecutar un detector-segmentador YOLO moderno en el ecosistema JAX, sin pasar por PyTorch en inferencia. La conversión preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, y el autor documenta una validación numérica frente a la implementación original con un error absoluto máximo de 0,0101 y un error absoluto medio de 0,000247. La licencia Apache 2.0 del proyecto upstream se mantiene, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 con cuello CSP-PAFPN y cabeza específica de segmentación de instancias |
| Parametros totales | 9.824.807 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 3 × 640 × 640) |
| Tipos de cuantizacion | no disponible (pesos en float32; la carga admite `dtype=` para otra precisión) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |
| Libreria | meristax |
| Pipeline | image-segmentation |
| Modelo base | LibreYOLO/LibreYOLO26s-seg (revisión d6341bd430c5267758dcbd1cbe54de6fc27ff361) |
| Entrada | tensor float32 de forma 3 × 640 × 640, RGB con letterbox en [0, 1] |
| Tamano de pesos | 39,4 MB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de la familia LibreYOLO26: un backbone HGNetv2 acoplado a una cabeza específica de tarea. En tareas densas, como esta segmentación de instancias, se emplea un cuello CSP-PAFPN y NMS por clase. La familia cubre detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365; esta conversión concreta corresponde a la variante `s` de segmentación.

Los pesos originales se entrenaron en el proyecto LibreYOLO (autor Xuban Ceccon, 2026) y se convirtieron al layout de parámetros de Meristax en JAX/Equinox, almacenándose como safetensors. La conversión mantiene las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, lo que la distingue de una exportación de inferencia pura. El `config.json` incluye un registro de validación con repetición en doble precisión de la cabeza original y las diferencias en float32 frente a la deriva de fusión de PyTorch. No se detallan en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino adicionales.

## Capacidades

- Segmentación de instancias sobre imágenes RGB: devuelve máscaras y detecciones por clase para objetos COCO.
- Detección de objetos con NMS por clase como parte del pipeline de tareas densas.
- Inferencia en JAX/Equinox mediante la librería Meristax, con carga verificada por SHA-256 de cada fichero descargado.
- Ejecución en batching mediante `jax.vmap` (los modelos Meristax toman un ejemplo sin batch).
- Carga directa en otra precisión o en acelerador mediante los argumentos `dtype=` y `device=`.
- Preprocesado integrado (`model.preprocessing.preprocess`) para letterbox y normalización a [0, 1].
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Segmentación de instancias en pipelines de visión industrial: el modelo recibe imágenes de 640 × 640 y devuelve máscaras por objeto, útil para conteo, control de calidad o inspección de piezas en cinta transportadora.
- Análisis de imágenes médicas o de laboratorio como etapa de preetiquetado: al ser un modelo pequeño (9,8 M de parámetros, 39,4 MB), puede ejecutarse en CPU o GPU modesta para generar máscaras iniciales que luego revisa un anotador humano.
- Procesamiento de vídeo con `jax.vmap`: al permitir batching explícito en JAX, se puede vectorizar la inferencia sobre frames consecutivos para seguimiento y conteo de objetos.
- Integración en stacks JAX existentes: equipos que ya entrenan o despliegan en JAX/Equinox pueden incorporar el modelo sin introducir una dependencia de PyTorch en producción.
- Investigación en destilación o ajuste fino: al conservar estadísticas de batch sin fusionar y ramas auxiliares entrenables, sirve como punto de partida para fine-tuning sobre dominios propios.
- Sistemas de robótica o conducción asistida de bajo coste: la ventana de entrada fija de 640 × 640 y el tamaño reducido permiten inferencia en tiempo real en GPUs de gama media, siempre que la tarea se limite a las clases COCO.
- Prototipado rápido de aplicaciones de segmentación: la carga con `meristax.from_pretrained` y la verificación de integridad por SHA-256 simplifican la puesta en marcha en entornos reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato numérico de rendimiento es la validación de la conversión frente a la implementación upstream: error absoluto máximo de 0,0101 y error absoluto medio de 0,000247 en las salidas comparadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,8 M de parámetros en float32 (39,4 MB de pesos) y entrada de 3 × 640 × 640, el consumo es bajo y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte JAX (NVIDIA con CUDA, Apple Silicon con Metal, TPU). No se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o equivalente; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: librería Meristax sobre JAX/Equinox (`libreyolo26_s_seg(pretrained=True)` o `meristax.from_pretrained`). No se documentan exportaciones a ONNX, TensorRT, GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un modelo de visión de este tipo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| libreyolo26-s-seg (esta ficha) | 9.824.807 | 3 × 640 × 640 | Segmentación de instancias | Apache 2.0 | Hugging Face, librería Meristax (JAX) |
| LibreYOLO/LibreYOLO26s-seg | no disponible | no disponible | Segmentación de instancias | Apache 2.0 | Hugging Face, implementación upstream (PyTorch) |
| Otras variantes de la familia LibreYOLO26 (detección COCO, pose, DOTA, clasificación) | no disponible | no disponible | Detección, pose, clasificación | Apache 2.0 | Hugging Face / GitHub de LibreYOLO |

La comparación más directa es con el modelo upstream `LibreYOLO/LibreYOLO26s-seg`, del que esta ficha es una conversión con validación numérica documentada. No se dispone de datos de benchmarks ni de parámetros de alternativas de otros proyectos (por ejemplo, segmentadores YOLO de otras familias) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión: no procesa texto, no tiene capacidades de razonamiento ni de generación de lenguaje.
- La entrada está fijada a 3 × 640 × 640 con letterbox en [0, 1]; no se documenta soporte para otras resoluciones.
- El dominio de clases está limitado al conjunto de entrenamiento (COCO, según la descripción de la familia); el rendimiento fuera de esas clases no está garantizado.
- No se han publicado métricas de precisión (mAP, máscaras IoU) en la información disponible, por lo que no se puede evaluar su calidad frente a alternativas sin medirla.
- La conversión es independiente y no cuenta con el respaldo de los autores originales de LibreYOLO; no implica endorsement.
- La licencia Apache 2.0 se hereda del upstream y puede cambiar; el repositorio incluye una instantánea (`LICENSE`) y un `NOTICE` con la atribución requerida, pero conviene verificar la versión vigente antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- La librería Meristax no procesa batches de forma nativa: es necesario usar `jax.vmap`, lo que añade complejidad frente a un pipeline convencional.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-s-seg
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26s-seg
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI): https://doi.org/10.5281/zenodo.25725781
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
