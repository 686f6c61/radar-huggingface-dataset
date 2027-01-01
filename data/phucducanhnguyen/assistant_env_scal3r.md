# PhucDucAnhNguyen/assistant_env_scal3r

## Resumen

`assistant_env_scal3r` no es un modelo de lenguaje ni un conjunto de pesos entrenados: es un **entorno de software empaquetado** (4,4 GB en `env.tar.gz`) que reproduce el entorno de ejecución del proyecto de investigación Scal3R (NVlabs, commit `af4c8e8`) para el estudio publicado en la página personal del autor. Incluye el entorno Python/CUDA, scripts de restauración con verificación de sumas SHA256, clones de código de las dependencias (CUT3R y VGGT-Long) y los artefactos de evaluación del estudio: puntuaciones en JSON y trayectorias de cámara predichas sobre KITTI, además de una simulación de *pose graph*.

Su relevancia es de reproducibilidad: permite reconstruir, con un solo comando (`setup.py`) y un test de humo con GPU (`smoke.sh`), un experimento de estimación de pose y reconstrucción 3D que de otro modo exigiría ensamblar manualmente versiones de PyTorch, CUDA y repositorios de terceros. El paquete **no contiene pesos de Scal3R** (no eran públicos a 31 de diciembre de 2026): los scripts usan los pesos públicos de CUT3R y alimentan el *pose graph* publicado de Scal3R con poses de CUT3R sobre pares de imágenes.

