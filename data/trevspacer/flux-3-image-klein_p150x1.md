# TrevSpacer/flux-3-image-klein_p150x1

## Resumen

`TrevSpacer/flux-3-image-klein_p150x1` es un paquete de ejecución (runtime bundle) para una única tarjeta Tenstorrent Blackhole P150 (`MeshShape(1, 1)`) que permite ejecutar FLUX 3 Image Klein de Black Forest Labs, junto con el upsampler de prompts Qwen3.5 9B PUP y un ViT de 27 capas, todo residente en la misma tarjeta. Lo publica el desarrollador independiente TrevSpacer y no redistribuye pesos: referencia el modelo base de Hugging Face mediante `WeightsRef`.

El proyecto resuelve la inferencia local de texto-a-imagen e imagen-a-imagen sobre hardware Tenstorrent (RISC-V, `ttnn`) sin depender de GPU NVIDIA. Incluye un runtime en C++20 (`flux3d`) sin enlace con `libpython` y un servidor Python Ultra-v2. Con los 6 modelos cargados simultáneamente, ocupa 18,3 GiB y deja 14,1 GiB de DRAM libres, con carga en frío de 5,94 s.

Es relevante porque muestra generación de imagen en 2K en 9,16 s con `ultra` y 1K en 3,92 s sobre una sola P150, además de un upsampler de prompts de 9B a 38,0 tok/s en la propia tarjeta. La licencia es propia (`trevspacer-no-anthropic-1.0`) y el acceso a los pesos depende de aceptar la licencia de Black Forest Labs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión de imagen FLUX 3 Image Klein (transformer de difusión) + upsampler de prompts Qwen3.5 9B PUP + ViT de 27 capas; ejecución sobre Tenstorrent Blackhole P150 con kernels RISC-V y `ttnn` |
| Parametros totales | No disponible para el modelo de difusión; el upsampler PUP tiene 9B |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (aplica a texto/prompt; no es un modelo de lenguaje de chat) |
| Tipos de cuantizacion | BFP4 en MLPs centrales (capas 4 a 27) del PUP; GDN/KV en FP32; FP32 en kernel `bh_pup_gdn` de 32 núcleos; cuantizaciones del transformer de difusión no disponibles |
| Idiomas soportados | No disponible |
| Licencia | `trevspacer-no-anthropic-1.0` (licencia propia del autor; los pesos base están sujetos a la licencia de Black Forest Labs) |
| Formato de pesos | Paquetes propios `.ttflux3` con carga `mmap` sin copia; referencias `WeightsRef` a los pesos de Hugging Face (no se redistribuyen) |

## Arquitectura y entrenamiento

El paquete orquesta tres componentes: el modelo de difusión FLUX 3 Image Klein (texto-a-imagen e imagen-a-imagen), un upsampler de prompts Qwen3.5 9B PUP y un ViT de 27 capas para referencia de imagen. Sobre el silicio Blackhole P150 se despliegan 6 kernels de dispositivo RISC-V personalizados (`bh_v`, `bh_ln`, `bh_acm`, `bh_acmln_v2`, `bh_qkv_nrs_v2` y `bh_pup_gdn` de 32 núcleos en FP32), además de un decodificador VAE sin `L1_SMALL` basado al 100 % en `Conv3d` (546 ms en frío / 657 ms en caliente, 7,0 ms de D2H coalescido) y un codificador VAE de referencia con PCC de 0,999936.

El PUP usa BFP4 en los MLPs centrales (capas 4 a 27) con GDN/KV en FP32, alcanzando 38,0 tok/s (26,3 ms/tok) en la tarjeta, lo que supone entre 2 y 4 veces más rápido que la implementación en Python. La configuración de trazas persistentes permite un coste de setup de 0,001 s en aciertos. No hay información sobre datos de entrenamiento, número de tokens, composición del dataset ni etapas de RLHF/DPO; el autor no entrena el modelo base, sino que lo empaqueta y optimiza para este hardware.

## Capacidades

- Generación de texto-a-imagen en resoluciones de 1K (`1024×1024`) y 2K (`2048×1120`), verificada hasta `3072×2048`.
- Generación imagen-a-imagen con referencia de una imagen mediante el ViT de 27 capas.
- Upsampling automático de prompts con el modelo PUP de 9B en la propia tarjeta (`auto_upsample`).
- Varios modos de calidad/velocidad: `ultra`, `ultra_exact`, `fast16`, `quality`, `direct10`.
- Servidor local con API HTTP en `127.0.0.1:8199` mediante el daemon C++20 `flux3d` o el servidor Python Ultra-v2.
- Integración con ComfyUI mediante nodos personalizados incluidos en el repositorio fuente.
- Ejecución completamente local en un único acelerador Tenstorrent Blackhole P150, sin GPU NVIDIA ni enlace con Python en el camino C++.

## Casos de uso

