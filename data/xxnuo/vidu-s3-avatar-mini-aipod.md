# xxnuo/Vidu-S3-Avatar-Mini-AIPod

## Resumen

Vidu-S3-Avatar-Mini-AIPod es un repositorio de distribucion que empaqueta el runtime de contenedores `pico-vidu`, disenado para ejecutar el modelo Vidu-S3 Avatar Mini sobre dispositivos NVIDIA Jetson (AGX Thor y AGX Orin) sin dependencias de Python ni PyTorch. Lo publica el usuario xxnuo en Hugging Face y no redistribuye pesos propios: los pesos se referencian desde el repositorio upstream `locraftapp/vidu-s3-avatar-mini-int4`, un subconjunto NVFP4 de 27 ficheros de aproximadamente 19,75 GiB.

El interes practico del repositorio reside en su enfoque de despliegue: dos archivos tarball de runtime autocontenidos que incluyen CUDA 13.2, cuDNN 9.20, TensorRT 10.16.2, FFmpeg 7.0.2 estatico y glibc, preparados para `sm_110a` (Thor) y `sm_87` (Orin con JetPack 7.2 / L4T R39.x). Esto permite ejecutar un modelo de avatar generativo orientado a video con cuantizacion de 4 bits (NVFP4) en hardware embebido de NVIDIA sin montar un stack de Python completo.

