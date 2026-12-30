# RhizomeResearch/libreyolo26-l-cls

## Resumen

`RhizomeResearch/libreyolo26-l-cls` es una conversión a JAX/Equinox, publicada en Hugging Face, de los pesos de clasificación de imágenes del modelo `LibreYOLO/LibreYOLO26l-cls`, el miembro de mayor tamaño de la rama de clasificación (ImageNet) de la familia LibreYOLO26. El modelo original lo desarrolla LibreYOLO y combina un backbone HGNetv2 con una cabeza específica de tarea; en este caso, una cabeza de clasificación de imágenes para entradas RGB de 224 × 224 píxeles normalizadas según ImageNet.

La relevancia de esta ficha es doble. Por un lado, ofrece un clasificador de imágenes de aproximadamente 15,65 millones de parámetros con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Por otro lado, demuestra un flujo de conversión reproducible de pesos PyTorch a un diseño de parámetros JAX/Equinox con validación numérica explícita: el error absoluto máximo frente a la implementación original es de 9,45e-06 y el error absoluto medio de 1,58e-06.

La publicación es muy reciente (creada el 30 de diciembre de 2026), sin descargas ni valoraciones, y está orientada a usuarios de la librería Meristax, una biblioteca JAX/Equinox de modelos multimodales. No es un lanzamiento oficial de los autores originales de LibreYOLO26, sino una conversión independiente que conserva la licencia Apache 2.0 del proyecto de origen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional: backbone HGNetv2 con cabeza de clasificación específica de tarea (familia LibreYOLO26) |
| Parámetros totales | 15.648.072 (según metadatos del Hub) |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 3 × 224 × 224) |
| Tipos de cuantización | No disponible (pesos almacenados en safetensors; el código permite cargar con `dtype=` en distinta precisión) |
| Idiomas soportados | No disponible (no aplica; tarea de clasificación de imágenes) |
| Licencia | Apache 2.0 (licencia upstream de LibreYOLO26, no la del repositorio Meristax) |
| Formato de pesos | Safetensors (diseño de parámetros JAX/Equinox) |

Datos adicionales del repositorio: tamaño aproximado de 0,1 GB, checkpoint de 62,7 MB, librería `meristax`, pipeline `image-classification`, entrada `float32` con ejes canales, altura y anchura, RGB normalizado según ImageNet, y revisión upstream `e1078145ba400300974bc38019fbe75502bd0686` con SHA-256 del checkpoint PyTorch original `9a555779479436bdab3920a730ca164ca104dbc6d228ec6e39b9ec90b9301a4c`.

## Arquitectura y entrenamiento

LibreYOLO26 empareja un backbone HGNetv2 con cabezas específicas de tarea. Las tareas densas emplean un cuello CSP-PAFPN y NMS por clase; la rama de clasificación, que es la que corresponde a este repositorio, usa una cabeza de clasificación sobre el backbone. La conversión a Meristax conserva las estadísticas de lote sin fusionar y las ramas auxiliares entrenables, y el registro de validación en `config.json` incluye la reproducción de la cabeza en doble precisión y las diferencias en float32 junto con la deriva de fusión del propio PyTorch.

Los detalles de entrenamiento del modelo original (número de tokens o imágenes, composición del dataset, uso de técnicas como RLHF o DPO, aumento de datos o recetas específicas) no están disponibles en la información proporcionada. La model card indica únicamente que la familia cubre detección COCO, segmentación de instancias y pose, detección orientada DOTA, clasificación ImageNet y preentrenamiento con Objects365, lo que sugiere que el backbone se preentrena en Objects365 antes de especializarse, pero no se detalla la receta.

La innovación técnica destacable de esta publicación es el proceso de conversión: los pesos se traducen al diseño de parámetros JAX/Equinox y se almacenan en safetensors, con carga que evita asignar pesos aleatorios antes de tiempo, verificación de cada archivo descargado frente a su digest SHA-256 y soporte para cargar directamente en otra precisión o en acelerador mediante `dtype=` y `device=`. La validación numérica frente a la implementación upstream reporta un error absoluto máximo de 9,45e-06 y un error absoluto medio de 1,58e-06.

## Capacidades

