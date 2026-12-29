# tysirai/YuNet-FaceDet

## Resumen

YuNet-FaceDet es un modelo de deteccion de rostros publicado por tysirai en Hugging Face bajo el identificador `tysirai/YuNet-FaceDet`. Se trata de una encapsulacion (modelo `hosted`) de los pesos originales de YuNet, el detector facial diminuto de Shiqi Yu (paper en Machine Intelligence Research, 2023), cargados desde el repositorio `opencv/opencv_zoo` en el commit `eb9f4f2d`. El modelo resuelve dos tareas simultaneas: localizacion de rostros con cajas delimitadoras y prediccion de cinco puntos clave faciales.

Su relevancia practica radica en que YuNet es un detector disenado para inferencia de nivel milisegundo en CPU, con un tamano de parametros muy reducido, lo que lo hace idoneo para sistemas embebidos, procesado de video en tiempo real y pipelines que no disponen de GPU. La publicacion de tysirai anade una interfaz tipada (`images`, `boxes`, `landmarks`, `scores`, `valid`) y resultados de evaluacion en la tabla de deteccion facial TysirAI 2026.1 sobre WIDER FACE.

El repositorio ocupa 0,0 GB y el modelo se distribuye como dependencia externa: en lugar de copiar los pesos, el nodo carga el fichero ONNX de `opencv_zoo` y verifica su SHA-256. No se especifican en la informacion disponible la arquitectura interna detallada, el numero exacto de parametros ni la longitud de contexto, ya que no es un modelo de lenguaje sino un detector de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion facial (YuNet) distribuida como grafo `hosted`; detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el fichero original es ONNX |
| Idiomas soportados | no aplica (deteccion de rostros; sin idioma) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento CC-BY-NC-ND-4.0 |
| Formato de pesos | ONNX cargado externamente desde `opencv/opencv_zoo` (commit `eb9f4f2d`) |

## Arquitectura y entrenamiento

YuNet es un detector facial de baja complejidad computacional presentado en el articulo "YuNet: A Tiny Millisecond-level Face Detector" (Wu, Peng y Yu, 2023). El modelo realizado en esta publicacion es un envoltorio de inferencia que expone cuatro salidas tensorizadas: cajas `boxes` con formato `[B, N, 4]` en coordenadas x, y, w, h en pixeles de la imagen de entrada; `landmarks` con forma `[B, N, 5, 2]`; puntuaciones `scores` `[B, N]`; y una mascara booleana `valid` `[B, N]` que indica que detecciones son reales. Las salidas se rellenan al maximo numero de rostros del lote, ordenadas por puntuacion descendente.

El modelo se entreno sobre la particion `train` de `CUHK-CSE/wider_face` (WIDER FACE). La evaluacion del autor sigue la configuracion de `opencv_zoo`: imagen a su tamano original, umbral de puntuacion 0,3 y umbral de NMS 0,45. No se dispone de informacion sobre volumen de datos, composicion exacta del dataset, tecnicas de regularizacion ni procesos de ajuste fino adicionales.

## Capacidades

- Deteccion de rostros en imagenes RGB con salida de cajas delimitadoras en pixeles (x, y, w, h).
- Localizacion de cinco puntos clave faciales (dos ojos, nariz y dos comisuras de la boca) por rostro detectado.
- Puntuacion de confianza por deteccion (`scores`) y mascara de validez (`valid`).
- Procesamiento por lotes de imagenes (`Tensor(B, N, ...)`), con relleno al maximo numero de rostros del lote.
- Inferencia en CPU, segun la ejecucion de ejemplo declarada por el autor con `tysirai 0.1.8` el 2026-12-29.
- Sin soporte de tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: no es un modelo de proposito general.

## Casos de uso

- **Control de acceso y verificacion biométrica**: el modelo localiza el rostro y sus cinco puntos clave, lo que permite alinear la cara antes de pasarla a un sistema de reconocimiento facial; la salida `valid` facilita descartar imagenes sin rostro.
- **Procesado de video en tiempo real en dispositivos sin GPU**: al ejecutarse en CPU, puede integrarse en camaras IP, ordenadores de placa reducida o sistemas embebidos para conteo de personas o segmentacion de escenas.
- **Preprocesado de datasets de vision**: uso como etapa previa para recortar y normalizar rostros en pipelines de etiquetado o de entrenamiento de otros modelos faciales.
- **Aplicaciones de edicion fotografica**: deteccion automatica de caras para aplicar retoques, desenfoques o filtros solo en las regiones faciales identificadas.
- **Moderacion de contenido**: deteccion de la presencia de personas en imagenes subidas por usuarios, combinada con otras etapas de clasificacion.
- **Analitica de afluencia y retail**: conteo de rostros por fotograma en camaras de tienda o de eventos, con el umbral de score configurable (0,3 por defecto) para ajustar sensibilidad.
- **Prototipado rapido con la API `tysirai`**: carga directa mediante `tysirai.load("hf://tysirai/YuNet-FaceDet@v1")` para validar pipelines de deteccion antes de invertir en modelos mayores.