El repo ocupa 3,4 GB, no declara pipeline de inferencia ni idiomas soportados, y se distribuye bajo la licencia `vidu-s3-community-model-license`. La informacion publicada en la model card se limita a los artefactos de runtime, la referencia a los pesos upstream y las notas de licencias de terceros; no incluye detalles de arquitectura, benchmarks ni requisitos de memoria del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (subconjunto int4 upstream de 27 ficheros, ~19,75 GiB) |
| Idiomas soportados | no disponible |
| Licencia | vidu-s3-community-model-license |
| Formato de pesos | no disponible (los pesos se referencian desde `locraftapp/vidu-s3-avatar-mini-int4` @ `30d223fc2caafceb1785193a38465d8ca0ea8bad`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo Vidu-S3 Avatar Mini, el numero de parametros, los datos de entrenamiento ni si hubo fases de RLHF o DPO. Tampoco describe innovaciones tecnicas del modelo base; la unica informacion tecnica disponible se refiere al entorno de ejecucion.

El repositorio distribuye dos tarballs de runtime `pico-vidu` version 0.1.0: `runtime/runtime-thor-0.1.0.tar.gz` para Jetson AGX Thor (`sm_110a`) y `runtime/runtime-orin-jp7-0.1.0.tar.gz` para Jetson AGX Orin (`sm_87`, JetPack 7.2 / L4T R39.x). Ambos incluyen CUDA 13.2, cuDNN 9.20 y TensorRT 10.16.2, con versionado de librerias de NVIDIA fijado para evitar conflictos con el entorno del host. El runner se describe como "zero-Python / zero-PyTorch", es decir, todo el stack de inferencia se empaqueta en binarios nativos y bibliotecas dinamicas. Componentes de terceros incluidos (FFmpeg 7.0.2 estatico GPLv3, curl, glibc) mantienen sus licencias originales.

## Capacidades

- Ejecucion del modelo Vidu-S3 Avatar Mini en Jetson AGX Thor y Jetson AGX Orin mediante runtime de contenedor sin Python ni PyTorch.
- Soporte de cuantizacion NVFP4 (4 bits) para cargar los pesos int4 upstream.
- Inferencia acelerada por TensorRT 10.16.2 y cuDNN 9.20 sobre los dos SoC destino.
- Integracion de FFmpeg 7.0.2 estatico en el runtime, presumiblemente para tareas de video y audio (no detallado en la model card).
- Generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues o modos de razonamiento: no disponibles en la informacion publicada.

## Casos de uso

- Despliegue de avatares generativos en dispositivo: el runtime permite levantar el modelo Vidu-S3 Avatar Mini en Jetson AGX Thor sin instalar Python ni PyTorch, lo que simplifica la puesta en produccion en unidades embebidas con soporte de TensorRT.
- Aplicaciones de video en tiempo real en borde: la inclusion de FFmpeg 7.0.2 estatico y TensorRT 10.16.2 sugiere un pipeline orientado a streaming o generacion de video/avatar, adecuado para instalaciones que requieren baja latencia local.
- Sistemas de IA en escenarios sin conectividad: los archivos tarball autocontenidos permiten desplegar el modelo en equipos Jetson aislados, sin descargas adicionales ni stack de Python, siempre que los pesos upstream se hayan copiado previamente.
- Prototipos en Jetson AGX Orin con JetPack 7.2: el runtime `runtime-orin-jp7-0.1.0.tar.gz` esta versionado especificamente para L4T R39.x, lo que facilita la reproduccion exacta de entornos entre equipos.
- Punto de partida para integradores de hardware: al no requerir Python, el runtime se puede envolver en orquestadores de contenedores o scripts de arranque del dispositivo, reduciendo la superficie de dependencias.
- Repositorio de referencia para pesos cuantizados: los pesos referenciados `locraftapp/vidu-s3-avatar-mini-int4` @ `30d223fc2caafceb1785193a38465d8ca0ea8bad` proporcionan un punto de anclaje reproducible (commit fijado) para equipos que quieran validar exactamente la misma version del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU recomendadas: NVIDIA Jetson AGX Thor (`sm_110a`, CUDA 13.2, cuDNN 9.20, TensorRT 10.16.2) y NVIDIA Jetson AGX Orin (`sm_87`, JetPack 7.2 / L4T R39.x, CUDA 13.2, cuDNN 9.20, TensorRT 10.16.2). No se indica soporte para GPUs de escritorio ni para otros accelerators.
- VRAM estimada: no disponible. Como referencia, los pesos upstream en NVFP4 ocupan aproximadamente 19,75 GiB (27 ficheros), por lo que el dispositivo debe disponer al menos de ese espacio de memoria unificada o de VRAM para cargarlos, sin contar activaciones ni buffers de TensorRT.
- Cabida en GPU de consumo: la informacion solo documenta soporte en Jetson AGX Thor y AGX Orin; no se mencionan RTX, A100, H100 ni otros modelos.
- Opciones de despliegue: runtime propio `pico-vidu` empaquetado como tarball autocontenido (sin Python ni PyTorch). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Tamanos en disco: el repositorio Hugging Face ocupa 3,4 GB; el commit upstream de pesos ocupa aproximadamente 19,75 GiB.

## Comparativa con modelos similares

No disponible. La informacion publicada no incluye modelos comparables ni alternativas de la misma tarea o tamano.

## Limitaciones y advertencias

- La model card no publica arquitectura, parametros, contexto, datos de entrenamiento ni idiomas; cualquier evaluacion de capacidades del modelo requiere consultar la ficha upstream `locraftapp/vidu-s3-avatar-mini-int4`.
- La licencia `vidu-s3-community-model-license` no se detalla en el repositorio; las condiciones para uso comercial, redistribucion o modificacion deben verificarse en los archivos `LICENSE` y `NOTICE` referenciados.
- El runtime incluye FFmpeg 7.0.2 estatico bajo GPLv3, lo que puede condicionar la distribucion de productos derivados que lo integren; tambien se incluyen curl, glibc y librerias de NVIDIA con sus propias condiciones.
- El soporte hardware esta restringido a Jetson AGX Thor y Jetson AGX Orin con versiones muy concretas de JetPack/L4T, CUDA, cuDNN y TensorRT; no hay evidencia de compatibilidad con otras plataformas.
- Los pesos se referencian, no se redistribuyen: el usuario debe descargarlos desde el repositorio upstream en el commit `30d223fc2caafceb1785193a38465d8ca0ea8bad`, y una futura retirada del repo upstream invalidaria la reproducibilidad.
- No hay informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma.
- El repositorio no declara pipeline ni tareas concretas en Hugging Face; tampoco figuran descargas ni "likes", lo que indica que no existe un historial observable de uso en la plataforma.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xxnuo/Vidu-S3-Avatar-Mini-AIPod
- Pesos upstream (int4 / NVFP4): https://huggingface.co/locraftapp/vidu-s3-avatar-mini-int4
- Commit de pesos referenciado: `30d223fc2caafceb1785193a38465d8ca0ea8bad`
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
