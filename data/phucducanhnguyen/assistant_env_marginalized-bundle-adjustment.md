# PhucDucAnhNguyen/assistant_env_marginalized-bundle-adjustment

## Resumen

El repositorio `PhucDucAnhNguyen/assistant_env_marginalized-bundle-adjustment` no es un modelo de lenguaje, sino un entorno de ejecucion empaquetado (3,5 GB) para reproducir el estudio de Marginalized Bundle Adjustment del proyecto ShngJZ, fijado al commit `d367871`. Incluye el entorno completo (`env.tar.gz`), listas de dependencias, scripts de verificacion de integridad (`SHA256SUMS`), utilidades de instalacion automatica (`setup.py`, `assets.json`, `files/`) y datos de evaluacion propios en `data/` con las puntuaciones (JSON) y, para 98 ejecuciones sobre ventanas cortas de KITTI, las poses estimadas, escalas y desplazamientos de profundidad y longitudes focales a lo largo de los pasos del optimizador.

Su relevancia es de reproducibilidad: empaqueta un stack concreto (Linux x86_64, Python 3.10, PyTorch 2.6.0 con CUDA 12.4, CuPy 13.6, compilado sobre RHEL 9) junto con los commits de codigo, enlaces a pesos con su sha256 y un smoke test con GPU que ejecuta DUSt3R y RoMa sobre 5 fotogramas y los primeros 5.000 pasos del optimizador, comparando la focal y las poses con la ejecucion guardada. No contiene pesos de modelo ni imagenes del conjunto de datos: es un entorno, no un checkpoint.