## Benchmarks y rendimiento

Resultados declarados por el autor en la tabla de evaluacion TysirAI (run `3816dc43e196fb84`, dataset `tysirai/WIDER-FACE-Detection`, split `val`, revision `v1`). Los valores **no estan verificados** (`verified: false`):

| Metrica | Valor |
|---|---|
| AP@easy | 88,44 |
| AP@medium | 86,57 |
| AP@hard | 75,04 |

Los mismos valores aparecen como promedio en el dataset `face/wider@v1 average` de la tabla `tysirai/Face-Detection-Leaderboard-results` revision `2026.1`. No se han publicado otros resultados (ni comparativas con otros detectores) en la informacion disponible.

## Requisitos de hardware

- **VRAM**: no disponible de forma explicita; al ser un detector diminuto y poder ejecutarse en CPU, el consumo de memoria es bajo, aunque no se aportan cifras.
- **GPU recomendadas**: no se especifican; el modelo esta pensado para inferencia en CPU.
- **Consumer GPU**: cabe con holgura en cualquier GPU consumer, aunque no se documenta el requisito minimo.
- **Opciones de despliegue**: la libreria `tysirai` (ejemplo oficial con `tysirai.load("hf://tysirai/YuNet-FaceDet@v1")`) o el fichero ONNX original de `opencv/opencv_zoo` mediante OpenCV DNN u otros runtimes ONNX.
- **Latencia y throughput**: no se publican cifras; el paper de YuNet describe inferencia de nivel milisegundo, pero no se aporta medicion en esta ficha.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada para modelos alternativos (por ejemplo, detectores MTCNN, RetinaFace o BlazeFace). La tabla siguiente recoge unicamente los datos disponibles del propio modelo:

| Modelo | Parametros | Contexto | AP@easy WIDER FACE | Licencia |
|---|---|---|---|---|
| tysirai/YuNet-FaceDet | no disponible | no aplica | 88,44 | MIT (pesos) |
| Alternativas (RetinaFace, BlazeFace, MTCNN) | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- **Licencia de datos de entrenamiento**: el dataset WIDER FACE se distribuye como CC-BY-NC-ND-4.0, lo que restringe usos comerciales sobre los datos; los pesos se liberan como MIT, pero conviene revisar la compatibilidad legal en produccion.
- **Pesos no incluidos en el repo**: el modelo depende de `opencv/opencv_zoo` en un commit concreto (`eb9f4f2d`). Cualquier cambio o desaparicion de ese repositorio afecta a la reproducibilidad.
- **Sin verificacion de resultados**: los valores AP del model-index tienen `verified: false` y proceden de la propia tabla del autor; no hay validacion independiente.
- **Sin datos de sesgo ni robustez**: no se documentan sesgos por demografia, iluminacion, oclusion o angulos extremos.
- **Sin informacion sobre cuantizacion ni precision numerica**: no se indica si los pesos ONNX estan en FP32 o FP16 ni el impacto en precision.
- **Contexto limitado a la interfaz declarada**: solo se ofrecen deteccion y cinco landmarks; no hay reconocimiento de identidad, emociones ni atributos faciales.
- **Dependencia de umbrales fijos**: la evaluacion usa score 0,3 y NMS 0,45; en produccion estos umbrales deberan ajustarse segun el caso de uso.

## Enlaces

- [Hugging Face: tysirai/YuNet-FaceDet](https://huggingface.co/tysirai/YuNet-FaceDet)
- [Paper YuNet (Machine Intelligence Research, 2023)](https://github.com/ShiqiYu/libfacedetection.train)
- [Codigo original libfacedetection.train](https://github.com/ShiqiYu/libfacedetection.train)
- [Pesos originales opencv_zoo](https://github.com/opencv/opencv_zoo/tree/eb9f4f2d4b79b58e5513b5d25d5f0243a8357bf4/models/face_detection_yunet)
- [Repositorio de pesos externos en Hugging Face](https://huggingface.co/opencv/opencv_zoo)
- [Dataset WIDER FACE (CUHK-CSE/wider_face)](https://huggingface.co/datasets/CUHK-CSE/wider_face)
- [Resultados de la tabla TysirAI 2026.1](https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1)
- [Ejemplo de imagen de entrada (tysirai/examples)](https://github.com/tysirai/examples/blob/samples-v1/samples/face/portrait.jpg)
