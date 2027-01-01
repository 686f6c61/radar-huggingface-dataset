# PhucDucAnhNguyen/assistant_env_camera-height-doesnt-change

## Resumen

Este repositorio de Hugging Face no contiene un modelo de lenguaje ni pesos de red neuronal: es un entorno de ejecución empaquetado (2,5 GB) para reproducir el estudio "Camera Height Doesn't Change (FUMET)", asociado al repositorio de GitHub `kyotovision-public/fumet` en el commit `5866cf0`. Lo mantiene el usuario PhucDucAnhNguyen y su propósito es permitir que terceros instalen, ejecuten y verifiquen las mediciones publicadas en el estudio sobre estimación de profundidad monocular y altura de cámara.

El paquete incluye un archivo `env.tar.gz` con el entorno completo, listas de requisitos, scripts de restauración (`restore.py`, `setup.py`, `SHA256SUMS`) y un directorio `data/` con mediciones en JSON: puntuaciones KITTI Eigen, ratios de escala de nueve redes, escala por imagen en cuatro clips de KITTI y en nuScenes mini, y datos de altura y cabeceo de cámara obtenidos de LiDAR. No contiene imágenes de conjuntos de datos ni puntos LiDAR, y los pesos de las redes se descargan desde el Google Drive de los autores originales.

