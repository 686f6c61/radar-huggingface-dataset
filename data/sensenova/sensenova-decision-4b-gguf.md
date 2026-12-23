# sensenova/SenseNova-Decision-4B-GGUF

## Resumen

SenseNova-Decision-4B-GGUF es la version cuantizada en formato GGUF de SenseNova-Decision-4B, un modelo multimodal ligero de 4.547 millones de parametros desarrollado por SenseTime (OpenSenseNova). A diferencia de un LLM generativo convencional, esta disenado como modelo de decision: recibe un contexto, preguntas y respuestas candidatas (opcionalmente con imagenes o un video) y devuelve un JSON con probabilidades por opcion, probabilidad de veracidad de afirmaciones, puntuaciones esperadas, cajas delimitadoras normalizadas o marcas temporales de eventos.

El modelo unifica tres tareas que habitualmente requieren pipelines separados: prediccion estructurada (clasificacion de texto, multiple choice, scoring), grounding espacial sobre imagen y grounding temporal sobre video. Su relevancia actual radica en que ofrece una ventana de contexto de hasta 256K tokens en un modelo de 4B, lo que permite procesar videos largos y documentos extensos en hardware de consumo.

Este repositorio GGUF empaqueta en un unico archivo `model.gguf` (aproximadamente 9,11 GB) el backbone de lenguaje, el codificador visual y las cabezas de decision, con tensores en BF16, FP16 y FP32. La inferencia se realiza mediante un runtime en C++ propio del proyecto SenseNova-Decision, con soporte para CUDA en Linux/Windows y Metal en macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal con backbone de lenguaje, codificador visual y cabezas de decision) |
| Parametros totales | 4.547.151.364 (4B) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | GGUF (repo principal con tensores BF16, FP16 y FP32); variantes Q8 y Q4 anunciadas |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`model.gguf`, ~9,11 GB) y Safetensors en el repo base |

## Arquitectura y entrenamiento

La informacion disponible indica que SenseNova-Decision-4B es un modelo multimodal que acepta texto, imagen y video, y que combina un backbone de lenguaje, un codificador visual y cabezas de decision especializadas. El modelo base se publico en formato Safetensors el 23 de diciembre de 2026, y esta version GGUF se creo el 21 de diciembre de 2026 y se actualizo el 23 de diciembre de 2026.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas concretas como decodificacion especulativa o atencion lineal. Tampoco se detalla la arquitectura interna del backbone (transformer, hibrida, etc.). El modelo se presenta como un "decision model" que produce salidas estructuradas en JSON en lugar de texto libre, con campos como `answers` indexados por ID de pregunta, probabilidades por opcion, probabilidad de que una afirmacion sea verdadera, puntuacion esperada, caja delimitadora normalizada o tiempos de inicio y fin de evento.

## Capacidades

- Prediccion estructurada: multiple choice, clasificacion binaria y scoring de texto, con salida JSON por ID de pregunta.
- Grounding espacial sobre imagen: localizacion de objetos mediante cajas delimitadoras normalizadas.
- Comprension de video y grounding temporal: identificacion de intervalos de inicio y fin de eventos.
- Entrada multimodal: contexto, preguntas y respuestas candidatas, opcionalmente acompanadas de imagenes o un unico video.
- Salida con probabilidades: probabilidad por opcion, probabilidad de veracidad de una afirmacion y puntuacion esperada.
- Soporte multilingue limitado a chino e ingles.
- Capacidad de feature extraction (etiqueta `feature-extraction` en el Hub).
- Compatible con endpoints del Hub (`endpoints_compatible`).
- No se menciona soporte de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion de correos y deteccion de phishing: el modelo recibe el texto del correo y preguntas de multiple choice; en el ejemplo oficial, la categoria esperada es "phishing". Es adecuado porque devuelve probabilidades por opcion en lugar de texto libre, lo que facilita umbrales y auditoria.
- Moderacion de contenido en produccion: clasificacion binaria y scoring de afirmaciones con probabilidad de veracidad, integrable en un pipeline que descarte automaticamente contenido dudoso.
- Localizacion de objetos en imagenes para inventario o control de calidad: el modelo devuelve cajas delimitadoras normalizadas, lo que permite contar o verificar presencia de objetos sin un detector especializado adicional.
- Analisis de video para vigilancia o deporte: grounding temporal que devuelve tiempos de inicio y fin de eventos, util para indexar clips relevantes en videos largos gracias a la ventana de 256K tokens.
- Evaluacion automatica de respuestas: scoring con puntuacion esperada para calificar examenes o respuestas de usuarios en plataformas educativas.
- Enrutamiento de consultas en atencion al cliente: multiple choice sobre categorias de incidencia para dirigir tickets al equipo correcto, con probabilidades que permiten escalado cuando la confianza es baja.
- Extraccion de caracteristicas para sistemas de recuperacion: la etiqueta `feature-extraction` sugiere uso como extractor de embeddings en pipelines de busqueda multimodal.
- Despliegue local en estaciones de trabajo: al caber en GPUs de consumo con la variante Q8 (algo mas de 6 GB de VRAM), permite procesar imagenes y videos sin depender de la nube.

