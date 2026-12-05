# OpenBloom/runtime-releases

## Resumen

OpenBloom/runtime-releases no es un modelo de IA, sino un repositorio de artefactos de ejecución (runtimes) que la aplicación de escritorio OpenBloom descarga y aprovisiona durante la instalación. Contiene binarios y bundles de motores de inferencia para servir modelos de pesos abiertos en local: una compilación propia de llama.cpp (llama-server, CUDA 12.8), una compilación de stable-diffusion.cpp (sd-server, CPU) y KrisKross, la compilación de OpenBloom del runtime de inferencia MOSS-TTS (fork de llama.cpp de OpenMOSS más el tokenizador de audio MOSS en ONNX).

El repositorio no aloja pesos de modelos. Su función es distribuir las herramientas que permiten ejecutar modelos en el dispositivo (on-device): chat y ASR mediante llama-server, generación de imágenes mediante sd-server y síntesis de voz mediante KrisKross. Cada artefacto está fijado por hash sha256 y el instalador que lo consume falla de forma cerrada ante cualquier desviación, lo que lo convierte en una pieza de infraestructura de distribución más que en un modelo evaluable.

Es relevante para desarrolladores que quieran reproducir el stack local de OpenBloom o reutilizar sus compilaciones (por ejemplo, el build CUDA de llama.cpp b12110 o el fork de MOSS-TTS), así como para entender cómo se empaquetan y verifican runtimes de inferencia en aplicaciones de escritorio. El dato de "parámetros totales" que aparece en los metadatos del repo (2.020.775.936) no corresponde a un modelo servido aquí, ya que la model card indica explícitamente que no hay pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de runtimes, no de pesos). Incluye llama.cpp (transformer-based LLM/ASR), stable-diffusion.cpp (difusión) y fork de MOSS-TTS |
| Parametros totales | No disponible como modelo; los metadatos del repo indican 2.020.775.936, pero la model card afirma que no contiene pesos |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende del modelo que sirva cada runtime) |
| Tipos de cuantizacion | No disponible como especificación del repo; llama-server soporta los formatos GGUF que implemente llama.cpp b12110 |
| Idiomas soportados | No disponible |
| Licencia | Mixta MIT / Apache-2.0 (mixed-mit-apache-2.0); cada artefacto conserva la licencia de su upstream |
| Formato de pesos | No contiene pesos. Artefactos: tar.gz (llama-server, sd-server) y tar.zst (KrisKross); los pesos servidos viven en repos aparte (p. ej. GGUF en OpenBloom/MOSS-TTS-Realtime-GGUF) |

## Arquitectura y entrenamiento

Este repositorio no entrena ni publica modelos, por lo que no hay arquitectura de red ni datos de entrenamiento propios. Lo que distribuye son compilaciones de motores de inferencia: llama-server b12110 (llama.cpp v0.9.0 con CUDA 12.8, fusionado con su bundle de cudart en un único artefacto plano) para chat y ASR; sd-server en el commit 5dcfa79 de stable-diffusion.cpp (build CPU) para servir modelos de difusión tipo SD/SDXL/Flux sobre una API HTTP en loopback; y KrisKross (versiones 1.0.0 a 2.1.1) para MOSS-TTS, construido a partir del fork de llama.cpp de OpenMOSS (tag openbloom-realtime-e1) más el MOSS Audio Tokenizer en ONNX, con variantes CPU y CUDA 12.

La innovación técnica relevante no está en el aprendizaje sino en el empaquetado y la integridad de la cadena de suministro: cada bundle incluye un MANIFEST.json con el sha256 de cada componente, cada familia de versiones lleva un SHA256SUMS y el instalador consume un sha256 fijado con fallo cerrado. Los artefactos son públicos y descargables sin autenticación (requisito del downloader de OpenBloom) y están direccionados por contenido; la política del repo prohíbe reescribir versiones publicadas y exige publicar rutas versionadas nuevas.

## Capacidades

- Servir modelos de lenguaje y ASR en local mediante llama-server (build CUDA 12.8 de llama.cpp b12110).
- Generación de imágenes text-to-image con modelos de difusión SD/SDXL/Flux mediante sd-server sobre API HTTP en loopback.
- Síntesis de voz (TTS) en tiempo real con el runtime KrisKross basado en MOSS-TTS, con variantes CPU y CUDA.
- Verificación criptográfica de artefactos mediante MANIFEST.json y SHA256SUMS con política fail-closed.
- Distribución desatendida y sin autenticación apta para el downloader de la aplicación OpenBloom.
- No incluye capacidades de modelo propias (no hay pesos, no hay tool calling ni agentes definidos en este repo).

