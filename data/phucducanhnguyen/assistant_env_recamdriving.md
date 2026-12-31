# PhucDucAnhNguyen/assistant_env_recamdriving

## Resumen

`assistant_env_recamdriving` es un paquete de entorno reproducible publicado por PhucDucAnhNguyen para el proyecto de investigacion ReCamDriving (repositorio Iron-LYK/ReCamDriving, commit `f4ef01e`). No contiene pesos de modelos ni imagenes o videos de un dataset: es un archivo `env.tar.gz` de 3,2 GB con las dependencias congeladas, scripts de restauracion, comprobaciones de integridad (SHA256), enlaces a los pesos originales de los autores y los resultados de 40 ejecuciones en formato JSON.

El paquete resuelve un problema concreto de reproducibilidad: reconstruir en una maquina nueva el entorno exacto (Linux x86_64, Python 3.10, PyTorch 2.7.1, CUDA 12.6, compilado sobre RHEL 9) en el que se ejecutaron los experimentos, incluyendo commits de codigo, checksums de los pesos descargados y un test de humo que repite uno de los ejemplos del repositorio original (20 pasos) y compara las puntuaciones con las guardadas. La validacion del 31 de diciembre de 2026 sobre una GPU L40S reproduce exactamente las puntuaciones del ejemplo de humo.

