# Xylolabs/table-transformer-structure-recognition-CoreML

## Resumen

`Xylolabs/table-transformer-structure-recognition-CoreML` es la conversión a Core ML en FP16 del modelo `microsoft/table-transformer-structure-recognition` (commit `f4d4bdc85c3f`, 58 MB en su versión original), empaquetada por Xylolabs para su ejecución sobre la Apple Neural Engine. El modelo resuelve la detección de la estructura interna de tablas en documentos: localiza filas, columnas, cabeceras y celdas fusionadas, devolviendo cajas delimitadoras que permiten reconstruir la tabla completa.

Se trata de un modelo de visión por computador (pipeline `object-detection`) orientado a document AI, pensado para funcionar íntegramente en local sobre hardware Apple silicon con macOS 15 o superior. El repositorio incluye un script (`table.py`) que combina la salida del detector con la extracción de texto de un PDF (vía `pypdfium2`) o de un lector propio, y genera la tabla final en CSV, HTML o JSON.

Su relevancia actual radica en que permite procesar tablas de PDF e imágenes sin enviar documentos a la nube ni depender de GPUs, con latencias de entre 5,8 ms y 24,8 ms en una Apple M4 según la relación de aspecto de la imagen, y con una precisión en GriTS de estructura y contenido de 0,9858 sobre 687 tablas de PubTables-1M, prácticamente idéntica a la del modelo original en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Table Transformer (transformer de visión para detección de objetos, base del original `microsoft/table-transformer-structure-recognition`) |
| Parametros totales | no disponible (el paquete FP16 ocupa 58 MB; el repositorio completo 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa imágenes de una tabla por inferencia) |
| Tipos de cuantizacion | FP16 (Core ML, `base_model_relation: quantized`) |
| Idiomas soportados | no disponible (el reconocimiento de texto lo aporta el lector externo: PDF o Vision de macOS) |
| Licencia | MIT |
| Formato de pesos | Core ML (`.mlpackage`/`.mlmodel`), más `table.py` como utilidad de inferencia |

## Arquitectura y entrenamiento

El modelo es un detector de objetos basado en transformer (DETR-like) especializado en la estructura de tablas: recibe la imagen recortada de una tabla y predice cajas para filas, columnas, cabeceras y celdas fusionadas. Xylolabs no ha reentrenado el modelo; realiza una conversión de `microsoft/table-transformer-structure-recognition` a Core ML en FP16, manteniendo la relación `base_model_relation: quantized` respecto al original.

Los datos de entrenamiento del modelo base corresponden a PubTables-1M, según se desprende de la evaluación del autor sobre 687 tablas de ese conjunto. No se dispone de información detallada en la model card sobre el número de tokens, composición del dataset ni si hubo RLHF/DPO, por lo que esos datos se consideran no disponibles. La innovación técnica del paquete es la conversión a Core ML con segmentación para Neural Engine, CPU y GPU, y el script `table.py`, que añade el margen fijo esperado por el modelo, empareja las cajas con palabras y emite avisos cuando hay palabras fuera de celda o celdas dudosas.

## Capacidades

- Detección de estructura de tablas: filas, columnas, cabeceras y celdas fusionadas sobre imágenes de tablas recortadas.
- Conversión de tablas de PDF o imagen a CSV, HTML y JSON mediante `table.py`.
- Extracción de texto desde el propio PDF (`pypdfium2`) o desde un lector externo (lista de palabras con bounding boxes), y uso del reconocimiento de texto nativo de macOS (Vision) cuando se indica.
- Detección de errores de extracción: avisos de palabras que caen fuera de cualquier celda y marcado de celdas dudosas en la salida JSON (`"check"`).
- Detección de discrepancias entre el texto del PDF y la página (por ejemplo, PDFs que almacenan −3,35 como 23,35).
- Gestión de caracteres elevados con el prefijo `^` (por ejemplo, `10^5`).
- No incluye generación de texto, razonamiento, código, matemáticas, tool calling ni capacidades de agente; su alcance es exclusivamente la detección de estructura de tablas.

## Casos de uso

- Digitalización de informes financieros en PDF: recortando la tabla y ejecutando `table.py` con la página y la caja en puntos, se obtiene el CSV de la tabla con filas, columnas y cabeceras detectadas, sin salir del equipo.
- Extracción de tablas en pipelines de document AI on-device: el paquete Core ML se integra en aplicaciones macOS que procesan facturas o formularios localmente, con latencias de 5,8–24,8 ms por tabla en M4.
- Reconstrucción de tablas a HTML para visores o exportadores: la salida HTML permite incrustar la tabla detectada en un documento o en una interfaz web conservando la estructura de cabeceras y celdas fusionadas.
- Auditoría y control de calidad de extracciones: los avisos de palabras fuera de celda y el campo `"check"` en JSON permiten señalar celdas dudosas; según el autor, esa marca detectó 292 de las 338 celdas numéricas que macOS extrajo mal u omitió.
- Procesamiento por lotes en macOS: con el modelo en Neural Engine y un tiempo de arranque posterior de 0,9 s por tabla completa desde PDF, es viable procesar colecciones de documentos en un flujo por lotes.
- Integración con lectores OCR propios: el modo `--words words.json` acepta listas de `{"text", "bbox"}` en píxeles, lo que permite usar el detector con cualquier motor OCR que ya se tenga desplegado.
- Validación de cifras en documentos regulatorios o científicos: la comparación entre el texto del PDF y la página detecta casos de signos o dígitos corruptos en el PDF antes de dar por buena la extracción.

## Benchmarks y rendimiento

