# PhucDucAnhNguyen/assistant_env_depth-pro-2

## Resumen

Este repositorio no contiene un modelo de pesos, sino un entorno reproducible empaquetado para ejecutar Depth Pro 2 (y también la primera versión de Depth Pro), modelos de estimación de profundidad monocular desarrollados por Apple Machine Learning Research, fijados al commit `aa389cb` del repositorio `apple-aiml-research/ml-depth-pro-2`. El paquete lo publica el usuario PhucDucAnhNguyen y está orientado a reproducir un estudio sobre escala métrica y longitud focal estimadas por el modelo.

El artefacto principal es `env.tar.gz` (3,2 GB), acompañado de scripts de restauración (`restore.py`, `setup.py`, `SHA256SUMS`), un `requirements.txt`, enlaces a los pesos con sus sumas SHA-256 y datos de resultados en JSON (escala y focal por imagen, por cámara, por distancia, barrido de recortes y resultados por clip). No incluye ni pesos ni imágenes de los datasets.

Su relevancia es de tipo infraestructural: permite reconstruir en un solo comando un entorno Linux x86_64 con Python 3.12, PyTorch 2.7.1 y CUDA 12.6, descargar los pesos de los autores, verificar checksums y ejecutar un smoke test con 12 fotogramas de KITTI con LiDAR, comparando Depth Pro 2 (variante H+) y Depth Pro original frente a una ejecución guardada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no aplicable (entorno de ejecucion; el modelo subyacente es Depth Pro 2, estimacion de profundidad monocular) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplicable |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other / mixed-third-party (pesos de Depth Pro 2: Apple Machine Learning Research Model License, solo investigacion no comercial; Depth Pro original: Apple Sample Code License) |
| Formato de pesos | no incluidos en el repo; enlazados por `assets.json` con verificacion SHA-256 |

Datos adicionales del repositorio: tamano de 3,2 GB, IDs `PhucDucAnhNguyen/assistant_env_depth-pro-2`, 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 1 de enero de 2027.

## Arquitectura y entrenamiento

El repositorio empaqueta el codigo de Depth Pro 2 (commit `aa389cb`) y el entorno de ejecucion necesario, no una arquitectura propia. El contenido se organiza en cuatro bloques: `env.tar.gz` con el entorno completo; `requirements.txt` con la lista de paquetes; `restore.py` y `SHA256SUMS` para comprobar, desempaquetar y configurar rutas; y `setup.py`, `assets.json` y `files/` para una instalacion en un solo comando que clona el codigo en los commits estudiados, restaura el entorno, descarga los pesos de los autores, verifica todos los checksums y coloca los scripts del autor del repo.

El directorio `data/` contiene los resultados del estudio en JSON: escala y longitud focal por imagen, por camara, desglosadas por distancia, el barrido de recortes (crop sweep) y todas las imagenes de los clips. No se incluyen imagenes ni puntos LiDAR. El smoke test (`smoke.sh`) descarga 12 fotogramas de KITTI con LiDAR desde el archivo publico, ejecuta Depth Pro 2 en la variante H+ y la primera version de Depth Pro, y compara escala y focal con la ejecucion guardada. No se documenta informacion sobre datos de entrenamiento, número de tokens ni tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Estimacion de profundidad monocular; el modelo subyacente predice profundidad metrica y longitud focal nominal por imagen.
- Inferencia sobre imagenes y fotogramas de video (`video.py` en el conjunto de scripts).
- Evaluacion de escala y longitud focal por camara y por rango de distancia mediante los scripts y resultados incluidos.
- Comparacion entre Depth Pro 2 (H+) y Depth Pro original sobre el mismo conjunto de prueba.
- Ejecucion en GPU NVIDIA con entorno Python y CUDA preconfigurado, sin instalacion manual de dependencias.
- Verificacion de integridad de pesos y entorno mediante sumas SHA-256.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Reproduccion de resultados de investigacion: `setup.py` clona los commits exactos y descarga los pesos con checksums, de modo que un tercero puede replicar el estudio sobre escala y focal sin ambiguedad de versiones.
- Validacion rapida de un modelo de profundidad antes de integrarlo: `smoke.sh` ejecuta una pasada con 12 fotogramas de KITTI con LiDAR y compara contra una referencia guardada, lo que sirve como prueba de regresion en un entorno nuevo.
- Desarrollo de pipelines de percepcion 3D: el entorno incluye PyTorch 2.7.1 con CUDA 12.6 y los scripts de ejecucion del modelo, util como base para prototipar estimacion de profundidad sobre video.
- Analisis de escala metrica en flotas de camaras: los JSON en `data/` incluyen escala y focal por camara y por distancia, utiles para estudiar errores sistematicos segun la distancia al objeto.
- Auditar el comportamiento del modelo con perturbaciones de recorte: el barrido de recortes (`sweep.py` y los datos asociados) permite medir la sensibilidad del modelo al encuadre y al campo de vision.
- Comparativa entre generaciones de modelos: los scripts y datos cubren Depth Pro 2 y Depth Pro original, por lo que el repositorio sirve como banco de pruebas comparativo entre ambos.
- Integracion con nuScenes: `run_scale.py`, `sweep.py` y `video.py` estan preparados para trabajar con nuScenes mini cuando el usuario aporta ese conjunto de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los `data/` del repositorio contienen salidas del estudio (escala, focal, resultados por camara y por distancia, barrido de recortes), pero no se proporcionan numeros concretos en la model card.

