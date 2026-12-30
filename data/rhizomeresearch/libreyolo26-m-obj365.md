# RhizomeResearch/libreyolo26-m-obj365

## Resumen

`libreyolo26-m-obj365` es la conversión a JAX/Equinox, publicada bajo la librería `meristax`, de los pesos de detección de objetos `LibreYOLO/LibreYOLO26m-obj365` del proyecto LibreYOLO26. No es un modelo de lenguaje: es un detector de objetos de visión por computador entrenado sobre Objects365 (pretraining), pensado para ser utilizado como base o directamente para tareas densas de detección.

La arquitectura combina un backbone HGNetv2 con un cuello CSP-PAFPN y una cabeza específica de tarea con NMS por clase. El checkpoint tiene 12.608.907 parámetros (unos 50,5 MB en safetensors, 0,1 GB de tamaño total del repositorio) y espera entradas RGB de 3×640×640 en `float32`, con letterboxing en el rango [0, 1].

Su relevancia es doble: por un lado, lleva un detector YOLO a un stack puro JAX/Equinox, lo que permite diferenciación, `jax.vmap` y despliegue en aceleradores sin depender de PyTorch; por otro, la conversión conserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, además de documentar un registro de validación con replay de cabeza en doble precisión y las diferencias en float32 frente a la deriva de fusión de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LibreYOLO26: backbone HGNetv2 + cuello CSP-PAFPN + cabeza específica de tarea con NMS por clase |
| Parametros totales | 12.608.907 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija 3×640×640) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin componentes lingüísticos) |
| Licencia | Apache 2.0 (heredada de LibreYOLO26) |
| Formato de pesos | safetensors (layout de parámetros JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo sigue la familia LibreYOLO26, que empareja un backbone HGNetv2 con cabezas específicas por tarea. Las tareas densas emplean un cuello CSP-PAFPN y un esquema de NMS por clase. La familia cubre detección COCO, segmentación de instancias, pose, detección orientada DOTA, clasificación ImageNet y pretraining sobre Objects365; este repositorio corresponde a la variante de pretraining Objects365 del tamaño `m`.

La información disponible no detalla el número de tokens ni la composición exacta del dataset de entrenamiento Objects365, ni si hubo etapas de ajuste fino posteriores. Sí se documenta el proceso de conversión: los pesos originales `LibreYOLO26m-obj365.pt` (revisión `3161e2ef6e562837dd92077a4c67d94d38db0d6e`, SHA-256 `261975f7846d5c7c48a7dedd55015351a023f4c461c89a2999869e14ad2586ce`) se trasladaron al layout de parámetros JAX/Equinox y se almacenaron en safetensors. La conversión preserva las estadísticas de batch sin fusionar y las ramas auxiliares entrenables, y el `config.json` incluye un registro de validación con replay de la cabeza en doble precisión y diferencias en float32. La comparación de salidas frente a la implementación original arroja un error absoluto máximo de 0,00984 y un error absoluto medio de 0,000154.

## Capacidades

- Detección de objetos en imágenes RGB con entrada fija de 3×640×640 y letterboxing en [0, 1].
- Pretraining sobre Objects365: adecuado como punto de partida para ajuste fino en dominios específicos.
- Cabeza con NMS por clase para tareas densas.
- Integración nativa con JAX/Equinox: un solo ejemplo por llamada y batching mediante `jax.vmap`.
- Carga de pesos verificada con SHA-256 de cada fichero descargado y sin asignación previa de pesos aleatorios.
- Soporte de `dtype=` y `device=` para cargar directamente en otra precisión o en acelerador.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni procesamiento de lenguaje, audio o vídeo.

## Casos de uso

- Pretraining y ajuste fino en dominios verticales: partir de los pesos Objects365 y reentrenar la cabeza sobre un dataset propio (retail, industria, satélite) aprovechando las 365 categorías como representación base.
- Detección en pipelines de visión sobre JAX: integrar el modelo en un flujo existente de JAX/Equinox sin introducir una dependencia de PyTorch en producción.
- Procesamiento por lotes en acelerador: usar `jax.vmap` sobre lotes de imágenes en TPU o GPU para inferencia de alto volumen en tareas de inventario o control de calidad.
- Prototipado de investigación: al estar implementado en Equinox, permite diferenciar respecto a los pesos y experimentar con ajuste fino o análisis de gradientes.
- Sistemas de vigilancia o conteo de objetos en vídeo: alimentar fotogramas a 640×640 y aplicar la cabeza con NMS por clase para conteo y localización.
- Preprocesado para modelos multimodales de Meristax: usar las detecciones como región de interés antes de pasar a un modelo de visión-lenguaje de la misma librería.
- Validación de conversiones: el registro de validación incluido en `config.json` sirve como referencia para comprobar la paridad numérica al portar el modelo a otros formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato cuantitativo de rendimiento es la comparación de la conversión frente a la implementación original de LibreYOLO26: error absoluto máximo de 0,00984 y error absoluto medio de 0,000154.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 50,5 MB en safetensors en float32; el consumo real incluye activaciones de la entrada 3×640×640 y del cuello, no cuantificadas en la información disponible.
- Con 12,6 millones de parámetros, el modelo cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.), así como en CPU.
- GPU recomendadas para producción: no disponibles en la documentación; al ser JAX/Equinox, es compatible con aceleradores NVIDIA, TPU y Apple Silicon (Metal vía JAX).
- Opciones de despliegue: la librería `meristax` con `meristax.vision.models.libreyolo26_m_obj365` o `meristax.from_pretrained(...)`. No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un detector de objetos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `RhizomeResearch/libreyolo26-m-obj365` | 12,6 M | 640×640 | Error max 0,00984 y MAE 0,000154 frente al original | Apache 2.0 | Hugging Face, librería `meristax` |
| `LibreYOLO/LibreYOLO26m-obj365` | no disponible en la información | 640×640 | Implementación de referencia PyTorch | Apache 2.0 | Hugging Face |
| Otras variantes de la familia LibreYOLO26 (COCO, segmentación, pose, DOTA, ImageNet) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face / GitHub LibreYOLO26 |

