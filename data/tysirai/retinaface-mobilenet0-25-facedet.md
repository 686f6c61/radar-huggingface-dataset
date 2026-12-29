# tysirai/RetinaFace-MobileNet0.25-FaceDet

## Resumen

RetinaFace-MobileNet0.25-FaceDet es un modelo de deteccion de rostros de una sola etapa publicado por TysirAI en Hugging Face. Combina la arquitectura RetinaFace (arXiv:1905.00641) con un backbone MobileNet de factor de ancho 0.25, lo que reduce drasticamente el coste computacional frente a variantes con ResNet. Su funcion es localizar caras en imagenes devolviendo cajas delimitadoras (formato x, y, w, h en pixeles), cinco puntos faciales (landmarks) y una puntuacion de confianza por deteccion.

El modelo se distribuye como nodo "hosted" dentro de la libreria `tysirai` (version 0.1.8): no almacena los pesos en el repositorio, sino que descarga en tiempo de carga un ONNX alojado en `tysirai/RetinaFace-MobileNet0.25-ONNX` (commit `4c01b575...`) y verifica su SHA-256. Es relevante porque ofrece deteccion facial documentada con metricas en WIDER FACE (AP@easy 90.75, AP@medium 88.17, AP@hard 73.69) y unos requisitos de recursos muy bajos, adecuados para CPU.

Las coordenadas de salida se rellenan al maximo numero de caras del lote, ordenadas por puntuacion y acompanadas de una mascara booleana `valid`. Los idiomas soportados no estan disponibles (es un modelo de vision sin interfaz de texto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RetinaFace con backbone MobileNet (factor de ancho 0.25), deteccion de una etapa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos originales en ONNX) |
| Idiomas soportados | no disponible (entrada de imagen, sin idioma) |
| Licencia | MIT en pesos; Apache-2.0 en codigo; CC-BY-NC-ND-4.0 en datos de entrenamiento |
| Formato de pesos | safetensors en el repo del nodo; grafo externo ONNX descargado de `tysirai/RetinaFace-MobileNet0.25-ONNX` |
| Tarea (pipeline) | object-detection (face/detection) |
| Entrada | `images` (imagen RGB) |
| Salidas | `boxes` (B, N, 4), `landmarks` (B, N, 5, 2), `scores` (B, N), `valid` (B, N) bool |
| Umbrales por defecto | score 0.02, NMS 0.4, maximo 750 caras |
| Tamano del repo | 0.0 GB (pesos externos) |
| Descargas | 1413 |

## Arquitectura y entrenamiento

RetinaFace es un detector facial de una etapa con deteccion densa sobre piramides de caracteristicas. En esta variante el backbone es MobileNet 0.25, orientado a inferencia ligera; RETINAFACE anade cabezas especificas para regresion de cajas, puntuacion de rostro y regresion de cinco landmarks por cara. El grafo implementado proviene del release UniFace (`github.com/yakhyo/uniface`) y se distribuye como ONNX verificado por SHA-256.

El entrenamiento se realizo sobre el split de entrenamiento de `CUHK-CSE/wider_face` (WIDER FACE), un dataset de deteccion facial en escenas naturales con licencia CC-BY-NC-ND-4.0 segun su tarjeta. No se dispone de detalles adicionales sobre numero de tokens/pasos, composicion exacta del dataset ni uso de tecnicas como RLHF o DPO (no disponibles para un modelo de deteccion). El paper de referencia es Deng, Guo, Zhou, Yu, Kotsia y Zafeiriou (2019).

Nota tecnica sobre el nodo `tysirai`: las salidas se rellenan al mayor numero de caras del lote, se ordenan por puntuacion y se acompanan de la mascara `valid`. Las cajas se expresan como x, y, w, h en pixeles de la imagen de entrada. El nodo incluye un conjunto de fidelidad (`fidelity`) con tolerancias atol/rtol (boxes 0.05/0; landmarks 0.05/0; scores 0.001/0; valid 0/0) frente al modelo de referencia ejecutado en CPU.

## Capacidades

- Deteccion de rostros en imagenes con salida de cajas delimitadoras (x, y, w, h en pixeles).
- Localizacion de cinco puntos faciales (landmarks: ojos, nariz y comisuras de la boca) por cara.
- Puntuacion de confianza por deteccion y filtrado por NMS (0.4) y umbral de score (0.02).
- Procesamiento por lotes con relleno (`padding`) y mascara `valid` para manejar distinto numero de caras por imagen.
- Maximo configurable de 750 caras por imagen.
- Ejecucion en CPU con la libreria `tysirai` (ejemplo reproducido en CPU con version 0.1.8).
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).

## Casos de uso

- Moderacion de imagenes en plataformas UGC: el detector permite contar y localizar caras para aplicar politicas de contenido (por ejemplo, exigir incrustado de caras o marcar imagenes con personas). Su bajo coste permite ejecutarlo en CPU dentro del pipeline de subida.
- Anonimizacion automatica (blurring) en aplicaciones de privacidad: a partir de `boxes` se difumina o pixela cada region facial antes de almacenar o publicar la imagen; los landmarks permiten validar que la deteccion corresponde a una cara real.
- Control de acceso ligero y verificacion de presencia: en camaras o kioscos de baja carga se ejecuta en CPU para confirmar que hay una cara en el encuadre y obtener los landmarks para alinear antes de un reconocimiento posterior.
- Deteccion previa en pipelines de reconocimiento facial: actua como etapa de criba (proposal) que recorta y alinea caras usando los cinco puntos, reduciendo el trabajo del modelo de identificacion.
- Analisis de aforo y ocupacion en locales: contando `valid`/`scores` superiores a umbral en fotogramas muestreados se estima el numero de personas presentes en una escena sin necesitar GPU.
- Recorte y centrado automatico de retratos para avatares o perfiles: los landmarks permiten recortar una region centrada en la cara con margenes consistentes, util en procesos batch de generacion de miniaturas.
- Indexado de archivos multimedia por deteccion de caras: procesar un archivo de fotos para etiquetar automaticamente las que contienen rostros y almacenar las cajas junto con los metadatos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model-index (no verificados), evaluados sobre WIDER FACE val (`tysirai/WIDER-FACE-Detection`, revision v1; fuente: TysirAI face-detection board 2026.1, run `a0afaff5797c736b`).

