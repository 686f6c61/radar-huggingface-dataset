# s1lvrn0/whiscribe-diarization

## Resumen

Whiscribe-diarization es un repositorio de dos modelos ONNX especializados en diarización de hablantes (identificar quien habla y cuando), publicados por el desarrollador s1lvrn0 como componentes del motor de una aplicacion Android llamada Whiscribe que transcribe audio localmente en el telefono. No es un modelo de lenguaje: es un par de redes neuronales de audio que trabajan en cadena, una para segmentar ventanas de 10 segundos y otra para extraer embeddings de voz de 192 dimensiones.

El primer componente es una conversion ONNX sin modificar del modelo pyannote segmentation 3.0 (CNRS), publicado originalmente por k2-fsa/sherpa-onnx. El segundo es ReDimNet2-B3 de Palabra.ai, entrenado exclusivamente sobre VoxCeleb2 y exportado a ONNX con opset 17. Ambos corren sobre el proveedor CPU de ONNX Runtime, con builds adicionales del extractor de embeddings compilados para las NPU Hexagon de cuatro chips Snapdragon mediante Qualcomm AI Hub y QAIRT 2.50.

La relevancia practica del repositorio esta en su tamano (0,1 GB en total, con modelos de 6 MB y 18 MB) y en que ofrece una via de diarizacion completa ejecutable en dispositivos moviles sin conexion ni GPU dedicada, algo poco habitual en un campo dominado por pipelines de servidor con modelos de cientos de megabytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: segmentacion (pyannote segmentation 3.0, salida powerset) + embeddings (ReDimNet2-B3, red convolucional de reconocimiento de hablante) |
| Parametros totales | No disponible (los ficheros ONNX pesan 5.992.913 y 18.041.088 bytes respectivamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de segmentacion de 10 s (160.000 muestras a 16 kHz), ventanas deslizadas cada 2,5 s |
| Tipos de cuantizacion | Builds NPU en fp16 (QNN context binaries); exportaciones ONNX en float32; no se documentan otras cuantizaciones |
| Idiomas soportados | Independiente del idioma (modelo acustico de hablante); validado por el autor en conversaciones en ocho idiomas |
| Licencia | MIT (repositorio, conversion pyannote y ReDimNet2-B3) |
| Formato de pesos | ONNX (opset 17) y QNN context binaries (.bin) para NPU Hexagon |

## Arquitectura y entrenamiento

El pipeline combina dos modelos independientes. La segmentacion usa pyannote segmentation 3.0, que recibe un tensor float32 de forma `[batch, 1, 160000]` (10 segundos a 16 kHz) y devuelve `[batch, 589, 7]`: por cada una de las 589 tramas, las puntuaciones de siete clases powerset (nadie, hablante 1, 2, 3, 1+2, 1+3, 2+3), lo que permite representar hasta tres hablantes solapados por ventana. La extraccion de embeddings emplea ReDimNet2-B3, que recibe audio mono a 16 kHz en el rango [-1, 1] de longitud arbitraria y produce un vector `[1, 192]`; la similitud entre voces se mide por coseno.

El modelo de embeddings se entreno unicamente sobre VoxCeleb2 (audio de entrevistas de YouTube, metadatos CC BY-SA 4.0). No hubo reentrenamiento: la exportacion a ONNX se hizo con el exportador TorchScript de PyTorch en el commit `c5bbe0b` del repositorio de ReDimNet2, y los embeddings resultantes coinciden con los de PyTorch (coseno 1.000000 en audio de 0,5 a 10 s). Para las NPU Snapdragon se exporto una variante de longitud fija (3 s, entrada `[1, 48000]`) y se compilo con QAIRT 2.50; en ese proceso se reescribio la capa `stage4.2` (convolucion depthwise 1x4 con stride 4, que consumia el 73% del tiempo de NPU) como multiplicaciones y suma equivalentes, con salida identica a PyTorch (coseno 1.0).

El algoritmo de agrupacion que usa la aplicacion es clustering por enlace promedio sobre distancia coseno con umbral de corte en 0,6, y fusion de clusters pequenos con el cluster mayor mas cercano en el tiempo. Un detalle de ingenieria relevante: en NPU, la app rellena audio corto repitiendo fragmentos hasta 3 s y trocea audio largo en bloques de 3 s promediando sus vectores unitarios; segun el autor, en reuniones AMI esto puntua igual que longitud arbitraria en CPU.

## Capacidades

- Segmentacion de hablantes con solapamiento: detecta hasta tres hablantes simultaneos por ventana de 10 s mediante salida powerset de siete clases.
- Extraccion de embeddings de voz de 192 dimensiones para comparacion por similitud coseno.
- Diarizacion completa offline en dispositivo: segmentacion cada 2,5 s, un embedding por hablante y ventana, clustering por enlace promedio.
- Ejecucion en CPU via ONNX Runtime sin GPU.
- Aceleracion en NPU Hexagon de Snapdragon 8 Gen 2, 8 Gen 3, 8 Elite y 8 Elite Gen 5 mediante builds QNN fp16 especificos por chip.
- Independencia del idioma en la fase acustica (validado en ocho idiomas por el autor).
- No realiza transcripcion, traduccion ni generacion de texto: es exclusivamente un componente de diarizacion.

## Casos de uso

- Transcripcion de reuniones con atribucion de hablante: la app integra la segmentacion cada 2,5 s con el clustering para etiquetar cada turno de palabra; el contexto de 10 s por ventana captura intervenciones tipicas de reunion sin necesidad de servidor.
- Actas y resumenes de entrevistas: al separar voces se puede asociar cada fragmento transcrito a un participante concreto, lo que permite generar resumenes por interlocutor en aplicaciones de notas de voz.
- Subtitulado de podcasts y contenido multimedia: el pipeline identifica cambios de locutor en grabaciones de dos o tres personas, util para etiquetar guiones o generar subtitulos con nombre de hablante.
- Investigacion cualitativa y transcripcion de entrevistas: el procesamiento local en el telefono evita enviar audio sensible a la nube, relevante para consentimiento informado y proteccion de datos.
- Herramientas de accesibilidad: etiquetado de hablantes en tiempo real o diferido en aplicaciones de transcripcion para personas con discapacidad auditiva, ejecutable en moviles de gama alta sin coste de inferencia en servidor.
- Analisis de llamadas y atencion al cliente: separacion de agente y cliente en grabaciones para metricas de tiempo de habla, interrupciones y turnos, con despliegue on-device que simplifica el cumplimiento normativo.
- Verificacion de locutor ligera: el embedding de 192 dimensiones permite comparar muestras de voz por coseno para tareas basicas de identificacion, aunque el autor no lo presenta como sistema de verificacion biometrica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones cualitativas sobre reuniones AMI y conversaciones en ocho idiomas, y afirma que la variante NPU de 3 s con troceado y promediado puntua igual que longitud arbitraria en CPU, pero no se aportan cifras de DER (diarization error rate) ni de EER.

## Requisitos de hardware

- Inferencia CPU: ambos modelos ONNX suman unos 24 MB en float32; el consumo de RAM es minimo y cabe en cualquier dispositivo moderno, incluidos moviles de gama media.
- GPU dedicada: no es necesaria; el pipeline esta disenado para el proveedor CPU de ONNX Runtime. No se documenta soporte CUDA ni TensorRT.
- NPU movil: builds QNN especificos para Hexagon V73 (Snapdragon 8 Gen 2), V75 (8 Gen 3), V79 (8 Elite) y V81 (8 Elite Gen 5), de aproximadamente 21 MB cada uno, en fp16.
- Despliegue: ONNX Runtime (CPU), runtime QNN de Qualcomm para NPU; el autor no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card solo indica que la capa `stage4.2` consumia el 73% del tiempo de NPU antes de reescribirse, sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whiscribe-diarization (este) | Segmentacion + embedding ONNX | ~24 MB (CPU) | Ventana de 10 s, paso 2,5 s | MIT | Hugging Face, on-device |
| pyannote segmentation 3.0 original | Segmentacion | Similar (mismo modelo convertido) | Ventana de 10 s | MIT | Repositorio pyannote / sherpa-onnx |
| ReDimNet2-B3 original | Embedding de hablante | Pesos PyTorch | Longitud arbitraria | MIT (variante VoxCeleb2) | GitHub Palabra.ai |
| Variantes ReDimNet2 con VoxBlink2 | Embedding de hablante | No disponible | Longitud arbitraria | CC BY-NC-SA (no comercial) | GitHub Palabra.ai |

La comparativa relevante es frente a los modelos de origen: este repositorio no introduce pesos nuevos, sino conversiones ONNX y builds NPU de pyannote segmentation 3.0 y ReDimNet2-B3. Frente a pipelines de diarizacion de servidor (por ejemplo, combinaciones de pyannote con embeddings de mayor tamano), la propuesta aqui prioriza el despliegue movil y el coste cero de inferencia en la nube a cambio de un modelo de embeddings mas pequeno (18 MB).

## Limitaciones y advertencias

- Maximo de tres hablantes simultaneos por ventana debido a la codificacion powerset de siete clases; escenarios con mas solapamiento no se representan correctamente.
- El clustering con umbral fijo de 0,6 puede fusionar o separar en exceso en grabaciones con voces similares, ruido o cambios de canal; no se documenta calibracion automatica.
- Riesgo de confusion entre hablantes en audio de baja calidad, reverberante o con musica de fondo; no hay metricas publicadas de DER que permitan acotar el error.
- Los embeddings se entrenaron solo con VoxCeleb2 (entrevistas de YouTube en su mayoria en ingles); el autor afirma validacion en ocho idiomas, pero no hay evaluacion cuantitativa por idioma y el sesgo hacia voces angloparlantes y condiciones de estudio es plausible.
- Los datos de VoxCeleb2 tienen metadatos CC BY-SA 4.0 y los derechos de los videos pertenecen a sus autores; el uso comercial de los pesos debe evaluarse con cautela aunque la licencia del repositorio sea MIT.
- Los builds NPU solo funcionan con el runtime QNN de Qualcomm y en el chip especifico para el que se compilaron; no son portables.
- El repositorio no esta afiliado ni respaldado por pyannote, CNRS, k2-fsa ni Palabra.ai.
- No es un sistema de verificacion biometrica: el autor no documenta tasas de falsos positivos ni EER, por lo que no deberia usarse para autenticacion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/s1lvrn0/whiscribe-diarization
- pyannote-audio (CNRS): https://github.com/pyannote/pyannote-audio
- Modelos de segmentacion de sherpa-onnx (origen de la conversion): https://github.com/k2-fsa/sherpa-onnx/releases/tag/speaker-segmentation-models
- ReDimNet2 (Palabra.ai): https://github.com/PalabraAI/redimnet2