No se dispone de datos de benchmarks comparativos con otros detectores (YOLOv8, YOLO11, RT-DETR y similares) en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de visión: no genera texto, no razona y no soporta instrucciones en lenguaje natural.
- La entrada está fijada a 3×640×640 e imágenes RGB con letterboxing en [0, 1]; las imágenes de otras resoluciones deben adaptarse.
- Es un checkpoint de pretraining Objects365, no un detector ajustado a COCO; la calidad en las categorías de Objects365 frente a otras no está documentada.
- No se han publicado benchmarks propios, sesgos ni tasas de falsos positivos en la información disponible.
- La licencia Apache 2.0 proviene de LibreYOLO26 y no de Meristax; el texto puede cambiar aguas arriba, por lo que conviene revisar la versión enlazada antes de usarlo.
- Es una conversión independiente y no una release oficial de los autores originales; no implica respaldo de estos.
- El modelo se publica como repositorio de tipo conversión (0 descargas, 0 likes en el momento de la consulta), sin evidencia pública de uso en producción.
- La librería `meristax` procesa un único ejemplo sin lote; los lotes deben gestionarse con `jax.vmap`.
- No se documentan cuantizaciones ni formatos alternativos (GGUF, ONNX), lo que limita su uso fuera del stack JAX/Equinox.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/libreyolo26-m-obj365
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26m-obj365
- Repositorio LibreYOLO26: https://github.com/LibreYOLO/libreyolo26
- Paper (DOI Zenodo): https://doi.org/10.5281/zenodo.25725781
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Licencia Apache 2.0 upstream: https://github.com/LibreYOLO/libreyolo26/blob/main/LICENSE
