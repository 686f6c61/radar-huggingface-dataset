# Serqan/MotionSmith-Mocap-Runtime

## Resumen

MotionSmith Mocap Runtime es un repositorio de distribución de software para captura de movimiento (mocap) basada en visión por computador, orientado a la extensión gratuita de Blender 5.2 denominada MotionSmith Mocap (v0.0.3). Lo desarrolla Serqan/MotionSmith AI y el repositorio aloja el paquete de la extensión de Blender (`blender-addon/`) junto con un archivo de runtime para Windows x64 (versión 1.0.0) de aproximadamente 3,1 GB.

A diferencia de una ficha de modelo generativo convencional, este repositorio no contiene pesos de modelos de IA entrenados por el autor: distribuye infraestructura de ejecución (Python 3.12.10 embebido, PyTorch 2.11.0 con CUDA 12.8) y un worker de captura de movimiento que orquesta modelos de terceros descargados por separado (GEM-X, FlowHMR, ExMR, GVHMR, PromptHMR y MAMMA, además del runtime PEAR Live Link). El problema que resuelve es la integración de pipelines de mocap monocámara y multicámara —vídeo offline y streaming en tiempo real— dentro de Blender para animación de personajes.

Su relevancia es acotada pero concreta en el ecosistema de animación 3D: combina varios estimators de pose y forma humana bajo una interfaz unificada en Blender, con retargeting a Mixamo/Rigify, shape keys ARKit y conexión directa con el producto MotionSmith Animate. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no declara idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA: distribucion de software (extension Blender + runtime Python/PyTorch). Los modelos subyacentes (GEM-X, FlowHMR, ExMR, GVHMR, PromptHMR, MAMMA, PEAR) se descargan por separado |
| Parametros totales | No disponible (no se alojan pesos en el repositorio) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (no aplica) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos) |
| Idiomas soportados | No disponibles |
| Licencia | Mixta: extension Blender bajo GPL-3.0-or-later; runtime 1.0.0 con codigo propietario de MotionSmith AI (Copyright 2026, todos los derechos reservados); pesos de modelos bajo licencias de sus respectivos proveedores |
| Formato de pesos | No disponible (los pesos no estan incluidos; el runtime valida dependencias Python de GEM-X/SOMA-X) |
| Tamano del repositorio | 3,1 GB |
| Plataforma objetivo | Windows x64, Blender 5.2 LTS, GPU NVIDIA con CUDA para inferencia |
| Runtime incluido | Python 3.12.10 local, PyTorch 2.11.0, CUDA 12.8 |
| Extension Blender | v0.0.3, 106.206 bytes, 22 archivos, SHA-256 `c373dce29330be138e28ce7049e420a580e7acf9d2211963ae32f241df5e2a60` |
| Archivo legacy runtime | 1.0.0, 3.141.367.826 bytes, SHA-256 `c764ffb8b9f4b1dade5c22cb811a6629da2ee2d5f8b5ad500d4d42424c499b8c` |

## Arquitectura y entrenamiento

El repositorio no documenta entrenamiento de ningún modelo propio. El runtime 1.0.0 agrupa un intérprete Python 3.12.10 para Windows x64 de ámbito de aplicación, PyTorch 2.11.0 con CUDA 12.8, un worker de MotionSmith Mocap con reserva compartida de GPU, y configuración de captura YOLOX COCO junto con avisos de licencias de terceros. El README indica explícitamente que no se incluyen pesos de modelos, activos de geometría SOMA, binarios de FFmpeg, Blender, material de rodaje ni proyectos de usuario.

La extensión de Blender (v0.0.3) actúa como capa de integración: ofrece descarga directa de GEM-X como modelo por defecto (sin API key), y soporta opcionalmente FlowHMR, ExMR, GVHMR, PromptHMR y MAMMA multicámara con detección de personas ("Find People"), remuestreo SLERP para vídeos por debajo de 30 fps con pulldown de fotogramas duplicados, suavizado SO(3) selectivo en GEM-X y corrección de movimiento. Para streaming en tiempo real emplea PEAR Live Link desde webcam de PC, cámara IP Android (HTTP/RTSP) o un stream RGB externo en `127.0.0.1:49168`, con suavizado en vivo, realineado vertical, seguimiento de dedos con calibración 3-DOF de palma y alineación de brazo en A-pose, shape keys ARKit y grabación de tomas en Actions de Blender 5.2.