El ID despliega claramente categoria `environment`, licencia `mixed-third-party` y no declara pipeline ni idiomas. Cualquier evaluacion del modelo subyacente debe hacerse, por tanto, consultando los papers y repositorios referenciados, no este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de entorno de ejecucion; el metodo es Marginalized Bundle Adjustment) |
| Parametros totales | No disponible (no contiene pesos de modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | mixed-third-party (`license: other`, `license_name: mixed-third-party`); cada paquete conserva su propia licencia |
| Formato de pesos | No aplica: el repo contiene `env.tar.gz` (3,5 GB), `requirements.txt`, `restore.py`, `SHA256SUMS`, `setup.py`, `assets.json`, `files/` y `data/` (JSON) |

## Arquitectura y entrenamiento

El repositorio empaqueta un entorno de investigacion, no un modelo entrenado. El metodo estudiado, Marginalized Bundle Adjustment, se corresponde con el repositorio ShngJZ fijado en el commit `d367871` y se evalua con modelos de geometria y correspondencia de terceros: DUSt3R (CC BY-NC-SA 4.0), RoMa, y, en ejecuciones adicionales, MoGe-2, Depth Anything V2, UniDepth, ZoeDepth y MASt3R. No hay informacion en la model card sobre arquitectura de red propia, regimen de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

Lo que si se documenta es el procedimiento de operacion: `setup.py` clona el codigo en los commits estudiados, restaura el entorno, descarga los pesos de los autores y verifica todos los checksums; `smoke.sh` requiere GPU, descarga clips de KITTI del archivo publico y ejecuta DUSt3R y RoMa sobre 5 fotogramas y los primeros 5.000 pasos del optimizador, comparando focal y poses con la ejecucion guardada. Se advierte que la ruta absoluta de la carpeta nueva no puede superar 99 caracteres y que `preprocess_nw.py` y `run_sfm_nw.py` deben usarse en lugar de los loaders originales, que se cuelgan con rutas largas.

## Capacidades

- Despliegue reproducible del entorno completo de Marginalized Bundle Adjustment con verificacion SHA256 de pesos y ficheros.
- Ejecucion de experimentos de ajuste de haces marginalizado sobre ventanas cortas de KITTI: estimacion de poses, escalas y desplazamientos de profundidad y longitud focal por paso del optimizador.
- Comparacion paso a paso de ejecuciones propias y de referencia (focal y poses a un mismo step).
- Evaluacion de metricas de reconstruccion: se incluyen los logs de metricas de los autores para dos escenas de ETH3D.
- Smoke test con GPU que valida la instalacion end-to-end en pocos fotogramas y 5.000 pasos.
- Compatibilidad declarada con 98 ejecuciones registradas en `data/` para ventanas cortas de KITTI.
- No soporta generacion de texto, codigo, razonamiento, tool calling, agentes ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Reproduccion de resultados de investigacion: replicar las cifras del metodo en ventanas cortas de KITTI con un comando y comparar focal y poses frente a las ejecuciones guardadas en `data/`.
- Auditoria de pipelines de reconstruccion 3D: inspeccionar la evolucion de poses, escalas de profundidad y focales a lo largo de los pasos del optimizador para detectar divergencias entre commits o versiones de librerias.
- Entorno base para experimentos de SfM: partir de un stack fijado (PyTorch 2.6.0 + CUDA 12.4 + CuPy 13.6) y sustituir unicamente el modelo de profundidad o correspondencia, reutilizando `make_inputs.py` y los scripts de ejecucion.
- Integracion en CI con GPU: usar `smoke.sh` como test de regresion de 5 fotogramas y 5.000 pasos tras cambios en el codigo o en las dependencias.
- Docencia y talleres: distribuir un entorno preinstalado de 3,5 GB con checksums verificados para que los asistentes ejecuten el metodo sin configurar CUDA, CuPy ni las dependencias del repositorio original.
- Comparativa entre estimadores de profundidad: ejecutar el metodo con MoGe-2, Depth Anything V2, UniDepth o ZoeDepth generando antes los mapas con `make_inputs.py`, y contrastar metricas frente a los logs de ETH3D de los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio si aporta artefactos para comparar: puntuaciones en JSON en `data/` y, para 98 ejecuciones sobre ventanas cortas de KITTI, poses estimadas, escalas y desplazamientos de profundidad y longitudes focales por paso del optimizador, ademas de los logs de metricas de los autores en dos escenas de ETH3D. No hay cifras de MMLU, HumanEval, GSM8K ni equivalentes, por tratarse de un entorno de vision geometrica y no de un LLM.

## Requisitos de hardware

- GPU NVIDIA obligatoria para el optimizador; el smoke test no funciona sin GPU.
- VRAM concreta no disponible en la informacion proporcionada.
- Plataforma: Linux x86_64, Python 3.10, PyTorch 2.6.0 con CUDA 12.4, CuPy 13.6; entorno compilado sobre RHEL 9.
- Almacenamiento: 3,5 GB solo para el entorno empaquetado, mas los clips de KITTI que descarga `smoke.sh`, los pesos de los autores descargados por `setup.py` y, en su caso, los mapas de profundidad generados.
- Restriccion de ruta: la ruta absoluta de la carpeta de trabajo no puede exceder 99 caracteres.
- Opciones de despliegue: `restore.py` para solo el entorno, `setup.py` para el despliegue completo y `smoke.sh` como validacion; no se documenta despliegue mediante vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Aspecto | Este repositorio | Repo Marginalized Bundle Adjustment (ShngJZ) | assistant_env_reposed (PhucDucAnhNguyen) |
|---|---|---|---|
| Tipo | Entorno empaquetado + datos de evaluacion | Codigo de investigacion del metodo | Entorno del mismo autor orientado a generar mapas de profundidad |
| Contenido | `env.tar.gz` (3,5 GB), scripts, checksums, `data/` con 98 ejecuciones | Codigo fijado en el commit `d367871` | Utilidades como `make_inputs.py` |
| Licencia | mixed-third-party (`other`) | Sin archivo de licencia en el repo | No disponible |
| Modelos de terceros | DUSt3R (CC BY-NC-SA 4.0), RoMa, MoGe-2, Depth Anything V2, UniDepth, ZoeDepth, MASt3R | Depende de lo que instale el usuario | No disponible |
| Reproducibilidad | Alta (checksums y smoke test) | Baja sin empaquetado | No disponible |

## Limitaciones y advertencias

- No contiene pesos de modelo ni imagenes del dataset; no puede usarse como checkpoint para inferencia directa.
- El repositorio del metodo no tiene archivo de licencia; para uso comercial hay que clarificarlo con los autores.
- DUSt3R se distribuye bajo CC BY-NC-SA 4.0, que restringe el uso comercial.
- Las librerias CUDA y cuDNN incluidas con PyTorch estan sujetas a los terminos propios de NVIDIA, no a licencias open source.
- Los pesos de ETH3D, UniDepth, ZoeDepth y MASt3R no se incluyen.
- Los mapas de profundidad de MoGe-2 y Depth Anything V2 no se incluyen porque muestran escenas de KITTI; deben generarse con `make_inputs.py` y colocarse en `work/marginalized-bundle-adjustment/data/shared_depth/`.
- Solo Linux x86_64 con NVIDIA; no hay soporte documentado para macOS, Windows ni CPU.
- Los loaders de datos originales se cuelgan con rutas temporales largas: es obligatorio usar `preprocess_nw.py` y `run_sfm_nw.py`.
- La ruta absoluta del directorio de trabajo esta limitada a 99 caracteres, lo que puede invalidar instalaciones en directorios profundos.
- No hay datos de sesgos, alucinacion ni cobertura idiomatica por no tratarse de un modelo de lenguaje.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria publicada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_marginalized-bundle-adjustment
- Codigo de Marginalized Bundle Adjustment (commit `d367871`): https://github.com/ShngJZ/Marginalized-Bundle-Adjustment
- Estudio del metodo: https://phucnda.github.io/assistant/papers/marginalized-bundle-adjustment/
- Entorno relacionado: `assistant_env_reposed` (autor PhucDucAnhNguyen), referenciado para `make_inputs.py`
