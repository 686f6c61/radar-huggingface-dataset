# PhucDucAnhNguyen/assistant_env_depth-anything-3

## Resumen

Este repositorio no contiene un modelo entrenado, sino un entorno de ejecución empaquetado para Depth Anything 3, el modelo de estimación de profundidad y geometría monocular desarrollado por ByteDance Seed. Lo publica el usuario PhucDucAnhNguyen como artefacto de reproducibilidad: un archivo `env.tar.gz` de 3,8 GB con las dependencias de Python y CUDA, junto con scripts (`setup.py`, `restore.py`, `smoke.sh`) que clonan el código en los commits estudiados, descargan los pesos originales de los autores y verifican sus sumas SHA-256.

El paquete está orientado a replicar un estudio comparativo entre el modelo métrico de Depth Anything 3 y la variante «nested» no métrica, evaluando escala y longitud focal por imagen y por cámara, con barrido de recortes. Incluye los resultados del estudio en JSON (`data/`), pero no las imágenes ni los puntos LiDAR empleados.

Es relevante ahora porque facilita la reproducción exacta de un pipeline de profundidad en entornos Linux con GPU NVIDIA, evitando la deriva de dependencias entre PyTorch, CUDA y xformers. No obstante, es un artefacto de nicho: su licencia es mixta, no incluye pesos, y requiere descargar modelos y datos de terceros sujetos a sus propias condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (entorno de ejecución para Depth Anything 3; el modelo subyacente es un modelo de profundidad monocular) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Mixta: modelo anidado CC BY-NC 4.0; modelo métrico y código Apache 2.0; librerías CUDA/cuDNN bajo términos de NVIDIA; el repositorio declara `license: other` / `mixed-third-party` |
| Formato de pesos | No incluidos en el repositorio (se descargan desde los enlaces de los autores durante `setup.py`); entorno empaquetado en `env.tar.gz` |

## Arquitectura y entrenamiento

El repositorio no aporta información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de ajuste del modelo Depth Anything 3; únicamente referencia el código oficial en el commit `3d835ec` y un estudio asociado. El material empaquetado consiste en un entorno Python 3.10 con PyTorch 2.6.0 y CUDA 12.4, compilado sobre RHEL 9 para Linux x86_64, más una lista de requisitos (`requirements.txt`), un manifiesto de archivos (`assets.json`, `files/`) y scripts de restauración y prueba de humo.

El flujo de reproducción clona el código en los commits fijados, restaura el entorno virtual, descarga los pesos de los autores y comprueba cada suma de verificación. `restore.py` permite descomprimir el entorno de forma aislada, mientras que `setup.py` automatiza el montaje completo. La limitación documentada es que la ruta absoluta de la carpeta de destino no puede superar los 89 caracteres, y que el entorno excluye `xformers`, `gsplat` y `gradio`, por lo que no hay soporte para Gaussianas 3D ni demo web.

## Capacidades

- Estimación de profundidad monocular y geometría por imagen mediante Depth Anything 3 (a través del código oficial clonado por los scripts).
- Cálculo de escala y longitud focal por imagen y por cámara, con resultados guardados en `data/` en formato JSON.
- Evaluación de acuerdo por rango de distancia y barrido de recortes (crop sweep).
- Prueba de humo (`smoke.sh`) que descarga 12 fotogramas KITTI con LiDAR, ejecuta ambos modelos y compara escala y longitud focal con la ejecución guardada.
- Comparación entre la variante métrica y la variante anidada no métrica del modelo.
- No dispone de generación de texto, razonamiento, código, tool calling ni capacidades de agentes.

## Casos de uso

