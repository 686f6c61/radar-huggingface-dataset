# TrevSpacer/flux-3-image-klein_p150x1

## Resumen

`TrevSpacer/flux-3-image-klein_p150x1` es un paquete de ejecución (runtime bundle) para una única tarjeta Tenstorrent Blackhole P150 (`MeshShape(1, 1)`) que permite ejecutar el modelo de generación de imágenes Black Forest Labs FLUX 3 Image Klein, junto con un amplificador de prompts opcional Qwen3.5 9B PUP residente en la misma tarjeta. No es un modelo entrenado desde cero, sino un artefacto de despliegue que referencia los pesos originales de `black-forest-labs/flux-3-image-klein` y `black-forest-labs/flux-3-image-klein-pup` mediante `WeightsRef`, sin redistribuir pesos.

El interés técnico del paquete reside en que mantiene los seis modelos implicados residentes de forma simultánea en una sola P150 (unos 19,8 GiB asignados, con 12,4 GiB de DRAM libres), con latencias de 3,8–4,0 s a 1024×1024 y 9,3 s a 2048×1120 con 16 pasos. Incluye cuatro kernels C++ de `ttnn.generic_op` en FP32 completo para Blackhole y un VAE Conv3d/Welford con 56,0 dB, además de soporte de image-to-image con hasta diez imágenes de referencia.

Está orientado a desarrolladores que quieran servir FLUX 3 Image Klein sobre hardware Tenstorrent mediante `tt-metal`, con soporte para nodos personalizados de ComfyUI y un servidor HTTP propio (`tt-flux3-server`). La licencia del repositorio es Apache 2.0, pero el uso de los pesos referenciados exige aceptar previamente la licencia de Black Forest Labs en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de ejecución sobre `tt-metal`/`ttnn` para el modelo base FLUX 3 Image Klein; incluye kernels C++ `ttnn.generic_op` y VAE Conv3d/Welford) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el paquete menciona kernels en FP32 completo para Blackhole; no se detallan esquemas de cuantizacion del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (repositorio); los pesos referenciados requieren aceptar la licencia de Black Forest Labs en Hugging Face |
| Formato de pesos | No redistribuye pesos; referencia `black-forest-labs/flux-3-image-klein` y `black-forest-labs/flux-3-image-klein-pup` mediante `WeightsRef` |

## Arquitectura y entrenamiento

El artefacto no documenta la arquitectura interna del modelo base FLUX 3 Image Klein ni su proceso de entrenamiento (tokens, composición del dataset, RLHF/DPO u otras técnicas). Lo que sí describe es la capa de ejecución: un bundle para una sola tarjeta Tenstorrent Blackhole P150 con `MeshShape(1, 1)`, ejecutado sobre `tt-metal` v0.81.1, que mantiene simultáneamente residentes los seis modelos que componen el pipeline (modelo de difusión, VAE, codificadores y el amplificador de prompts Qwen3.5 9B PUP).

Las innovaciones técnicas destacadas del paquete son cuatro kernels C++ `ttnn.generic_op` en FP32 completo específicos para Blackhole, un VAE Conv3d/Welford con una métrica de 56,0 dB, y un coste de setup de 0,001 s en caso de acierto de traza (trace-hit). El pipeline admite tanto text-to-image como image-to-image con múltiples referencias (hasta diez imágenes).

## Capacidades

- Generación de imágenes texto-a-imagen (text-to-image) con FLUX 3 Image Klein.
- Generación imagen-a-imagen (image-to-image) con soporte multi-referencia de hasta diez imágenes; el ejemplo documentado combina 2K con tres referencias personalizadas en 14,5 s.
- Amplificación de prompts opcional en tarjeta mediante Qwen3.5 9B PUP.
- Resoluciones soportadas en los ejemplos: 1024×1024 (1K) y 2048×1120 (2K `ultra`).
- Control de pasos de muestreo: 16 pasos en modo `ultra` y 10 pasos en modo `direct10`.
- Servidor HTTP propio (`tt-flux3-server`) con flags de configuración y warmup.
- Integración con ComfyUI mediante nodos personalizados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos de los del modelo base (no disponible).

## Casos de uso

- Prototipado de generación de imágenes en hardware Tenstorrent: el paquete permite levantar un servidor local (`tt-flux3-server --warmup`) sobre una P150 y generar imágenes a 1K en 3,8–4,0 s, útil para evaluar el rendimiento de Blackhole en cargas de difusión.
- Producción de imágenes a 2K con control de pasos: el modo `ultra` a 2048×1120 con 16 pasos (9,3 s) o el modo `direct10` con 10 pasos (5,4 s) permiten ajustar calidad frente a latencia según el caso.
- Edición de imágenes con múltiples referencias: el soporte I2I con hasta diez imágenes de referencia encaja en flujos de trabajo de composición, variaciones de producto o consistencia de personaje.
- Integración en pipelines de ComfyUI: los nodos personalizados permiten insertar el modelo en grafos de generación ya existentes sin escribir código de servidor.
- Mejora automática de prompts: el amplificador Qwen3.5 9B PUP residente en la misma tarjeta permite reescribir prompts cortos antes de la difusión sin un salto de red ni un segundo dispositivo.
- Despliegue en entornos con restricciones de memoria: al mantener los seis modelos en unos 19,8 GiB con 12,4 GiB de DRAM libres en una sola P150, el paquete sirve para escenarios donde no hay margen para cargar y descargar modelos entre peticiones.
- Evaluación comparativa de kernels: los cuatro kernels C++ `ttnn.generic_op` en FP32 y el VAE Conv3d/Welford sirven como referencia para medir el impacto de kernels personalizados en Blackhole.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos de rendimiento aportados por la model card son métricas de latencia y memoria del paquete de ejecución:

