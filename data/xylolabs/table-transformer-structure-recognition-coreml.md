# Xylolabs/table-transformer-structure-recognition-CoreML

## Resumen

`table-transformer-structure-recognition-CoreML` es una conversión a Core ML (FP16) del modelo `microsoft/table-transformer-structure-recognition`, publicada por Xylolabs para ejecutarse en el Apple Neural Engine. El modelo resuelve la detección de estructura de tablas en documentos: identifica filas, columnas, cabeceras y celdas combinadas sobre una imagen o una región de PDF, y el script `table.py` incluido en el repositorio convierte esa detección en CSV, HTML o JSON.

La relevancia del paquete está en el despliegue: el modelo original (58 MB, checkpoint `f4d4bdc85c3f`) se ha convertido a un formato Core ML optimizado para inferencia local en Apple silicon con macOS 15 o superior, manteniendo la precisión del original (AP 90,8 frente a 90,1 en FP32 según la model card) y reduciendo la latencia a entre 5,8 ms y 24,8 ms en un Apple M4 según la relación de aspecto de la imagen. Es útil para pipelines de document AI que necesitan extraer tablas de PDF o imágenes sin salir del dispositivo.

El modelo no es un modelo de lenguaje: es un detector de objetos basado en la arquitectura Table Transformer, entrenado sobre PubTables-1M, con licencia MIT y un tamaño de repositorio de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Table Transformer (detector de objetos basado en transformer, DETR-like) |
| Parametros totales | no disponible (checkpoint original de 58 MB en FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP16 (Core ML) |
| Idiomas soportados | no disponible (modelo de vision independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete `.mlpackage`), libreria `coreml` |

## Arquitectura y entrenamiento

El modelo es una conversión del checkpoint `f4d4bdc85c3f` de `microsoft/table-transformer-structure-recognition`, un detector de objetos basado en Table Transformer. Toma como entrada una imagen de tabla (o una región recortada de una página de PDF) y predice cajas delimitadoras para elementos estructurales: filas, columnas, cabeceras y celdas combinadas. El autor del paquete indica que el original fue entrenado sobre el conjunto PubTables-1M, y que la evaluación de precisión se ha realizado sobre 687 tablas de ese mismo dataset.

La innovación de este paquete no está en el entrenamiento, sino en la conversión: se ha cuantizado el modelo a FP16 y se ha empaquetado para Core ML, con ejecución verificada en Neural Engine, CPU y GPU. La model card reporta que la conversión no degrada la calidad de las tablas finales (GriTS structure 0,9858 en Neural Engine frente a 0,9857 en FP32) y que la ligera subida de AP (90,8 frente a 90,1) proviene del port, no de un modelo mejor. No se documentan detalles de dataset, número de tokens de entrenamiento ni técnicas de RLHF/DPO, ya que no aplican a un modelo de detección.

## Capacidades

- Detección de estructura de tablas: filas, columnas, cabeceras y celdas combinadas sobre imágenes o páginas de PDF.
- Conversión de tablas a CSV, HTML o JSON mediante el script `table.py` incluido en el repositorio.
- Extracción de texto desde el propio PDF (con `pypdfium2`) o desde un lector externo que aporte palabras con cajas delimitadoras (`words.json`).
- Lectura de texto mediante macOS Vision cuando se procesa una imagen suelta.
- Marcado de celdas dudosas y de palabras que caen fuera de cualquier celda, con motivo en el campo `"check"` del JSON.
- Detección de discrepancias entre el texto del PDF y la página (por ejemplo, signos negativos que el PDF almacena mal).
- Ejecución en Neural Engine, CPU y GPU de Apple silicon.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo de visión especializado.

## Casos de uso

- Extracción de tablas de informes financieros en PDF: el script `table.py` recibe el PDF, la página y la caja de la tabla en puntos, y devuelve CSV o JSON; el modelo identifica filas y columnas y macOS o el propio PDF aportan el texto.
- Digitalización de tablas escaneadas en imágenes: se pasa la imagen al modelo, macOS Vision lee el texto y el resultado se ensambla en JSON o HTML, con marcas de celdas dudosas para revisión.
- Pipelines de document AI en local: al ejecutarse en Core ML sobre Apple silicon, permite procesar documentos sin enviar datos a la nube, algo relevante para documentos con datos personales o confidenciales.
- Validación de extracciones: el campo `"check"` y los avisos de palabras fuera de celda permiten detectar columnas omitidas o celdas mal asignadas antes de dar por buena una tabla; la model card cita que esa marca detectó 292 de las 338 celdas numéricas erróneas o perdidas de macOS.
- Procesamiento por lotes de tablas en macOS: con latencias de 5,8 ms a 24,8 ms por tabla en un M4 (según relación de aspecto), es viable procesar cientos de tablas por minuto en un solo equipo.
- Integración en aplicaciones macOS nativas: el paquete Core ML se puede cargar directamente desde Swift o Python con `coremltools`, sin dependencias de servidores de inferencia.
- Revisión de calidad de extracciones de terceros: comparar el texto del PDF con la página para marcar celdas donde el PDF almacena valores incorrectos, como `−3.35` guardado como `23.35`.

## Benchmarks y rendimiento

La model card publica resultados sobre 687 tablas de PubTables-1M. AP mide las cajas; GriTS mide la tabla final con las palabras del dataset.

| Modelo | AP | AP50 | GriTS structure | GriTS content |
|---|---:|---:|---:|---:|
| Original, FP32 | 90,1 | 97,4 | 0,9857 | 0,9858 |
| Neural Engine | 90,8 | 97,4 | 0,9858 | 0,9858 |
| CPU | 90,7 | 97,2 | 0,9859 | 0,9861 |
| GPU | 90,8 | 97,4 | 0,9859 | 0,9860 |

Tiempos medianos en un Apple M4 según la relación de aspecto de la imagen (ancho:alto):

| Relación de aspecto | Neural Engine | CPU | GPU |
|---|---:|---:|---:|
| 2,6:1 o más ancha | 5,8 ms | 16,6 ms | 12,7 ms |
| 1,6:1 a 2,6:1 | 11,7 ms | 27,1 ms | 19,6 ms |
| Hasta 1,6:1 | 24,8 ms | 47,4 ms | 30,8 ms |

La model card indica además que la primera ejecución tarda 4 segundos y las posteriores 0,9 segundos para una tabla completa extraída de un PDF. En una prueba con 120 tablas pequeñas, macOS acertó exactamente el 84 % de las celdas numéricas y el 61 % de las demás celdas.

## Requisitos de hardware

- Plataforma: Apple silicon con macOS 15 o superior.
- Memoria: no disponible de forma explícita; el checkpoint original ocupa 58 MB y el repositorio 0,1 GB, por lo que la huella de memoria es reducida.
- Aceleradores: Neural Engine, CPU y GPU de Apple silicon, con latencias de 5,8 a 24,8 ms en M4 según la forma de la imagen.
- GPU consumer: no aplica a GPU NVIDIA o AMD; el paquete Core ML está pensado para el hardware de Apple.
- Despliegue: Core ML mediante `coremltools`, con dependencias `numpy`, `pillow`, `huggingface_hub`, `pypdfium2` y `pyobjc-framework-Vision`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia: primera ejecución de 4 s y 0,9 s por tabla completa en ejecuciones posteriores.
- Throughput: no disponible de forma explícita; se puede estimar a partir de las latencias medianas por tabla.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/table-transformer-structure-recognition-CoreML | Detector de estructura de tablas, Core ML FP16 | no disponible (checkpoint de 58 MB) | no aplica | AP 90,8; GriTS structure 0,9858 | MIT | Hugging Face, ejecución local en Apple silicon |
| microsoft/table-transformer-structure-recognition | Detector de estructura de tablas, PyTorch | no disponible (checkpoint de 58 MB) | no aplica | AP 90,1; GriTS structure 0,9857 (FP32) | MIT | Hugging Face, ejecución en PyTorch |
| Otros modelos de detección de tablas | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa solo es posible con el modelo original de Microsoft, del que este paquete es una conversión cuantizada a FP16 para Core ML. No se dispone de datos de otros detectores de estructura de tablas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de visión especializado en estructura de tablas: no genera texto, no razona y no soporta tool calling ni agentes.
- La precisión de las celdas depende del texto aportado por el PDF o por macOS; en la prueba con 120 tablas pequeñas, macOS solo acertó el 61 % de las celdas no numéricas.
- El modelo espera un margen fijo alrededor de la tabla: hay que recortar la tabla sin su pie ni el texto circundante, y el script añade ese margen.
- Puede omitir columnas o asignar mal celdas; la model card recomienda revisar los avisos de palabras fuera de celda y el campo `"check"` del JSON.
- Algunos PDF almacenan valores con signo incorrecto (por ejemplo, `−3.35` como `23.35`); el script marca esas celdas, pero conviene verificar el resultado.
- La marca de celdas dudosas tuvo 251 falsos positivos sobre celdas correctas en la prueba citada, además de detectar 292 de 338 errores u omisiones.
- Requiere Apple silicon con macOS 15 o superior; no es ejecutable en Linux, Windows ni GPU NVIDIA sin reconvertir el modelo.
- Licencia MIT, igual que el original, con archivos `LICENSE` y `NOTICE` en el repositorio; se debe conservar la atribución correspondiente.
- No se documentan sesgos, idiomas soportados ni límites de tamaño de imagen más allá de las relaciones de aspecto evaluadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/table-transformer-structure-recognition-CoreML
- Modelo base: https://huggingface.co/microsoft/table-transformer-structure-recognition
- BENCHMARKS.md: https://huggingface.co/Xylolabs/table-transformer-structure-recognition-CoreML/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/table-transformer-structure-recognition-CoreML/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/table-transformer-structure-recognition-CoreML/blob/main/NOTICE
- Script table.py: https://huggingface.co/Xylolabs/table-transformer-structure-recognition-CoreML/blob/main/table.py
- Repositorio de Xylolabs citado en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
- Dataset PubTables-1M: no disponible como enlace en la información proporcionada
