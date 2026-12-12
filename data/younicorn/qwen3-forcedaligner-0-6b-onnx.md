# Younicorn/Qwen3-ForcedAligner-0.6B-ONNX

## Resumen

Qwen3-ForcedAligner-0.6B-ONNX es la conversion a formato ONNX del modelo Qwen/Qwen3-ForcedAligner-0.6B-hf, un alineador forzado (forced aligner) de audio y texto desarrollado por el equipo Qwen de Alibaba. El modelo original pertenece a la familia Qwen3 y esta especializado en la tarea de alineamiento forzado, es decir, determinar los limites temporales exactos de cada unidad linguistica (fonema, palabra o caracter) dentro de una senal de audio dada su transcripcion. Esta publicacion, mantenida por el usuario Younicorn, no aporta pesos nuevos: empaqueta el modelo base en grafos ONNX con multiples precisiones para facilitar su despliegue en entornos heterogeneos.

La relevancia de esta version radica en la portabilidad. Al ofrecer grafos ONNX ejecutables desde Python, C++, C#, transformers.js o WebGPU, el modelo puede integrarse en pipelines de produccion sin depender del stack de PyTorch. El repositorio incluye doce variantes de precision, desde fp16 hasta cuantizaciones dinamicas propietarias de 4,5 bits, con tamanos que van de los 895 MB a los 2.099 MB, lo que permite elegir el equilibrio entre fidelidad numerica y huella de memoria segun el hardware objetivo.