| Metrica | Valor |
|---|---|
| Latencia a 1024×1024 (1K) | 3,8–4,0 s |
| Latencia a 2048×1120 (2K `ultra`, 16 pasos) | 9,3 s |
| Latencia en modo `direct10` (10 pasos) | 5,4 s |
| I2I 2K con 3 referencias personalizadas | 14,5 s |
| Memoria asignada (6 modelos en 1× P150) | ~19,8 GiB |
| DRAM libre | ~12,4 GiB |
| Setup en trace-hit | 0,001 s |
| Metrica del VAE Conv3d/Welford | 56,0 dB |

## Requisitos de hardware

- Hardware objetivo: una única tarjeta Tenstorrent Blackhole P150 con `MeshShape(1, 1)`; no se documenta soporte para otras tarjetas Tenstorrent ni para GPU convencionales.
- Memoria: aproximadamente 19,8 GiB asignados para los seis modelos residentes, con 12,4 GiB de DRAM libres en el ejemplo documentado.
- Entorno de software: `tt-metal` v0.81.1 (`TT_METAL_HOME`), instalación del paquete con `pip install -e .` y variables `TT_VISIBLE_DEVICES=0` y `TT_METAL_INSPECTOR=0` en el ejemplo de arranque.
- Despliegue: servidor propio `tt-flux3-server` con `--host`, `--port` y `--warmup`; también mediante nodos personalizados de ComfyUI.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, ni requisitos de VRAM para GPU NVIDIA o AMD.
- Latencia y throughput: las latencias por imagen se indican en la sección de benchmarks; no se documenta throughput agregado bajo carga concurrente.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada (no se detallan parámetros, contexto ni resultados de benchmarks del modelo base FLUX 3 Image Klein ni de alternativas). La única comparación posible es de tipo de artefacto:

| Modelo | Tipo | Hardware objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `TrevSpacer/flux-3-image-klein_p150x1` | Bundle de ejecución sobre `tt-metal` | 1× Tenstorrent Blackhole P150 | Apache 2.0 (repositorio); pesos con licencia de Black Forest Labs | Hugging Face y GitHub (`TrevSpacer/tt-flux3-1p150`) |
| `black-forest-labs/flux-3-image-klein` | Modelo base (pesos) | No disponible | Licencia de Black Forest Labs (aceptación en Hugging Face) | Hugging Face |
| `black-forest-labs/flux-3-image-klein-pup` | Amplificador de prompts (pesos) | No disponible | Licencia de Black Forest Labs (aceptación en Hugging Face) | Hugging Face |

## Limitaciones y advertencias

- El paquete no redistribuye pesos: es necesario aceptar la licencia de Black Forest Labs en Hugging Face antes de descargar `black-forest-labs/flux-3-image-klein` (y opcionalmente `flux-3-image-klein-pup`). La licencia Apache 2.0 del repositorio no cubre esos pesos.
- Dependencia estricta de hardware Tenstorrent Blackhole P150 y de `tt-metal` v0.81.1; no hay indicios de portabilidad a GPU u otras plataformas.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma del modelo base; al ser un modelo de generación de imágenes, el riesgo de alucinación se traslada a fidelidad visual respecto al prompt, sin métricas publicadas.
- No se documentan esquemas de cuantización ni requisitos de memoria para configuraciones distintas de la descrita (seis modelos residentes, ~19,8 GiB).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (2026-12-20), por lo que no hay historial de uso ni validación comunitaria.
- Las latencias publicadas corresponden a los modos y resoluciones indicados; no se documenta comportamiento bajo concurrencia, con lotes mayores ni con prompts de longitud extrema.
- El ejemplo de arranque desactiva el inspector (`TT_METAL_INSPECTOR=0`) y fija `TT_VISIBLE_DEVICES=0`; no se detallan implicaciones de estas variables en entornos multi-tarjeta.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/flux-3-image-klein_p150x1
- Repositorio fuente: https://github.com/TrevSpacer/tt-flux3-1p150
- Release v1.0.0: https://github.com/TrevSpacer/tt-flux3-1p150/releases/tag/v1.0.0
- Discusión en tt-metal: https://github.com/tenstorrent/tt-metal/discussions/70654
- Perfil del autor: https://github.com/TrevSpacer
- Modelo base: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Modelo base (PUP): https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