## Benchmarks y rendimiento

La model card menciona puntuaciones del "Decision Index" para el modelo base SenseNova-Decision-4B:

| Benchmark | Resultado | Nota |
|---|---|---|
| Vision Public | 79,02 | #1 entre modelos de escala 4B |
| Text Public | 75,80 | - |

No se han publicado en la informacion disponible resultados detallados por sub-tarea (MMLU, HumanEval, GSM8K, etc.) ni comparativas numericas con modelos concretos.

## Requisitos de hardware

- VRAM estimada: la variante Q8 anunciada usara algo mas de 6 GB de VRAM; el archivo GGUF principal pesa aproximadamente 9,11 GB con tensores BF16, FP16 y FP32, por lo que la inferencia sin cuantizar adicional requiere mas memoria.
- GPU recomendadas: NVIDIA con CUDA en Linux o Windows, o Apple silicon con Metal en macOS. La model card cita explicitamente la NVIDIA GeForce RTX 3060 8GB como capaz de ejecutar la variante Q8.
- Cabe en GPU de consumo: si, segun la model card, en GPUs como la RTX 3060 8GB con la variante Q8.
- Opciones de despliegue: runtime C++ propio del proyecto SenseNova-Decision (`run.sh` en Linux/macOS, `run.cmd` en Windows), con guia de API HTTP; el repo base Safetensors permite carga en PyTorch. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.
- Requisitos adicionales: `ffmpeg` y `ffprobe` para tareas de video; el runtime usa por defecto la ventana de 256K tokens y puede reducirse con la variable `SENSENOVA_DECISION_MAX_CTX`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos suficientes sobre modelos comparables de la misma categoria (modelos de decision multimodales de 4B) para construir una comparativa con parametros, contexto, rendimiento y licencia. La unica referencia comparativa es la afirmacion de la model card de que el modelo base ocupa el puesto #1 entre modelos de escala 4B en Vision Public del Decision Index.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se garantiza rendimiento en castellano ni en otros idiomas.
- El modelo no es un generador de texto libre: devuelve JSON estructurado con probabilidades y coordenadas, por lo que no sirve para tareas conversacionales abiertas.
- Riesgo de alucinacion en las probabilidades y cajas delimitadoras: no se han publicado metricas de calibracion ni de falsos positivos.
- La ventana de 256K tokens por defecto puede agotar la memoria; la model card recomienda reducir el contexto con `SENSENOVA_DECISION_MAX_CTX` o acortar la entrada y reducir las dimensiones de imagen si hay falta de memoria.
- Requiere herramientas externas (`ffmpeg`, `ffprobe`) para video y un runtime C++ especifico del proyecto; no es compatible de forma directa con servidores de inferencia estandar como vLLM u Ollama.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar el archivo LICENSE del repo.
- El repositorio tiene muy pocas descargas (3) y likes (1) en el momento de la consulta, lo que indica una adopcion temprana y poca validacion comunitaria.
- No se han publicado detalles de sesgos, datos de entrenamiento ni evaluaciones de seguridad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF
- Modelo base Safetensors: https://huggingface.co/sensenova/SenseNova-Decision-4B
- Variante Q8 anunciada: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q8
- Variante Q4 anunciada: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF-Q4
- Repositorio GitHub: https://github.com/OpenSenseNova/SenseNova-Decision
- Guia de API HTTP: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/en/api.md
- Guia de compilacion: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/docs/en/build.md
- README en chino: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF/blob/main/README_CN.md
- Licencia: https://huggingface.co/sensenova/SenseNova-Decision-4B-GGUF/blob/main/LICENSE
- Ejemplos: https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/examples/en/text.json , https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/examples/en/image.json , https://github.com/OpenSenseNova/SenseNova-Decision/blob/main/examples/en/video.json
