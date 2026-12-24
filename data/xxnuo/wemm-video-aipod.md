# xxnuo/WeMM-Video-AIPod

## Resumen

WeMM-Video AIPod Runtime Archives es un repositorio de archivos de ejecución (runtime archives) para `pico-wemm`, un servidor de inferencia escrito en C++20 y CUDA que permite ejecutar los modelos Tencent WeMM-Video en dispositivos NVIDIA Jetson a través de AIPod. El repositorio lo mantiene el usuario xxnuo y está orientado a despliegue en el borde (edge): no contiene pesos del modelo, sino imágenes construidas desde `FROM scratch` con el binario de inferencia, `ffmpeg`/`ffprobe` estáticos, `curl` y las bibliotecas de usuario de CUDA Runtime y cuBLASLt necesarias.

Los modelos objetivo son `tencent/WeMM-Video-4B` (o `WeChat-Vision/WeMM-Video-4B`) y `tencent/WeMM-Video-35BA3B` (o `WeChat-Vision/WeMM-Video-35BA3B`), que se descargan desde revisiones fijadas de upstream en tiempo de ejecución. La propuesta relevante ahora es la de empaquetar una pila de inferencia mínima, sin Python y auditable, para Jetson AGX Thor (`sm_110a`, JetPack 7.2 / CUDA 13.2, L4T 38.4+/39.x) y Jetson AGX Orin (`sm_87`, JetPack 7.2 / CUDA 13.2, L4T 39.x).

El tamaño total del repositorio es de 1.0 GB, correspondiente a los dos tarballs de runtime y su cierre de bibliotecas dinámicas. No se publican parámetros, contexto ni idiomas en la información disponible; los modelos subyacentes pertenecen a la familia WeMM-Video de Tencent, que por nomenclatura apunta a tamaños de 4B y a una variante MoE 35B-A3B, pero esos datos no están confirmados en la model card de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio distribuye el runtime `pico-wemm`, servidor de inferencia en C++20 / CUDA, no la arquitectura del modelo) |
| Parametros totales | no disponible (los modelos referenciados en upstream se denominan WeMM-Video-4B y WeMM-Video-35BA3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible para el repositorio; se remite a las condiciones de los modelos Tencent WeMM-Video upstream, a la EULA de NVIDIA CUDA Toolkit para las bibliotecas de runtime y a GPLv3 para FFmpeg estático |
| Formato de pesos | no disponible (los pesos no se incluyen; se descargan de las revisiones fijadas de `tencent/WeMM-Video-4B` y `tencent/WeMM-Video-35BA3B`) |

Artefactos incluidos en el repositorio:

| Artefacto | Plataforma objetivo | Detalles |
|---|---|---|
| `runtime/runtime-thor-0.1.0.tar.gz` | Jetson AGX Thor | `sm_110a`, JetPack 7.2 / CUDA 13.2, L4T 38.4+/39.x |
| `runtime/runtime-orin-jp7-0.1.0.tar.gz` | Jetson AGX Orin | `sm_87`, JetPack 7.2 / CUDA 13.2, L4T 39.x |

Contenido de las imágenes: `/runtime/pico-wemm`, `/runtime/healthcheck`, `/runtime/ffmpeg` y `/runtime/ffprobe` (builds estáticos arm64 de FFmpeg 7.0.2), `/runtime/curl` con bundle mínimo de NSS/CA, y el cierre de bibliotecas dinámicas, excluyendo explícitamente las bibliotecas del controlador host NVIDIA/Tegra y `libcuda.so*`.

## Arquitectura y entrenamiento

Este repositorio no describe la arquitectura del modelo ni su entrenamiento: distribuye únicamente artefactos de ejecución. El componente técnico es `pico-wemm`, un servidor de inferencia escrito en C++20 con kernels CUDA, compilado para dos capacidades de cómputo específicas (`sm_110a` en Jetson AGX Thor y `sm_87` en Jetson AGX Orin), lo que implica binarios nativos separados y ningún paso de compilación en el dispositivo destino.

Las imágenes se construyen `FROM scratch`, de modo que no hay sistema operativo, intérprete de Python ni gestor de paquetes embebidos: solo el binario de inferencia, el healthcheck, herramientas estáticas de medios, `curl` y la clausura de bibliotecas dinámicas en espacio de usuario. Las bibliotecas de controlador de NVIDIA y Tegra se montan desde el host, práctica que evita acoplar el runtime a una versión concreta de controlador y reduce la superficie de la imagen. Los modelos, `tencent/WeMM-Video-4B` y `tencent/WeMM-Video-35BA3B`, se obtienen de revisiones fijadas upstream, por lo que el repositorio funciona como capa de despliegue más que como distribución de pesos.

En cuanto a datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) e innovaciones técnicas del modelo subyacente, no se dispone de información en la model card proporcionada.

