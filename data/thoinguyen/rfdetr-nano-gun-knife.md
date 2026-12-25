# thoinguyen/rfdetr-nano-gun-knife

## Resumen

RF-DETR Nano (gun & knife detection) es un modelo de deteccion de objetos basado en RF-DETR Nano, un detector en tiempo real de la familia DETR desarrollada por Roboflow, afinado por el usuario thoinguuyen para localizar armas de fuego y armas blancas en imagenes. Resuelve una tarea concreta de vision por computador: la deteccion automatica de dos clases, `gun` (pistolas, rifles y escopetas) y `knife` (cuchillos, machetes, dagas y espadas), con entrada fija de 384 x 384 pixeles.

El modelo se publica en tres formatos (checkpoint PyTorch, ONNX FP32 y ONNX mixto FP16) y con licencia Apache-2.0, lo que facilita su integracion en pipelines de vigilancia, control de accesos o analisis forense. Su relevancia practica radica en que ofrece un detector pequeno y desplegable en CPU o GPU de consumo, con metricas publicadas sobre un conjunto de test independiente (mAP50 de 0,7729 global) y una tabla explicita de umbrales de confianza que permite calibrar el compromiso entre recall y falsas alarmas.

El repositorio ocupa 0,3 GB e incluye un video de demostracion de 20 segundos con detecciones a umbral 0,65 para ambas clases. Se trata de un ajuste fino de un modelo base de Roboflow, no de un entrenamiento desde cero, y la model card documenta de forma transparente el origen de los datos, las limitaciones y los conjuntos de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Nano (detector DETR en tiempo real, modelo base Roboflow/rf-detr-nano) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 384 x 384 pixeles) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX) y FP16 mixto (ONNX con entrada/salida FP32) |
| Idiomas soportados | en (etiquetas de clase en ingles; el modelo no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pth) y ONNX (.onnx, .fp16.onnx) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR (Detection Transformer) orientado a inferencia en tiempo real, con la variante Nano como el escalon mas pequeno de la familia. El modelo parte del checkpoint base `Roboflow/rf-detr-nano` y se ha afinado mediante fine-tuning para una tarea de dos clases: `gun` (indice 0) y `knife` (indice 1), manteniendo ademas la clase de fondo que el codigo de ejemplo descarta filtrando `class_id < 2`. La entrada se procesa como imagen cuadrada de 384 x 384 tras un relleno (`ImageOps.pad`) que preserva la relacion de aspecto.

Los datos de entrenamiento provienen de Open Images V7 y de 14 conjuntos de Roboflow Universe declarados por sus subidores como CC BY 4.0, entre ellos `cctv-weapon-detect`, `surveillance`, `armed-robbery`, `gun-knife-uv5kw`, `robbery-detection-gsdo4` y `armed-robbery-detection`. No se informa del numero total de imagenes ni de tokens, ni de si hubo fases de RLHF o refuerzo, algo esperable en un detector supervisado puro. La evaluacion se realiza sobre dos conjuntos: un test de 808 imagenes procedentes de Dangerous Items y Sohas (317 armas de fuego, 327 cuchillos y 236 imagenes sin armas), tras eliminar casi-duplicados de las fuentes de entrenamiento, y un conjunto de validacion de 848 recortes de personas con 199 pistolas y 279 cuchillos.

## Capacidades

- Deteccion de objetos en imagenes con dos clases: `gun` (pistolas, rifles, escopetas) y `knife` (cuchillos, machetes, dagas, espadas).
- Localizacion mediante cajas delimitadoras en las coordenadas de la imagen procesada; en CCTV se recomienda ejecutar sobre recortes cuadrados centrados en cada persona detectada.
- Inferencia en PyTorch con la libreria `rfdetr` (version 1.11.2) y en ONNX mediante el script `inference.py` incluido, que imprime cajas en coordenadas de pixeles de la imagen original.
- Exportacion ONNX FP32 y ONNX mixto FP16, seleccionable con el parametro `--fp16`.
- Funcionamiento en tiempo real gracias al tamano Nano y a la entrada reducida de 384 x 384; el demo procesa fotograma a fotograma sin seguimiento ni audio.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues; no procesa audio ni video de forma nativa (el video se analiza fotograma a fotograma).

## Casos de uso