Evaluación sobre 687 tablas de PubTables-1M (AP para cajas; GriTS para la tabla final):

| Versión | AP | AP50 | GriTS estructura | GriTS contenido |
|---|---:|---:|---:|---:|
| Original, FP32 | 90,1 | 97,4 | 0,9857 | 0,9858 |
| Neural Engine | 90,8 | 97,4 | 0,9858 | 0,9858 |
| CPU | 90,7 | 97,2 | 0,9859 | 0,9861 |
| GPU | 90,8 | 97,4 | 0,9859 | 0,9860 |

El autor indica que los 0,7 puntos adicionales de AP provienen del port, no de una mejora del modelo, y que la calidad de las tablas finales es equivalente.

Latencia mediana del modelo en una Apple M4 según la forma de la imagen (ancho:alto):

| Forma | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| 2,6:1 o más ancha | 5,8 ms | 16,6 ms | 12,7 ms |
| 1,6:1 a 2,6:1 | 11,7 ms | 27,1 ms | 19,6 ms |
| Hasta 1,6:1 | 24,8 ms | 47,4 ms | 30,8 ms |

El primer arranque tarda 4 segundos; los posteriores, 0,9 segundos para una tabla completa desde PDF. En una prueba del autor con 120 imágenes pequeñas de tablas y macOS como lector de texto, se obtuvo un 84 % de celdas numéricas y un 61 % de celdas no numéricas exactas.

## Requisitos de hardware

- VRAM/almacenamiento: paquete FP16 de 58 MB; el repositorio completo ocupa 0,1 GB. No requiere GPU dedicada en el sentido de un servidor; está pensado para el Apple Neural Engine.
- Hardware objetivo: Apple silicon con macOS 15 o superior (mediciones publicadas en Apple M4). No se indican requisitos mínimos de memoria unificada, por lo que este dato es no disponible.
- Aceleración: Neural Engine, CPU y GPU de Apple son compatibles; las latencias medidas favorecen a Neural Engine en todas las formas de imagen.
- Consumer GPU (NVIDIA/AMD): el formato Core ML no está pensado para esas plataformas; para el modelo original se usaría la versión de `microsoft/table-transformer-structure-recognition` en PyTorch.
- Opciones de despliegue: Core ML con `coremltools`, `pyobjc-framework-Vision` y `table.py`; dependencias declaradas: `coremltools`, `numpy`, `pillow`, `huggingface_hub`, `pypdfium2`, `pyobjc-framework-Vision`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: mediana de 5,8 ms (relación ≥2,6:1), 11,7 ms (1,6:1–2,6:1) y 24,8 ms (≤1,6:1) en Neural Engine sobre M4; arranque inicial de 4 s y 0,9 s por tabla completa posterior.

## Comparativa con modelos similares

| Modelo | Formato / plataforma | Tamaño | Precisión (GriTS estructura) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Xylolabs/table-transformer-structure-recognition-CoreML` | Core ML FP16, Apple Neural Engine, CPU y GPU | 58 MB | 0,9858 | MIT | HF, 15 descargas, 1 like (a 2026-12-31) |
| `microsoft/table-transformer-structure-recognition` | PyTorch, FP32 | 58 MB | 0,9857 (según el autor del port) | MIT | HF, modelo base oficial |
| Otros modelos comparables de detección de estructura de tablas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otras alternativas de la misma tarea con datos verificables. El paquete Core ML no mejora la precisión del original, pero añade ejecución en Neural Engine con latencias de milisegundos y una utilidad de extracción a CSV, HTML y JSON.

## Limitaciones y advertencias

- Modelo de visión sin capacidades generativas: no produce texto, no razona, no soporta tool calling ni agentes. Solo detecta la estructura de tablas.
- Requiere recortar la imagen exactamente a la tabla, sin título ni texto circundante; el modelo espera un margen fijo que añade `table.py`.
- El reconocimiento de texto no forma parte del modelo: depende del PDF, de un lector externo o de macOS Vision. En la prueba del autor con 120 imágenes pequeñas, solo el 61 % de las celdas no numéricas fue correcto, frente al 84 % de las numéricas.
- Riesgo de errores de extracción no detectados: la marca de celdas dudosas detectó 292 de las 338 celdas numéricas erróneas u omitidas, pero también marcó 251 celdas correctas, por lo que genera falsos positivos.
- Algunos PDFS almacenan mal el texto (por ejemplo, −3,35 como 23,35); el script compara texto y página y marca esos casos, pero conviene revisar los avisos.
- Compatibilidad limitada: solo Apple silicon con macOS 15 o superior; no funciona en Windows Linux, NVIDIA u otros aceleradores sin reconvertir a otro formato.
- Licencia MIT: permite uso comercial, modificación y redistribución manteniendo el aviso de copyright; el autor remite a `LICENSE` y `NOTICE`.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; se desconoce el comportamiento fuera de la distribución de PubTables-1M.
- Soporte de idiomas: no disponible, ya que el reconocimiento de texto lo aporta el lector empleado y no el detector.
- El autor advierte que los 0,7 puntos de AP frente al original se deben al port y no implican una mejora real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/table-transformer-structure-recognition-CoreML
- Modelo base: https://huggingface.co/microsoft/table-transformer-structure-recognition
- Guía de ejecución en el Model Zoo: https://modelzoo.xylolabs.com/m/table-transformer-structure-recognition-coreml/
- Repositorio de Xylolabs referenciado en la model card (imágenes del logo): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks en el repositorio: `BENCHMARKS.md` (enlace no disponible)
- Licencia y avisos: `LICENSE` y `NOTICE` en el repositorio (enlaces no disponibles)