## Requisitos de hardware

- GPU: se requiere una GPU NVIDIA; el entorno esta construido sobre CUDA 12.6 y PyTorch 2.7.1.
- VRAM: aproximadamente 10 GB para ejecutar el smoke test, tal y como indica la model card.
- GPU recomendadas: no se enumeran modelos concretos; la model card indica explicitamente que no funciona en B200 ni en chips mas nuevos, y que el entorno se construyo sobre RHEL 9.
- Consumer GPU: no se confirma compatibilidad con GPUs de consumo; la unica restriccion documentada es el rango de 10 GB de VRAM y la exclusion de hardware Blackwell.
- Sistema operativo: Linux x86_64, Python 3.12.
- Despliegue: instalacion mediante `hf download` + `setup.py + smoke.sh`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un repositorio de entorno con modelos de vision).
- Latencia y throughput: no disponibles.
- Restriccion operativa: la ruta completa de la carpeta de destino puede tener como maximo 84 caracteres.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de Depth Pro 2 en la informacion proporcionada para establecer una comparativa con alternativas como Depth Anything (la model card menciona `analyze.py` lee salidas guardadas de Depth Anything 3 para la mascara de cielo y la comparacion, pero no aporta resultados). Se listan unicamente los modelos mencionados en el repositorio:

| Modelo | Tipo | Incluido en el repo | Licencia |
|---|---|---|---|
| Depth Pro 2 (H+) | Modelo de profundidad monocular | No, enlazado | Apple Machine Learning Research Model License (no comercial, investigacion) |
| Depth Pro (original) | Modelo de profundidad monocular | No, enlazado | Apple Sample Code License |
| Depth Anything 3 | Modelo de profundidad | No, solo referenciado en `analyze.py` | no disponible |

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo ni imagenes; solo un entorno y enlaces. Los pesos se descargan desde los enlaces de los autores en `assets.json`.
- Licencia de los pesos de Depth Pro 2: Apple Machine Learning Research Model License, restringida a investigacion no comercial. Depth Pro original usa Apple Sample Code License. El repo se etiqueta como `mixed-third-party` y cada paquete conserva su propia licencia.
- Las bibliotecas CUDA y cuDNN incluidas en PyTorch estan bajo los terminos de NVIDIA, no bajo una licencia open source.
- Plataforma muy restringida: solo Linux x86_64, Python 3.12, PyTorch 2.7.1 con CUDA 12.6; no soporta B200 ni chips mas nuevos.
- `run_scale.py`, `sweep.py` y `video.py` requieren nuScenes mini, que no se incluye; los clips y LiDAR de KITTI se descargan mediante script, por lo que el smoke test necesita acceso a red.
- `analyze.py` depende de salidas previamente guardadas de Depth Anything 3 para la mascara de cielo y la comparacion.
- La ruta de destino no puede superar 84 caracteres, lo que puede fallar en entornos con rutas largas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas ni comportamiento del modelo subyacente en la model card, por lo que no pueden evaluarse desde este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_depth-pro-2
- Repositorio de codigo de Depth Pro 2: https://github.com/apple-aiml-research/ml-depth-pro-2
- Estudio sobre Depth Pro 2: https://phucnda.github.io/assistant/papers/depth-pro-2/
