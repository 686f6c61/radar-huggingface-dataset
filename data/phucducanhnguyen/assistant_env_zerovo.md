# PhucDucAnhNguyen/assistant_env_zerovo

## Resumen

`PhucDucAnhNguyen/assistant_env_zerovo` no es un modelo de lenguaje, sino un entorno Python empaquetado (2,1 GB) para reproducir el estudio ZeroVO (Zero-shot Visual Odometry) del repositorio h2xlab/ZeroVO en el commit `079174d`. El paquete contiene el entorno de ejecución (`env.tar.gz`), la lista de dependencias, scripts de verificación e instalación (`restore.py`, `setup.py`, `SHA256SUMS`) y datos auxiliares (puntuaciones en JSON y trayectorias predichas sobre cuatro clips de KITTI). No incluye pesos de modelo ni imágenes de dataset: los pesos se descargan desde el Google Drive de los autores originales.

El propósito es la reproducibilidad: permite reconstruir el entorno exacto (Python 3.9 del sistema en Linux x86_64, PyTorch 2.0.1 con CUDA 11.7, construido sobre RHEL 9), clonar el código en el commit estudiado, descargar los pesos con verificación de checksum y ejecutar una prueba de humo (`smoke.sh`) que reproduce un resultado guardado sobre CPU en unos 15 minutos con 8 núcleos. Es relevante para investigadores que quieran auditar o extender ZeroVO sin reconstruir manualmente un entorno frágil de dependencias.