Su relevancia radica en que facilita la verificacion independiente de resultados de investigacion en un campo (reconstruccion de escenas de conduccion) donde el codigo y los pesos por separado no garantizan reproducibilidad; el paquete empaqueta las restricciones de version, el estado de los repositorios y las comprobaciones de integridad en un flujo de tres comandos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (entorno de inferencia para el proyecto ReCamDriving; no incluye pesos de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | `other` / `mixed-third-party` (cada paquete conserva su propia licencia) |
| Formato de pesos | no disponible (el paquete enlaza pesos con SHA256; no los contiene) |

Datos adicionales del repositorio:

| Parametro | Valor |
|---|---|
| ID de Hugging Face | `PhucDucAnhNguyen/assistant_env_recamdriving` |
| Tamano del repo | 3,2 GB |
| Contenido principal | `env.tar.gz`, `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, `files/`, `data/` |
| Descargas / likes | 0 / 0 |
| Fecha de creacion | 2026-12-31 |
| Ultima actualizacion | 2026-12-31 |

## Arquitectura y entrenamiento

No aplica: el artefacto no es un modelo de lenguaje ni incluye pesos entrenados. Es un entorno de ejecucion empaquetado para el repositorio ReCamDriving. El contenido de `env.tar.gz` reproduce las versiones fijadas en el `pyproject.toml` del proyecto original (no el `environment.yml` completo) y se usa mediante `PYTHONPATH`; la integracion con GaussianSTORM no esta incluida.

El paquete incluye `data/` con las puntuaciones y ajustes de ejecucion en JSON de 40 ejecuciones, pero sin videos, frames ni latentes. La reconstruccion se realiza con `setup.py`, que clona el codigo en los commits estudiados, restaura el entorno, descarga los pesos de los autores, verifica cada checksum y coloca los scripts del autor del paquete. `smoke.sh` ejecuta un ejemplo del repositorio original durante 20 pasos y compara resultados. La validacion documentada se realizo el 31 de diciembre de 2026 en una GPU L40S con coincidencia exacta de puntuaciones; en otro tipo de GPU pueden aparecer pequenas diferencias.

## Capacidades

- Restauracion automatizada de un entorno Python con versiones fijadas (Python 3.10, PyTorch 2.7.1, CUDA 12.6) sobre Linux x86_64.
- Descarga y verificacion SHA256 de los pesos originales del proyecto ReCamDriving.
- Ejecucion de un test de humo reproducible con 20 pasos de inferencia que compara puntuaciones con las almacenadas.
- Almacenamiento de puntuaciones y configuraciones de 40 ejecuciones en JSON para analisis posterior.
- Incluye scripts de comprobacion (`run_checks.py`, `probe.py`, `sweep_slope.py`, `lead/swap_check.py`) que requieren los videos y latentes originales, no incluidos.
- Solo inferencia: el entorno no esta pensado para reentrenar.
- No soporta tool calling, agentes, vision generativa, audio ni capacidades de modelo fundacional, al no contener pesos.

## Casos de uso

- Replicacion de experimentos academicos: un grupo de investigacion restaura el entorno con `setup.py` y ejecuta `smoke.sh` para comprobar que obtiene las mismas puntuaciones que los autores originales antes de adaptar el codigo a sus propios datos.
- Auditoria de resultados publicados: con `data/` (puntuaciones JSON de 40 ejecuciones) se puede contrastar cifras reportadas con las configuraciones exactas, sin necesitar los videos ni latentes.
- Puesta en marcha rapida en un cluster nuevo: el paquete evita resolver manualmente conflictos de dependencias (PyTorch, CUDA, cuDNN bajo licencia NVIDIA) porque las versiones estan congeladas y evaluadas sobre RHEL 9.
- Integracion en pipelines de CI para investigacion: `SHA256SUMS` y `setup.py` permiten automatizar la verificacion de integridad de codigo y pesos antes de correr experimentos.
- Formacion de nuevos miembros de un equipo: un test de humo de 20 pasos con GPU de 16 GB o mas permite validar que el entorno funciona en una estacion de trabajo antes de lanzar trabajos completos.
- Comparacion entre GPUs: ejecutar `smoke.sh` en L40S, A100 u otra GPU para cuantificar diferencias numericas respecto a las puntuaciones de referencia guardadas.
- Reproduccion parcial de analisis sin datos originales: los scripts de analisis que dependen de videos o latentes estan documentados y fallan con claridad; el paquete indica ejecutar `run_checks.py` primero para detectar su ausencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la validacion del test de humo: coincidencia exacta de puntuaciones con las guardadas en GPU L40S el 31 de diciembre de 2026.

## Requisitos de hardware

- GPU: el test de humo `smoke.sh` requiere una GPU con 16 GB de VRAM o mas; probado en NVIDIA L40S.
- Sistema operativo: Linux x86_64 (compilado sobre RHEL 9).
- Software: Python 3.10, PyTorch 2.7.1 con CUDA 12.6; las librerias CUDA y cuDNN incluidas en PyTorch se rigen por la licencia de NVIDIA, no por una licencia open source.
- Almacenamiento: 3,2 GB para el repositorio de Hugging Face mas el espacio de los pesos descargados por `setup.py` (no se indica el tamano de los pesos) y de los datos de prueba.
- Opciones de despliegue: ejecucion directa con Python y `PYTHONPATH`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no hay pesos de un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Restriccion de ruta: la ruta absoluta de la carpeta de destino debe tener como maximo 83 caracteres.

## Comparativa con modelos similares

| Alternativa | Tipo | Contenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| `assistant_env_recamdriving` | Entorno reproducible | `env.tar.gz`, scripts, puntuaciones JSON; sin pesos | `mixed-third-party` | Hugging Face, 3,2 GB |
| Repositorio Iron-LYK/ReCamDriving | Codigo fuente | Solo codigo en el commit `f4ef01e` | Segun el repositorio original (no disponible) | GitHub |
| `environment.yml` original del proyecto | Especificacion de entorno | Lista de dependencias sin congelar | No disponible | Repositorio del proyecto |
| Imagen Docker generica de PyTorch 2.7.1 + CUDA 12.6 | Entorno base | Solo dependencias base | Licencias de componentes | Docker Hub / NGC (no verificado) |

La comparativa con modelos de IA generativa no es aplicable porque el artefacto no contiene pesos.

## Limitaciones y advertencias

- No contiene pesos de modelo ni imagenes del dataset: no sirve para inferencia por si solo sin ejecutar `setup.py`, que descarga los pesos de terceros.
- Solo inferencia: el entorno no esta preparado para reentrenamiento.
- El entorno usa las fijaciones de `pyproject.toml`, no el `environment.yml` completo; la integracion con GaussianSTORM no esta incluida.
- Los videos y latentes originales no se conservaron, por lo que `probe.py`, `sweep_slope.py` y `lead/swap_check.py` fallaran hasta ejecutar `run_checks.py` y confirmar su disponibilidad.
- La reproducibilidad exacta esta verificada solo en L40S y a fecha de 31 de diciembre de 2026; otros tipos de GPU pueden introducir diferencias numericas.
- Licencia `other` / `mixed-third-party`: cada dependencia mantiene su licencia y las librerias CUDA/cuDNN de PyTorch no son open source; revisar terminos antes de uso comercial.
- Sistema operativo y Python acotados: Linux x86_64 y Python 3.10; no se documenta soporte para Windows o macOS.
- La ruta del directorio de trabajo no puede exceder 83 caracteres, lo que puede romper scripts con rutas anidadas.
- El repositorio presenta 0 descargas y 0 likes y no hay pipeline declarado en Hugging Face.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_recamdriving
- Repositorio ReCamDriving: https://github.com/Iron-LYK/ReCamDriving
- Estudio del proyecto: https://phucnda.github.io/assistant/papers/recamdriving/
