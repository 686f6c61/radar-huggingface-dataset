# xxnuo/Vidu-S3-Avatar-Mini-AIPod

## Resumen

Vidu-S3-Avatar-Mini-AIPod es un repositorio de distribución de runtimes precompilados para ejecutar el modelo Vidu-S3 Avatar Mini en dispositivos NVIDIA Jetson, publicado por el usuario xxnuo. No contiene un modelo entrenado desde cero, sino dos archivos tar.gz con el runtime `pico-vidu` (sin Python ni PyTorch) para Jetson AGX Thor (`sm_110a`) y Jetson AGX Orin (`sm_87`). Los pesos del modelo no se alojan en este repositorio: se referencian desde el repositorio upstream `locraftapp/vidu-s3-avatar-mini-int4` en el commit `30d223fc2caafceb1785193a38465d8ca0ea8bad`, un subconjunto NVFP4 de 27 ficheros (~19,75 GiB).

Su relevancia radica en que facilita el despliegue en el borde (edge) de un modelo de avatar cuantizado a int4/NVFP4 sobre Jetson, un escenario habitual en robótica, kioskos interactivos y asistentes locales sin dependencias de Python/PyTorch. El repositorio completo ocupa 28,8 GB, mayoritariamente por los runtimes empaquetados con las bibliotecas CUDA, cuDNN y TensorRT. No se dispone de información sobre arquitectura, número de parámetros, contexto ni idiomas del modelo subyacente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | NVFP4 (subconjunto int4 referenciado desde `locraftapp/vidu-s3-avatar-mini-int4`) |
| Idiomas soportados | No disponible |
| Licencia | vidu-s3-community-model-license (etiquetada en Hugging Face como `license:other`) |
| Formato de pesos | No disponible (los pesos residen en el repo upstream; este repo contiene archivos `.tar.gz` con el runtime) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo (transformer, MoE, híbrido, SSM, etc.), el número de parámetros ni el proceso de entrenamiento en la información disponible. Este repositorio no contiene el modelo en sí, sino el runtime de inferencia `pico-vidu` empaquetado para dos plataformas Jetson: AGX Thor (arquitectura `sm_110a`, CUDA 13.2, cuDNN 9.20, TensorRT 10.16.2) y AGX Orin (arquitectura `sm_87`, JetPack 7.2 / L4T R39.x, CUDA 13.2, cuDNN 9.20, TensorRT 10.16.2). El diseño sin Python ni PyTorch sugiere un runtime basado en TensorRT nativo, orientado a latencia baja y despliegue reproducible en sistemas embebidos.

Los artefactos son `runtime/runtime-thor-0.3.1.tar.gz` y `runtime/runtime-orin-jp7-0.3.1.tar.gz`, versión 0.3.1. El runtime incluye componentes de terceros: FFmpeg estático 7.0.2 bajo GPLv3, curl, glibc y bibliotecas de NVIDIA CUDA/cuDNN/TensorRT, cada una sujeta a sus licencias correspondientes.

## Capacidades