Al estar etiquetado como `environment` y no como modelo, las secciones de arquitectura, capacidades y benchmarks de un modelo de lenguaje no aplican; se documentan a continuación los datos disponibles del paquete y se marcan explícitamente como no disponibles los que no figuran en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un entorno Python empaquetado para el estudio ZeroVO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-third-party (cada paquete conserva su propia licencia) |
| Formato de pesos | no incluidos en el repo; los pesos se descargan del Google Drive de los autores de ZeroVO |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| ID en Hugging Face | PhucDucAnhNguyen/assistant_env_zerovo |
| Autor | PhucDucAnhNguyen |
| Tamano del repo | 2,1 GB |
| Fecha de creacion | 2026-12-31 |
| Fecha de actualizacion | 2026-12-31 |
| Descargas | 0 |
| Likes | 0 |
| Pipeline | no disponible |
| Contenido | `env.tar.gz`, `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, `files/`, `data/` |
| Entorno | Linux x86_64, Python 3.9 en `/usr/bin/python3.9`, PyTorch 2.0.1, CUDA 11.7, construido sobre RHEL 9 |
| Commit de referencia | h2xlab/ZeroVO en `079174d` |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene un modelo entrenado ni datos de entrenamiento. Contiene un entorno de ejecución congelado para el código ZeroVO (estimación de odometría visual, según la descripción del estudio enlazado) en un commit concreto. El entorno usa el Python 3.9 del sistema, PyTorch 2.0.1 y CUDA 11.7, y se construyó sobre RHEL 9.

El flujo de reconstrucción es: `hf download` del repositorio, ejecución de `setup.py` (que clona el código en el commit estudiado, restaura el entorno, descarga los pesos de los autores y verifica cada checksum) y ejecución de `smoke.sh` (que descarga los clips de KITTI y los mapas de profundidad estimados de fuentes públicas, reejecuta un resultado guardado en CPU y compara las cifras). La inferencia es solo en CPU en el script `run_clips.py`, que sustituye la capa de correlación exclusiva de CUDA por la misma suma en PyTorch; la capa compilada no se incluye y debe construirse desde el repositorio para usar GPU. No se dispone de información sobre el modelo ZeroVO en sí (arquitectura, parámetros, datos de entrenamiento) en la información proporcionada.

## Capacidades

- Reproducción de un entorno Python 3.9 completo para el código ZeroVO en el commit `079174d`.
- Verificación de integridad mediante `SHA256SUMS` y descarga de pesos con comprobación de checksum.
- Ejecución de una prueba de humo (`smoke.sh`) que descarga clips de KITTI y mapas de profundidad estimados de fuentes públicas.
- Inferencia en CPU mediante `run_clips.py`, con la capa de correlación CUDA reemplazada por una implementación equivalente en PyTorch.
- Datos incluidos: puntuaciones en JSON y trayectorias predichas sobre cuatro clips de KITTI.
- No incluye pesos de modelo ni imágenes de dataset.
- No se dispone de información sobre capacidades de generación de texto, razonamiento, código, visión, tool calling, agentes o multilingüismo, porque el paquete no es un modelo de lenguaje.

## Casos de uso

- Reproducción de resultados de investigación: un investigador descarga el repositorio, ejecuta `setup.py` y `smoke.sh` para validar que obtiene las mismas cifras que los autores sobre los cuatro clips de KITTI, lo que permite auditar el estudio antes de construir sobre él.
- Auditoría de entornos científicos: el paquete fija Python 3.9, PyTorch 2.0.1 y CUDA 11.7 sobre RHEL 9, lo que facilita comparar el entorno exacto usado en el estudio y detectar dependencias no declaradas.
- Integración en pipelines de CI: `setup.py` y `smoke.sh` pueden invocarse en un job de integración continua para comprobar que los cambios en el código de ZeroVO no rompen la inferencia en CPU.
- Desarrollo y depuración en máquinas sin GPU: `run_clips.py` sustituye la capa de correlación CUDA por una suma en PyTorch, lo que permite ejecutar la inferencia en CPU (unos 15 minutos con 8 núcleos) en portátiles o servidores sin acelerador.
- Punto de partida para extensiones de odometría visual: el repositorio aporta los scripts, las características de texto y las trayectorias predichas sobre KITTI, útiles para comparar nuevas variantes del método frente a la línea base del commit `079174d`.
- Archivado a largo plazo de un experimento: al empaquetar el entorno completo (2,1 GB) con checksums y enlaces a los pesos, se reduce el riesgo de que un entorno frágil deje de ser reconstruible cuando cambien las versiones de las dependencias.
- Formación y onboarding: un nuevo miembro del equipo puede poner en marcha el estudio con tres comandos (`hf download`, `setup.py`, `smoke.sh`) en lugar de reconstruir manualmente un entorno de PyTorch 2.0.1 con CUDA 11.7.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paquete incluye puntuaciones en JSON y trayectorias predichas sobre cuatro clips de KITTI, pero no se proporcionan las cifras ni métricas comparativas en la información disponible. El único dato de rendimiento indicado es que la prueba de humo en CPU tarda aproximadamente 15 minutos con 8 núcleos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la inferencia incluida es solo en CPU; la capa CUDA no se incluye y debe compilarse desde el repositorio para usar GPU).
- GPU recomendadas: no disponible. El entorno se construyó con PyTorch 2.0.1 y CUDA 11.7, por lo que cualquier GPU compatible con CUDA 11.7 sería candidata, pero no se especifican modelos concretos.
- Cabe en consumer GPU: no disponible; no se indica.
- Opciones de despliegue: no es un modelo desplegable con vLLM, llama.cpp, Ollama o TGI. El despliegue consiste en restaurar el entorno con `setup.py` y ejecutar `run_clips.py` o `smoke.sh`.
- Latencia y throughput estimados: la prueba de humo en CPU tarda unos 15 minutos con 8 núcleos; no se proporcionan cifras de latencia por clip ni de throughput en GPU.
- Requisitos de sistema: Linux x86_64, Python 3.9 en `/usr/bin/python3.9`, PyTorch 2.0.1, CUDA 11.7, construido sobre RHEL 9. Espacio en disco: al menos 2,1 GB para el repositorio, más el espacio de los pesos descargados y de los clips de KITTI.

## Comparativa con modelos similares

No disponible. Este repositorio no es un modelo de lenguaje ni un modelo de odometría visual en sí, sino un entorno empaquetado para reproducir el estudio ZeroVO. No se dispone de información sobre paquetes comparables de reproducibilidad para otros estudios de odometría visual en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni permite generar texto, código o imágenes. Cualquier expectativa de uso como modelo de lenguaje es incorrecta.
- Restricción de plataforma: solo Linux x86_64 con Python 3.9 en `/usr/bin/python3.9`; el entorno usa el Python del sistema y se construyó sobre RHEL 9.
- Inferencia solo en CPU en el script incluido: `run_clips.py` reemplaza la capa de correlación exclusiva de CUDA por una suma en PyTorch; la capa compilada no se incluye y debe construirse desde el repositorio para usar GPU.
- Dependencia de un Google Drive externo: los pesos están en el Drive de los autores; si la descarga falla, hay que obtener el archivo manualmente y colocarlo en la ruta indicada en `assets.json`.
- Licencias mixtas: cada paquete conserva su propia licencia; los wheels de PyTorch incluyen bibliotecas NVIDIA CUDA y cuDNN bajo los términos de NVIDIA, no bajo una licencia open source. La licencia del repositorio es `other` con nombre `mixed-third-party`, lo que exige revisar cada componente antes de un uso comercial.
- Sin datos de benchmarks ni métricas de rendimiento publicadas en la información disponible; no se puede evaluar la calidad del método ZeroVO a partir de esta ficha.
- Sin información sobre sesgos, alucinación o idiomas, porque no aplica a un entorno de ejecución.
- Repositorio sin descargas ni likes en el momento de la consulta (0 y 0), lo que no permite inferir validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_zerovo
- Repositorio de código ZeroVO: https://github.com/h2xlab/ZeroVO (commit `079174d`)
- Estudio ZeroVO: https://phucnda.github.io/assistant/papers/zerovo/
- Carpeta de pesos de los autores en Google Drive: https://drive.google.com/drive/folders/1ZsBjyYF477nNa0ovFPIM56LgwLn1txay