- Reproducción de resultados de investigación: permite reconstruir exactamente las condiciones del estudio de Depth Anything 3 (commits `3d835ec`, dependencias y pesos verificados) para validar las métricas de escala y longitud focal publicadas en `data/`.
- Integración en pipelines de percepción robótica: el entorno fijado con PyTorch 2.6.0 y CUDA 12.4 evita incompatibilidades de versiones al desplegar el modelo sobre GPUs NVIDIA en sistemas Linux.
- Evaluación de profundidad sobre datos KITTI: el script de humo descarga fotogramas y LiDAR de forma automática, útil para validar el despliegue frente a un conjunto de referencia conocido.
- Auditoría de procedencia de pesos: el manifiesto `assets.json` incluye enlaces de pesos con SHA-256, lo que permite verificar la integridad de los modelos descargados en entornos regulados.
- Calibración de cámaras y estimación de focal: los JSON con escala y focal por imagen y cámara sirven como referencia para experimentos de calibración con modelos de profundidad métricos.
- Docencia y formación: un único comando (`setup.py`) prepara un entorno funcional con prueba de humo, adecuado para laboratorios donde se enseña inferencia de profundidad con Depth Anything 3 en un mínimo de 12 GB de VRAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente documenta métricas propias del estudio (escala y focal por imagen y cámara y barrido de recortes) almacenadas en `data/`, sin tablas comparativas con modelos externos.

## Requisitos de hardware

- GPU NVIDIA obligatoria; el entorno está compilado para CUDA 12.4 sobre Linux x86_64 (RHEL 9).
- La prueba de humo `smoke.sh` requiere una GPU con aproximadamente 12 GB de VRAM.
- No se dispone de estimaciones de VRAM para inferencia del modelo completo ni de cuantizaciones (el repositorio no incluye pesos ni cuantizaciones).
- No se proporcionan GPU recomendadas específicas (A100, H100, RTX 4090) ni datos de latencia o throughput.
- Opciones de despliegue: ejecución directa con PyTorch 2.6.0 desde el entorno restaurado; sin soporte para vLLM, llama.cpp, Ollama, TGI ni interfaz web (gradio excluido).
- Python 3.10 con entorno virtual restaurado a partir de `env.tar.gz` (3,8 GB).
- La ruta absoluta de la carpeta destino está limitada a 89 caracteres.

## Comparativa con modelos similares

| Modelo / artefacto | Tipo | Contenido | Licencia | Pesos incluidos | Requisitos |
|---|---|---|---|---|---|
| Este repositorio (assistant_env_depth-anything-3) | Entorno empaquetado para Depth Anything 3 | Env, scripts, JSON de métricas | Mixta (CC BY-NC 4.0, Apache 2.0, NVIDIA) | No | Linux x86_64, Python 3.10, PyTorch 2.6.0, CUDA 12.4, GPU ~12 GB |
| Depth Anything 3 (repositorio oficial, ByteDance Seed) | Código y pesos del modelo | Código y pesos | Apache 2.0 (modelo métrico) y CC BY-NC 4.0 (variante anidada) | Sí | No disponible |
| Entorno Python + PyTorch sin empaquetar | Dependencias sueltas | Lista de paquetes | Según cada paquete | No | No disponible |

No se dispone de información sobre modelos comparables con datos verificables más allá del propio repositorio oficial de Depth Anything 3; no disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni imágenes de dataset; los pesos se descargan durante `setup.py` y los datos KITTI se obtienen por script.
- La licencia de la variante anidada es CC BY-NC 4.0, por lo que su uso comercial está restringido; el código y el modelo métrico son Apache 2.0, pero las librerías CUDA y cuDNN se rigen por los términos de NVIDIA y no son de código abierto.
- Está restringido a Linux x86_64, Python 3.10, PyTorch 2.6.0 y CUDA 12.4, y requiere GPU NVIDIA; no es portable a macOS, Windows o arm64.
- Se excluyen `xformers`, `gsplat` y `gradio`: no hay Gaussianas 3D ni demo web.
- `run_scale.py` requiere nuScenes mini, que no está incluido en el paquete; los clips KITTI y su LiDAR se descargan mediante script.
- La ruta absoluta del directorio de destino no puede exceder los 89 caracteres.
- No se dispone de información sobre sesgos, tasas de alucinación o cobertura multilingüe, ya que el modelo subyacente es de percepción visual y no de generación de texto.
- No se han documentado requisitos de VRAM para inferencia completa ni rendimiento en latencia o throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_depth-anything-3
- Código oficial de Depth Anything 3: https://github.com/ByteDance-Seed/Depth-Anything-3
- Estudio asociado: https://phucnda.github.io/assistant/papers/depth-anything-3/
