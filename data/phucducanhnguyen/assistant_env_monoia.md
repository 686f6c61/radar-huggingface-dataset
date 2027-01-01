# PhucDucAnhNguyen/assistant_env_monoia

## Resumen

`assistant_env_monoia` no es un modelo de lenguaje, sino un **entorno de ejecución empaquetado** para reproducir el proyecto de investigación MonoIA (visión monocular para estimación de distancia) del repositorio `alanzhangcs/MonoIA`, fijado en el commit `9f58467`. Lo publica el usuario de Hugging Face PhucDucAnhNguyen como un paquete de 3,2 GB con el entorno Python compilado (`env.tar.gz`, 3,1 GB), scripts de restauración con verificación SHA256, enlaces a los pesos oficiales de los autores (no incluidos) y los resultados propios del publicador sobre el split de validación de KITTI.

Su relevancia es de **reproducibilidad**: permite reconstruir con un comando (`setup.py`) el entorno Linux x86_64 con Python 3.9, PyTorch 2.4.1 y CUDA 12.1, descargar los pesos y ejecutar una prueba de humo (`smoke.sh`) que corre el modelo a 21 distancias focales sobre las primeras 32 imágenes de validación de KITTI y compara cada distancia con las salidas guardadas. No contiene pesos, ni imágenes, ni etiquetas.

