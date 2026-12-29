# prafulpurohit/isl-yolov8n-onnx

## Resumen

ISL YOLOv8n (ONNX) es un detector de objetos derivado de Ultralytics YOLOv8n, afinado por prafulpurohit para reconocer 32 signos del lenguaje de signos indio (Indian Sign Language, ISL) en imágenes. El modelo se ha exportado a un único fichero ONNX en fp32 (opset 12) diseñado para ejecutarse directamente en el navegador mediante `onnxruntime-web`, con WebGPU como ejecutor principal y WASM como alternativa, lo que permite inferencia en cliente sin servidor.

No es un modelo de lenguaje: la tarea es detección de objetos sobre fotogramas estáticos, con una entrada fija de `[1, 3, 352, 352]` y una salida de `[1, 36, 2541]` (cuatro coordenadas de caja más 32 puntuaciones de clase por ancla, sin NMS integrado). Su interés actual radica en que ocupa menos de 1 GB, no requiere GPU en servidor y sirve como componente de la herramienta "Signs" del proyecto Vision Studio, aunque fue entrenado sobre un conjunto de datos pequeño y con un número reducido de firmantes.

El modelo está publicado bajo AGPL-3.0 (licencia heredada de los pesos base de Ultralytics) y no declara idiomas soportados en los metadatos. La información disponible proviene únicamente de la model card del repositorio; no hay paper ni publicación técnica asociada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (Ultralytics), detector convolucional de una etapa exportado a ONNX |
| Parametros totales | no disponible (el modelo base is YOLOv8n; no se publica el conteo exacto) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje); entrada fija `[1, 3, 352, 352]` |
| Tipos de cuantizacion | no disponible; el artefacto publicado es fp32 |
| Idiomas soportados | no disponible en metadatos; las clases son etiquetas en inglés del Indian Sign Language |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (opset 12, fp32); fichero `isl-yolov8n.onnx` |

## Arquitectura y entrenamiento

La arquitectura es la de YOLOv8n, el modelo "nano" de la familia YOLOv8 de Ultralytics, típico de la tarea de detección de objetos en una sola etapa. El artefacto distribuido es un grafo ONNX con entrada estática `images` de forma `[1, 3, 352, 352]` y salida `output0` de forma `[1, 36, 2541]`: 36 canales corresponden a 4 coordenadas de caja (`cx`, `cy`, `w`, `h`) más 32 puntuaciones de clase por cada una de las 2541 anclas, sin NMS incluido en el grafo. El preprocesado esperado es un letterbox a 352x352 con relleno gris (valor 114), conversión a RGB, normalización dividiendo entre 255 y disposición NCHW en float32; el postprocesado es NMS por clase con umbral de IoU de 0,7 y deshacer el letterbox.

El ajuste fino se realizó durante 25 épocas a `imgsz` 350 en CPU sobre el conjunto de datos `roboflow/indian-sign-language` (Roboflow Universe, licencia CC BY 4.0), que contiene imágenes de unas pocas personas firmando en habitaciones interiores similares. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa; tampoco se detalla la composición del dataset ni el número de imágenes. El autor sí documenta una comprobación de paridad entre el pre/postprocesado en JavaScript (letterbox, NMS por clase, reescalado de cajas, implementado en TypeScript) y la función `predict` de Ultralytics sobre el `.pt`, con IoU de caja entre 0,991 y 0,998 en tres fotos de ejemplo.

## Capacidades

- Detección de 32 signos del Indian Sign Language sobre imágenes individuales: Bad, Brother, Father, Food, Friend, Good, Hello, Help, House, I, Indian, Loud, Mummy, Namaste, Name, No, Place, Please, Quiet, Sleeping, Sorry, Strong, Thank-you, Time, Today, Water, What, Yes, Your, language, sign, you.
- Salida con coordenadas de caja y puntuaciones por clase por ancla, pensada para aplicar NMS aguas abajo.
- Inferencia en navegador mediante `onnxruntime-web`, con WebGPU como ejecutor principal y WASM como alternativa.
- Ejecución offline en cliente, sin necesidad de servidor de inferencia ni GPU dedicada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso; no es un modelo de lenguaje.
- No procesa vídeo ni movimiento por sí mismo: lee fotogramas estáticos, por lo que la temporalidad debe gestionarse en la aplicación.
- Capacidades multilingües: no disponibles; las etiquetas de clase están en inglés.

## Casos de uso

