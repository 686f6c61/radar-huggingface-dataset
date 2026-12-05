# uhyon/mv2npp-gauge-pose

## Resumen

mv2npp gauge pose (Version 5b) es un modelo de deteccion de keypoints basado en YOLO11s-pose, desarrollado por el usuario uhyon, que localiza un manometro analogico de aguja en una fotografia y estima siete puntos clave sobre el: el centro de la esfera, la punta de la aguja, el minimo de escala, el maximo de escala y tres puntos intermedios sobre el arco de escala (25, 50 y 75 por ciento). El modelo forma parte de un estudio de vision artificial orientado a la lectura automatizada de indicadores en rondas de inspeccion de centrales nucleares.

La relevancia tecnica del modelo reside en su estrategia de entrenamiento: se entreno exclusivamente con 20.000 imagenes sinteticas generadas proceduralmente, sin fotografias reales de planta. A pesar de ello, sobre el conjunto MeterFL de 262 fotos reales de manometros de presion reporta un error medio de 1,36 por ciento de escala completa y un 86 por ciento de lecturas dentro del 2 por ciento de escala completa entre las fotos efectivamente leidas.

El modelo no realiza la lectura por si mismo: los siete keypoints son la entrada de un lector externo (`gauge_reader.reader.GaugeReader`) que recorta, rectifica la perspectiva, ajusta el arco de escala como circulo en perspectiva y calcula el valor de la aguja. La Version 5b sustituyo a la Version 3 como version por defecto el 21 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s-pose (Ultralytics), deteccion de keypoints |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible; se distribuye en ONNX y checkpoint Ultralytics (.pt) |
| Idiomas soportados | no aplica (vision); no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (`best.onnx`, entrada 640x640, salida (1, 26, 8400)) y Ultralytics `.pt` (`best.pt`, run `arc_v5b`) |

## Arquitectura y entrenamiento

Se trata de un modelo YOLO11s-pose de Ultralytics, es decir, un detector de un solo paso con cabeza de pose que predice simultaneamente la caja delimitadora del manometro y siete keypoints. La entrada es una imagen de 640x640 y la salida ONNX tiene forma (1, 26, 8400): 4 coordenadas de caja, 1 puntuacion de objeto, 1 puntuacion de clase y 7 keypoints con dos coordenadas cada uno (mas las visibilidades correspondientes segun el formato Ultralytics).

El entrenamiento se realizo unicamente sobre 20.000 renders sinteticos generados por el autor, sin datos reales de central nuclear. No se especifica en la informacion disponible el numero de epocas, la composicion exacta del dataset sintetico ni si hubo aumento de datos mas alla del propio generador. La model card indica que la Version 5b reemplazo a la Version 3 el 21 de noviembre de 2026.

La innovacion principal no esta en la arquitectura, sino en el pipeline completo: los keypoints alimentan un lector geometrico que recorta manometros pequenos, lee la foto en posicion vertical y girada mas o menos 25 grados, ajusta el arco de escala como un circulo visto en perspectiva, lee la aguja sobre la cara rectificada y responde RETAKE cuando las tres lecturas difieren en mas del 5 por ciento de la escala. El rango de escala proviene de un registro de manometros o de OCR de los numeros del dial.

## Capacidades

- Deteccion de manometros analogicos de aguja en fotografias, con caja delimitadora.
- Estimacion de siete keypoints: centro del dial, punta de la aguja, minimo de escala, maximo de escala y puntos al 25, 50 y 75 por ciento del arco de escala.
- Lectura indirecta de valores mediante el lector geometrico del repositorio, que rectifica perspectiva y gestiona rotaciones de la foto de hasta aproximadamente 25 grados.
- Deteccion de lecturas no fiables mediante la respuesta RETAKE cuando las tres lecturas difieren en mas del 5 por ciento de la escala.
- Integracion con registro de manometros o OCR de numeros del dial para fijar el rango de escala.
- Exportacion a ONNX para despliegue portable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Digitalizacion de rondas de inspeccion en planta: el modelo detecta el manometro y sus keypoints en la foto tomada por el operario, y el lector del repositorio calcula el valor para registrarlo en el sistema de rondas, reduciendo el error de transcripcion manual.
- Verificacion de lecturas en campo con respuesta RETAKE: cuando la foto es ambigua (perspectiva, giro excesivo, desenfoque), el pipeline rechaza la lectura y solicita una nueva captura, lo que evita registrar valores erroneos.
- Control de calidad de fotografias de instrumentacion: el modelo puede usarse para comprobar automaticamente que la foto contiene un dial completo y legible antes de archivarla o enviarla a revision.
- Preprocesado para OCR de esferas: los keypoints permiten recortar y rectificar la esfera del manometro, de modo que un OCR posterior lea los numeros del dial con mucha mayor fiabilidad.
- Prototipado rapido en entornos con datos escasos: al haberse entrenado solo con sinteticos, sirve como punto de partida para fine-tuning con fotografias reales de una instalacion concreta.
- Demostracion y docencia en vision artificial: el Space publico y el generador de datos sinteticos del repositorio permiten reproducir el pipeline completo y estudiar la brecha entre datos sinteticos y reales.
- Monitorizacion de manometros en entornos industriales no nucleares (agua, gas, climatizacion): el modelo es generico para diales redondos de una aguja con escala lineal en sentido horario, por lo que puede reutilizarse en otros sectores.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre MeterFL (262 fotografias reales de manometros de presion, con rango de escala proporcionado):