El repositorio incluye además datos derivados: detecciones por distancia focal y regla de embedding (`phase1.npz`, `phase2.npz`), puntuaciones derivadas, análisis de embeddings y un test de recorte (*clip test*). La licencia es mixta (`mixed-third-party`), ya que cada paquete conserva la suya.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (no es un modelo; es un entorno empaquetado para el modelo MonoIA) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | `mixed-third-party` (cada paquete mantiene su propia licencia; las librerías CUDA/cuDNN de PyTorch se rigen por la licencia de NVIDIA) |
| Formato de pesos | no incluido en el repo; `setup.py` descarga los pesos de los autores con verificación sha256 |
| Tamaño del repo | 3,2 GB (`env.tar.gz`: 3,1 GB) |
| Runtime declarado | Linux x86_64, Python 3.9, PyTorch 2.4.1, CUDA 12.1 (compilado sobre RHEL 9) |
| GPUs soportadas por la op de atención deformable | tipos 7.5, 8.0, 8.6 y 8.9 (Blackwell no funciona) |
| Contenido del paquete | `env.tar.gz`, `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, `files/`, `data/` |
| Pipeline de Hugging Face | no disponible |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura del modelo MonoIA, solo el entorno que lo ejecuta. El paquete depende de una operación de *deformable attention* compilada específicamente para GPUs con compute capability 7.5 (Turing), 8.0 (A100), 8.6 (RTX 30xx) y 8.9 (RTX 40xx), lo que indica que el modelo base emplea mecanismos de atención deformable propios de la visión por computador, aunque no se detallan capas, número de parámetros ni tamaño de entrada.

No se publican datos de entrenamiento (tokens, composición del dataset, RLHF/DPO). Lo único documentado sobre datos es el uso del split de validación de KITTI (imágenes y etiquetas no incluidas; se descargan con `fetch_kitti.py` desde el archivo público bajo CC BY-NC-SA 3.0) y los pesos utilizados: `MonoIA_Leaderboard.pth` queda fuera del alcance y solo se emplean los pesos de validación de KITTI.

## Capacidades

- Ejecución reproducible del modelo MonoIA de los autores: el paquete `setup.py` clona el código en los commits estudiados, restaura el entorno, descarga los pesos y verifica cada checksum.
- Inferencia de estimación de distancia monocular a 21 distancias focales distintas sobre imágenes de KITTI valid.
- Prueba de humo automatizada (`smoke.sh`) que requiere GPU: descarga las 32 primeras imágenes de validación de KITTI, ejecuta el modelo a 21 distancias focales y compara cada distancia con la ejecución guardada por el publicador.
- Análisis de resultados: detecciones por distancia focal y regla de embedding (`phase1.npz`, `phase2.npz`), puntuaciones derivadas, análisis de embeddings y test de recorte.
- Evaluación en CPU de IoU mediante `iou_cpu.py`, que ejecuta el mismo código fuente sin el compilador CUDA de numba.
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni visión generativa.

## Casos de uso

- Reproducción de resultados de investigación: un equipo que quiera verificar las cifras del paper de MonoIA puede reconstruir el entorno completo con `setup.py` y comparar las distancias predichas con las ejecuciones guardadas en `data/`, evitando diferencias de versiones de CUDA o PyTorch.
- Auditoría de baseline de visión monocular: el paquete fija el commit `9f58467` y los pesos exactos, lo que permite usar MonoIA como referencia estable frente a nuevos métodos de estimación de distancia.
- Desarrollo de pipelines de evaluación en KITTI: `fetch_kitti.py`, `iou_cpu.py` y los archivos `.npz` permiten calcular métricas sin depender del compilador CUDA de numba, útil en entornos sin GPU.
- Estudio de sensibilidad a la distancia focal: los 21 puntos de evaluación por imagen permiten analizar cómo degrada la predicción al alejarse de la focal de entrenamiento, un análisis poco habitual en literatura de profundidad monocular.
- Integración en un CI con GPU: `smoke.sh` actúa como test de regresión numérica (no solo de ejecución) ante cambios de dependencias o controladores, comparando cada distancia con la referencia.
- Formación de nuevos investigadores: el repositorio empaqueta entorno, scripts, enlaces a pesos y datos derivados, de modo que un estudiante puede partir de un estado funcional en lugar de resolver un conflicto de dependencias de CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- GPU obligatoria para `smoke.sh`; la inferencia del modelo no está cuantificada en la información disponible.
- GPU compatibles con la op de deformable attention compilada: compute capability 7.5, 8.0, 8.6 y 8.9. Esto incluye Turing (T4, RTX 20xx), A100 (8.0) y RTX 30xx/40xx (8.6/8.9); las GPU Blackwell quedan explícitamente excluidas.
- No se indica si cabe en GPU de consumo, aunque el rango de compute capability 8.9 sugiere que las RTX 40xx son compatibles.
- Software: Linux x86_64, Python 3.9, PyTorch 2.4.1, CUDA 12.1, compilado sobre RHEL 9.
- Restricción de rutas: la ruta completa de la carpeta de destino puede tener como máximo 78 caracteres.
- Opciones de despliegue: únicamente ejecución local mediante `setup.py`, `restore.py` y los scripts incluidos; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (son pilas de LLM y no aplican a este paquete).
- Latencia y throughput: no disponibles. Solo se conoce el volumen del test de humo (32 imágenes × 21 distancias focales).

## Comparativa con modelos similares

No disponible. El paquete no es un modelo de lenguaje y la información proporcionada no incluye otros entornos empaquetados comparables del mismo proyecto ni alternativas de estimación de distancia monocular con cifras para contrastar.

## Limitaciones y advertencias

- No contiene pesos ni datos: sin descargar los pesos de los autores y las imágenes de KITTI, el paquete no permite ejecutar nada más allá de restaurar el entorno.
- Solo cubre los pesos de validación de KITTI; los pesos de leaderboard (`MonoIA_Leaderboard.pth`) quedan fuera, por lo que no sirve para reproducir resultados de leaderboard.
- Incompatible con GPU Blackwell: la op de deformable attention está compilada solo para 7.5, 8.0, 8.6 y 8.9.
- El código de AP de los autores requiere el compilador CUDA de numba, ausente en el entorno; hay que usar `iou_cpu.py` como alternativa en CPU, con el coste de tiempo asociado.
- Las imágenes y etiquetas de KITTI no se redistribuyen y su licencia es CC BY-NC-SA 3.0, lo que restringe el uso comercial de los datos descargados.
- Licencia mixta (`mixed-third-party`): cada dependencia mantiene sus términos y las librerías CUDA/cuDNN de PyTorch no son de código abierto, lo que condiciona la redistribución del entorno.
- La ruta de instalación no puede superar los 78 caracteres; rutas más largas rompen el proceso.
- Riesgo de alucinación y sesgos: no aplica como modelo generativo, pero no se documentan sesgos ni precisión del estimador en la información disponible.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2027-01-01, por lo que no hay evidencia de uso o mantenimiento por parte de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_monoia
- Código de MonoIA: https://github.com/alanzhangcs/MonoIA
- Paper de MonoIA: https://phucnda.github.io/assistant/papers/monoia/
- Documentación de instalación: `INSTALL.md` dentro del repositorio de Hugging Face