## Capacidades

- Ejecución de los modelos Tencent WeMM-Video (4B y 35BA3B) en dispositivos Jetson AGX Thor y AGX Orin mediante el servidor nativo `pico-wemm`.
- Servicio de inferencia HTTP con endpoint de salud (`/runtime/healthcheck`) para orquestación y monitorización.
- Obtención de medios: `ffmpeg` y `ffprobe` estáticos arm64 permiten demux, remuestreo y extracción de metadatos de vídeo local.
- Descarga de medios remotos por HTTPS con `curl` y bundle de certificados mínimo.
- Despliegue sin Python y sin dependencias de sistema operativo, lo que reduce el consumo de disco y la superficie de ataque en el dispositivo.
- Separación de pesos y runtime: el modelo se descarga de revisiones fijadas, lo que permite fijar versiones y reproducir despliegues.
- Capacidades concretas del modelo (visión, audio, tool calling, agentes, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Análisis de vídeo en el borde con Jetson AGX Orin: desplegar `runtime-orin-jp7-0.1.0.tar.gz` en una unidad embarcada y procesar flujos locales con `ffmpeg`/`ffprobe` y el modelo `WeMM-Video-4B` descargado de su revisión fijada, sin servidor intermedio ni dependencias Python.
- Inferencia multimodal en Jetson AGX Thor: usar `runtime-thor-0.1.0.tar.gz` en la plataforma `sm_110a` para cargas con mayor exigencia de cómputo, con la variante `WeMM-Video-35BA3B`.
- Pipelines de vídeo en vehículos o robots: el binario nativo y la ausencia de Python simplifican el empaquetado en sistemas con espacio restringido y arranque rápido, donde `healthcheck` permite integración con supervisores.
- Entornos con requisitos de cumplimiento: al construirse `FROM scratch`, la imagen contiene una lista cerrada y auditable de componentes (CUDA Runtime, cuBLASLt, FFmpeg GPLv3, `curl` y el binario propio), lo que facilita revisiones de licencias y de superficie de ataque.
- Despliegue offline en planta industrial: los pesos pueden precargarse desde revisiones fijadas y el runtime ejecutarse sin salida a internet, usando `curl` solo cuando se permita la descarga de medios.
- Prototipado y evaluación de modelos WeMM-Video sobre hardware NVIDIA embebido: permite comparar 4B y 35BA3B en Thor y Orin manteniendo el mismo servidor de inferencia y el mismo procedimiento de descarga de pesos.
- Servicio de inspección de vídeo con orquestación externa: el endpoint de salud y la ausencia de capas de sistema operativo hacen viable el ciclo de vida gestionado por Kubernetes o un supervisor propio en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Plataformas soportadas: Jetson AGX Thor (`sm_110a`, JetPack 7.2 / CUDA 13.2, L4T 38.4+/39.x) y Jetson AGX Orin (`sm_87`, JetPack 7.2 / CUDA 13.2, L4T 39.x). Los binarios están compilados para esas capacidades de cómputo concretas.
- VRAM estimada: no disponible. Depende del modelo elegido (`WeMM-Video-4B` o `WeMM-Video-35BA3B`) y del tipo de cuantización, dato que no se publica en este repositorio.
- GPU de escritorio (A100, H100, RTX 4090): no soportadas por estos artefactos, que son builds arm64 para Tegra y Jetson.
- Compatibilidad con GPU de consumo: no aplica a este repositorio; no se distribuyen builds para arquitecturas de escritorio.
- Controladores: las bibliotecas del controlador NVIDIA/Tegra y `libcuda.so*` no se incluyen; se montan desde el host, por lo que la versión de controlador y JetPack del dispositivo debe corresponder a la indicada.
- Almacenamiento: el repositorio ocupa 1.0 GB; a ello hay que sumar el tamaño de los pesos descargados de upstream, no indicado.
- Opciones de despliegue: contenedores o archivos de runtime AIPod sobre Jetson con JetPack 7.2 y CUDA 13.2. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | WeMM-Video AIPod Runtime (este repo) | vLLM (servidor de inferencia GPU) | llama.cpp (inferencia en CPU/GPU) |
|---|---|---|---|
| Naturaleza | Runtime C++20/CUDA para Jetson, sin Python | Servidor de inferencia para GPU de servidor | Motor de inferencia con formatos GGUF |
| Plataformas | Jetson AGX Thor y AGX Orin (arm64, JetPack 7.2) | GPU NVIDIA de servidor (x86_64) | CPU, Apple Silicon, GPU de consumo |
| Pesos incluidos | No (se descargan de revisiones fijadas) | No | No |
| Licencia | No disponible el repo; componentes con licencias propias (NVIDIA EULA, GPLv3) | Apache 2.0 | MIT |
| Rendimiento publicado | No disponible | benchmarks públicos propios | benchmarks públicos propios |

No se dispone de datos de rendimiento ni de modelos comparables específicos dentro de la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos: sin acceso a `tencent/WeMM-Video-4B` o `tencent/WeMM-Video-35BA3B` en sus revisiones fijadas, el runtime no es funcional.
- La licencia del repositorio no está declarada. El uso comercial de los modelos subyacentes queda sujeto a los términos del repositorio y las model cards de Tencent WeMM-Video, que deben revisarse antes de producción.
- Las imágenes redistribuyen CUDA Runtime y cuBLASLt bajo la EULA de NVIDIA CUDA Toolkit y sus términos de redistribución comercial; conviene verificar el cumplimiento en despliegues comerciales.
- `ffmpeg` y `ffprobe` son builds estáticos bajo GPLv3 (FFmpeg 7.0.2, John Van Sickle). La GPLv3 impone obligaciones de distribución de código fuente y puede afectar a la distribución del producto que los integre.
- Los binarios están compilados para capacidades de cómputo concretas (`sm_110a`, `sm_87`); no funcionarán en otras GPUs ni en versiones de JetPack/CUDA distintas de las indicadas.
- Dependencia estricta del controlador del host: las bibliotecas NVIDIA/Tegra y `libcuda.so*` se montan desde el dispositivo, por lo que un desajuste de versión puede impedir el arranque.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y se creó el 2026-12-24, por lo que no hay evidencia pública de uso en producción.
- No se publican datos de sesgos, riesgo de alucinación, cobertura de idiomas ni límites de contexto; deben evaluarse sobre los modelos upstream.
- El contenido multimedia descargado con `curl` debe tratarse como no confiable: la imagen incluye `curl` y un bundle de certificados, pero no se documentan controles de validación de medios más allá de `ffprobe`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xxnuo/WeMM-Video-AIPod
- Modelo upstream `tencent/WeMM-Video-4B`: https://huggingface.co/tencent/WeMM-Video-4B
- Modelo upstream `tencent/WeMM-Video-35BA3B`: https://huggingface.co/tencent/WeMM-Video-35BA3B
- Modelo upstream `WeChat-Vision/WeMM-Video-4B`: https://huggingface.co/WeChat-Vision/WeMM-Video-4B
- Modelo upstream `WeChat-Vision/WeMM-Video-35BA3B`: https://huggingface.co/WeChat-Vision/WeMM-Video-35BA3B
- FFmpeg (builds estáticos arm64): https://johnvansickle.com/ffmpeg/
