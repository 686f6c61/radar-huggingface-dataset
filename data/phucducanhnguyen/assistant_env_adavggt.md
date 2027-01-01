# PhucDucAnhNguyen/assistant_env_adavggt

## Resumen
`assistant_env_adavggt` es un entorno empaquetado publicado por el usuario PhucDucAnhNguyen para reproducir el flujo de trabajo de AdaVGGT, un proyecto de estimacion de poses y parametros intrinsecos a partir de secuencias de imagenes basado en VGGT. El repositorio no contiene pesos de modelo ni imagenes de datasets: incluye un archivo `env.tar.gz` de 3,6 GB, scripts de restauracion y configuracion, enlaces a pesos externos con comprobacion SHA256, y datos de resultados del estudio en formato JSON.

Es relevante porque facilita la reproducibilidad de un estudio tecnico concreto: fija commits del codigo, entornos de Python y CUDA, y ofrece scripts de humo que comparan perdidas y poses frente a ejecuciones guardadas. El entorno esta pensado para Linux x86_64 con Python 3.10 y PyTorch 2.8.0 sobre CUDA 12.6, y se ha probado en una unica GPU NVIDIA L40S de 48 GB.

No se trata de un modelo de lenguaje ni de un checkpoint entrenable, sino de un paquete de investigacion con dependencias de terceros sujetas a licencias no comerciales en algunos componentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de entorno para AdaVGGT/VGGT; no es un modelo en si) |
| Parametros totales | no disponible (los pesos VGGT-1B referenciados son externos; el paquete no los incluye) |
| Parametros activos | no aplica |
| Longitud de contexto | no aplica (se mencionan ventanas de 60 fotogramas en la prueba; no es una ventana de contexto de LLM) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | mixed-third-party (`license: other`) |
| Formato de pesos | no aplica (el paquete distribuye `env.tar.gz`, scripts y JSON; pesos externos con enlaces y SHA256) |

## Arquitectura y entrenamiento
El repositorio no define una arquitectura propia. Es un entorno empaquetado para AdaVGGT en el commit `74cef2d`, que depende de VGGT y de otros componentes. La descripcion del autor indica que no incluye pesos ni imagenes de datasets; en su lugar aporta un archivo de entorno de 3,6 GB (`env.tar.gz`), una lista de paquetes (`requirements.txt`), scripts de restauracion y comprobacion (`restore.py`, `SHA256SUMS`), y un flujo de configuracion en un solo comando (`setup.py`, `assets.json`, `files/`) que clona el codigo en los commits estudiados, restaura el entorno, descarga pesos de los autores y verifica cada suma de comprobacion.

La carpeta `data/` contiene resultados propios en JSON: para cada ventana de cuatro clips de KITTI, guarda poses predichas, longitudes focales y perdidas en cada una de las 70 actualizaciones, para tres formas de obtener las intrinsecas, con y sin mascaras de cielo. No hay informacion sobre datos de entrenamiento, numero de tokens ni tecnicas de ajuste tipo RLHF/DPO, ya que no es un modelo de lenguaje.

## Capacidades
- Reproduccion de experimentos: clona codigo en commits concretos (`74cef2d` y otros), restaura el entorno y descarga pesos externos verificando checksums.
- Ejecucion de AdaVGGT sobre secuencias de imagenes: el script `run_ada.py` permite modos con intrinsecas conocidas, predichas (`--k pred`) y libres (`--k free`).
- Evaluacion comparativa: guarda y compara poses, focales y perdidas a lo largo de 70 actualizaciones.
- Prueba de humo (`smoke.sh`): descarga clips de KITTI del archivo publico, adapta VGGT en dos ventanas del clip 07 y compara perdida y poses con una ejecucion guardada.
- Generacion de mascaras de cielo: `scripts/sky_masks.py` usa `skyseg` (red abierta) porque los pesos de SAM 3 requieren aceptar una licencia.
- Soporte multilingue, tool calling, agentes y razonamiento: no aplica; no es un modelo de lenguaje.

