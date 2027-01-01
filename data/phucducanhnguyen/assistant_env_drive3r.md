# PhucDucAnhNguyen/assistant_env_drive3r

## Resumen

`PhucDucAnhNguyen/assistant_env_drive3r` no es un modelo de lenguaje, sino un entorno empaquetado reproducible para el proyecto de investigación Drive3R (estimación de trayectorias de cámara y vehículo a partir de imágenes de carretera, del laboratorio AutoLab-SAI-SJTU). El repositorio de 2,9 GB contiene el entorno completo (entorno conda-like empaquetado en `env.tar.gz`), la lista de dependencias, scripts de verificación e instalación y los resultados propios del autor sobre cuatro clips del conjunto KITTI.

El paquete está diseñado para reproducir el experimento de Drive3R en un sistema Linux x86_64 con Python 3.10, PyTorch 2.5.1 y CUDA 12.1, fijando los commits exactos del código fuente y descargando los pesos originales mediante enlaces verificados con SHA-256. Su relevancia radica en que elimina la fricción de reconstruir un entorno de investigación complejo y permite validar resultados con un smoke test sobre 40 imágenes de una cámara frontal.

No contiene pesos del modelo ni imágenes del conjunto de datos: únicamente el entorno de ejecución, utilidades de instalación y resultados de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (paquete de entorno de ejecución para Drive3R, no un modelo) |
| Parametros totales | No disponible (los pesos se descargan por separado desde el repositorio de los autores) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `mixed-third-party` (cada paquete mantiene su propia licencia; el código de los autores es CC BY-NC 4.0, no comercial; la página de pesos no declara licencia) |
| Formato de pesos | No incluidos en el repositorio; se descargan dinámicamente mediante `setup.py` con verificación SHA-256 |

## Arquitectura y entrenamiento

Este repositorio no entrena ni distribuye un modelo propio: empaqueta un entorno de ejecución reproducible para Drive3R a partir del commit `76eaaa3` de su repositorio oficial. El contenido incluye `env.tar.gz` (2,9 GB), `requirements.txt`, los scripts `restore.py`, `setup.py`, `smoke.sh`, la lista `SHA256SUMS` y `assets.json` que enumera commits de código, enlaces a los pesos con sus sumas de verificación y scripts propios del autor.

El `setup.py` clona el código en los commits estudiados, restaura el entorno, descarga los pesos originales de los autores, comprueba todos los checksums y coloca los scripts del usuario. El directorio `data/` aporta los resultados del autor sobre cuatro clips de KITTI: trayectorias estimadas de cámara y vehículo, factores métricos, confianza, reinicios y puntuaciones de 140 ejecuciones, sin imágenes, mapas de profundidad ni poses reales.

La plataforma objetivo es Linux x86_64 compilada sobre RHEL 9, con Python 3.10, PyTorch 2.5.1 y CUDA 12.1. El autor indica que se usó una L40S y que la prueba de validación se ejecutó en una RTX A5000; explícitamente no está soportado en GPUs con CUDA más reciente, como la B200.

## Capacidades

- Instalación completa y verificada de un entorno de investigación de visión por computador (Drive3R) con `setup.py` en un solo comando.
- Restauración del entorno virtual/conda empaquetado mediante `restore.py`.
- Validación funcional con `smoke.sh`, que descarga clips de KITTI del archivo público y compara trayectorias y factores métricos con una ejecución guardada por el autor.
- Ejecución de Drive3R sobre 40 imágenes de una cámara frontal (cualquier GPU con 12 GB de VRAM o más).
- Soporte de configuración con dos cámaras: `fetch_right.py` descarga las imágenes KITTI necesarias (123 MB).
- Resultados de referencia precalculados sobre cuatro clips KITTI: 140 ejecuciones con trayectorias, factores métricos, confianza, reinicios y puntuaciones.
- Verificación de integridad de todos los artefactos mediante `SHA256SUMS`.
- Trazabilidad exacta de commits de código y de pesos de los autores mediante `assets.json`.
- Delimitación estricta del sistema objetivo (Linux x86_64, Python 3.10, CUDA 12.1) para garantizar reproducibilidad.

## Casos de uso