- Clasificación de imágenes RGB de 224 × 224 píxeles con normalización ImageNet.
- Inferencia en JAX/Equinox mediante la librería Meristax, con carga desde configuración guardada o desde el constructor del modelo.
- Procesamiento de un ejemplo sin lote por llamada; el batching se realiza con `jax.vmap`.
- Carga de pesos en distinta precisión (`dtype=`) y en acelerador (`device=`).
- Verificación de integridad de los archivos descargados mediante SHA-256.
- Compatibilidad con el ecosistema JAX para diferenciación, compilación con XLA y despliegue en TPU/GPU.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo, audio ni visión más allá de la clasificación de imágenes.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo se integra en servicios ya construidos sobre JAX/XLA y clasifica imágenes RGB de 224 × 224 con un checkpoint de 62,7 MB, lo que simplifica el empaquetado en contenedores y el despliegue en TPU o GPU.
- Etiquetado automático de conjuntos de datos: al ser un clasificador ImageNet con licencia Apache 2.0, puede usarse para preetiquetar imágenes en pipelines de curación de datos antes de una revisión humana, sin restricciones comerciales.
- Filtrado de contenido en plataformas: clasificación rápida de imágenes subidas por usuarios para enrutar candidatas a revisión o a categorías concretas, aprovechando el bajo coste de inferencia de un modelo de 15,6 millones de parámetros.
- Moderación y control de calidad en comercio electrónico: verificación de que las imágenes de producto corresponden a la categoría declarada, usando la cabeza de clasificación como primer filtro antes de modelos más costosos.
- Investigación en visión por computador: punto de partida para fine-tuning en JAX/Equinox sobre dominios específicos, con pesos ya convertidos y validados numéricamente frente a la implementación PyTorch.
- Evaluación comparativa de backbones: referencia HGNetv2 de 15,6 millones de parámetros para comparar precisión y coste frente a otros clasificadores en estudios de eficiencia energética o de latencia en aceleradores.
- Docencia y prototipado: ejemplo reproducible de conversión de pesos entre frameworks (PyTorch a JAX/Equinox) con verificación SHA-256 y métricas de error, útil para enseñar flujos de portabilidad de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la conversión frente a la implementación upstream: error absoluto máximo de 9,45e-06 y error absoluto medio de 1,58e-06. No hay datos de precisión top-1 o top-5 en ImageNet, ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 62,7 MB en safetensors; con 15,65 millones de parámetros en float32, los pesos ocupan aproximadamente 62,6 MB, y en float16/bfloat16 unos 31,3 MB. Sumando activaciones para una imagen de 3 × 224 × 224, el consumo total es inferior a 1 GB en cualquier precisión estándar.
- GPU recomendadas: cualquier GPU con soporte CUDA y JAX, desde una RTX 3060 o superior; también es viable en CPU para inferencia puntual. En entornos de servidor, A100 o H100 resultan sobredimensionadas para un solo modelo, pero permiten procesar lotes grandes con `jax.vmap`.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 1 GB de VRAM libre, incluidas GTX 1650, RTX 3050, RTX 4060 y RTX 4090.
- Opciones de despliegue: la librería Meristax sobre JAX/Equinox es la vía documentada. No se mencionan exportaciones a GGUF, ONNX, TensorRT, vLLM, llama.cpp, Ollama ni TGI, y al ser un modelo de visión no encaja en servidores de LLM.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/libreyolo26-l-cls | 15,65 M | Imagen 3 × 224 × 224 | No disponible (solo error de conversión 9,45e-06 máx.) | Apache 2.0 | Hugging Face, librería Meristax |
| LibreYOLO/LibreYOLO26l-cls (upstream) | No disponible en la información | Imagen 3 × 224 × 224 | No disponible | Apache 2.0 | Hugging Face, PyTorch |
| Otros clasificadores de la familia LibreYOLO26 (variantes s/m) | No disponible | Imagen 224 × 224 | No disponible | Apache 2.0 | Repositorio LibreYOLO26 |
| Clasificadores ImageNet de referencia (ResNet, EfficientNet) | No disponible en esta búsqueda | Imagen 224 × 224 | No disponible | Variables | Amplia disponibilidad |

La única comparación documentada es con el modelo upstream `LibreYOLO/LibreYOLO26l-cls`, del que esta publicación es una conversión directa con diferencias numéricas del orden de 1e-06. No se dispone de datos para comparar con alternativas de otros proyectos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de un entrenamiento sobre ImageNet, es previsible que herede los sesgos de etiquetado de ese conjunto, aunque no se documenta.
- Riesgo de alucinación: en clasificación de imágenes, el riesgo se traduce en etiquetas incorrectas o confiadas en exceso; no se publican curvas de calibración ni umbrales de confianza.
- Limitaciones de entrada: solo acepta imágenes RGB de 224 × 224 normalizadas según ImageNet; no hay soporte documentado para otras resoluciones, otras modalidades ni texto.
- Restricciones de licencia: la licencia es Apache 2.0, heredada de LibreYOLO26 y no la del repositorio Meristax (MIT y Apache 2.0). Los términos pueden cambiar upstream, por lo que conviene revisar la versión vigente antes del uso comercial.
- Es una conversión independiente: no es un lanzamiento oficial de los autores de LibreYOLO26 y no implica respaldo por su parte.
- Modelo sin métricas de rendimiento publicadas: no hay precisión top-1/top-5 ni comparaciones que permitan evaluar su calidad frente a alternativas.
- Repositorio recién creado, con 0 descargas y 0 valoraciones: no hay evidencia comunitaria de uso en producción.
- Dependencia de Meristax: el uso documentado requiere esta librería JAX/Equinox; no se ofrecen exportaciones a otros formatos de despliegue.
- La reproducción numérica es muy cercana, pero no idéntica al original (error máximo de 9,45e-06), lo que puede importar en aplicaciones sensibles a diferencias de precisión.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-l-cls
- Modelo upstream: https://huggingface.co/LibreYOLO/LibreYOLO26l-cls
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper LibreYOLO26: https://doi.org/10.5281/zenodo.25725781
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