## Casos de uso
- Reproduccion de resultados de investigacion: restaurar el entorno con `setup.py` y ejecutar la prueba de humo para validar que el pipeline de AdaVGGT coincide con las perdidas y poses guardadas, reduciendo el tiempo de configuracion frente a una instalacion manual.
- Auditoria de experimentos: revisar los JSON de `data/` para comprobar como evolucionan poses, focales y perdidas durante 70 actualizaciones, y comparar las tres variantes de intrinsecas y el efecto de las mascaras de cielo.
- Desarrollo sobre odometria visual: partir de un entorno ya fijado (Python 3.10, PyTorch 2.8.0, CUDA 12.6) para experimentar con secuencias tipo KITTI sin resolver dependencias incompatibles.
- Integracion en pipelines de investigacion: usar `restore.py` y `SHA256SUMS` para reconstruir entornos identicos en maquinas de un laboratorio y asegurar reproducibilidad entre estaciones de trabajo.
- Pruebas de regresion de codigo: fijar commits concretos de AdaVGGT y VGGT y comparar las salidas tras cambios en scripts propios, detectando desviaciones en perdidas y poses.
- Formacion tecnica sobre estimacion de poses: emplear el flujo de configuracion en un solo comando y los datos guardados como referencia para explicar el efecto de intrinsecas conocidas, predichas y libres.
- Punto de partida para licenciamiento comercial: identificar los componentes con licencias no comerciales (VGGT-1B, SAM 3) antes de decidir si se sustituyen o se solicita una licencia aceptada.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta mediciones de recursos: probado en una L40S de 48 GB, una ventana de 60 fotogramas requirio hasta 27,4 GiB para tensores y 28,6 GiB reservados; `smoke.sh` necesita una GPU de unos 30 GB.

## Requisitos de hardware
- VRAM estimada: unos 30 GB para `smoke.sh`; en la L40S (48 GB), una ventana de 60 fotogramas alcanzo 27,4 GiB de tensores y 28,6 GiB reservados.
- GPU recomendadas: NVIDIA L40S (unica probada segun el autor); no hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: no disponible informacion sobre compatibilidad con tarjetas tipo RTX 4090; el autor solo reporta pruebas en L40S.
- Entorno: Linux x86_64, Python 3.10, PyTorch 2.8.0 con CUDA 12.6, compilado sobre RHEL 9.
- Despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el despliegue es por scripts propios (`setup.py`, `restore.py`, `smoke.sh`, `run_ada.py`).
- Restriccion operativa: la ruta completa de la carpeta de destino puede tener como maximo 75 caracteres.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. Se trata de un paquete de entorno de investigacion (no un modelo de lenguaje), y la informacion proporcionada no incluye paquetes equivalentes comparables.

## Limitaciones y advertencias
- No es un modelo entrenado: no contiene pesos y no sirve para inferencia directa sin descargar pesos externos.
- Licencia `mixed-third-party`: cada paquete conserva su propia licencia; no es software abierto uniforme.
- VGGT-1B se distribuye bajo CC BY-NC 4.0 (no comercial) desde el enlace de los autores; la version comercial requiere aceptar una licencia y no se uso.
- Los pesos de SAM 3 requieren aceptar una licencia; por eso las mascaras de cielo provienen de `skyseg`, una red abierta.
- Las mascaras de cielo no se incluyen porque muestran las imagenes.
- El cierre de lazo (SALAD, DINOv2) no esta instalado.
- `run_ada.py --k pred` y `--k free` son una reconstruccion propia del autor del test del apendice del paper; el codigo publicado solo acepta intrinsecas conocidas.
- Las bibliotecas CUDA y cuDNN incluidas con PyTorch se rigen por los terminos de NVIDIA, no por una licencia de codigo abierto.
- Plataforma restringida a Linux x86_64, Python 3.10 y CUDA 12.6; no se documentan pruebas en Windows, macOS ni Apple Silicon.
- Riesgo de reproducibilidad: depende de enlaces externos a pesos y a archivos de KITTI; si esos enlaces cambian, la restauracion puede fallar.
- No se documentan sesgos, alucinacion ni cobertura de idiomas porque no es un modelo de lenguaje.

## Enlaces
- Hugging Face: https://huggingface.co/PhucDucAnhNguyen/assistant_env_adavggt
- Repositorio AdaVGGT: https://github.com/shaoyaoqw/AdaVGGT
- Estudio (paper): https://phucnda.github.io/assistant/papers/adavggt/