Es relevante ahora porque documenta de forma reproducible una crítica técnica concreta: la altura de cámara no cambia en los vídeos empleados por los métodos comparados, lo que afecta a la validez de sus evaluaciones. Aun así, la cuota de Google Drive agotada el 1 de enero de 2027 impide completar la descarga de pesos en el momento de escribir esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un entorno de investigacion para redes de profundidad monocular como Monodepth2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` / `mixed-third-party`; el codigo empaquetado usa la licencia de Monodepth2 (no comercial); los pesos no tienen licencia propia |
| Formato de pesos | no disponible (los pesos se descargan externamente desde Google Drive con verificacion sha256) |

## Arquitectura y entrenamiento

No aplica: el repositorio no define ni entrena un modelo. Contiene un entorno conda/pip reproducible fijado a Linux x86_64, Python 3.10, PyTorch 2.0.1 y CUDA 11.7, junto con scripts que clonan el codigo de los autores en commits concretos, restauran dependencias, descargan los pesos originales y verifican sus sumas SHA-256.

El material de investigacion asociado (FUMET) analiza nueve redes de profundidad monocular y sus ratios de escala, comparando las alturas de cámara reportadas por los autores con las cajas de KITTI y derivando la altura de cámara a partir de LiDAR. Los datos aportados (`data/` en JSON) permiten reproducir esas mediciones sin distribuir las imágenes ni los puntos LiDAR originales, que quedan fuera del paquete por motivos de licencia.

## Capacidades

- Reproduccion de un entorno de investigacion completo: `env.tar.gz`, `requirements.txt`, `restore.py` y `SHA256SUMS`.
- Instalacion automatizada en un solo comando mediante `setup.py` y `assets.json`, que fija commits de codigo, enlaces de pesos con sha256 y scripts propios.
- Prueba de humo (`smoke.sh`) ejecutable en GPU o CPU: verifica funciones de altura de cámara, descarga cinco imágenes de KITTI con LiDAR del archivo público y compara resultados con los valores guardados.
- Conjunto de mediciones JSON: puntuaciones KITTI Eigen y ratios de escala de nueve redes, escala por imagen en cuatro clips de KITTI y nuScenes mini, alturas y cabeceos de cámara alternativos, desplazamientos de imagen y altura de cámara calculada desde LiDAR.
- No incluye generacion de texto, tool calling, razonamiento multi-paso, capacidades multilingues ni vision generativa: el entorno es de evaluacion, no un asistente.

## Casos de uso

- Auditoria de un estudio de profundidad monocular: replicar las puntuaciones KITTI Eigen y los ratios de escala de las nueve redes para comprobar si los resultados publicados se sostienen con los datos del paquete.
- Validacion de hipotesis sobre altura de cámara: usar `data/` para contrastar si la altura de cámara permanece constante en los clips y evaluar el impacto en la estimacion de profundidad.
- Puesta en marcha rapida de un entorno legacy: `setup.py` fija Python 3.10, PyTorch 2.0.1 y CUDA 11.7, evitando conflictos de dependencias al reproducir codigo de 2020-2021.
- Integracion en pipelines de evaluacion: `smoke.sh` sirve como test de regresion en GPU o CPU que descarga una muestra publica de KITTI con LiDAR y compara frente a valores de referencia.
- Analisis de sensibilidad a la pose de cámara: los JSON de alturas, cabeceos y desplazamientos de imagen permiten estudiar la robustez de las redes ante variaciones de la camara sin recomputar todo el dataset.
- Calibracion asistida por LiDAR: los datos de altura de cámara derivada de LiDAR y su comparacion con las cajas de KITTI sirven para validar estimaciones de calibracion en secuencias de conduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paquete incluye mediciones en JSON (puntuaciones KITTI Eigen y ratios de escala de nueve redes), pero no se proporcionan valores numericos en la informacion disponible para incluirlos en una tabla.

## Requisitos de hardware

- Espacio en disco: el entorno ocupa 2,5 GB (`env.tar.gz`), mas el espacio de los pesos descargados externamente y las imagenes de KITTI que descarga `smoke.sh`.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponibles de forma especifica; el entorno requiere CUDA 11.7, lo que implica GPUs NVIDIA compatibles con esa version.
- Uso en GPU consumer: no confirmado; la prueba de humo puede ejecutarse en GPU o en CPU en pocos minutos.
- Opciones de despliegue: entorno conda/pip empaquetado; no se contemplan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles; la prueba de humo tarda "unos minutos" en CPU o GPU segun la model card.
- Restriccion de instalacion: la ruta absoluta de la carpeta de instalacion puede tener como maximo 102 caracteres.

## Comparativa con modelos similares

| Elemento | Este repositorio | Alternativa 1 | Alternativa 2 | Alternativa 3 |
|---|---|---|---|---|
| Tipo | Entorno de investigacion empaquetado (FUMET) | Repositorio `kyotovision-public/fumet` (codigo y scripts de los autores) | Repositorios de Monodepth2 y redes comparadas | no disponible |
| Parametros | no disponible | no disponible | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible | no disponible |
| Rendimiento | Mediciones KITTI Eigen en JSON, sin valores en esta ficha | no disponible | no disponible | no disponible |
| Licencia | `mixed-third-party`; codigo heredado de Monodepth2 (no comercial); pesos sin licencia | no disponible | no disponible | no disponible |
| Disponibilidad | Publico en Hugging Face; pesos en Google Drive de los autores con cuota agotada el 1 de enero de 2027 | Publico en GitHub (commit `5866cf0`) | Publico en GitHub | no disponible |

## Limitaciones y advertencias

- No es un modelo: no tiene pesos propios, parametros ni capacidades generativas; un usuario que busque un modelo de lenguaje no debe emplear este repositorio.
- Restriccion de licencia: el codigo heredado usa la licencia de Monodepth2, que es no comercial; los pesos no tienen licencia propia y cada paquete conserva su licencia.
- CUDA y cuDNN incluidos en PyTorch se rigen por los terminos de NVIDIA, no por una licencia de codigo abierto.
- Dependencia externa fragil: los pesos solo estan en el Google Drive de los autores y el 1 de enero de 2027 rechazaron todas las descargas ("Quota exceeded"); las sumas sha256 estan documentadas, pero la descarga puede fallar hasta que se restablezca la cuota.
- Compatibilidad restringida: solo Linux x86_64, Python 3.10, PyTorch 2.0.1 y CUDA 11.7.
- Limite de ruta: la ruta de instalacion no puede superar 102 caracteres.
- Exclusiones: se omitio el paquete de learning-rate de los requisitos originales (solo necesario para entrenar) y no se distribuyen imagenes, puntos LiDAR ni anotaciones de los conjuntos de datos.
- Sin datos de entrenamiento ni sesgos documentados: al no haber modelo, no aplican analisis de alucinacion o sesgos linguisticos, pero las mediciones de `data/` provienen de KITTI y nuScenes mini, condicionadas por sus escenarios de conduccion y calibracion.

## Enlaces

- Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_camera-height-doesnt-change
- Repositorio de codigo FUMET: https://github.com/kyotovision-public/fumet
- Estudio "Camera Height Doesn't Change (FUMET)": https://phucnda.github.io/assistant/papers/camera-height-doesnt-change/
- Instalacion (INSTALL.md del repositorio de Hugging Face): https://huggingface.co/PhucDucAnhNguyen/assistant_env_camera-height-doesnt-change/blob/main/INSTALL.md