- Reconocimiento de signos en el navegador: integrar el ONNX en una aplicación web con `onnxruntime-web` (WebGPU o WASM) para clasificar y localizar un signo en una foto o fotograma capturado por la cámara, sin enviar imágenes a un servidor.
- Herramienta "Signs" de Vision Studio: el modelo es el componente de detección de esa herramienta, de modo que su uso más directo es el propio proyecto de origen para demostraciones interactivas de ISL.
- Prototipos educativos de ISL: en un aula o taller, cargar el modelo en cliente y mostrar en pantalla la caja detectada y la etiqueta del signo para practicar vocabulario básico (saludos, nombres, alimentos, expresiones de cortesía).
- Kioscos o aplicaciones de accesibilidad de bajo coste: desplegar la inferencia en equipos sin GPU dedicada mediante la ruta WASM, usando el modelo para señalar el signo reconocido en un panel.
- Etiquetado asistido y control de calidad de datasets: usar el detector para preanotar imágenes de ISL y revisar manualmente las detecciones, aprovechando el mAP@50 de 0,992 en el split de validación del dataset de entrenamiento.
- Pruebas de rendimiento de pipelines ONNX en navegador: emplear el fichero como caso de referencia (entrada estática 352x352, fp32, salida sin NMS) para medir latencia de WebGPU frente a WASM y validar implementaciones propias de pre/postprocesado comparando con los valores de paridad publicados.
- Filtro previo en aplicaciones de visión: detectar la presencia de un signo concreto (por ejemplo, "Help" o "Water") como disparador de una acción en una aplicación de accesibilidad, aceptando la limitación de que solo analiza fotogramas sueltos.

## Benchmarks y rendimiento

Métricas de validación publicadas por el autor, correspondientes a la época 24 (la que Ultralytics guardó como `best.pt`) sobre el split de validación del dataset de entrenamiento:

| Precisión | Recall | mAP@50 | mAP@50-95 |
|---|---|---|---|
| 0,977 | 0,994 | 0,992 | 0,740 |

Comprobación de paridad entre el pipeline JavaScript y `predict` de Ultralytics en Python sobre las tres fotos de ejemplo del repositorio de entrenamiento:

| Imagen | Clase | Score Python | Score JS | IoU de caja |
|---|---|---|---|---|
| good.jpg | Good | 0,9753 | 0,9727 | 0,991 |
| hello.jpg | Hello | 0,9164 | 0,9149 | 0,994 |
| what.jpg | What | 0,8930 | 0,8995 | 0,998 |

No se han publicado resultados de benchmarks en la informacion disponible más allá de estas métricas propias del autor (no hay MMLU, HumanEval, GSM8K ni comparaciones con otros detectores).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con YOLOv8n en fp32 y entrada 352x352 el requisito es bajo y cabe en cualquier GPU de consumo, aunque el autor no publica cifras de memoria.
- GPU recomendadas: no disponibles; el autor no indica GPU concretas. El entrenamiento se realizó en CPU.
- Cabe en GPU de consumo: sí, al tratarse de un YOLOv8n en fp32 con entrada de 352x352; no se especifican modelos concretos (RTX 4090, etc.).
- Opciones de despliegue: `onnxruntime-web` (WebGPU con fallback a WASM) en navegador; en Python puede ejecutarse con `onnxruntime` al ser un ONNX estándar. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: no disponibles; no se publican mediciones de tiempo por inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ISL YOLOv8n ONNX (este) | no disponible (base YOLOv8n) | entrada fija 352x352 | mAP@50 0,992; mAP@50-95 0,740 en validación propia | AGPL-3.0 | Hugging Face, ONNX fp32 |
| Ultralytics YOLOv8n (base) | no disponible en la información | no aplica (detección) | no disponible | AGPL-3.0 | Ultralytics / GitHub |
| Otros detectores de ISL | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de modelos comparables con métricas publicadas sobre el mismo dataset de Indian Sign Language, por lo que la comparativa cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Conjunto de datos pequeño y con unas pocas personas firmantes en habitaciones interiores similares: es probable que falle con personas nuevas, fondos cargados o iluminación pobre, según advierte el propio autor.
- Analiza fotogramas estáticos, no movimiento: no modela la dinámica temporal de la lengua de signos, lo que limita su uso en vídeo en tiempo real sin lógica adicional en la aplicación.
- Riesgo de alucinación propio de un detector: puede producir detecciones espurias en fondos o posturas no vistas; el NMS (IoU 0,7) y el umbral de confianza deben ajustarse por aplicación.
- Licencia AGPL-3.0 heredada de Ultralytics YOLOv8n: impone obligaciones de copyleft en red para uso comercial o distribución de servicios derivados; conviene revisar la compatibilidad antes de integrarlo en productos propietarios.
- El dataset de origen es CC BY 4.0, con obligación de atribución.
- La salida ONNX no incluye NMS: cualquier integración debe implementar el postprocesado (NMS por clase y deshacer letterbox) o reutilizar el código de referencia de Vision Studio.
- Paridad verificada solo en tres imágenes de ejemplo; no hay evaluación exhaustiva en navegador ni mediciones de latencia publicadas.
- Soporte de idiomas no declarado y etiquetas de clase en inglés; el modelo no es un sistema de traducción ni genera texto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta y tamaño de repo informado de 0,0 GB: conviene verificar la integridad real del fichero antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prafulpurohit/isl-yolov8n-onnx
- Código de entrenamiento y pesos originales: https://github.com/prafulla2121/Indian-Sign-Language-Detection
- Proyecto Vision Studio: https://github.com/prafulla2121/vision-studio
- Dataset Indian Sign Language (Roboflow Universe): https://universe.roboflow.com/school-fzizy/indian-sign-language-fkx1f
- Ultralytics YOLOv8 (modelo base y licencia): https://ultralytics.com / https://github.com/ultralytics/ultralytics (no incluido explícitamente en la información proporcionada)
