# todo1111/drawing-ocr-det-obb2

## Resumen

`drawing-ocr-det-obb2` es un detector de objetos orientados (oriented object detection, OBB) desarrollado por el usuario todo1111 y publicado bajo ID `todo1111/drawing-ocr-det-obb2`. Su tarea concreta es localizar los bloques de texto de un plano tecnico mecanico —cotas, tolerancias dimensionales, tolerancias geometricas y filas de tablas de dos niveles— devolviendo cajas giradas junto con la orientacion de lectura del texto en un rango de 0 a 360 grados. El modelo se apoya en RF-DETR Small en su variante OBB (PR #921 del repositorio roboflow/rf-detr) y se ha entrenado exclusivamente con 3.000 planos sinteticos generados a partir de piezas de Zero-to-CAD.

La diferencia respecto a la version anterior del mismo autor (denominada s21Bd) es que la deteccion se descompone en cuatro orientaciones de lectura (`item_r0`, `item_r90`, `item_r180`, `item_r270`), mas las clases `table` y `line_r0` a `line_r270` para las filas de tolerancia en dos niveles. Combinando el angulo de la caja girada (0 a 180 grados) con la clase de orientacion se obtiene un angulo que distingue texto invertido, girado 90 grados a la izquierda y girado 90 grados a la derecha. Ademas, las cuatro esquinas de cada caja se aprenden ordenadas segun la direccion de lectura, lo que permite recortar y reorientar el texto directamente.

Su relevancia actual es acotada pero tecnica: el OCR clasico sobre planos falla con texto rotado y con tolerancias dispuestas en filas apiladas, y este modelo ataca precisamente ese paso de preprocesado. El repositorio ocupa 0,1 GB, tiene 0 descargas y 0 likes en el momento de la consulta, y no se ha evaluado todavia sobre planos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Small en variante OBB (oriented object detection), deteccion de objetos con cajas giradas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa imagenes por teselas de 896 px con solape de 672 px y lado largo reescalado a 2400 px) |
| Tipos de cuantizacion | no disponible (pesos en `checkpoint_best_ema.pth`, formato PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), acompanado de `obb.json` con los nombres de clase y la configuracion de entrenamiento |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Clases de salida | `item_r0`, `item_r90`, `item_r180`, `item_r270`, `table`, `line_r0`, `line_r90`, `line_r180`, `line_r270` |
| Resolucion de entrada | lado largo 2400 px; teselas de 896 px con paso de 672 px |
| Dataset de entrenamiento | 3.000 planos sinteticos; 68.263 teselas por epoca |
| Hardware de entrenamiento | RTX PRO 6000, 23 minutos por epoca |
| Repositorio | 0,1 GB |
| Fecha de creacion | 2026-12-27 |

## Arquitectura y entrenamiento

El modelo es un detector RF-DETR Small adaptado a cajas orientadas mediante la modificacion OBB del PR #921 de roboflow/rf-detr. La salida por deteccion incluye, ademas de la clase y la puntuacion, un angulo de lectura en grados (positivo en sentido antihorario en pantalla, rango de -180 a 180), la clave `rotate` equivalente a `-angle` para pasarla directamente a `Image.rotate` de PIL, las cuatro esquinas `corners` ordenadas segun la direccion de lectura, el centro `cx`/`cy`, la anchura `w` medida en la direccion de lectura y la altura `h`. Para cajas casi cuadradas (relacion lado largo / lado corto menor que 1,5, constante `detect.SQUARE`) el modelo fija `angle` a 0 y devuelve la caja alineada con los ejes, para evitar leer mal digitos sueltos girados 90 grados.

El entrenamiento se hizo integramente sobre planos sinteticos: 3.000 laminas dibujadas a partir de piezas de Zero-to-CAD. Las aumentaciones fueron especificas para preservar la orientacion: rotacion de teselas de mas o menos 8 grados, de 10 a 80 grados, de mas o menos 90 grados y de 180 grados, aplicada a la mitad de las teselas; se descarto el volteo horizontal y vertical porque invierte la direccion de lectura. Se anadieron tambien recortes de items rotados entre 10 y 80 grados y recompuestos sobre la lamina ("copia oblicua") y anotaciones cercanas como "agujero de referencia" o "4 lugares" colocadas bajo o a la derecha de la cota. No se menciona uso de RLHF ni de DPO, que no aplican a un detector.

## Capacidades