| Metrica | Version 3 | Version 5b |
|---|---|---|
| Fotos leidas (resto RETAKE) | 90% | 88% |
| Error medio, % de escala completa | 1,79 | 1,36 |
| Dentro del 2% de escala completa, fotos leidas | 81% | 86% |
| Dentro del 2% de escala completa, todas las fotos | 73% | 76% |

Resultados adicionales de la Version 5b en formato ONNX: 89 por ciento de fotos leidas, 1,43 por ciento de error medio de escala completa, y 85 por ciento / 75 por ciento dentro del 2 por ciento (fotos leidas / todas). El repositorio incluye pruebas de robustez adicionales (poca luz, ruido por radiacion, desenfoque de movimiento) en `docs/RESULTS.md`. No se han publicado resultados de benchmarks estandar de vision (COCO, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del modelo (YOLO11s-pose, repo de 0,1 GB) es previsible que quepa holgadamente en GPUs de consumo, pero no se confirma en la informacion proporcionada.
- GPU recomendadas: no disponible. Un modelo de este tamano suele ejecutarse en RTX 3060 o superiores, pero el autor no lo especifica.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano del checkpoint, aunque no se confirma.
- Opciones de despliegue: Ultralytics (checkpoint `.pt`), ONNX Runtime u otros runtimes ONNX (`best.onnx`). El autor usa el ONNX en las demos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de lectura de manometros en la informacion disponible. Como referencia interna, el propio autor compara la Version 5b con la Version 3 del mismo modelo (ver tabla de benchmarks). Las alternativas genericas serian otros detectores de keypoints de la familia YOLO (YOLO11-pose de Ultralytics en variantes n/s/m), pero no hay datos que permitan una comparacion cuantitativa en esta tarea concreta.

## Limitaciones y advertencias

- Entrenado exclusivamente con renders sinteticos; no se dispuso de fotografias reales de central nuclear durante el entrenamiento.
- Solo maneja diales redondos con una aguja y escala lineal en sentido horario. Los diales de doble escala, los girados 90 grados o mas y el desenfoque de movimiento fuerte suelen producir lecturas erroneas o RETAKE.
- El autor lo describe explicitamente como una demostracion, no como un instrumento de medida de seguridad.
- La lectura final depende del lector externo (`GaugeReader`) y del rango de escala, que debe provenir de un registro o de OCR; un rango incorrecto invalida la lectura aunque los keypoints sean correctos.
- Riesgo de alucinacion: en un modelo de vision se traduce en detecciones espurias o keypoints mal localizados en imagenes fuera de distribucion (iluminacion extrema, oclusiones, diales no estandar).
- No se han publicado evaluaciones de sesgo; al ser un modelo de vision industrial, el riesgo de sesgo demografico es bajo, pero no se ha analizado.
- Licencia MIT: permite uso comercial y modificacion, pero el autor no ofrece garantias y los datos de evaluacion (MeterFL, MeasureBench, Roboflow Universe) pertenecen a sus autores bajo sus propias licencias y no se redistribuyen.
- Para produccion se recomienda validar con fotografias reales de la instalacion destino y calibrar el umbral de RETAKE.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uhyon/mv2npp-gauge-pose
- Repositorio de codigo, generador de datos, evaluacion y limitaciones: https://github.com/uhyon/mv2npp-gauge-reading
- Demo en navegador: https://huggingface.co/spaces/uhyon/mv2npp-gauge-reader
- Resultados y pruebas de robustez: `docs/RESULTS.md` en el repositorio de GitHub
