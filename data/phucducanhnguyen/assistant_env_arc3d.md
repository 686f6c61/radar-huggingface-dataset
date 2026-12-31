# PhucDucAnhNguyen/assistant_env_arc3d

## Resumen

`PhucDucAnhNguyen/assistant_env_arc3d` no es un modelo de IA entrenado, sino un entorno empaquetado (repositorio de Hugging Face con la etiqueta `environment`) que reproduce la configuración utilizada en un estudio sobre ARC3D, una herramienta de reconstrucción y anotación 3D. Lo publica el usuario PhucDucAnhNguyen y contiene el entorno de ejecución (`arc3d_env`) congelado en el commit `aa1b402` del repositorio ARC3D, scripts de restauración, comprobación de integridad y resultados de auditoría sobre la escena `scene-0103`.

El paquete resuelve un problema de reproducibilidad: permite reconstruir en una máquina nueva el entorno de software exacto (Linux x86_64, Python 3.11, Blender 5.2.1, NumPy 1.26.4, SciPy 1.14.1, OpenCV 5.1.0) que se usó en el estudio, con verificación de sumas SHA-256 de todos los componentes. Es relevante para investigadores que quieran replicar los resultados geométricos del estudio sin reconstruir manualmente un entorno conda complejo.

No contiene pesos de modelo ni imágenes de dataset: el repositorio ocupa 0,5 GB y su contenido principal es `env.tar.gz` junto con utilidades de instalación y validación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplica (entorno de software empaquetado, no modelo neuronal) |
| Parametros totales | no disponible (no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | `other` con denominación `mixed-third-party`; cada paquete mantiene su propia licencia |
| Formato de pesos | no disponible (el artefacto principal es `env.tar.gz`, 0,5 GB) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni proceso de entrenamiento asociado: el artefacto es un entorno de ejecución empaquetado para ARC3D. El repositorio incluye `env.tar.gz` con el entorno conda congelado, `requirements.txt` con la lista de paquetes, `restore.py` y `SHA256SUMS` para verificar y descomprimir, y `setup.py` con `assets.json` y `files/` para una instalación en un solo comando que clona el código en los commits estudiados, descarga los pesos de los autores de ARC3D, comprueba cada checksum y coloca los scripts propios.

El flujo de validación (`smoke.sh`) descarga nuScenes mini (4,2 GB) y reconstruye la escena `scene-0103`, comparando el hash de geometría y las huellas (footprints) en CPU; con GPU (8 GB libres) ejecuta además tres auditorías y el cálculo de IoU del contorno. El entorno se reconstruyó el 31 de diciembre de 2026 con el comando conda del estudio; no se guardó la lista original de paquetes, por lo que solo NumPy 1.26.4, SciPy 1.14.1 y OpenCV 5.1.0 coinciden con el log del estudio original. Blender no viene en el paquete: `setup.py` lo descarga de blender.org y verifica su SHA-256.

## Capacidades

- Reproducción de un entorno conda completo y congelado para ARC3D (toolkit `arc3d_env`), verificado con sumas SHA-256.
- Instalación guiada en un solo comando: clonado de código en commits concretos, descarga de pesos de los autores y colocación de scripts propios.
- Validación automática (`smoke.sh`) de geometría y footprints sobre `scene-0103` en CPU.
- Auditorías adicionales, cálculo de `support-fit` y IoU de contorno cuando hay GPU con al menos 8 GB libres.
- Resultados de auditoría, footprint, outline y hash de geometría ya precalculados para `scene-0103`.
- Registro exacto de builds conda (`conda_explicit.txt`) para trazabilidad.
- No incluye el agente basado en modelo de lenguaje (requiere cuenta de ChatGPT), ni SAM3 ni SAM3D (pesos con acceso restringido).
- Requiere Linux x86_64, Python 3.11 y Blender 5.2.1; la ruta de destino no puede superar los 80 caracteres.

## Casos de uso

- Replicación de experimentos académicos: un investigador descarga el repositorio, ejecuta `setup.py` y obtiene el mismo entorno conda y los mismos hashes de geometría que en el estudio, lo que permite validar resultados publicados sobre `scene-0103` sin ambigüedad de versiones.
- Auditoría de resultados 3D: los ficheros en `data/` contienen las auditorías y footprints precalculados, útiles para comparar contra nuevas ejecuciones mediante el IoU de contorno que calcula `smoke.sh`.
- Integración en pipelines de CI: el script de humo permite comprobar en CPU que una modificación del código de ARC3D no altera el hash de geometría ni las huellas de la escena de referencia.
- Preparación de entornos para docencia: el empaquetado con `env.tar.gz` y `requirements.txt` evita que cada estudiante resuelva dependencias de Blender, OpenCV y NumPy por su cuenta.
- Diagnóstico de discrepancias de software: al estar congelados los commits de código y las sumas de los pesos, se pueden aislar fallos por versiones de paquetes comparando con `conda_explicit.txt`.
- Punto de partida para extensiones del toolkit ARC3D: `work/arc3d/scripts/run_study.sh` contiene la ejecución completa del estudio y sirve como base para modificar el pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas comparativas de modelos; la única validación reportada es el script `smoke.sh`, que comprueba coincidencia de hash de geometría y footprints (y, con GPU de 8 GB, auditorías y IoU de contorno), pero no se proporcionan valores numéricos en la información disponible.

## Requisitos de hardware

- CPU: suficiente para la parte de CPU de `smoke.sh`; reconstrucción de la escena `scene-0103` en CPU.
- GPU: opcional, con al menos 8 GB de VRAM libres para ejecutar las tres auditorías, `support-fit` y el IoU de contorno.
- Almacenamiento: 0,5 GB para el repositorio, 4,2 GB adicionales para nuScenes mini, más el peso de Blender 5.2.1 descargado por `setup.py`.
- Sistema operativo: Linux x86_64 (compilado sobre RHEL 9), Python 3.11. Windows y macOS no están soportados según la model card.
- Limitaciones de ruta: la ruta absoluta de la carpeta de destino no puede exceder los 80 caracteres.
- Opciones de despliegue: instalación conda gestionada por `setup.py`; para el entorno solo, `restore.py`.
- Latencia y throughput: no disponibles.
- CUDA y cuDNN: las librerías incluidas en PyTorch están bajo los términos de NVIDIA, no bajo licencia open source.

## Comparativa con modelos similares

| Aspecto | assistant_env_arc3d | Repositorio upstream ARC3D | Entornos conda estándar (`environment.yml`) |
|---|---|---|---|
| Tipo | Entorno empaquetado + scripts de verificación | Código fuente y toolkit | Declaración de dependencias sin artefacto binario |
| Contenido principal | `env.tar.gz` de 0,5 GB, `setup.py`, checksums | Código de ARC3D en commit `aa1b402` | Fichero de texto de dependencias |
| Verificación de integridad | SHA-256 de pesos y paquetes | No disponible en la información | No disponible |
| Validación funcional automática | `smoke.sh` con escena de referencia | No disponible en la información | No disponible |
| Licencia | `other` / `mixed-third-party`, cada paquete mantiene la suya | No disponible en la información | Variable por paquete |

No se dispone de datos suficientes para comparar con otros entornos publicados de la misma tarea ARC3D.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, código ni inferencias; la etiqueta `environment` lo clasifica como artefacto de entorno.
- Licencia `other` con `mixed-third-party`: cada dependencia conserva su propia licencia; CUDA y cuDNN dentro de PyTorch se rigen por los términos de NVIDIA, no por una licencia open source. Revisar cada componente antes de un uso comercial.
- El estudio original no guardó su lista de paquetes; el entorno se reconstruyó el 31 de diciembre de 2026, de modo que solo NumPy 1.26.4, SciPy 1.14.1 y OpenCV 5.1.0 garantizan coherencia exacta con el log; el resto de paquetes puede diferir.
- Linux x86_64 y Python 3.11 exclusivamente; Blender 5.2.1 se descarga aparte desde blender.org y se verifica su SHA-256.
- La ruta de destino no puede superar los 80 caracteres, lo que puede provocar fallos en sistemas con rutas largas.
- No incluye el agente basado en lenguaje (requiere cuenta de ChatGPT), ni SAM3 o SAM3D (pesos con acceso restringido), ni sus dos entornos.
- La renderización de vista previa no fue probada según la propia model card.
- nuScenes mini (4,2 GB) se obtiene mediante un enlace público y se rige por las condiciones propias de nuScenes; su uso está sujeto a dichos términos.
- Riesgo de alucinación: no aplica (no hay generación de lenguaje).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_arc3d
- Repositorio ARC3D: https://github.com/nicolasugrinovic/ARC3D
- Publicación del estudio ARC3D: https://phucnda.github.io/assistant/papers/arc3d/
- Blender (descarga gestionada por `setup.py`): https://www.blender.org
