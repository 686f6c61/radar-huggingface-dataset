# OpenBloom/runtime-releases

## Resumen

OpenBloom/runtime-releases no es un modelo de inteligencia artificial, sino un repositorio de artefactos de ejecución (runtimes) precompilados que la aplicación de escritorio OpenBloom descarga e instala para servir modelos de pesos abiertos en local. Publicado por OpenBloom en noviembre de 2026 y actualizado a finales de diciembre de 2026, el repositorio ocupa 95,6 GB y reúne binarios y grafos de inferencia, no pesos de terceros: el propio autor lo describe como "engines and bundles" que se aprovisionan en el momento de la instalación.

El contenido se organiza en cuatro familias: `llama-server` (compilación CUDA 12.8 de llama.cpp en el tag b12110, v0.9.0, fusionada con su bundle de cudart, usada como sidecar de chat y ASR), `sd-server` (compilación CPU de stable-diffusion.cpp en el commit 5dcfa79, sidecar de generación de imágenes con API HTTP en loopback), `KrisKross` (compilación de OpenBloom del runtime de inferencia MOSS-TTS sobre un fork de llama.cpp de OpenMOSS más el tokenizador de audio MOSS en ONNX, con variantes CPU y CUDA 12) y `bloomstudio-ai` (grafo ONNX de superresolución basado en Real-ESRGAN, `realesr-general-x4v3.onnx`).

