# ThyaTechnology/yoloe-26n-open

## Resumen

YOLOE-26n Open es un adaptador experimental de deteccion de objetos zero-shot y segmentacion de instancias con vocabulario abierto, publicado por ThyaTechnology a partir del checkpoint prompt-free de Ultralytics YOLOE-26n. El modelo acepta indicaciones de texto arbitrarias en ingles y devuelve cajas delimitadoras, puntuaciones de clase y coeficientes de mascara, todo en un unico pase de imagen. Thya ha convertido los pesos originales a ONNX para ejecucion en dispositivo (navegador movil mediante ONNX Runtime Web).

La innovacion del adaptador consiste en sustituir el pipeline estandar de text-prompt de Ultralytics por una regresion kernel ridge ajustada sobre los 4.585 pesos de clasificador del checkpoint. Cada etiqueta se embebe con el modelo de texto CLIP ViT-B/32 INT8 de Xenova y las nuevas indicaciones condicionan los clasificadores en tiempo de ejecucion. No se emplearon imagenes de entrenamiento adicionales ni datos de usuario.

Es relevante porque demuestra una via ligera para dotar de vocabulario abierto a detectores YOLOE ya entrenados sin reentrenamiento, con un artefacto ONNX de unos 0,1 GB apto para inferencia en navegador. No obstante, el autor advierte explicitamente de que los resultados difieren del pipeline estandar de Ultralytics y de que las puntuaciones no establecen precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOE-26n prompt-free (detector YOLO con cabeza de segmentacion y condicionamiento por texto via CLIP ViT-B/32) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; maximo 8 etiquetas por prompt) |
| Tipos de cuantizacion | ONNX; el codificador de texto es INT8, el detector no especifica cuantizacion |
| Idiomas soportados | Ingles (el autor recomienda frases cortas en ingles) |
| Licencia | AGPL-3.0 (con aviso MIT para los pesos y merges BPE de CLIP) |
| Formato de pesos | ONNX (`yoloe26n_open.onnx`, `clip_text_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo base es el checkpoint YOLOE-26n prompt-free segmentation de Ultralytics (version 8.4.239), un detector YOLO de una etapa con cabeza de segmentacion de instancias y 32 prototipos de mascara a resolucion 128x128. La entrada es una imagen RGB de 1x3x512x512 normalizada a [0,1] con letterboxing negro. La salida `output0` tiene forma 1x(4+N+32)x5376 (centro XY, ancho, alto, puntuaciones por clase y coeficientes de mascara) y `output1` contiene los 32 prototipos.

El adaptador de Thya embebe las 4.585 etiquetas del checkpoint con el modelo de texto CLIP ViT-B/32 INT8 de Xenova y ajusta una regresion kernel ridge sobre los pesos y sesgos del clasificador de cada cabeza. El kernel es k(s) = s + s^4 sobre similitudes coseno, con regularizacion 0,018. En inferencia, las nuevas indicaciones se codifican con CLIP (hasta ocho etiquetas por pasada, token IDs INT64 con relleno a cero y `text_embeds` de 512 dimensiones normalizados L2) y condicionan los clasificadores en tiempo de ejecucion. No hubo entrenamiento adicional ni uso de imagenes de usuario. El postprocesado recomendado aplica NMS por clase con umbral de puntuacion 0,2 e IoU 0,7, y deshace el relleno de la entrada.

## Capacidades

- Deteccion de objetos zero-shot con vocabulario abierto: cajas delimitadoras a partir de indicaciones de texto arbitrarias en ingles.
- Segmentacion de instancias: devuelve coeficientes de mascara y 32 prototipos de 128x128 para reconstruir mascaras por instancia.
- Condicionamiento dinamico por prompt: hasta ocho etiquetas por inferencia, codificadas con CLIP ViT-B/32 INT8.
- Ejecucion en dispositivo: artefactos ONNX pensados para ONNX Runtime Web en navegador movil (PWA de Thya), con modelo y codificador almacenados en IndexedDB.
- Inferencia en un solo pase de imagen (single-shot) con postprocesado NMS configurable.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades de audio o lenguaje generativo: es un modelo puramente perceptivo de vision.

## Casos de uso

- Deteccion en navegador sin servidor: el modelo y el codificador de texto se ejecutan con ONNX Runtime Web y se almacenan en IndexedDB, lo que permite busqueda visual por texto directamente en un dispositivo movil sin enviar imagenes a la nube.
- Etiquetado asistido de imagenes: generar cajas y mascaras iniciales para clases definidas por el usuario con frases cortas en ingles, que luego un anotador revisa y corrige antes de entrenar un detector supervisado.
- Inventario y conteo en comercio minorista: consultar "bottle", "box" o "shelf" sobre fotos de estanteria para estimar ocupacion o deteccion de huecos, aprovechando la salida de mascaras para separar instancias solapadas.
- Moderacion visual en el borde: filtrar imagenes de usuario en el propio dispositivo buscando categorias definidas por politica (por ejemplo, armas o determinados objetos) antes de subirlas a un backend.
- Robotica y vision embebida de bajo coste: usar el ONNX de 0,1 GB en placas o moviles para localizacion de objetos con prompts configurables por mision, sin reentrenar el detector.
- Analisis de imagenes de trafico o vial: el propio benchmark del autor emplea una foto de calle con la indicacion "blue bus", lo que ilustra el uso para localizar vehiculos u objetos concretos en escenas urbanas.
- Prototipado de busqueda semantica visual: indexar detecciones por etiqueta de texto generada dinamicamente para construir un buscador por descripcion sobre un catalogo de imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una pestana de Benchmark en la PWA de Thya que cronometra cinco pasadas de imagen tras el calentamiento con una foto fija de calle y la frase "blue bus", excluyendo la codificacion del prompt, pero no se proporcionan cifras de latencia ni de precision (mAP).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que el detector ONNX y el codificador CLIP INT8 caben holgadamente en memoria de un dispositivo movil o en GPU de consumo.
- GPU recomendadas: no se especifican; el diseno apunta a ejecucion en dispositivo (navegador movil con ONNX Runtime Web) y es compatible con cualquier GPU consumer para ejecucion nativa con ONNX Runtime.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna, dado el tamano del artefacto; no se dan cifras concretas por modelo.
- Opciones de despliegue: ONNX Runtime Web (navegador, PWA de Thya), ONNX Runtime nativo en CPU/GPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponibles; el autor solo indica que el benchmark de la PWA mide cinco pasadas de imagen tras calentamiento, sin publicar los tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Vocabulario | Licencia | Formato |
|---|---|---|---|---|---|
| YOLOE-26n Open (Thya) | Detector + segmentacion zero-shot | no disponible | Abierto via CLIP ViT-B/32 | AGPL-3.0 | ONNX |
| YOLOE-26n estandar (Ultralytics) | Detector + segmentacion zero-shot | no disponible | Abierto (pipeline text-prompt estandar) | AGPL-3.0 | PyTorch (.pt) |
| Grounding DINO | Detector zero-shot | no disponible | Abierto via texto | Apache-2.0 (variantes) | PyTorch |
| SAM + CLIP | Segmentacion + clasificacion | no disponible | Abierto via texto | Apache-2.0 / MIT | PyTorch / ONNX |

La comparativa se limita a caracteristicas cualitativas porque la informacion disponible no incluye parametros ni metricas de los modelos alternativos. La diferencia principal de la variante de Thya frente al YOLOE estandar es el mecanismo de condicionamiento (regresion kernel ridge sobre pesos de clasificador en lugar del pipeline text-prompt de Ultralytics) y el empaquetado ONNX para navegador.

## Limitaciones y advertencias

- El autor advierte de que es un adaptador experimental y que sus puntuaciones y comportamiento difieren del pipeline estandar de Ultralytics.
- Riesgo de falsos positivos, omisiones y contornos aproximados; las puntuaciones no establecen precision y los ejemplos son solo exploratorios.
- Las indicaciones deben ser frases cortas en ingles; el soporte multilingue no esta disponible.
- Maximo de ocho etiquetas por inferencia, con `text_embeds` normalizados L2 y token IDs INT64 con relleno a cero.
- Licencia AGPL-3.0: impone obligaciones de copyleft que afectan al uso comercial y a la distribucion de obras derivadas; los pesos y merges BPE de CLIP estan cubiertos por un aviso MIT adicional.
- El umbral de puntuacion (0,2) y el de IoU (0,7) son los usados por Thya y pueden requerir ajuste segun el dominio.
- No se han publicado metricas de precision ni de latencia, por lo que no es posible validar su rendimiento en produccion sin evaluacion propia.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; creado y actualizado el mismo dia, lo que indica un artefacto recien publicado y sin validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThyaTechnology/yoloe-26n-open
- Checkpoint original YOLOE-26n prompt-free segmentation: https://github.com/ultralytics/assets/releases/download/v8.4.0/yoloe-26n-seg-pf.pt
- Documentacion de YOLOE en Ultralytics: https://docs.ultralytics.com/models/yoloe/
- Codificador de texto CLIP ViT-B/32 INT8 de Xenova: https://huggingface.co/Xenova/clip-vit-base-patch32/tree/6b7c523703ae26e39be4b03774966f8571c7f523
- Demo PWA movil de Thya: https://demo.thya-technology.com/mobile/