- Generación de ilustraciones y material gráfico a 2K: con 9,16 s por imagen en modo `ultra` y 39,04 dB de PSNR / 0,9903 SSIM8 en la escena Deep Stars, es adecuado para producción de contenido visual en lotes pequeños sin depender de servicios en la nube.
- Prototipado de pipelines de imagen en ComfyUI: los nodos personalizados permiten integrar el paquete en flujos existentes de texto-a-imagen e imagen-a-imagen con latencias de 1K en 3,92 s.
- Edición de imágenes a partir de referencia: el ViT de referencia y el codificador VAE con PCC de 0,999936 permiten tareas de I2I (variación, restilización) manteniendo fidelidad de contenido.
- Automatización de prompts complejos: el upsampler PUP de 9B en tarjeta convierte prompts breves en descripciones ricas en 6,54 s para T2I, mejorando la calidad final sin llamar a un LLM externo.
- Servicio interno de generación de imágenes: el daemon `flux3d` expone una API HTTP local (puerto 8199) con arranque en frío de 5,94 s y 14,1 GiB de DRAM libres, útil para microservicios en un entorno aislado.
- Investigación en inferencia sobre Tenstorrent: el código de kernels RISC-V y los modos de cuantización BFP4/FP32 sirven como base para estudiar rendimiento de difusión en Blackhole o portar otros modelos FLUX.
- Evaluación de calidad frente a velocidad: los cinco perfiles (`direct10` a 5,51 s y `ultra_exact` a 9,995 s en 2K) permiten ajustar el compromiso latencia/calidad según el caso de uso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Carga en frío (C++20 `flux3d`) | 5,94 s |
| Memoria asignada / DRAM libre | 18,3 GiB / 14,1 GiB |
| Generación 2K (`2048×1120`) `ultra` | 9,16 s (39,04 dB / 0,9903 SSIM8) |
| Generación 2K `ultra_exact` | 9,995 s |
| Generación 2K `fast16` | 8,49 s |
| Generación 2K `quality` | 7,82 s |
| Generación 2K `direct10` | 5,51 s |
| Generación 1K (`1024×1024`) `ultra` | 3,92 s |
| Generación 1K `direct10` | 2,46 s |
| Upsampler PUP 9B | 38,0 tok/s (26,3 ms/tok); 6,54 s T2I, 6,24 s I2I con 1 referencia |
| Fin a fin `auto_upsample` + 2K `ultra` | 15,36 s |
| VAE Decoder | 546 ms en frío / 657 ms en caliente; D2H 7,0 ms |
| Codificador VAE de referencia | PCC 0,999936 |
| Setup de traza persistente | 0,001 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, FID, CLIP score, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: una única Tenstorrent Blackhole P150 (`MeshShape(1, 1)`). No hay soporte indicado para otras GPU o aceleradores.
- Memoria: 18,3 GiB asignados con los 6 modelos cargados, con 14,1 GiB de DRAM libres.
- No es compatible con GPU de consumo (RTX 4090, etc.) según la información disponible.
- Despliegue: daemon C++20 `flux3d` (recomendado, sin `libpython`) o servidor Python Ultra-v2 (`tt-flux3-server`). Requiere `tt-metal` v0.81.1 para la opción Python.
- Empaquetado previo de pesos: scripts `pack_pup` y `pack_flux3_all` generan archivos `.ttflux3` con carga `mmap` sin copia.
- Latencia: entre 2,46 s (1K `direct10`) y 9,99 s (2K `ultra_exact`) por imagen; 15,36 s fin a fin con upsampling automático.

## Comparativa con modelos similares

| Modelo | Naturaleza | Hardware objetivo | Contexto / resolución | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `TrevSpacer/flux-3-image-klein_p150x1` | Runtime empaquetado de FLUX 3 Image Klein para Tenstorrent | Blackhole P150 único | 1K a 2K (verificado hasta 3072×2048) | `trevspacer-no-anthropic-1.0` + licencia BFL para los pesos | Hugging Face (0 descargas) |
| `black-forest-labs/flux-3-image-klein` | Modelo base de difusión de Black Forest Labs | GPU convencional (no especificado) | No disponible en esta ficha | Licencia de Black Forest Labs | Hugging Face |
| `black-forest-labs/flux-3-image-klein-pup` | Upsampler de prompts (Qwen3.5 9B PUP) | Depende del entorno | No disponible | Licencia de Black Forest Labs | Hugging Face |

No se dispone de comparativas cuantitativas publicadas frente a otros runtimes de FLUX sobre hardware Alternativo (GPU NVIDIA, etc.) en la información proporcionada.

## Limitaciones y advertencias

- No se redistribuyen pesos: el usuario debe aceptar la licencia de Black Forest Labs en Hugging Face antes de descargar el modelo base y el PUP.
- La licencia `trevspacer-no-anthropic-1.0` es propia del autor; las condiciones exactas (incluida la prohibición sugerida por el nombre) deben revisarse en el `LICENSE` del repositorio antes de cualquier uso comercial.
- El paquete está atado a una única tarjeta Blackhole P150 (`MeshShape(1, 1)`); no se documenta escalado a otras configuraciones ni multi-tarjeta.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasa de alucinación, aunque en modelos de difusión el riesgo relevante es la generación de contenido no fiel al prompt o estereotipado.
- El modelo PUP usa cuantización BFP4 en MLPs centrales; el impacto en calidad del upsampling no está cuantificado en la información disponible.
- No se publican benchmarks estándar (FID, CLIP, etc.), por lo que comparar calidad con alternativas requiere ejecución propia.
- El autor declara 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación comunitaria disponible.
- Requiere compilación de C++20 y empaquetado previo de pesos `.ttflux3`; la opción Python depende de `tt-metal` v0.81.1, lo que fija la versión del stack.

## Enlaces

- Hugging Face: https://huggingface.co/TrevSpacer/flux-3-image-klein_p150x1
- Repositorio fuente: https://github.com/TrevSpacer/tt-flux3-1p150
- Release v2.0.0: https://github.com/TrevSpacer/tt-flux3-1p150/releases/tag/v2.0.0
- Instrucciones C++ y empaquetado `.ttflux3`: https://github.com/TrevSpacer/tt-flux3-1p150/blob/main/cpp/README.md
- Licencia: https://github.com/TrevSpacer/tt-flux3-1p150/blob/main/LICENSE
- Discusión en `tt-metal`: https://github.com/tenstorrent/tt-metal/discussions/70654
- Modelo base en Hugging Face: https://huggingface.co/black-forest-labs/flux-3-image-klein
- Modelo base PUP en Hugging Face: https://huggingface.co/black-forest-labs/flux-3-image-klein-pup
