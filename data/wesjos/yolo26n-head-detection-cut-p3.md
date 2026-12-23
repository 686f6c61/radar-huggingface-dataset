# wesjos/YOLO26n-head-detection-cut-P3

## Resumen

YOLO26n-head-detection-cut-P3 es un modelo de deteccion de objetos de una sola clase (`head`, que en la practica delimita la region facial) derivado de Ultralytics YOLO26n, publicado por el usuario `wesjos` en Hugging Face. Se trata de un detector especializado en rostros a corta y media distancia, con entrada fija de 320x320 pixeles y salida de una caja delimitadora con su confianza por cada cara detectada.

Su principal particularidad es que se ha eliminado por completo la rama de deteccion P3 (la de mayor resolucion espacial, sensible a objetos pequenos), conservando solo las ramas P4 y P5 para objetivos medianos y grandes. Segun la model card, esto reduce el coste computacional en torno al 17,5 % (de 1,450 a 1,196 GFLOPs a 320x320) a cambio de renunciar a la deteccion de caras muy pequenas. El modelo se entreno con el conjunto completo de anotaciones, sin descartar cajas.

Es relevante para desarrolladores que necesitan un detector facial ligero y desplegable en tiempo real sobre CPU o GPU modesta, en escenarios donde el rostro ocupa al menos un 2 % del encuadre (videoconferencia, control de acceso de proximidad, fotogramas de streaming o camaras frontales de movil). La licencia es AGPL-3.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO (Ultralytics YOLO26n) con rama P3 eliminada; cabezas de deteccion P4 y P5 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 320x320) |
| Tipos de cuantizacion | no disponible (se mencionan pesos PyTorch y ONNX; no se detallan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`, p. ej. `head320_yolo26n_full2h_best.pt`) y ONNX |
| Entrada | Imagen fija 320x320 (cambiar a 640 degrada la precision) |
| Clases | Una sola: `head` (cajas sobre la region facial) |
| Biblioteca | Ultralytics (inferencia con `ultralytics 8.4.211` en los ejemplos) |
| Coste computacional | 1,196 GFLOPs a 320x320 (frente a 1,450 del YOLO26n completo) |
| Post-procesado | Requiere NMS (la salida ONNX en bruto debe pasarse por NMS) |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26n, un detector de una etapa basado en red convolucional con backbone multi-escala que produce tres niveles de caracteristicas: P3 (resolucion 1/8, sensible a objetos pequenos), P4 (1/16, objetos medianos) y P5 (1/32, objetos grandes). En esta variante se elimina no solo la cabeza de deteccion P3, sino toda la ruta que conduce a ella (upsample, concatenacion y convoluciones). Segun la model card, eliminar solo la cabeza ahorra alrededor del 2,5 % de computo (1,450 a 1,414 GFLOPs), mientras que eliminar la rama completa ahorra el 17,5 % (1,450 a 1,196 GFLOPs); tras la fusion de capas BatchNorm, la comparacion es del 1,2 % y del 17,5 % respectivamente.

Se entreno con el conjunto completo de anotaciones, sin descartar cajas delimitadoras, y la resolucion de entrenamiento es 320x320. La model card no detalla el numero de imagenes, la composicion del dataset ni si se aplicaron tecnicas de aumento de datos o ajuste fino adicional. Tampoco se indica si hubo fases de destilacion o regularizacion especificas. La clase almacenada en los pesos se denomina `head`, nombre heredado de los datos de entrenamiento, aunque las cajas cubren la region facial.

## Capacidades

- Deteccion de rostros de una sola clase en imagenes y video, con salida de caja (x1, y1, x2, y2) y puntuacion de confianza.
- Inferencia en tiempo real a 320x320, con coste reducido gracias a la eliminacion de la rama P3.
- Buen comportamiento en objetivos medianos y grandes: la model card indica que es adecuado cuando la cara ocupa al menos un 2 % del encuadre (bucket `mid` 2-10 % y `large` >10 %).
- Ejecucion en CPU y GPU mediante Ultralytics; exportacion a ONNX para despliegue en `onnxruntime`.
- Capacidad de procesar lotes (`b1`, `b8`, `b32`, `b64`) para reducir la latencia media por imagen.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, vision generativa, audio ni capacidades multilingues, al no ser un modelo de lenguaje.
- No detecta de forma fiable objetivos muy pequenos (bucket `tiny`, area <2 %, es decir, menos de 45x45 px a 320x320).

## Casos de uso

- Videoconferencia y reuniones remotas: el modelo detecta caras a distancia de escritorio, donde el rostro suele ocupar mas del 10 % del encuadre, y puede alimentar funciones de encuadre automatico, censura de fondo o conteo de participantes a baja latencia.
- Control de acceso de proximidad: en un lector de entrada con camara frontal, la cara ocupa una fraccion grande del encuadre, por lo que las ramas P4 y P5 son suficientes y el ahorro de computo permite ejecutar en dispositivos de borde.
- Fotogramas de streaming en directo: al procesar video a 320x320 con NMS, se puede integrar en pipelines de analitica de audiencia (conteo de rostros, deteccion de presencia) sin sobrecargar la GPU.
- Camaras frontales de movil o webcam: la entrada fija de 320x320 encaja con la resolucion habitual de captura en primer plano y permite inferencia en CPU con `onnxruntime`.
- Etiquetado asistido y pre-anotacion: el modelo puede generar cajas iniciales sobre un dataset de caras para revision humana, aprovechando su salida de confianza y su umbral configurable (`conf`).
- Filtrado de privacidad en imagenes: deteccion de rostros para aplicar desenfoque o pixelado antes de publicar contenido, en escenarios donde las caras son cercanas y visibles.
- Analisis de asistencia en aulas o salas pequenas: con camaras situadas a corta distancia, el modelo puede contar personas presentes sin necesidad de detectar caras diminutas.

## Benchmarks y rendimiento

La model card proporciona datos de evaluacion del propio modelo, aunque sin comparacion con otros modelos en tabla. Los valores citados son:

| Metrica | Valor |
|---|---|
| mAP50-95 a 320x320 (resolucion de entrenamiento) | 0,930 |
| mAP50-95 a 640x640 | 0,686 |
| GFLOPs a 320x320 (modelo con rama P3 eliminada) | 1,196 |
| GFLOPs a 320x320 (YOLO26n completo) | 1,450 |
| Ahorro de computo por eliminacion de rama P3 | 17,5 % |

La model card menciona tambien metricas de precision (P), recall (R) y recall por buckets de tamano (`tiny` <2 %, `mid` 2-10 %, `large` >10 %), asi como intervalos de confianza obtenidos mediante bootstrap pareado con 1.000 remuestreos, pero no se incluyen los valores numericos concretos en la informacion disponible. No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 1,196 GFLOPs a 320x320 y un modelo de tipo `n` (nano), la huella es muy reducida y cabe holgadamente en cualquier GPU consumer; no se indica una cifra concreta de memoria.
- GPU recomendadas: no se especifican modelos concretos. Por el perfil de computo (nano, 320x320), es adecuado para GPUs de gama media y baja, e incluso para CPU.
- Cabe en GPU consumer: si, por el reducido coste computacional; no se detallan modelos concretos como RTX 4090 o similares.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX y ejecucion con `onnxruntime`; la model card menciona `opencv-python` para el pipeline de inferencia. No se citan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput: la model card describe la latencia en ms/imagen y el efecto del tamano de lote (`b1`, `b8`, `b32`, `b64`), pero no se incluyen valores numericos concretos en la informacion disponible. Los ejemplos de demo se ejecutaron en CPU con `ultralytics 8.4.211`.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Entrada | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26n-head-detection-cut-P3 | Detector facial de una clase (P4+P5) | no disponible | 320x320 fija | AGPL-3.0 | Rama P3 eliminada; 1,196 GFLOPs; mAP50-95 0,930 a 320 |
| Ultralytics YOLO26n (completo) | Detector de objetos multi-clase | no disponible | configurable | AGPL-3.0 | Incluye rama P3; 1,450 GFLOPs a 320; detecta objetos pequenos |
| Detector facial generico basado en YOLO | Detector facial | no disponible | variable | variable | No disponible en la informacion proporcionada |

La comparativa se limita al YOLO26n completo, del que este modelo deriva, ya que la informacion proporcionada no incluye datos de otros detectores faciales comparables.

## Limitaciones y advertencias

- No detecta caras pequenas: la eliminacion de la rama P3 implica que los objetivos con area inferior al 2 % del encuadre (menos de 45x45 px a 320x320) no se detectan de forma fiable. No es adecuado para vigilancia de largo alcance, multitudes densas vistas desde el aire ni miniaturas de fotos de carnet.
- La resolucion de entrada debe ser 320x320: cambiar a 640 degrada la precision de forma notable (mAP50-95 cae de 0,930 a 0,686).
- La salida ONNX en bruto requiere NMS obligatoriamente; sin este paso, una misma cara genera multiples cajas solapadas.
- La clase almacenada en los pesos se llama `head`, aunque las cajas cubren la region facial; hay que tenerlo en cuenta al interpretar etiquetas.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el codigo derivado y puede condicionar el uso en productos propietarios o servicios en red; conviene revisar el cumplimiento antes de produccion.
- No se dispone de datos sobre sesgos del dataset de entrenamiento, composicion demografica ni rendimiento por grupos etnicos o condiciones de iluminacion.
- Riesgo de falsos positivos y negativos dependiente del umbral `conf` (por defecto 0,25); la model card indica que bajar el umbral aumenta el recall a costa de mas falsos positivos.
- No se detallan requisitos de memoria, latencias concretas ni compatibilidad con aceleradores especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/YOLO26n-head-detection-cut-P3
- Repositorio Ultralytics (biblioteca de inferencia): no disponible en la informacion proporcionada
- Paper o blog tecnico de YOLO26: no disponible en la informacion proporcionada
- Demos: imagenes de demostracion incluidas en el repositorio del modelo (carpeta `demo/`)