## Casos de uso

- Reproducir el stack local de OpenBloom: descargar llama-server b12110 y sd-server 5dcfa79 con los hashes indicados para montar un entorno de inferencia en local idéntico al que aprovisiona la aplicación.
- Integrar chat y ASR en una aplicación de escritorio: usar el artefacto llama-server con CUDA 12.8 como sidecar de conversación y transcripción, aprovechando que viene fusionado con cudart y evita gestionar dependencias CUDA por separado.
- Generación de imágenes offline: desplegar sd-server en CPU para servir modelos SD/SDXL/Flux sobre loopback en equipos sin GPU, útil en portátiles o entornos restringidos.
- TTS en tiempo real: emplear KrisKross 2.1.1 (CPU) o la variante CUDA junto con los pesos GGUF de OpenBloom/MOSS-TTS-Realtime-GGUF para añadir voz sintética a un asistente local.
- Cadena de suministro verificable: reutilizar el esquema MANIFEST.json + SHA256SUMS como referencia para pinchar artefactos en pipelines de CI/CD con verificación fail-closed.
- Auditoría y compliance de dependencias: revisar la tabla de atribución upstream (llama.cpp MIT, stable-diffusion.cpp MIT, MOSS-TTS y tokenizador Apache-2.0) para validar licencias antes de redistribuir.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el repositorio en sí; depende del modelo que sirva cada runtime. llama-server requiere una GPU compatible con CUDA 12.8; sd-server es un build CPU y no requiere GPU.
- GPU recomendadas: no disponible de forma específica; el artefacto llama-server está compilado para CUDA 12.8, por lo que necesita una GPU NVIDIA con driver compatible con CUDA 12.8.
- Cabe en GPU de consumo: no disponible como dato del repo; la viabilidad depende del modelo GGUF cargado en llama-server.
- Opciones de despliegue: llama-server (llama.cpp b12110), sd-server (stable-diffusion.cpp 5dcfa79), KrisKross (MOSS-TTS, CPU y CUDA 12). Formatos de artefacto: tar.gz y tar.zst para Linux amd64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Criterio | OpenBloom/runtime-releases | llama.cpp upstream (ggml-org) | stable-diffusion.cpp upstream (leejet) |
|---|---|---|---|
| Tipo | Repositorio de runtimes empaquetados | Motor de inferencia LLM | Motor de inferencia de difusión |
| Pesos incluidos | No | No | No |
| Builds propios | Sí (CUDA 12.8, CPU; fork MOSS-TTS) | Sí (oficial) | Sí (oficial) |
| Verificación de integridad | MANIFEST.json + SHA256SUMS fail-closed | No estandarizada en el repo | No estandarizada en el repo |
| Licencia | Mixta MIT / Apache-2.0 | MIT | MIT |
| Disponibilidad | Hugging Face (público, sin auth) | GitHub | GitHub |

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni permite evaluar calidad de generación, razonamiento o fidelidad. Cualquier expectativa de rendimiento de modelo es inaplicable a este repo.
- Los metadatos de Hugging Face declaran 2.020.775.936 parámetros y pipeline text-to-image, lo que contradice la model card; conviene tratar esos campos como ruido de metadatos, no como especificación real.
- La licencia es mixta (MIT para llama.cpp y stable-diffusion.cpp; Apache-2.0 para componentes de OpenMOSS) y cada artefacto conserva la de su upstream; verificar antes de uso comercial o redistribución.
- Solo se publican artefactos para Linux amd64 (tar.gz/tar.zst); no se indican builds para macOS ni Windows en la información disponible.
- El repositorio debe permanecer público y sin autenticación por requisito del downloader; no debe gatearse.
- No se deben reescribir versiones publicadas en su sitio: la política exige nuevas rutas versionadas, lo que implica disciplina de versionado en producción.
- Los modelos servidos por los sidecars se publican en repos aparte bajo sus propias licencias; el soporte y la responsabilidad de esos pesos recaen en sus autores.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenBloom/runtime-releases
- Pesos GGUF de MOSS-TTS: https://huggingface.co/OpenBloom/MOSS-TTS-Realtime-GGUF
- llama.cpp upstream: https://github.com/ggml-org/llama.cpp
- stable-diffusion.cpp upstream: https://github.com/leejet/stable-diffusion.cpp
- Fork de llama.cpp de OpenBloom (OpenMOSS): https://codeberg.org/OpenBloom/llama.cpp
- MOSS-TTS: https://huggingface.co/OpenMOSS-Team/MOSS-TTS
- MOSS Audio Tokenizer ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-ONNX