| Metrica | Valor |
|---|---|
| AP@easy | 90.75 |
| AP@medium | 88.17 |
| AP@hard | 73.69 |

La misma ejecucion aparece reportada tambien en `face/wider@v1 average` (tysirai/Face-Detection-Leaderboard-results, revision 2026.1) con los mismos valores (90.75 / 88.17 / 73.69). No se han publicado en la informacion disponible resultados comparativos adicionales frente a otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el backbone MobileNet 0.25 y el ejemplo ejecutado en CPU, el consumo debe situarse en el rango de decenas de MB a unos pocos cientos de MB, pero no hay cifra oficial.
- GPU recomendadas: no disponibles especificamente; el modelo esta pensado para ejecucion en CPU (el ejemplo reproducible usa CPU).
- Cabe en GPU consumer: si, dado el backbone MobileNet 0.25, aunque no hay datos oficiales de memoria.
- Opciones de despliegue: libreria `tysirai` (con carga via `hf://...@v1`), y el grafo subyacente es ONNX (`tysirai/RetinaFace-MobileNet0.25-ONNX`), por lo que puede ejecutarse con runtimes ONNX Runtime si se descarga directamente. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de caras).
- Latencia y throughput: no disponibles en la informacion proporcionada; el ejemplo de la model card se ejecuto en CPU con `tysirai 0.1.8` el 2026-12-29, sin medir tiempos.
- Configuracion por defecto: imagen a su tamano original, score 0.02, NMS 0.4, maximo 750 caras.

## Comparativa con modelos similares

| Modelo | Backbone | Tarea | Contexto/tamano | Licencia | Disponibilidad | Rendimiento WIDER FACE |
|---|---|---|---|---|---|---|
| tysirai/RetinaFace-MobileNet0.25-FaceDet | MobileNet 0.25 | Deteccion de caras + landmarks | no disponible (repo 0.0 GB, pesos externos) | Pesos MIT / Codigo Apache-2.0 / Datos CC-BY-NC-ND-4.0 | Hugging Face (nodo `tysirai` + ONNX) | AP@easy 90.75, AP@medium 88.17, AP@hard 73.69 |
| RetinaFace-MobileNet0.25-ONNX (original) | MobileNet 0.25 | Deteccion de caras + landmarks | no disponible | MIT | Hugging Face (`tysirai/RetinaFace-MobileNet0.25-ONNX`) | Mismo grafo subyacente; no se reportan metricas propias |
| Otras variantes RetinaFace (ResNet u otros backbones) | no disponible | Deteccion de caras | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa disponible en la informacion es con el propio ONNX de origen, del que este modelo reutiliza el grafo sin cambios. No se dispone de datos de otros detectores faciales (YOLO-face, SCRFD, MTCNN, etc.) en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia de datos restrictiva: el entrenamiento usa WIDER FACE con licencia CC-BY-NC-ND-4.0, lo que puede imponer restricciones para uso comercial aunque los pesos se publiquen como MIT. Revisar antes de un despliegue en produccion.
- Pesos externos: el repositorio no contiene los pesos; el nodo descarga el ONNX de `tysirai/RetinaFace-MobileNet0.25-ONNX` en un commit concreto y lo verifica con SHA-256. Cambios de commit o indisponibilidad del repo externo afectan a la reproducibilidad.
- Sesgos: no se documentan en la informacion disponible. Al entrenarse en WIDER FACE, el rendimiento en dominio (AP@hard 73.69) cae frente a escenas faciles (AP@easy 90.75), lo que sugiere peor comportamiento en caras pequenas, ocluidas o con iluminacion adversa.
- Riesgo de falsos positivos y detecciones espurias: el umbral por defecto de score es muy bajo (0.02), por lo que el nodo puede devolver varias detecciones de baja confianza (en el ejemplo de la model card aparecen tres con score <= 0.038). Conviene aplicar un filtro por `scores` y usar la mascara `valid`.
- Salida con relleno: las salidas se rellenan al maximo numero de caras del lote; es obligatorio consultar `valid` para no tratar entradas vacias como detecciones reales.
- Sin idiomas ni texto: las filas de idiomas y contexto no aplican a este modelo; la informacion las marca como no disponibles.
- Metricas no verificadas: los valores de WIDER FACE aparecen con `verified: false` en la model-index; son declarados por el autor.
- Sin datos de rendimiento: no hay cifras oficiales de latencia, throughput ni VRAM; no debe asumirse comportamiento de produccion sin medicion propia.
- Formato de cajas: x, y, w, h en pixeles de la imagen de entrada; integraciones que esperen x1, y1, x2, y2 deben convertir la salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/RetinaFace-MobileNet0.25-FaceDet
- ONNX de origen (pesos externos): https://huggingface.co/tysirai/RetinaFace-MobileNet0.25-ONNX
- Repositorio de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Face-Detection-Leaderboard-results/tree/2026.1
- Paper RetinaFace: https://arxiv.org/abs/1905.00641
- Dataset WIDER FACE: https://huggingface.co/datasets/CUHK-CSE/wider_face
- Codigo de referencia (UniFace): https://github.com/yakhyo/uniface
- Ejemplo de imagen y licencia: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