- Deteccion de bloques de texto en planos mecanicos con cajas giradas y angulo de lectura de 0 a 360 grados.
- Clasificacion en cuatro orientaciones de lectura (`r0`, `r90`, `r180`, `r270`) que distingue texto invertido, girado 90 grados a la izquierda y girado 90 grados a la derecha.
- Deteccion de tablas (`table`) y de filas de tolerancia en dos niveles (`line_r0` a `line_r270`).
- Devolucion de las cuatro esquinas ordenadas segun la direccion de lectura, lo que permite recortar y reorientar el texto con `crop_upright(im, b, pad=0.1)`.
- Union de cajas partidas en los bordes entre teselas consecutivas.
- Compatibilidad hacia atras: carga los pesos del detector anterior de tres clases (sin campo `version` en `obb.json`).
- No es un modelo de lenguaje: no genera texto, no hace reconocimiento de caracteres, no soporta tool calling ni razonamiento multi-paso ni capacidades de audio o vision general.

## Casos de uso

- Digitalizacion de planos mecanicos en papel o PDF: el detector localiza cotas y tolerancias antes de pasarlas a un OCR de caracteres, con lo que se evita el fallo tipico del OCR sobre texto girado 90 grados o invertido en hojas escaneadas en distintas orientaciones.
- Extraccion de tablas de tolerancia geometrica: las clases `table` y `line_r0` a `line_r270` permiten segmentar filas de dos niveles y reconstruir la estructura de la tabla antes de leer el contenido celda a celda.
- Reorientacion automatica previa al reconocimiento: con `crop_upright` y `o["rotate"]`, cada recorte se endereza y se entrega al motor OCR en su orientacion de lectura, lo que reduce las tasas de error en cadenas como "±0,05" o "4x M6".
- Control de calidad de documentacion tecnica en CAD: el modelo permite comprobar que las anotaciones de un plano exportado estan presentes y correctamente orientadas antes de liberar el paquete de fabricacion.
- Alimentacion de pipelines de inspeccion dimensional: los digitos y simbolos detectados se asocian a la geometria de la pieza para construir un indice consultable de tolerancias por plano.
- Preprocesado en buscadores tecnicos internos: indexar miles de planos historicos por las cotas y tolerancias que contienen sin necesidad de rehacer los planos en CAD.
- Investigacion en OCR de diagramas: el modelo sirve como detector de referencia con angulo de lectura anotado, util para construir datasets y comparar enfoques de deteccion orientada en documentos tecnicos.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion sintetico, medidos por tesela y considerando acierto con IoU igual o superior a 0,5:

| Conjunto | Orientacion del texto | Cantidad | Detectados % | Angulo a 10 grados % | Direccion de lectura a 45 grados % |
|---|---|---|---|---|---|
| Validacion estandar | Horizontal | 3.765 | 96,2 | 99,97 | 99,97 |
| Validacion estandar | Vertical (90 grados izquierda) | 560 | 96,3 | 76,4 | 77,2 |
| Validacion con copias oblicuas | Oblicuo 10 a 80 grados | 590 | 87,1 | 53,5 | 83,1 |
| Validacion con teselas rotadas | Invertido | 688 | 94,9 | 98,6 | 98,8 |
| Validacion con teselas rotadas | Vertical (90 grados derecha) | 816 | 93,3 | 76,2 | 80,2 |
| Validacion con teselas rotadas | Oblicuo | 1.413 | 90,5 | 74,3 | 92,3 |