## Capacidades

- Captura de movimiento desde vídeo offline mediante seis modelos de IA: GEM-X (por defecto), FlowHMR, ExMR, GVHMR, PromptHMR y MAMMA multicámara.
- Streaming de mocap en tiempo real (PEAR Live Link) desde webcam, cámara IP o stream RGB externo.
- Detección y telemetría de múltiples personas para configuraciones multicámara.
- Remuestreo automático con SLERP de vídeos de baja frecuencia de fotogramas, con pulldown de duplicados.
- Suavizado configurable de rotaciones SO(3) y corrección de movimiento.
- Captura facial mediante shape keys ARKit.
- Seguimiento de dedos con calibración de palma 3-DOF y alineación de brazos en A-pose.
- Retargeting a rigs Mixamo y Rigify, y biblioteca de mocap integrada.
- Grabación de tomas en Actions de Blender 5.2 con ranuras (slotted Actions).
- Interoperabilidad con MotionSmith Animate mediante perfiles extendidos y cambio de pestaña en la barra lateral.
- Aceleración por GPU NVIDIA CUDA obligatoria para la inferencia.

## Casos de uso

- **Animación de personajes en Blender a partir de vídeo de referencia**: se graba a un intérprete con una cámara RGB, se pasa el vídeo por GEM-X en modo offline y se obtienen acciones retargeteadas a Mixamo o Rigify, evitando sesiones de captura con trajes de marcadores.
- **Captura multicámara para escenas con varios personajes**: el pipeline MAMMA con detección de personas y remuestreo SLERP permite reconstruir movimientos de varios intérpretes que interactúan, algo habitual en animación de escenas de diálogo.
- **Animación facial y gestual de personajes**: las shape keys ARKit y el seguimiento de dedos con calibración 3-DOF permiten trasladar mímica y gestos de manos a personajes con blendshapes faciales estándar.
- **Doblaje y animación para producción indie o educativa**: al ser la extensión gratuita (GPL-3.0-or-later) y no requerir API key para GEM-X, estudios pequeños y docencia pueden montar un pipeline de captura sin licencias costosas, usando una GPU NVIDIA consumer.
- **Streaming de actuación en vivo para Vtubers y animación en tiempo real**: PEAR Live Link entrega esqueletos a Blender 5.2 con suavizado en directo desde webcam o cámara IP Android, y graba tomas si se necesita revisión posterior.
- **Producción con MotionSmith Animate**: los usuarios del producto Animate pueden alternar pestaña en la barra lateral de Blender y compartir perfiles de retargeting y biblioteca de mocap, reduciendo el trabajo manual de configuración entre herramientas.
- **Integración con pipelines de captura de pose existentes**: si un estudio ya dispone de pesos de FlowHMR o GVHMR, el runtime valida las dependencias Python de GEM-X/SOMA-X y unifica su ejecución bajo el worker de MotionSmith con reserva compartida de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Se requiere GPU NVIDIA con CUDA para la inferencia; el README especifica "NVIDIA CUDA GPU required for inference".
- El runtime 1.0.0 embebe PyTorch 2.11.0 con CUDA 12.8 sobre Windows x64; no hay soporte documentado para Linux ni macOS.
- El archivo de runtime pesa aproximadamente 3,14 GB; no incluye pesos de modelos, que se descargan aparte (GEM-X, PEAR, etc.) y consumen espacio adicional.
- VRAM estimada: no disponible (los pesos de los modelos no se alojan ni se documentan en el repositorio, por lo que el consumo real depende de GEM-X, PEAR o los modelos opcionales).
- GPU recomendadas: no disponible en la documentación del repositorio. Las pistolas de estos modelos son transformadores de estimación de pose humana, por lo que en la práctica conviene una GPU NVIDIA con varios GB de VRAM, pero no hay cifra oficial.
- Cabida en GPU consumer: probable para modelos de estimación de pose monocámara, pero no hay datos confirmados en el repositorio.
- Opciones de despliegue: la extensión se instala en Blender 5.2 LTS (Edit → Preferences → Get Extensions → Install from Disk) y el runtime se ubica en `%LOCALAPPDATA%\MotionSmith\Mocap\` con subcarpetas `Video\` y `Live\`. No hay rutas de despliegue con vLLM, llama.cpp, Ollama ni TGI, porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no aloja un modelo de IA propio, y la model card no ofrece comparaciones con herramientas de mocap alternativas (como Rokoko, Move.ai, Plask o DeepMotion) ni enlaces a benchmarks. Los modelos subyacentes (GEM-X, GVHMR, PromptHMR, FlowHMR, ExMR) sí tienen artefactos propios y comparativas publicadas en sus respectivos repositorios, pero no se incluyen aquí.

## Limitaciones y advertencias

- No es un modelo de IA: no contiene pesos entrenados; las descargas del repositorio solo aportan software de ejecución y la extensión de Blender.
- Restricción de plataforma: exclusivo para Windows x64; el runtime 1.0.0 está construido con Python 3.12.10 y PyTorch CUDA 12.8 orientados a esa plataforma.
- Dependencia de Blender 5.2 LTS: la extensión v0.0.3 está dirigida a esa versión; versiones anteriores de Blender no están garantizadas.
- Licencias mixtas: la extensión es GPL-3.0-or-later, pero el worker propietario del runtime 1.0.0 es propiedad de MotionSmith AI con todos los derechos reservados, y los pesos de GEM-X, PEAR y el resto de modelos quedan sujetos a las licencias de sus proveedores. Cualquier uso comercial debe revisar `LICENSES/README.md`, las noticias de componentes de terceros y `runtime/Scripts/LICENSE.txt`.
- El archivo de runtime legacy 1.0.0 se conserva sin cambios por compatibilidad con su `installer.py`; para el flujo actual con PEAR Live Link y el conjunto de modelos V2 hay que seguir la organización de runtime compartido descrita en las guías de la web de MotionSmith.
- No se documentan sesgos, tasas de error ni límites de calidad en la detección de poses; las inferencias dependen de los modelos de terceros descargados, con sus propias limitaciones.
- La reserva compartida de GPU del worker puede generar contención si se ejecutan inferencias simultáneas con MotionSmith Animate.
- No se distribuyen binarios de FFmpeg, geometría SOMA ni Blender: hay que obtenerlos por separado para completar el pipeline.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime
- Página del producto MotionSmith Mocap: https://www.motionsmithai.com/p/motionsmith-mocap.html
- Producto complementario MotionSmith Animate: https://www.motionsmithai.com/p/motionsmith-animate.html
- Guía de runtime V2: https://www.motionsmithai.com/p/motionsmith-docs-v2.html#mocap
- Guía de modelos opcionales: https://www.motionsmithai.com/p/motionsmith-v2-mocap-models-runtime.html#pipelines
- Guía de configuración de Live Link: https://www.motionsmithai.com/p/motionsmith-v2-mocap-models-runtime.html#live-link
- Extensión Blender v0.0.3 (ZIP): https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime/resolve/main/blender-addon/motionsmith_mocap-0.0.3-windows_x64.zip
- Runtime legacy 1.0.0 (ZIP): https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime/resolve/main/MotionSmith-Mocap-Runtime-1.0.0-windows-x64.zip
- Manifiesto del runtime: https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime/blob/main/runtime-manifest.json
- Sumas SHA-256: https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime/blob/main/SHA256SUMS.txt
- Sección de licencias del README: https://huggingface.co/Serqan/MotionSmith-Mocap-Runtime/blob/main/README.md#licensing