- Vigilancia con CCTV en comercios o bancos: aplicar el modelo sobre recortes cuadrados alrededor de cada persona detectada por un detector previo de personas, con umbral de confianza calibrado (por ejemplo 0,65, donde la tasa de falsas alarmas es del 31,36 %) para lanzar alertas verificables por un operador humano.
- Control de accesos en instalaciones sensibles: filtrado automatico de imagenes o fotogramas en puntos de entrada, usando el checkpoint ONNX FP16 para reducir la latencia en dispositivos perimetrales de baja potencia.
- Analisis forense de imagenes de redes sociales o denuncias ciudadanas: procesamiento por lotes de miles de imagenes con el ONNX FP32 para priorizar manualmente las candidatas con boxes de alta confianza, dado que la precision a confianza 0,8 sube a 0,8539.
- Prototipado academico o investigacion en deteccion de armas: punto de partida reproducible y evaluado (Apache-2.0) con conjuntos de referencia (Dangerous Items, Sohas) y una tabla de umbrales que permite comparar curvas precision/recall frente a otros enfoques.
- Modulos de seguridad en plataformas de streaming o tiendas de videojuegos: revision automatizada de contenidos subidos por usuarios para detectar armas reales o replicas; el modelo no distingue juguetes de armas reales, por lo que exige revision humana posterior.
- Integracion en drones o robots de inspeccion: dado su tamano reducido y las variantes FP16 para inferencia en GPU de consumo, puede embeberse junto a un detector de personas para reportar objetos peligrosos en escenarios de patrullaje.
- Sistemas de alerta en transporte publico: analisis de fotogramas de camaras de vagones con umbral alto para minimizar falsas alarmas (a 0,8 la tasa de falsas alarmas baja al 19,49 %), derivando a personal de seguridad las detecciones no confirmadas.

## Benchmarks y rendimiento

Conjunto de test: 808 imagenes (317 armas de fuego, 327 cuchillos, 236 sin armas), checkpoint PyTorch.

| Metrica | All | Gun | Knife |
|---|---:|---:|---:|
| mAP50 | 0,7729 | 0,8575 | 0,6884 |
| mAP50-95 | 0,4685 | 0,5067 | 0,4304 |
| mAP75 | 0,4539 | 0,4706 | 0,4372 |

Precision, recall y F1 con IoU >= 0,5 y confianza 0,65 (media micro ponderada por clase):

| Metrica | All | Gun | Knife |
|---|---:|---:|---:|
| Precision | 0,8173 | 0,8791 | 0,7546 |
| Recall | 0,6879 | 0,7571 | 0,6208 |
| F1 | 0,7470 | 0,8136 | 0,6812 |

Calibracion por umbral de confianza (mismo test, IoU >= 0,5):

| Confianza | Precision | Recall | F1 | Tasa de falsas alarmas |
|---:|---:|---:|---:|---:|
| 0,3 | 0,7157 | 0,8012 | 0,7560 | 0,5127 |
| 0,4 | 0,7437 | 0,7842 | 0,7634 | 0,4661 |
| 0,5 | 0,7700 | 0,7484 | 0,7591 | 0,4025 |
| 0,65 | 0,8173 | 0,6879 | 0,7470 | 0,3136 |
| 0,8 | 0,8539 | 0,5264 | 0,6513 | 0,1949 |

Conjunto de validacion: 848 recortes de personas (199 pistolas, 279 cuchillos), mejor epoca.

| mAP50 | mAP50-95 | mAP75 | mAR | Precision | Recall | F1 |
|---:|---:|---:|---:|---:|---:|---:|
| 0,8710 | 0,5479 | 0,5421 | 0,6913 | 0,8844 | 0,8191 | 0,8500 |

AP50-95 por clase en validacion: gun 0,4863; knife 0,6096. No se publican comparativas directas con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Al tratarse de la variante Nano de RF-DETR con entrada de 384 x 384 y un repositorio de 0,3 GB (que incluye tres checkpoints), la huella de memoria en inferencia es reducida; el ONNX FP16 reduce el peso del modelo a la mitad respecto a FP32.
- GPU recomendadas: no disponible. Al ser un modelo Nano de la familia RF-DETR, cabe esperar que sea ejecutable en GPU de consumo (gama RTX y similares) y en CPU; la model card no aporta mediciones de latencia ni throughput.
- Cabe en GPU de consumo: presumiblemente si, dado el tamano Nano y la resolucion de entrada reducida, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: PyTorch con `rfdetr==1.11.2` y `huggingface_hub`; ONNX Runtime mediante el script `inference.py` incluido en el repositorio (con opcion `--fp16`). No se documentan otros runners como vLLM, llama.cpp, Ollama o TGI (no aplicables a un detector de vision).
- Latencia y throughput: no disponible. El demo de 20 segundos procesa un video fotograma a fotograma sin seguimiento ni audio, pero no se informan FPS.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores de armas ni con variantes mayores de RF-DETR. A modo orientativo, se puede situar frente a los modelos base de su propia familia, aunque sin datos de rendimiento propios en esta ficha:

| Modelo | Parametros | Entrada | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Nano (gun & knife) | no disponible | 384 x 384 | gun, knife | Apache-2.0 | Hugging Face, PyTorch y ONNX |
| Roboflow/rf-detr-nano (base) | no disponible | no disponible | deteccion general (COCO, segun la familia) | Apache-2.0 | Hugging Face |
| Otros detectores de armas (no disponibles en la busqueda) | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento superior en imagenes nitidas; las armas pequenas, lejanas o borrosas en grabaciones de CCTV suelen escaparse (recall global del 0,6879 a confianza 0,65).
- Genera falsas alarmas ante objetos cotidianos sostenidos en la mano; se recomienda mantener siempre un humano en el bucle de decision.
- No distingue un arma real de un juguete o de una replica.
- La tabla de calibracion muestra un compromiso claro: bajar el umbral a 0,3 sube el recall a 0,8012 pero la tasa de falsas alarmas se dispara al 51,27 %; en produccion hay que elegir el umbral segun el coste del falso positivo.
- El modelo esta entrenado sobre imagenes con relleno cuadrado; utilizarlo sin el relleno (`ImageOps.pad`) puede degradar las detecciones, y las cajas devueltas estan en coordenadas de la imagen rellenada.
- Uso exclusivamente en ingles para las etiquetas de clase; no hay capacidades de lenguaje natural.
- Licencia Apache-2.0 en codigo y pesos; el video de demostracion y su miniatura se publican bajo CC BY-SA 4.0, con atribucion a los propietarios del metraje (U.S. Army, U.S. Department of Defense y Frank Schulenburg).
- No se detalla la composicion completa ni el numero de imagenes del conjunto de entrenamiento, solo las fuentes (Open Images V7 y 14 datasets de Roboflow Universe declarados CC BY 4.0), lo que dificulta auditar sesgos de dominio.
- El repo tiene 0 descargas y 1 like en el momento de la consulta: es un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thoinguyen/rfdetr-nano-gun-knife
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
- Demo (video): https://huggingface.co/thoinguyen/rfdetr-nano-gun-knife/resolve/main/demo.mp4
- Open Images V7: https://storage.googleapis.com/openimages/web/index.html
- Dangerous Items (Zenodo): https://zenodo.org/records/11582054
- Sohas (GitHub): https://github.com/ari-dasci/OD-WeaponDetection
- Datasets de Roboflow Universe citados:
  - https://universe.roboflow.com/aims2-cctv-dataset/cctv-weapon-detect
  - https://universe.roboflow.com/aims6-surveillance-gsuyc/surveillance-ggc4a
  - https://universe.roboflow.com/armed-robbery-aixzv/armed-robbery
  - https://universe.roboflow.com/armed-robbery-upzb5/armed-robbery-5vndv
  - https://universe.roboflow.com/hamuri/cctv-weapon-detection
  - https://universe.roboflow.com/project10/gun-knife-uv5kw
  - https://universe.roboflow.com/pyone-pyone-khin-0se7k/robbery-detection-gsdo4
  - https://universe.roboflow.com/rajabhat-buriram-university/gun-knife-discj
  - https://universe.roboflow.com/robbery/robbery-activity
  - https://universe.roboflow.com/sami-kuprn/cctv-weapon-yshhr
  - https://universe.roboflow.com/sample-aj0zd/robbery-vkndn
  - https://universe.roboflow.com/university-fnu7p/armed-robbery-detection
  - https://universe.roboflow.com/university-x02zg/robbery-detection-mfdqb
- Metraje del demo: https://commons.wikimedia.org/wiki/File:Trick_Shot_Tuesday-_Cutting_Cards_With_a_Service_Pistol_uRb-MzPF18I.webm ; https://commons.wikimedia.org/wiki/File:Pacific_Update-_Balikatan_25_-_U_S_,_Philippine_Military_Personnel_Host_Shooting_Range_Competition_(962634).webm ; https://commons.wikimedia.org/wiki/File:Schneiden_mit_einem_Gy%C5%ABt%C5%8D.webm
- Licencia CC BY-SA 4.0 del demo: https://creativecommons.org/licenses/by-sa/4.0/