Por tanto, la ficha describe un artefacto de entorno y evaluación, no un modelo desplegable; carece de arquitectura de red, parámetros y ventana de contexto propiamente dichos, y así se indica en cada campo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un entorno de ejecución empaquetado, no una red neuronal. El estudio subyacente usa CUT3R (Transformer de reconstrucción incremental) y un *pose graph* de Scal3R |
| Parametros totales | No disponible (el paquete no contiene pesos de modelo; las cifras corresponden a CUT3R, pesos públicos descargados por el setup) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no aplica a un entorno; no se especifica ventana de secuencia de CUT3R) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | `other` / `mixed-third-party`: cada paquete conserva su propia licencia; las librerías CUDA y cuDNN incluidas en PyTorch están bajo términos propietarios de NVIDIA, no bajo licencia open source |
| Formato de pesos | No contiene pesos de modelo. Contenido: `env.tar.gz` (4,4 GB), `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, `files/`, `data/` (JSON de puntuaciones y trayectorias de cámara sobre KITTI) |

## Arquitectura y entrenamiento

El repositorio no publica ni entrena una red: empaqueta un entorno Linux x86_64 con Python 3.11, PyTorch 2.16.0 con CUDA, construido sobre RHEL 9. El `setup.py` clona el código en los commits estudiados, restaura el entorno, descarga los pesos de los autores y verifica cada suma de comprobación; `smoke.sh` requiere GPU, descarga un clip de KITTI desde el archivo público, ejecuta CUT3R público y el *pose graph* de Scal3R liberado, y compara cada puntuación con la guardada.

Dos detalles técnicos condicionan el rendimiento: el kernel CUDA RoPE de CUT3R **no se compiló**, por lo que se ejecuta la versión PyTorch más lenta; y el setup clona también VGGT-Long, porque el detector de bucles de Scal3R lo importa. El parámetro estudiado (el *pose graph* de Scal3R) se ejecuta con poses de pares de imágenes producidas por CUT3R, no con el modelo Scal3R completo, cuyos pesos no estaban disponibles públicamente en la fecha indicada.

## Capacidades

- Reconstrucción reproducible de un entorno de investigación con verificación de integridad por SHA256.
- Ejecución de estimación de pose y trayectorias de cámara sobre secuencias de KITTI mediante CUT3R público.
- Ejecución del *pose graph* de Scal3R liberado, con detección de bucles dependiente de VGGT-Long.
- Simulación de *pose graph* y comparación automática de puntuaciones frente a resultados de referencia guardados (`smoke.sh`).
- Distribución de artefactos de evaluación: puntuaciones en JSON y trayectorias de cámara predichas sobre KITTI.
- No incluye generación de texto, razonamiento, código, *tool calling*, soporte de agentes, capacidades multilingües ni multimodalidad de lenguaje.

## Casos de uso

- **Reproducción de resultados de investigación en 3D:** un equipo que quiera replicar las puntuaciones de Scal3R en KITTI ejecuta `hf download`, `setup.py` y `smoke.sh` y comparar cada métrica con el JSON guardado, evitando ensamblar a mano versiones de PyTorch, CUDA y repositorios de terceros.
- **Punto de partida para experimentos de odometría visual:** el entorno restaurado permite sustituir el *pose graph* o el extractor de poses (CUT3R, VGGT-Long) y medir el efecto en las trayectorias sobre los clips públicos de KITTI.
- **Integración en CI de un laboratorio:** `setup.py` fija commits y verifica sumas SHA256, de modo que un pipeline de integración puede validar en cada cambio que el entorno sigue produciendo las mismas puntuaciones.
- **Auditoría de artefactos de terceros:** `SHA256SUMS`, `assets.json` y `restore.py` permiten comprobar qué pesos y commits concretos se descargan antes de ejecutar código de investigación en una máquina con GPU.
- **Evaluación de coste de compilación de kernels:** al ejecutarse la versión PyTorch del RoPE de CUT3R en lugar del kernel CUDA, sirve para medir la penalización de latencia que supone no compilar dicho kernel en un entorno controlado.
- **Referencia para trabajos de *pose graph* con detección de bucles:** incluye la simulación de *pose graph* y la dependencia VGGT-Long, útil como banco de pruebas para comparar métodos de cierre de bucle sobre trayectorias de cámara.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye puntuaciones propias en JSON y trayectorias predichas sobre KITTI, pero la model card no reproduce cifras numéricas comparables (ATE, RPE u otras) ni métricas de modelos de lenguaje.

## Requisitos de hardware

- **GPU:** obligatoria para `smoke.sh` (el test de humo ejecuta CUT3R y el *pose graph* sobre un clip de KITTI).
- **VRAM estimada:** no disponible; depende de los pesos de CUT3R descargados por el setup y del tamaño del clip procesado.
- **GPU recomendadas:** no disponible; el entorno se construyó con PyTorch 2.16.0 con CUDA sobre RHEL 9, sin especificar modelos de GPU concretos (A100, H100, RTX 4090 u otros).
- **Cabe en GPU de consumo:** no disponible.
- **Almacenamiento:** 4,4 GB para `env.tar.gz`, más el espacio de los pesos descargados, los clones de código y los datos de KITTI.
- **Requisitos de sistema:** Linux x86_64, Python 3.11, PyTorch 2.16.0 con CUDA. La ruta completa de la carpeta de destino puede tener como máximo 78 caracteres.
- **Opciones de despliegue:** no es un modelo servible; se usa mediante `restore.py` (solo entorno) o `setup.py` + `smoke.sh` (entorno completo con código, pesos y test). No aplica vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles; se sabe que el RoPE de CUT3R se ejecuta en PyTorch en lugar de su kernel CUDA, lo que reduce el rendimiento respecto a la versión compilada.

## Comparativa con modelos similares

No disponible. No hay modelos comparables en la misma categoría (entornos de investigación empaquetados para reconstrucción 3D) descritos en la información proporcionada. Como referencia del componente ejecutado, el paquete usa los pesos públicos de CUT3R y el *pose graph* liberado de Scal3R, pero no se ofrecen datos de parámetros, contexto, rendimiento ni licencia de esos componentes más allá de la mención a que cada paquete conserva su propia licencia.

## Limitaciones y advertencias

- **No es Scal3R:** los pesos entrenados de Scal3R no eran públicos el 31 de diciembre de 2026; los scripts usan CUT3R público y alimentan el *pose graph* liberado con poses de CUT3R de pares de imágenes. Los resultados no equivalen a los de Scal3R completo.
- **Licencia mixta de terceros:** el campo `license` es `other` con nombre `mixed-third-party`; cada paquete mantiene su licencia y las librerías CUDA/cuDNN incluidas en PyTorch están bajo términos propietarios de NVIDIA, no open source. Es obligatorio revisar cada licencia antes de cualquier uso comercial o redistribución.
- **Restricción de ruta:** la ruta completa de la carpeta de instalación no puede superar los 78 caracteres, lo que puede romper despliegues en directorios anidados.
- **Plataforma cerrada:** solo Linux x86_64, Python 3.11 y PyTorch 2.16.0 con CUDA; construido sobre RHEL 9. No hay soporte para macOS, Windows ni ARM.
- **Rendimiento degradado conocido:** el kernel CUDA RoPE de CUT3R no está compilado; se ejecuta la versión PyTorch, más lenta.
- **Dependencias externas en tiempo de instalación:** el setup clona repositorios (CUT3R, VGGT-Long) y descarga pesos y un clip de KITTI desde archivos públicos, por lo que la reproducibilidad depende de la disponibilidad de esas fuentes.
- **Sin datos de idioma ni de sesgos:** al no ser un modelo de lenguaje, no hay evaluación de sesgos, alucinación ni cobertura lingüística; los campos correspondientes figuran como no disponibles.
- **Actividad nula en el repositorio:** 0 descargas y 0 *likes* en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_scal3r
- Código de Scal3R (NVlabs): https://github.com/NVlabs/scal3r
- Estudio Scal3R: https://phucnda.github.io/assistant/papers/scal3r/
