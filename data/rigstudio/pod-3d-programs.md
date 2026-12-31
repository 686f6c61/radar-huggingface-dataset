# rigstudio/pod-3d-programs

## Resumen

`rigstudio/pod-3d-programs` no es un modelo de inteligencia artificial: es un repositorio de artefactos de software publicado en Hugging Face por el usuario `rigstudio`. Contiene un conjunto de ruedas de Python (`wheels/`) junto con sus ficheros fuente (`source/`) y textos de licencia (`licences/`), pensados para que una máquina alquilada pueda ejecutar ComfyUI sin pantalla (entorno headless) descargándolo todo desde un único punto.

El repositorio no incluye pesos de ningún modelo, ni arquitectura de red neuronal, ni tokenizador, ni configuración de inferencia. Su contenido es empaquetado de dependencias: FastAPI, aiohttp, boto3, comfy-kitchen, comfy-aimdo, kernels, kornia, entre otras, cada una con su licencia original. El autor declara explícitamente que no ha creado ni modificado ninguno de los ficheros, y que las ruedas son exactamente las publicadas en PyPI.

Es relevante ahora únicamente como referencia de aprovisionamiento reproducible para despliegues de ComfyUI en máquinas remotas: el fichero `programs.json` lista cada artefacto con su tamaño y su hash SHA-256, lo que permite verificar integridad en una instalación automatizada. El tamaño total del repositorio es de 0,7 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de ruedas de Python y código fuente, no es un modelo de IA) |
| Parámetros totales | No disponible (no aplica) |
| Parámetros activos | No disponible (no aplica) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantización | No disponible (no aplica) |
| Idiomas soportados | No disponible (no aplica) |
| Licencia | Varias; el autor indica `several-see-the-table` y remite a la tabla del README. Cada paquete conserva su licencia: GPL-3.0 (ComfyUI, comfy-aimdo), Apache-2.0, MIT, BSD-3-Clause, LGPL-2.1 o posterior (FFmpeg, libquadmath), NVIDIA CUDA Toolkit EULA (CUDA Runtime dentro de comfy-kitchen), entre otras |
| Formato de pesos | No aplica. Formatos presentes: ruedas de Python (`.whl`), tarballs y xz de código fuente (`ComfyUI.tar.gz`, `comfy-aimdo-0.6.2.tar.gz`, `ffmpeg-9.0.2.tar.xz`, `libquadmath-gcc-14.2.0.tar.gz`) y `programs.json` |

## Arquitectura y entrenamiento

No existe arquitectura de modelo ni proceso de entrenamiento. El repositorio empaqueta dependencias de ejecución para ComfyUI: el árbol fuente de ComfyUI en el commit `908b255d84823bcd8449ce149bdd1ef3706a6490` (GPL-3.0, íntegro y sin cambios), el código fuente del paquete `comfy-aimdo` (GPL-3.0), el código fuente de las bibliotecas FFmpeg incluidas en `opencv-python-headless` (LGPL-2.1 o posterior) y el código fuente de `libquadmath`, una parte pequeña de `scipy` y de `opencv-python-headless` (LGPL-2.1 o posterior).

No hay datos de entrenamiento, refuerzo por retroalimentación humana (RLHF), DPO, decodificación especulativa, atención lineal ni ninguna innovación algorítmica de inferencia. La única metadata operativa destacable es el fichero `programs.json`, que enumera cada artefacto con tamaño y SHA-256 para la verificación criptográfica de integridad durante la instalación. El directorio `licences/` recopila los textos de las licencias de los paquetes que se distribuyen sin licencia propia (`tqdm-loggable` declara MIT sin publicar texto). El paquete `comfy-kitchen` incorpora el NVIDIA CUDA Runtime redistribuido bajo los términos del NVIDIA CUDA Toolkit EULA, con su NOTICE dentro del propio paquete.

## Capacidades

- Aprovisionamiento reproducible de dependencias: una máquina sin pantalla descarga todas las ruedas necesarias para ejecutar ComfyUI desde una única fuente.
- Verificación de integridad mediante SHA-256 y tamaños listados en `programs.json`.
- Distribución de código fuente correspondiente para cumplir obligaciones de licencias copyleft (GPL y LGPL).
- No incluye generación de texto, razonamiento, generación o edición de imágenes, soporte de tool calling, soporte de agentes, capacidad multilingüe, modo de razonamiento ni capacidades multimodales propiamente dichas.

## Casos de uso