- Reproducción de experimentos de estimación de trayectoria visual: el paquete fija código, pesos, entorno y checksums, de modo que cualquier investigador obtiene el mismo resultado que condujo a los números publicados en el estudio de Drive3R, sin ambigüedad de versiones.
- Validación rápida de una GPU antes de un experimento grande: el `smoke.sh` procesa 40 imágenes de una cámara frontal con una GPU de 12 GB y compara la salida con la referencia guardada, lo que permite verificar la instalación en minutos.
- Integración en pipelines de CI para investigación reproducible: los scripts consisten en comandos de consola con código de salida, aptos para jobs que construyan el entorno, comprueben hashes y ejecuten el test de humo en cada cambio de commit.
- Estudio de precisión de estimación de pose cámara-vehículo: los archivos de `data/` contienen trayectorias estimadas, factores métricos, confianza y reinicios de 140 ejecuciones sobre cuatro clips KITTI, útiles para analizar la estabilidad del método y su sensibilidad a configuración.
- Comparación de configuraciones con dos cámaras: `fetch_right.py` descarga las imágenes del archivo público para pruebas estéreo, y el entorno puede compararse frente a la variante de una sola cámara usando las métricas guardadas.
- Base para nuevos trabajos de geometría y SLAM visual: el entorno permite extender Drive3R y evaluar contra los clips KITTI elegidos por el autor, con límites espaciales conocidos (rutas de longitud máxima 72 caracteres).
- Despliegue en máquinas virtuales o clústeres con RHEL 9: el entorno está construido para RHEL 9 y CUDA 12.1, lo que encaja con infraestructura de laboratorio gobernada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor incluye resultados propios sobre cuatro clips KITTI en el directorio `data/` (trayectorias de cámara y vehículo, factores métricos, confianza, reinicios y puntuaciones de 140 ejecuciones), pero no se proporcionan cifras numéricas concretas ni comparaciones con modelos similares en la información accesible.

## Requisitos de hardware

- VRAM mínima: 12 GB según el autor (requisito explícito de `smoke.sh`).
- GPU validadas: RTX A5000 (prueba de humo), L40S (uso principal del autor).
- No soportado: GPUs con CUDA más reciente que 12.1, en particular NVIDIA B200.
- Sistema operativo: Linux x86_64, compilado sobre RHEL 9.
- Entorno de software: Python 3.10, PyTorch 2.5.1, CUDA 12.1.
- Espacio en disco: al menos 2,9 GB del repositorio más los pesos descargados y el espacio del entorno descomprimido; no se indican cuantías exactas.
- Latencia y throughput: no disponibles; existe un `smoke.sh` sobre 40 imágenes de una cámara como referencia funcional, sin cifras de tiempo en la información.
- No se mencionan opciones de despliegue tipo vLLM, llama.cpp u Ollama, porque el paquete no es un modelo de lenguaje.

## Comparativa con modelos similares

No disponible. El paquete no es un modelo de lenguaje y no se han identificado en la información proporcionada entornos o artefactos comparables con los que hacer una tabla cuantitativa fiable.

## Limitaciones y advertencias

- Licencias heterogéneas: el código de los autores es CC BY-NC 4.0 (no comercial) y la página de pesos no declara licencia; las bibliotecas de CUDA y cuDNN incluidas en PyTorch se rigen por la licencia de NVIDIA, no por una licencia de código abierto.
- Restricción de uso comercial: el carácter no comercial de CC BY-NC 4.0 impide usar el código en productos comerciales sin permiso adicional.
- Compatibilidad restringida: Linux x86_64, Python 3.10, PyTorch 2.5.1 y CUDA 12.1; no funciona en GPUs con CUDA más reciente (B200 explícitamente excluida).
- Límite de longitud de ruta: el directorio de instalación completo no puede superar los 72 caracteres.
- No contiene pesos del modelo ni imágenes de KITTI; el smoke test descarga datos del archivo público y los pesos desde enlaces externos, por lo que depende de conectividad y de disponibilidad de dichos recursos.
- La prueba con dos cámaras requiere descargar además 123 MB de imágenes KITTI mediante `fetch_right.py`.
- Riesgo de desalineación si el archivo público de KITTI o los pesos externos cambian: se mitiga con los SHA-256 registrados en `assets.json` y `SHA256SUMS`, pero los enlaces de origen son externos.
- No hay datos de rendimiento numérico (latencia, throughput, precisión cuantitativa) en la información disponible, lo que limita la evaluación sin ejecutar el propio smoke test.
- La model card no describe sesgos ni tasa de alucinación, al no tratarse de un modelo generativo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_drive3r
- Repositorio de Drive3R (commit 76eaaa3): https://github.com/AutoLab-SAI-SJTU/Drive3R
- Estudio Drive3R: https://phucnda.github.io/assistant/papers/drive3r/
- Archivo público de KITTI (uso de `smoke.sh` y `fetch_right.py`): no disponible como enlace directo en la información proporcionada.