- Ejecución de inferencia del modelo Vidu-S3 Avatar Mini cuantizado a NVFP4 sobre Jetson AGX Thor y AGX Orin.
- Runtime sin Python ni PyTorch, basado en archivos nativos.
- Inferencia acelerada mediante TensorRT 10.16.2 y CUDA 13.2.
- Procesamiento de vídeo/audio implícito por la inclusión de FFmpeg 7.0.2 estático en el runtime (capacidad inferida por la dependencia; no confirmada por documentación).
- Generación de texto o razonamiento: no disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en Jetson AGX Thor: usar el archivo `runtime-thor-0.3.1.tar.gz` para ejecutar el modelo en dispositivos Thor con CUDA 13.2, TensorRT 10.16.2 y cuDNN 9.20, sin necesidad de instalar Python ni PyTorch en el sistema.
- Despliegue en Jetson AGX Orin con JetPack 7.2 / L4T R39.x: emplear `runtime-orin-jp7-0.3.1.tar.gz` para entornos de producción con versión fija de JetPack, reduciendo variabilidad entre despliegues.
- Kioskos interactivos o entornos de borde sin gestión de dependencias Python: el formato autocontenido `tar.gz` permite copiar, descomprimir y ejecutar, simplificando el mantenimiento en flotas de dispositivos.
- Integración en pipelines de vídeo en borde: la inclusión de FFmpeg estático permite procesar flujos de vídeo/audio junto con la inferencia en un único runtime.
- Reproducibilidad de despliegues: el runtime fija versiones exactas de CUDA (13.2), cuDNN (9.20), TensorRT (10.16.2) y los pesos del commit `30d223fc2caafceb1785193a38465d8ca0ea8bad`, lo que permite auditoría y versionado estricto.
- Prototipado de avatares en robótica o dispositivos autónomos: con un modelo cuantizado a NVFP4 (~19,75 GiB), se puede desplegar avatar/animación en Jetson sin depender de servidores en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No hay datos de latencia, throughput, calidad perceptual ni comparativas cuantitativas.

## Requisitos de hardware

- GPU de destino: NVIDIA Jetson AGX Thor (`sm_110a`) o NVIDIA Jetson AGX Orin (`sm_87`, JetPack 7.2 / L4T R39.x).
- Memoria: los pesos NVFP4 referenciados desde el repo upstream ocupan ~19,75 GiB; se necesita al menos esa cantidad de memoria unificada disponible para los pesos, más overhead del runtime.
- Compatibilidad con GPUs de consumo (RTX 4090, etc.): los runtimes están compilados específicamente para `sm_110a` y `sm_87`, por lo que no se declara soporte para GPUs de escritorio.
- Versiones de dependencias: CUDA 13.2, cuDNN 9.20, TensorRT 10.16.2. El runtime de Orin requiere JetPack 7.2 / L4T R39.x.
- Opciones de despliegue: el repositorio distribuye runtimes nativos `tar.gz`; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se dispone de información sobre modelos comparables (otros runtimes de avatar para Jetson o modelos de avatar equivalentes).

## Limitaciones y advertencias

- Los artefactos están compilados exclusivamente para `sm_110a` (Thor) y `sm_87` (Orin); en otras GPU no se garantiza (ni se documenta) funcionamiento.
- La licencia es `vidu-s3-community-model-license` (etiquetada como `license:other` en Hugging Face). El uso comercial está sujeto a los términos específicos de esa licencia, que no se detallan en la información disponible; es necesario revisar `LICENSE` y `NOTICE` en el repositorio.
- Los componentes de terceros incluidos (FFmpeg 7.0.2 GPLv3, curl, glibc, CUDA/cuDNN/TensorRT) imponen obligaciones adicionales de licencia.
- El repositorio no contiene pesos propios; depende de otro repositorio (`locraftapp/vidu-s3-avatar-mini-int4`) en un commit fijo. La disponibilidad de ese upstream condiciona el despliegue.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni evaluación de calidad. Para usos en producción que requieran estas garantías será necesario evaluar el modelo upstream directamente.
- El autor del repositorio (xxnuo) no es necesariamente el autor original del modelo; conviene verificar la cadena de custodia y soporte antes de usarlo en producción.
- El tamaño del repo (28,8 GB) incluye runtimes con bibliotecas NVIDIA pesadas; la descarga y el almacenamiento en dispositivos de borde deben planificarse.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/xxnuo/Vidu-S3-Avatar-Mini-AIPod
- Repositorio upstream de pesos referenciado: https://huggingface.co/locraftapp/vidu-s3-avatar-mini-int4 (commit `30d223fc2caafceb1785193a38465d8ca0ea8bad`)
- Licencia: archivo `LICENSE` y `NOTICE` dentro del propio repositorio.
- No se han encontrado otros enlaces (paper, blog, demo) en la información disponible.
