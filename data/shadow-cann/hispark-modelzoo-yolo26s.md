# shadow-cann/hispark-modelzoo-yolo26s

## Resumen

YOLO26s es un modelo de deteccion de objetos en tiempo real de la familia Ultralytics YOLO, en su variante "small", redistribuido en el repositorio `shadow-cann/hispark-modelzoo-yolo26s` como espejo del portal de desarrolladores de HiSilicon. El modelo original esta pensado para inferencia en dispositivos de borde, y en este repositorio se distribuye en formato compilado `.om` (offline model) para aceleradores NPU de HiSilicon, no como pesos PyTorch entrenables.

La relevancia de esta ficha es acotada: no se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un artefacto de despliegue para hardware especifico (Hi3403V100 y Hi3516CV610) sobre OpenHarmony y Linux. Con 9,538 millones de parametros y 23,250 GFLOPs a una resolucion de entrada de 640x640, es un detector compacto orientado a vision por computador en el borde, no a tareas de generacion de texto, razonamiento o agentes.

La model card indica explicitamente que el material es solo para aprendizaje y evaluacion, y que cualquier integracion en producto requiere contactar con el autor original para obtener una licencia comercial. Esta restriccion, junto con la ausencia de pesos en formato estandar (safetensors/GGUF/ONNX de inferencia general), condiciona por completo su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO (familia Ultralytics YOLO26, variante small); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | 9,538 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | A16W8 (en los `.om` para Hi3403 SVP_NNN y Hi3516CV610 SVP_NNN) y FP16 (en el `.om` para Hi3403 NNN) |
| Idiomas soportados | zh (etiqueta declarada en el repo; no es un dato aplicable a un detector de objetos) |
| Licencia | No disponible en el repo; la model card remite a la licencia de Ultralytics y exige contactar con el autor para uso comercial |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); el repo tambien esta etiquetado con ONNX y PyTorch, pero no se listan pesos en esos formatos |
| Resolucion de entrada | 640x640 |
| Computo | 23,250 GFLOPs |
| Hardware objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Sistemas operativos | OpenHarmony, Linux |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo mas alla de identificarlo como un detector YOLO de la serie YOLO26 en variante small. No se proporcionan detalles sobre el backbone, la cabeza de deteccion, el mecanismo de asignacion de etiquetas ni sobre innovaciones tecnicas concretas de esta version.

Tampoco hay datos sobre el entrenamiento: no se indica el numero de tokens o imagenes, la composicion del dataset, el uso de tecnicas de aumento de datos, ni si hubo etapas de ajuste fino o destilacion. Lo unico verificable es el perfil de computo (23,250 GFLOPs) y el numero de parametros (9,538 M) a 640x640, que sitúan al modelo en el rango de detectores de borde de bajo coste computacional.

Los artefactos distribuidos son modelos compilados (`.om`) con cuantizacion A16W8 o FP16, generados para el compilador de HiSilicon y orientados a los aceleradores SVP_NNN y NNN de los SoC Hi3403V100 y Hi3516CV610. Esto implica que el flujo de trabajo es de despliegue, no de reentrenamiento: no se incluyen checkpoints PyTorch ni recetas de entrenamiento.

## Capacidades

- Deteccion de objetos en imagenes a una resolucion de entrada de 640x640.
- Inferencia en tiempo real sobre aceleradores NPU de HiSilicon (SVP_NNN y NNN).
- Ejecucion en dispositivos con OpenHarmony y Linux.
- Cuantizacion A16W8 y FP16 para reducir el coste de memoria y computo en el borde.
- No se documenta soporte de segmentacion, estimacion de pose, clasificacion, vision-lenguaje, tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No se documentan capacidades multilingues (la etiqueta `zh` del repo no es aplicable a un detector de objetos).

## Casos de uso

