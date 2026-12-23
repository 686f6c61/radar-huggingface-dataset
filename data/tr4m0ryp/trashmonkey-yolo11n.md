# Tr4m0ryp/trashmonkey-yolo11n

## Resumen

TrashMonkey YOLO11n es un modelo de deteccion de objetos entrenado mediante fine-tuning de YOLO11n (la variante mas pequena de la familia YOLO11 de Ultralytics) para clasificar residuos en seis categorias de material: plastico, papel, carton, metal, vidrio y organico. Lo desarrolla el usuario Tr4m0ryp y se publica en Hugging Face bajo licencia AGPL-3.0, con pesos en formato ONNX y safetensors.

El modelo nace de un caso de uso industrial concreto: un sistema de clasificacion automatica de residuos en cinta transportadora. Se entreno sobre el dataset TrashNet y se evaluo sobre RealWaste (3.939 imagenes), obteniendo un 55,4% de acierto en la identificacion del material correcto por foto, frente al 36,2% de un clasificador lineal de referencia. La arquitectura es un detector YOLO11n con entrada de 640x640, 8.400 predicciones por imagen y supresion por IoU de 0,7.

Es relevante ahora como ejemplo documentado de los limites de los detectores de objetos de proposito general aplicados a clasificacion de materiales: el propio autor reconoce que el modelo no llego a produccion porque fallaba sobre fondos oscuros, y lo publica como punto de partida para imagenes con fondo claro y como caso de estudio de fallos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (detector de objetos de una etapa, familia Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision; etiquetas en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX y safetensors |
| Entrada | imagen escalada a 640x640 con borde libre de 16 px y relleno gris (114) |
| Numero de clases | 6 (plastico, papel, carton, metal, vidrio, organico) |
| Predicciones por imagen | 8.400 (rejillas de 80x80, 40x40 y 20x20) |
| Umbral NMS | IoU > 0,7 entre cajas de la misma clase |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de entrenamiento | garythung/trashnet |

## Arquitectura y entrenamiento

YOLO11n es un detector de objetos de una etapa basado en redes convolucionales con extraccion de caracteristicas multi-escala. La imagen se redimensiona a un cuadrado de 640x640 con un margen de 16 pixeles y relleno gris; la red produce una prediccion por celda en tres rejillas de distinta resolucion (80x80, 40x40 y 20x20), sumando 8.400 candidatos. Cada caja se parametriza mediante distribuciones de 16 bins por lado (DFL) y cada clase se puntua con una sigmoide independiente, de modo que las seis puntuaciones no tienen por que sumar 1. La supresion de cajas solapadas se aplica con un umbral de IoU de 0,7.

El entrenamiento parte de los pesos preentrenados de Ultralytics YOLO11 y aplica fine-tuning sobre el dataset TrashNet. La funcion de perdida combina CIoU para la regresion de cajas, entropia cruzada binaria para las clases y DFL para los bordes de las cajas, con pesos de 7,5, 0,5 y 1,5 respectivamente. El autor indica que fusiono varias fuentes publicas de residuos, genero las cajas ausentes con otro modelo y entreno sobre un conjunto mayoritariamente compuesto por un objeto sobre fondo blanco o liso. No se documentan el numero de tokens ni de imagenes de entrenamiento, ni si hubo fases de ajuste adicionales.

## Capacidades

- Deteccion de objetos en imagen con caja delimitadora y etiqueta de material entre seis clases: plastico, papel, carton, metal, vidrio y organico.
- Clasificacion de material por objeto, no de tipo de objeto: la salida es la categoria de residuo, no la identidad del articulo.
- Puntuacion de confianza por clase mediante sigmoide independiente, lo que permite umbrales de corte ajustables.
- Inferencia en una sola pasada sobre la imagen completa (deteccion de una etapa), con 8.400 candidatos por imagen.
- Exportacion a ONNX y safetensors para despliegue en distintos runtimes.
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de vision generativa ni de descripcion textual de la escena; solo cajas y etiquetas.

## Casos de uso

- Clasificacion de residuos en fotografia con fondo claro: el modelo detecta y etiqueta cada pieza de residuo en imagenes de un solo objeto sobre fondo blanco o liso, que es el dominio para el que se entreno. Es adecuado como punto de partida para prototipos de reciclaje.
- Prototipado rapido en placas de bajo coste: al ser la variante n de YOLO11 y exportarse a ONNX, puede ejecutarse en dispositivos embebidos para experimentos de vision en el borde, siempre que el fondo sea claro.
- Etiquetado asistido de datasets de residuos: puede usarse para preanotar cajas y materiales en imagenes nuevas, revisando manualmente las predicciones antes de incorporarlas a un conjunto de entrenamiento.
- Investigacion sobre limites de detectores genericos: el propio autor documenta el fallo sobre cinta transportadora negra, por lo que el modelo sirve como caso de estudio de dominio de entrenamiento y generalizacion.
- Educacion y demostraciones de vision por computador: su tamano reducido y su formato ONNX facilitan ejecutar ejemplos de deteccion y NMS en entornos docentes.
- Comparacion de baselines en tareas de clasificacion de materiales: el resultado del 55,4% sobre RealWaste frente al 36,2% del clasificador lineal sirve como referencia para nuevos experimentos.
- Filtro previo en pipelines de reciclaje con iluminacion controlada: puede actuar como primera etapa de deteccion en imagenes con fondo claro antes de un modelo mas grande o de un detector open-vocabulary.

## Benchmarks y rendimiento

Evaluacion sobre RealWaste (3.939 imagenes de las seis clases, no usadas en entrenamiento). Las cajas de referencia de RealWaste fueron generadas automaticamente con Grounding DINO, por lo que las metricas mAP comparan el modelo con cajas dibujadas por una maquina; la tasa de acierto de material por foto no depende de esas cajas.

| Metrica | Resultado |
|---|---|
| Acierto de material por foto (mejor caja) | 2.181 / 3.939 = 55,4% (+-1,6%) |
| Baseline lineal sobre caracteristicas de YOLO11n | 36,2% |
| Fotos sin respuesta con umbral 0,25 | 6% (contabilizadas como error) |
| mAP50 en RealWaste | no disponible en la informacion proporcionada |
| mAP50-95 en RealWaste | no disponible en la informacion proporcionada |
| Validacion con mismas fuentes que entrenamiento | no disponible (registrada, no reejecutada) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de una variante n de YOLO11 con entrada de 640x640, el consumo es bajo, pero no se publica una cifra concreta.
- GPU recomendadas: no disponible. El autor menciona que el modelo debia ser lo bastante pequeno para una placa barata, sin especificar hardware.
- Cabe en GPU de consumo: previsiblemente si, al ser la variante mas pequena de YOLO11, aunque no se documenta una lista de GPU probadas.
- Opciones de despliegue: exportacion a ONNX y safetensors; el autor no detalla runtimes concretos (vLLM, llama.cpp, Ollama o TGI no aplican a un detector de vision).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrashMonkey YOLO11n | Detector YOLO11n fine-tuned | no disponible | 6 materiales | AGPL-3.0 | Hugging Face (ONNX, safetensors) |
| YOLO11n (Ultralytics) | Detector generico | no disponible | 80 clases COCO | AGPL-3.0 | Ultralytics / Hugging Face |
| Grounding DINO | Detector open-vocabulary | no disponible | texto libre | no disponible | Repositorio publico |
| Clasificador lineal sobre YOLO11n | Baseline de clasificacion | no disponible | 6 materiales | no disponible | Referencia del propio autor |

El autor senala que sustituyo este modelo por un detector open-vocabulary en la cinta transportadora real, lo que lo sitúa como alternativa mas flexible pero de mayor coste computacional.

## Limitaciones y advertencias

- Dominio de entrenamiento restringido: las fotos de entrenamiento muestran mayoritariamente un objeto sobre fondo blanco o liso; sobre cinta transportadora negra el modelo fallaba, omitiendo objetos o asignando material incorrecto.
- Precision limitada: acierta el material en el 55,4% de las fotos de RealWaste, es decir, falla en casi la mitad.
- Las metricas mAP se calculan frente a cajas generadas por Grounding DINO, no frente a anotaciones humanas, lo que introduce incertidumbre en esa comparacion.
- Con umbral de confianza 0,25 el modelo no responde en el 6% de las fotos, contabilizado como error.
- No se documentan sesgos especificos, pero el dataset TrashNet y las fuentes fusionadas pueden no representar condiciones de iluminacion, angulos o tipos de residuo reales.
- Licencia AGPL-3.0: el uso comercial en productos distribuidos o servicios en red puede obligar a liberar el codigo fuente; conviene revisar las obligaciones antes de integrarlo en produccion.
- Riesgo de alucinacion en el sentido de falsos positivos y etiquetas de material erroneas, especialmente fuera del dominio de fondo claro.
- No se publican parametros, requisitos de hardware ni resultados de mAP, lo que dificulta la planificacion de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tr4m0ryp/trashmonkey-yolo11n
- Dataset TrashNet: https://huggingface.co/datasets/garythung/trashnet
- Dataset RealWaste (UCI): https://archive.ics.uci.edu/dataset/908/realwaste
- Modelo base Ultralytics YOLO11: https://huggingface.co/Ultralytics/YOLO11
