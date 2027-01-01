# PhucDucAnhNguyen/assistant_env_gravity-averaging

## Resumen

Este repositorio de Hugging Face no contiene un modelo de lenguaje, sino un entorno de software empaquetado para reproducir el metodo de calibracion global conjunta de camaras y refinamiento de la gravedad descrito en el trabajo "Joint Global Camera Calibration and Gravity Refinement" (repositorio de referencia `DaniilSinitsyn/gravity_averaging`, commit `be7c2dd`). Lo publica el usuario PhucDucAnhNguyen como artefacto de investigacion reproducible, con todos los scripts, dependencias, compilados y datos auxiliares necesarios para ejecutar el pipeline en Linux x86_64 con Python 3.12.

El paquete ocupa 1,2 GB e incluye el tarball del entorno (`env.tar.gz`), un `requirements.txt`, scripts de restauracion y verificacion (`restore.py`, `setup.py`, `SHA256SUMS`), binarios compilados (COLMAP 4.2.1, un modulo del autor y un binding propio en `env/ga_build`), y datos auxiliares (puntuaciones en JSON, salidas de GeoCalib sobre cuatro clips, poses de pares y de gravedad en npz y correspondencias de puntos clave para el smoke test). Explicita que no contiene pesos de modelo ni imagenes de datasets.

Es relevante ahora porque facilita la verificacion independiente de resultados de calibracion de camaras y estimacion de gravedad a partir de secuencias de video, un problema clasico en reconstruccion 3D y odometria visual. Al no ser un modelo de IA generativa, los apartados habituales de arquitectura, parametros, contexto y benchmarks no aplican y se documentan como "no disponible" indicando la naturaleza del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un entorno de software empaquetado para un metodo de calibracion de camaras y gravedad) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica |
| Tipos de cuantizacion | no aplica |
| Idiomas soportados | no disponibles |
| Licencia | mixed-third-party (licencia `other`, etiqueta `license:other`; cada paquete conserva su propia licencia) |
| Formato de pesos | no aplica (sin pesos de modelo; incluye `env.tar.gz`, scripts Python, binarios y archivos JSON/npz) |

## Arquitectura y entrenamiento

El repositorio no define una arquitectura neuronal; empaqueta un pipeline geometrico de vision por computador. El nucleo es el codigo del metodo de calibracion global de camaras y refinamiento de gravedad en el commit `be7c2dd` del repositorio `gravity_averaging`, junto con el proyecto GeoCalib (fijado al commit `1dedb29f94fc`, no instalado como paquete PyPI) y COLMAP 4.2.1 compilado en `env/ga_build`.

El entorno esta construido para RHEL 9 y Linux x86_64 con Python 3.12 y una build CPU-only de PyTorch 2.7.1. Los binarios compilados requieren `LD_LIBRARY_PATH=env/lib`, que fija `env.sh`; `scripts/build.sh` documenta el procedimiento de compilacion. El flujo de preparacion (`prep.sh`, `match.sh`) genera desde las secuencias los ficheros de matching necesarios para las ejecuciones completas, que no se incluyen en el paquete.

## Capacidades