Datos adicionales reportados por el autor: el tamano de caja coincide con el ancho y alto de la referencia en aproximadamente 1,00 veces la mediana. Todos los fallos de orientacion en texto vertical correspondieron a cajas casi cuadradas (relacion lado largo / lado corto menor que 1,5); las cajas verticales con relacion igual o superior a 1,5 acertaron 88 de 88. El punto debil declarado es el texto oblicuo corto con relacion de aspecto entre 1,5 y 3, con un 37 % de fallos de orientacion, ademas de detecciones omitidas en texto oblicuo. No hay mediciones sobre planos reales: el autor indica que las cajas de referencia de planos reales son horizontales y carecen de angulo de referencia. No hay benchmarks de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El entrenamiento se ejecuto en una RTX PRO 6000 y el repositorio de pesos ocupa 0,1 GB, lo que sugiere un modelo pequeno (variante Small de RF-DETR) apto para GPU de consumo, pero el dato no esta confirmado.
- GPU recomendadas: no disponible. El unico hardware documentado es la RTX PRO 6000 usada para entrenar (23 minutos por epoca sobre 68.263 teselas). Se menciona tambien `train/kaggle_run.py`, que documenta la ejecucion en Kaggle.
- Encaje en GPU de consumo: no confirmado. Por tamano de repositorio (0,1 GB) es plausible en GPUs de consumo actuales, aunque el coste puede venir del volumen de teselas por imagen: lado largo reescalado a 2400 px, teselas de 896 px y paso de 672 px, lo que implica multiples pasadas por plano.
- Opciones de despliegue: el codigo de inferencia se distribuye como `drawing_ocr/detect.py` con la clase `Detector`, pesos `weights/checkpoint_best_ema.pth` y configuracion `obb.json`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector visual.
- Latencia y throughput: no disponible. No se publican tiempos de inferencia ni de deteccion por plano.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| drawing-ocr-det-obb2 | Detector RF-DETR Small OBB | no disponible | Teselas de 896 px, lado largo 2400 px | 96,2 % de deteccion en val sintetico horizontal; angulo 99,97 % a 10 grados | Apache 2.0 | Hugging Face, 0 descargas |
| Detector previo s21Bd del mismo autor | Detector RF-DETR, 3 clases, sin OBB | no disponible | Mismo esquema de teselas | no disponible en la informacion | no disponible | Compatible con los mismos pesos; se puede cargar desde este repositorio con un `obb.json` sin campo `version` |
| RF-DETR Small (roboflow/rf-detr) | Detector en cajas alineadas a ejes | no disponible | no disponible | no disponible en la informacion | no disponible | Repositorio publico de Roboflow; PR #921 anade la variante OBB |
| OCR de caracteres clasico (por ejemplo, motores de deteccion + reconocimiento) | Pipeline deteccion + reconocimiento | no disponible | no disponible | no disponible en la informacion | no disponible | no disponible |

La comparativa se limita a los elementos citados en la informacion disponible; no hay datos publicados que permitan comparar directamente con detectores orientados genericos como los de la familia DOTA.

## Limitaciones y advertencias

- Entrenamiento 100 % sintetico: los 3.000 planos provienen de piezas de Zero-to-CAD. No se ha medido el rendimiento sobre planos reales y el autor lo advierte explicitamente. El uso en produccion con escaneos reales requiere una evaluacion propia previa.
- Texto oblicuo: deteccion del 87,1 % en copias oblicuas y del 90,5 % en teselas rotadas, con precision angular del 53,5 % y 74,3 % a 10 grados. El caso mas debil es el texto oblicuo corto con relacion de aspecto entre 1,5 y 3, con un 37 % de fallos.
- Texto vertical: la precision angular a 10 grados baja al 76,4 % y 76,2 % en las dos orientaciones verticales, y todos los fallos se concentran en cajas casi cuadradas (relacion menor que 1,5). Para digitos aislados girados 90 grados, el modelo devuelve `angle` 0 por diseno, de modo que no se debe inferir orientacion en cajas casi cuadradas.
- Sin reconocimiento de caracteres: el modelo solo detecta y orienta regiones de texto; cualquier lectura del contenido exige un OCR posterior.
- Sin idiomas declarados ni datos de sesgo: la model card no indica idiomas soportados ni analisis de sesgo. Los simbolos tecnicos (tolerancias geometricas, signos de diametro, angulos) no estan cuantificados como clases propias.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin obligacion de compartir derivados, pero conviene verificar la licencia de las imagenes sinteticas generadas con Zero-to-CAD si se redistribuye el dataset de entrenamiento.
- Riesgo de alucinacion: al ser un detector, el riesgo equivalente es de falsos positivos y de cajas con clase u orientacion incorrecta, especialmente en texto oblicuo y en cajas casi cuadradas; no se publican curvas de precision y exhaustividad por umbral de confianza.
- Sin soporte documentado de cuantizacion ni de formatos de despliegue estandar, lo que limita su integracion en servidores de inferencia convencionales.
- Adopcion practica nula en el momento de la consulta: 0 descargas y 0 likes, sin pipeline asignado en Hugging Face y sin validacion externa por parte de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-det-obb2
- Repositorio RF-DETR de Roboflow (mencionado en la model card): https://github.com/roboflow/rf-detr
- Pull request de la variante OBB (mencionado en la model card): https://github.com/roboflow/rf-detr/pull/921
- Archivos incluidos en el repositorio: `weights/checkpoint_best_ema.pth`, `obb.json`, `drawing_ocr/detect.py`, `train/det_train_obb2.py`, `train/det_train.py`, `train/eval_obb2.py`, `train/kaggle_run.py`, `eval/eval_obb2a.json`