- Deteccion de objetos en camaras de vigilancia o domotica sobre OpenHarmony: el modelo se ejecutaria en el NPU del SoC (Hi3403V100 o Hi3516CV610) con entrada 640x640, procesando fotogramas en el propio dispositivo sin enviar video a la nube.
- Control de calidad en linea de produccion: integrado en un sistema Linux embebido con NPU HiSilicon, el detector permitiria identificar piezas defectuosas o fuera de posicion en la cinta transportadora a baja latencia.
- Robotica de bajo coste: como modulo de percepcion en un robot movil con SoC Hi3516CV610, detectando obstaculos o marcadores visuales a partir de la salida del detector.
- Sistemas de aforo y conteo: el modelo podria contar personas u objetos en escenas controladas usando la salida de cajas del detector, siempre que el caso de uso no requiera licencia comercial adicional.
- Prototipado y evaluacion academica: el repositorio esta declarado como material de aprendizaje y evaluacion, por lo que es adecuado para practicas de despliegue de modelos en NPU y comparacion de cuantizaciones A16W8 frente a FP16.
- Pruebas de concepto de vision en el borde con OpenHarmony: permite validar pipelines de captura, preprocesado a 640x640, inferencia `.om` y postprocesado de cajas en un dispositivo HiSilicon antes de decidir una solucion comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision (mAP), latencia ni throughput para ninguna de las configuraciones (Hi3403 SVP_NNN, Hi3403 NNN o Hi3516CV610 SVP_NNN).

## Requisitos de hardware

- Hardware objetivo declarado: Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610. No se menciona soporte para GPU convencionales (A100, H100, RTX 4090) ni para CPU de proposito general.
- VRAM estimada: no disponible. Al tratarse de modelos `.om` para NPU, el recurso relevante es la memoria del acelerador y del sistema, no la VRAM de una GPU.
- Cabe en GPU de consumo: no disponible; no hay artefactos para CUDA ni para llama.cpp/Ollama.
- Opciones de despliegue: los `.om` estan compilados para el runtime de HiSilicon en OpenHarmony y Linux. No se documentan opciones como vLLM, TGI, llama.cpp u Ollama, que no aplican a este tipo de artefacto.
- Latencia y throughput: no disponibles. La unica referencia de coste es el computo de 23,250 GFLOPs por inferencia a 640x640.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26s (este repo) | 9,538 M | 640x640 | `.om` (NPU HiSilicon) | No disponible en el repo; requiere licencia comercial de Ultralytics | Repo espejo en Hugging Face |
| Otras variantes YOLO de Ultralytics | No disponible | No disponible | `.pt`, ONNX, etc. | AGPL-3.0 / comercial | Repositorio oficial de Ultralytics |
| Detectores de borde genericos (p. ej. SSD MobileNet) | No disponible | No disponible | ONNX, TFLite | Variable segun proyecto | Multiples repositorios publicos |

La comparativa se limita a lo verificable: el modelo comparte familia con los detectores YOLO de Ultralytics, pero este repositorio concreto solo distribuye artefactos compilados para NPU HiSilicon, lo que lo hace incomparable en despliegue con los checkpoints `.pt` o los exportes ONNX estandar. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Restriccion de licencia: la model card indica que el modelo es solo para aprendizaje y evaluacion, y que su integracion en producto requiere contactar con el autor original para obtener una licencia comercial. La licencia de referencia apunta a Ultralytics (AGPL-3.0), con las obligaciones que ello implica.
- Formato cerrado: solo se distribuyen `.om` compilados para NPU HiSilicon; no hay pesos PyTorch, safetensors ni GGUF en el repositorio, lo que impide reentrenar, ajustar o ejecutar el modelo en GPU/CPU convencionales.
- Dependencia de hardware: el modelo solo es utilizable en los SoC Hi3403V100 y Hi3516CV610 con el runtime de HiSilicon; fuera de ese ecosistema no es ejecutable.
- Sin datos de rendimiento: no hay mAP, latencia ni comparativas publicadas, por lo que no es posible evaluar su precision frente a alternativas sin medirla en el dispositivo objetivo.
- Sesgos y alucinacion: no se documentan sesgos del dataset de entrenamiento ni comportamiento en dominios no vistos; como detector de objetos, el riesgo principal es de falsos positivos y falsos negativos, no de alucinacion textual.
- Trazabilidad: el repositorio es un espejo del portal de HiSilicon; la propiedad de los ficheros sigue el mapeo del portal y no la similitud de nombres, segun las notas del propio repo.
- Etiqueta de idioma `zh`: es una etiqueta de metadatos del repositorio y no debe interpretarse como soporte multilingue del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolo26s
- Ficha del portal de HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lok0p5bsv000
- Repositorio upstream en GitCode: https://gitcode.com/HiSpark/modelzoo/blob/master/samples/samples_GPL/built-in/yolo26s
- Licencia de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