Con 0,6 mil millones de parametros, el modelo es lo bastante pequeno para ejecutarse en CPU y en GPUs de consumo, lo que lo hace adecuado para tareas de alineamiento a gran escala donde el coste por hora de GPU resulta prohibitivo. La licencia Apache 2.0 del modelo base se mantiene en esta conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), especializado en alineamiento forzado audio-texto |
| Parametros totales | 0,6 mil millones (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4, q4f16, q8, q8f16, yd-q4mf16 (4,85 bits), yd-q4sf16 (4,5 bits), yd-q4xf16 (5,3 bits), yd-q8mf16 (8,4 bits), yd-q8xf16 (9,0 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-ForcedAligner-0.6B-hf es un transformer de la familia Qwen3 adaptado a la tarea de alineamiento forzado. En lugar de generar texto libre, el modelo recibe un par (audio, transcripcion) y produce los limites temporales de cada unidad de la transcripcion dentro del audio. La arquitectura interna concreta (numero de capas, dimensiones de atencion, mecanismo de fusion audio-texto) no se detalla en la informacion disponible de esta conversion.

Esta publicacion no documenta el proceso de entrenamiento del modelo base: no se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card se limita a describir el proceso de conversion a ONNX y las metricas de fidelidad de cada precision respecto al grafo float32 de referencia. Las cuantizaciones "Youni Dynamic" (yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16) son esquemas de cuantizacion dinamica propietarios del autor de la conversion, con precisiones medias que van de 4,5 a 9,0 bits y fidelidad coseno respecto a float32 de entre 0,999 y 1,000.

## Capacidades

- Alineamiento forzado de audio y texto: dado un audio y su transcripcion, devuelve los limites temporales de cada unidad linguistica.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en GPU, CPU, NPU, TensorRT y wasm segun la precision elegida.
- Precisiones con fidelidad numerica alta respecto a float32 (coseno de 0,996 a 1,000 en todas las variantes publicadas).
- Soporte de cuantizacion agresiva (hasta 4,5 bits medios) manteniendo fidelidad de 0,999.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes; el modelo esta especializado exclusivamente en alineamiento.

## Casos de uso

- Subtitulado automatico con marcas de tiempo a nivel de palabra: el modelo permite generar subtitulos sincronizados con precision de palabra a partir de una transcripcion existente, usando la variante q8f16 en GPU para minimizar latencia.
- Generacion de karaoke y resaltado sincronizado: al conocer los limites temporales de cada palabra, se puede resaltar el texto en tiempo real durante la reproduccion de audio.
- Analisis fonetico y linguistico: investigadores pueden obtener alineamientos a nivel de fonema para estudios de prosodia, duracion vocalica o variacion dialectal, ejecutando la variante int8 en CPU.
- Anotacion de corpus de voz: alineamiento masivo de datasets de ASR para generar etiquetas temporales, aprovechando la variante q4 en CPU para procesar grandes volumenes sin GPU.
- Sincronizacion de audiolibros y transcripciones: alinear el texto de un libro con su narracion para crear experiencias de lectura sincronizada, usando yd-q4sf16 (895 MB) en entornos con poca memoria.
- Control de calidad en pipelines de ASR: detectar desalineamientos entre la salida del reconocedor y el audio para identificar errores de transcripcion, desplegando la variante fp16 en GPU para maxima fidelidad.
- Aplicaciones web en el navegador: la variante yd-q4mf16 o q8f16 permite ejecutar el alineador en WebGPU o wasm directamente en el cliente, sin servidor.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de la tarea (WER, MASE u otras metricas) para el modelo base. Solo se documentan metricas de fidelidad de las cuantizaciones respecto al grafo float32:

| Precision | Tamano | Fidelidad a float32 (coseno) | Ejecuta en |
|---|---|---|---|
| fp16 | 1.837 MB | 1,000 | GPU, WebGPU |
| int16 | 1.405 MB | 1,000 | NPU |
| int8 | 1.405 MB | 0,996 | NPU, TensorRT, CPU |
| q4 | 2.099 MB | 0,999 | CPU |
| q4f16 | 1.185 MB | 0,999 | GPU, WebGPU |
| q8 | 920 MB | 0,999 | CPU |
| q8f16 | 1.412 MB | 1,000 | GPU, wasm |
| yd-q4mf16 | 915 MB | 0,999 | GPU, CPU, wasm |
| yd-q4sf16 | 895 MB | 0,999 | GPU, CPU, wasm |
| yd-q4xf16 | 940 MB | 0,999 | GPU, CPU, wasm |
| yd-q8mf16 | 1.117 MB | 1,000 | GPU, CPU, wasm |
| yd-q8xf16 | 1.148 MB | 1,000 | GPU, CPU, wasm |

No se han publicado resultados de benchmarks de la tarea (WER, MASE u otros) en la informacion disponible. Las mediciones de velocidad y VRAM no se incluyen en la model card: las celdas correspondientes estan vacias.

## Requisitos de hardware

- VRAM estimada: entre 895 MB y 2.099 MB segun la precision, mas el overhead del runtime ONNX y los buffers de activacion.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para las variantes mas ligeras; la model card cita una NVIDIA RTX 4070 Ti (12 GB) como banco de pruebas.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna (GTX 1060 en adelante) puede ejecutar las variantes q4f16 o yd-q4sf16.
- Ejecucion en CPU: las variantes q4, q8, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16 y yd-q8xf16 estan disenadas para CPU.
- Ejecucion en NPU: las variantes int16 e int8 estan orientadas a NPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), transformers.js, TensorRT, WebGPU.
- Latencia y throughput: no disponibles (la model card no incluye mediciones de velocidad).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ForcedAligner-0.6B-ONNX (esta ficha) | 0,6 B | no disponible | Apache 2.0 | ONNX (multiples precisiones) | Hugging Face |
| Qwen/Qwen3-ForcedAligner-0.6B-hf | 0,6 B | no disponible | Apache 2.0 | safetensors (PyTorch) | Hugging Face |
| Otros alineadores forzados (Montreal Forced Aligner, WhisperX) | no disponible | no disponible | varian | varian | varian |

No se dispone de datos de rendimiento comparativo entre esta conversion y otros alineadores forzados en la informacion proporcionada. La comparacion principal es con el modelo base en PyTorch: esta version ONNX anade portabilidad y cuantizacion a costa de una fidelidad numerica de entre 0,996 y 1,000 respecto a float32.

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en alineamiento forzado; no genera texto ni realiza otras tareas.
- No se documentan los idiomas soportados; la cobertura linguistica del modelo base es desconocida a partir de la informacion disponible.
- La fidelidad de las cuantizaciones se mide respecto al grafo float32, no respecto a la calidad de la tarea: una fidelidad de 0,999 no garantiza que el alineamiento resultante sea correcto en todos los casos.
- Las variantes "Youni Dynamic" son esquemas de cuantizacion propietarios del autor de la conversion; su comportamiento fuera de ONNX Runtime no esta documentado.
- Los grafos float32 de referencia no se publican, lo que impide verificar de forma independiente las metricas de fidelidad reportadas.
- El repositorio tiene 13,7 GB porque incluye todas las precisiones; descargar solo la variante necesaria requiere seleccionar archivos concretos.
- Riesgo de alucinacion: no aplica en el sentido habitual (no genera texto libre), pero un alineamiento incorrecto puede producir marcas de tiempo erroneas que afecten a subtitulos o sincronizacion.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-ForcedAligner-0.6B-hf por si el autor original anade restricciones adicionales.
- No hay mediciones de velocidad ni de VRAM real en la model card; las cifras de VRAM de esta ficha son estimaciones basadas en el tamano de los pesos.

## Enlaces

- Repositorio Hugging Face de esta conversion: https://huggingface.co/Younicorn/Qwen3-ForcedAligner-0.6B-ONNX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ForcedAligner-0.6B-hf