- Aprovisionamiento de un pod o máquina alquilada para ComfyUI en modo headless: el sistema descarga `programs.json`, valida hashes y comprueba que la instalación coincide con la lista esperada antes de lanzar el servidor.
- Instalación offline o en entornos con salida restringida a Internet: las ruedas ya están agrupadas y no obligan a consultar PyPI durante el despliegue.
- Auditoría de dependencias: los ficheros `licences/` y la tabla del README permiten revisar licencias por paquete antes de incorporarlo a un producto distribuido.
- Cumplimiento de licencias copyleft: `source/` permite acceder al código fuente de ComfyUI y de los componentes GPL/LGPL en la versión exacta empleada.
- Construcción de imágenes de contenedor reproducibles: fijar el commit de ComfyUI y las versiones de ruedas (por ejemplo `fastapi 0.170.4`, `aiohttp 3.14.5`, `kornia 0.9.2`, `kernels 0.19.3`) evita deriva entre despliegues.
- Verificación de integridad tras la descarga en un entorno de cómputo alquilado: recalcular el SHA-256 de cada fichero frente a `programs.json` para detectar corrupción o manipulación.
- Integración con el ecosistema CUDA: los paquetes `cuda-bindings 13.5.1` y `cuda-pathfinder 1.10.2` permiten construir un entorno Python con acceso al runtime de NVIDIA sin instalar manualmente los bindings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Este repositorio no contiene pesos ni código de inferencia de ningún modelo evaluable.

## Requisitos de hardware

- No se requiere VRAM para cargar este repositorio: no hay pesos de modelo, solo ruedas de Python, código fuente y metadata.
- Espacio en disco: aproximadamente 0,7 GB para el repositorio completo, más el espacio de descompresión de las ruedas y del código fuente (no cuantificado en la información disponible).
- GPU: ComfyUI requiere una GPU compatible con CUDA para ejecutar la inferencia, pero la elección (A100, H100, RTX 4090, etc.) depende del modelo que se cargue en ComfyUI, no de este repositorio. No disponible en la información proporcionada.
- Encaje en GPU de consumo: no aplica a este repositorio; aplica al modelo que se ejecute sobre ComfyUI, dato no disponible.
- Opciones de despliegue: el propio ComfyUI (modo headless) desplegado sobre un pod, con las ruedas instaladas mediante `pip` a partir de `wheels/` y el fuente de `source/ComfyUI.tar.gz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, porque no procede.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Repositorio | Tipo de contenido | Contenido de modelos | Licencia | Tamaño |
|---|---|---|---|---|
| rigstudio/pod-3d-programs | Ruedas de Python + fuentes para ComfyUI headless | Ninguno | Varias (`several-see-the-table`) | 0,7 GB |
| Comfy-Org/ComfyUI (repo en GitHub citado en el README) | Código fuente de la aplicación | Ninguno | GPL-3.0 | No disponible |
| PyPI (fuente original de cada rueda) | Ruedas individuales | Ninguno | La de cada paquete | No disponible |

La comparación con modelos de lenguaje u otros modelos de IA no es aplicable: la categoría de este repositorio es la de artefactos de software empaquetados.

## Limitaciones y advertencias

- No es un modelo: no ofrece ninguna capacidad de generación, razonamiento ni proceso de prompting.
- Licencias heterogéneas: la licencia del repositorio es `other`/`several-see-the-table`; cada rueda conserva su licencia. Debe revisarse la tabla del README y los textos de `licences/` antes de cualquier redistribución.
- Obligaciones copyleft: ComfyUI y `comfy-aimdo` son GPL-3.0; FFmpeg y `libquadmath` son LGPL-2.1 o posterior. Cualquier redistribución debe cumplir sus requisitos de publicación de código fuente y avisos.
- NVIDIA CUDA Toolkit EULA: `comfy-kitchen` redistribuye el CUDA Runtime bajo los términos del EULA de NVIDIA, con restricciones específicas de redistribución.
- Repositorio sin señales de actividad ni popularidad: 0 descargas y 0 likes en el momento de la consulta; el autor no ha creado ni modificado los ficheros, por lo que no hay garantía de mantenimiento ni de actualización frente a CVEs en dependencias.
- Antigüedad y actualización de dependencias: las versiones están fijadas; no se indica un proceso de parcheo de seguridad.
- La información disponible está truncada en la tabla de licencias del README (el listado se corta tras `markupsafe`), por lo que puede haber más paquetes no documentados en los datos proporcionados.
- No hay pipeline declarado, ni idiomas, ni documentación sobre la composición exacta de `wheels/` más allá de `programs.json`.

## Enlaces

- Hugging Face: https://huggingface.co/rigstudio/pod-3d-programs
- Enlace de licencia indicado por el autor: https://huggingface.co/rigstudio/pod-3d-programs/blob/main/README.md
- ComfyUI (repositorio citado): https://github.com/Comfy-Org/ComfyUI
- ComfyUI, commit fijado: `908b255d84823bcd8449ce149bdd1ef3706a6490`
- PyPI: https://pypi.org
- comfy-aimdo: https://github.com/Comfy-Org/comfy-aimdo
- comfy-angle: https://github.com/Comfy-Org/comfy-angle
- comfy-kitchen: https://github.com/Comfy-Org/comfy-kitchen
- GCC (fuente de libquadmath): https://gcc.gnu.org/git/?p=gcc.git
- cuda-python: https://github.com/NVIDIA/cuda-python
- kernels: https://github.com/huggingface/kernels
- kornia: https://www.kornia.org/