La relevancia del repositorio radica en su política de integridad y en su rol dentro del ecosistema on-device: cada artefacto está direccionado por contenido y verificado mediante un `MANIFEST.json` con hashes SHA-256, y el instalador falla de forma cerrada ante cualquier divergencia. Para desarrolladores que distribuyan aplicaciones de escritorio con inferencia local (texto, imagen, TTS, superresolución), este repositorio sirve como referencia de empaquetado reproducible de runtimes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: repositorio de runtimes precompilados (llama.cpp, stable-diffusion.cpp, ONNX Runtime) |
| Parametros totales | No disponible (el repositorio no aloja pesos de modelos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (depende del modelo servido por cada sidecar) |
| Tipos de cuantizacion | No disponible como dato propio del repositorio; los runtimes sirven GGUF y ONNX |
| Idiomas soportados | No disponible |
| Licencia | Mixta: MIT (llama-server, sd-server, KrisKross), Apache-2.0 (tokenizer y MOSS-Audio-Tokenizer-ONNX), BSD-3-Clause (grafo Real-ESRGAN) |
| Formato de pesos | No aplica al repositorio: los artefactos son binarios ejecutables (`.tar.gz`, `.tar.zst`) y un grafo ONNX (`realesr-general-x4v3.onnx`) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por OpenBloom, sino cuatro piezas de infraestructura de inferencia. `llama-server` es una compilación propia de llama.cpp (tag upstream `b12110`, versión 0.9.0) con CUDA 12.8, fusionando la librería con el bundle de cudart en un único artefacto plano; actúa como sidecar de chat y ASR. `sd-server` es una compilación CPU de stable-diffusion.cpp en el commit `5dcfa79` (etiqueta `master-1104-5dcfa79`) que sirve modelos de difusión SD, SDXL y Flux-clase mediante una API HTTP en loopback. `KrisKross` es la compilación de OpenBloom del runtime de inferencia de MOSS-TTS, que combina el fork de llama.cpp de OpenMOSS (tag `openbloom-realtime-e1`) con el MOSS Audio Tokenizer en formato ONNX, disponible en variante CPU y CUDA 12.

El único artefacto con pesos embebidos es `bloomstudio-ai/1.0.0/realesr-general-x4v3.onnx`, un grafo de superresolución SRVGGNetCompact con factor de escala x4 y altura y anchura dinámicas, exportado a ONNX por OpenBloom a partir del checkpoint oficial `realesr-general-x4v3.pth` de Real-ESRGAN v0.2.5.0. Según la model card, el checkpoint se exporta tal cual y nunca se reentrena; los derechos de la arquitectura y de los pesos pertenecen a los autores de Real-ESRGAN. No hay datos de entrenamiento, RLHF, DPO ni innovaciones de decodificación especulativa declarados para este repositorio.

## Capacidades

- Suministro de binarios de inferencia local verificables por hash SHA-256 mediante `MANIFEST.json` y archivos `SHA256SUMS` por familia y versión.
- Servicio de chat y reconocimiento automático de voz (ASR) como sidecar vía `llama-server` (llama.cpp b12110, CUDA 12.8).
- Servicio de generación de imágenes en local con modelos de difusión SD, SDXL y Flux-clase mediante `sd-server` sobre API HTTP en loopback.
- Servicio de texto a voz (TTS) en tiempo real con el runtime `KrisKross`, basado en el fork de llama.cpp de OpenMOSS y el MOSS Audio Tokenizer en ONNX, en variantes CPU y CUDA 12.
- Superresolución de imágenes con factor x4 y dimensiones dinámicas mediante el grafo ONNX `realesr-general-x4v3.onnx` servido por el sidecar de onnxruntime del motor BloomStudio AI.
- Descarga sin autenticación: todos los artefactos son públicos y recuperables sin credenciales, requisito explícito del descargador de OpenBloom.
- Política de inmutabilidad: las versiones publicadas no se reescriben en su sitio; cualquier cambio se publica como nueva ruta versionada.

## Casos de uso

- Distribución reproducible de inferencia local en aplicaciones de escritorio: el instalador fija un SHA-256 por artefacto y falla de forma cerrada ante cualquier divergencia, de modo que el binario que se ejecuta en la máquina del usuario es exactamente el que el fabricante publicó.
- Chat y asistencia offline como sidecar: `llama-server` expone un endpoint local con llama.cpp b12110 compilado contra CUDA 12.8, adecuado para aplicaciones que quieran conversación y ASR sin dependencia de la nube.
- Generación de imágenes en local para herramientas de diseño o prototipado: `sd-server` sirve modelos SD, SDXL y Flux-clase sobre una API HTTP en loopback, lo que permite integrar difusión en una app de escritorio sin exponer el puerto a la red.
- Texto a voz en tiempo real para asistentes y accesibilidad: el runtime `KrisKross` implementa MOSS-TTS con el tokenizador de audio en ONNX y dispone de variantes CPU y CUDA 12, cubriendo equipos con y sin GPU.
- Reescalado de imágenes x4 en flujos de publicación: el grafo `realesr-general-x4v3.onnx` con altura y anchura dinámicas permite ampliar capturas o miniaturas antes de subirlas a una plataforma, integrado mediante onnxruntime.
- Auditoría y verificación de cadena de suministro: equipos de seguridad pueden descargar los binarios sin autenticación, comparar los hashes publicados en la model card y validar que un despliegue no ha sido manipulado.
- Empaquetado de CI/CD para builds multiplataforma: los bundles planos en `.tar.gz` y `.tar.zst` simplifican la inclusión del runtime en pipelines de empaquetado de aplicaciones de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no describe modelos evaluables por MMLU, HumanEval o GSM8K; su contenido son binarios de inferencia y un grafo de superresolución.

## Requisitos de hardware

- No aplica un cálculo de VRAM por parámetros: el repositorio no aloja pesos, y el consumo depende exclusivamente de los modelos GGUF u ONNX que el usuario cargue en cada sidecar.
- `llama-server` b12110 requiere una GPU compatible con CUDA 12.8; para ejecuciones sin GPU existe `sd-server`, pero la model card no declara variante CPU de `llama-server`.
- `sd-server` 5dcfa79 está compilado solo para CPU; no se publica variante CUDA en la información disponible.
- `KrisKross` 2.1.1 se ofrece en variante CPU (`kriskross-2.1.1-linux-amd64.tar.zst`) y en variantes CUDA 12; la model card no concreta qué GPU mínimas exige la variante CUDA.
- `bloomstudio-ai` 1.0.0 (`realesr-general-x4v3.onnx`) se sirve mediante onnxruntime y la información disponible no especifica si requiere aceleración por GPU.
- Opciones de despliegue: llama.cpp / llama-server para chat y ASR, stable-diffusion.cpp para difusión, el runtime MOSS-TTS vía `KrisKross` para TTS y onnxruntime para el grafo de superresolución.
- Latencia y throughput: no disponibles; la model card no publica mediciones ni por modelo servido ni por cuantización.
- Almacenamiento: el repositorio completo ocupa 95,6 GB, por lo que conviene descargar solo la familia y versión necesarias en lugar de clonar todo el contenido.

## Comparativa con modelos similares

| Aspecto | OpenBloom/runtime-releases | ggml-org/llama.cpp (releases) | leejet/stable-diffusion.cpp | OpenMOSS-Team/MOSS-TTS |
|---|---|---|---|---|
| Tipo de artefacto | Runtimes precompilados + grafo ONNX propio | Código fuente y releases de llama.cpp | Código fuente de inferencia SD | Modelo y pesos TTS |
| Pesos incluidos | Solo el grafo Real-ESRGAN ONNX | No | No | Sí |
| Verificación de integridad | MANIFEST.json + SHA256SUMS + fail-closed | No especificada en la información disponible | No especificada en la información disponible | No disponible |
| Licencia | Mixta MIT / Apache-2.0 / BSD-3-Clause | MIT | MIT | Apache-2.0 |
| Variantes CUDA 12 | Sí (llama-server, KrisKross) | No disponible | No disponible | No disponible |
| Acceso sin autenticación | Sí, requisito del descargador | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Este repositorio no contiene pesos de terceros; la calidad, los sesgos y el riesgo de alucinación dependen íntegramente de los modelos que se sirvan en cada sidecar y no pueden evaluarse aquí.
- El pipeline declarado en la ficha de Hugging Face es `text-to-image`, pero el repositorio aloja runtimes de chat, ASR, difusión, TTS y superresolución; conviene no interpretar metadatos de la interfaz como descripción del contenido.
- La licencia es mixta (MIT para los runtimes, Apache-2.0 para el tokenizador y el MOSS Audio Tokenizer ONNX, BSD-3-Clause para el grafo Real-ESRGAN); cualquier uso comercial debe revisar el `LICENSE` y las atribuciones upstream antes de redistribuir.
- El grafo `realesr-general-x4v3.onnx` incorpora pesos entrenados con derechos de los autores de Real-ESRGAN y se exporta sin reentrenar; su redistribución está sujeta a BSD-3-Clause y a las condiciones de atribución.
- Los binarios publicados son de Linux amd64 (nombres `linux-amd64`); la información disponible no declara artefactos para macOS ni Windows.
- El alcance del recuento de parámetros no está verificado y el repositorio no declara tamaños de pesos, por lo que no debe inferirse VRAM a partir de los 95,6 GB totales.
- La política de inmutabilidad prohíbe reescribir versiones publicadas; consumir rutas sin versión (por ejemplo, alias genéricos) supone riesgo de obtener un artefacto distinto al auditado.
- No hay datos de idiomas, benchmarks ni latencias en la información disponible.
- El repositorio se actualizó por última vez el 27 de diciembre de 2026 y cuenta con 10 descargas, lo que indica una adopción muy baja y, por tanto, poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenBloom/runtime-releases
- Modelo GGUF de MOSS-TTS servido por el runtime KrisKross: https://huggingface.co/OpenBloom/MOSS-TTS-Realtime-GGUF
- Upstream llama.cpp: https://github.com/ggml-org/llama.cpp
- Upstream stable-diffusion.cpp: https://github.com/leejet/stable-diffusion.cpp
- Fork de llama.cpp de OpenBloom (OpenMOSS): https://codeberg.org/OpenBloom/llama.cpp
- Tokenizador MOSS-TTS (upstream): https://huggingface.co/OpenMOSS-Team/MOSS-TTS
- MOSS Audio Tokenizer ONNX (upstream): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-ONNX
- Real-ESRGAN (upstream): https://github.com/xinntao/Real-ESRGAN
- Licencia del repositorio: https://huggingface.co/OpenBloom/runtime-releases/blob/main/LICENSE