- Reconstruccion del entorno completo mediante un unico comando (`setup.py` clona el codigo en los commits fijados, restaura el entorno, descarga pesos de los autores y verifica checksums SHA-256).
- Verificacion por smoke test sin GPU (`smoke.sh`): requiere CPU de 8 nucleos y unos 9 minutos mas las descargas; descarga cuatro clips cortos de KITTI con sus ficheros GPS/IMU, reejecuta el metodo sobre correspondencias guardadas de dos clips, GeoCalib sobre 8 imagenes y COLMAP con el programa de los autores sobre 20 fotogramas, y compara con los numeros guardados.
- Restauracion solo del entorno mediante `restore.py`.
- Ejecucion del pipeline de calibracion global de camaras y refinamiento de la gravedad sobre secuencias de conduccion del dataset KITTI.
- Evaluacion con GeoCalib sobre imagenes individuales y reconstruccion con COLMAP sobre los fotogramas.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Reproduccion de resultados de investigacion: permite un tercero restaurar el entorno exacto (commits, pesos y versiones fijadas) y verificar los numeros del trabajo de calibracion de camaras y gravedad sin montar manualmente las dependencias, gracias a los checksums y al smoke test.
- Validacion en CI sin GPU: `smoke.sh` puede ejecutarse en un runner con 8 nucleos CPU para detectar regresiones en el pipeline (KITTI, GeoCalib, COLMAP) en unos 9 minutos, sin requerir acelerador grafico.
- Preparacion de un entorno de desarrollo para reconstruccion 3D: el paquete resuelve las dependencias nativas (COLMAP 4.2.1, GeoCalib, bindings propios) en una maquina Linux x86_64 con RHEL 9, eliminando la compilacion manual.
- Evaluacion de algoritmos de estimacion de gravedad y calibracion a partir de video: los datos guardados (puntuaciones JSON, poses de pares y gravedad en npz, correspondencias de puntos clave de dos clips) sirven como baseline para comparar implementaciones propias.
- Benchmarking con datos reales de conduccion: los cuatro clips de KITTI con ficheros GPS/IMU permiten medir calibracion y gravedad en un dominio de conduccion concreto antes de escalar a secuencias completas.
- Auditoria de reproducibilidad en publicaciones: la inclusion de `SHA256SUMS`, `assets.json` con enlaces de pesos y sus hashes, y de los commits exactos facilita el archivo de evidencia para revisiones por pares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio guarda puntuaciones JSON del metodo, salidas de GeoCalib sobre cuatro clips y poses de gravedad y de pares en formato npz, pero no se proporcionan cifras concretas en la informacion disponible para presentar una tabla comparativa.

## Requisitos de hardware

- Inferencia: no aplica (no hay modelo). El entorno es CPU-only con PyTorch 2.7.1 (build CPU).
- CPU minima para el smoke test: 8 nucleos, unos 9 minutos de ejecucion mas el tiempo de descarga.
- Sistema operativo: Linux x86_64, Python 3.12, construido sobre RHEL 9.
- GPU: no requerida por el entorno empaquetado; los binarios en `env/ga_build` necesitan `LD_LIBRARY_PATH=env/lib`.
- Espacio en disco: el repositorio ocupa 1,2 GB; el directorio destino debe tener una ruta de como maximo 85 caracteres.
- Despliegue: restauracion via `hf download` y `setup.py` (o `restore.py` solo para el entorno). No aplica vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la unica referencia temporal es la duracion aproximada del smoke test.

## Comparativa con modelos similares

No disponible. No es un modelo de lenguaje y no se identifican en la informacion proporcionada artefactos comparables de la misma categoria.

## Limitaciones y advertencias

- No contiene pesos de modelo ni imagenes de datasets; es unicamente un entorno de software y scripts auxiliares.
- Restriccion de plataforma: solo Linux x86_64 y Python 3.12; sin soporte documentado para Windows, macOS u otras versiones de Python.
- La ruta completa del directorio destino debe tener como maximo 85 caracteres.
- Las ejecuciones completas requieren bases de datos de correspondencias generadas por `prep.sh` y `match.sh`, que no estan incluidas.
- El matching de COLMAP con varios hilos puede alterar el resultado sobre 20 fotogramas entre un 1 % y un 2 %.
- Licencia `mixed-third-party`: cada dependencia conserva su licencia; las bibliotecas CUDA y cuDNN incluidas con PyTorch se rigen por los terminos de NVIDIA, no por una licencia de codigo abierto. Debe revisarse antes de cualquier uso comercial.
- El entorno enlaza pesos de terceros descargados en la restauracion; las condiciones de uso de esos pesos dependen de sus autores originales.
- No se declaran idiomas soportados ni se documentan sesgos o riesgo de alucinacion, al no existir componente generativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_gravity-averaging
- Repositorio de codigo del metodo: https://github.com/DaniilSinitsyn/gravity_averaging
- Estudio asociado: https://phucnda.github.io/assistant/papers/gravity-averaging/
