# OutrCore/outrcore-marketplace-sealed-packages

## Resumen

OutrCore Marketplace Sealed Packages es un repositorio privado de artefactos distribuidos por OutrCore (identificador `OutrCore/outrcore-marketplace-sealed-packages`) que contiene pesos y "cartuchos" de modelo cifrados con AES-256-GCM (`OCEN-v1`) y ligados mediante Ed25519 + HKDF-SHA256 XOR a un UUID de GPU física o a un SoC ID emitido por `https://license.outrcore.com/v1/activate`. No se distribuyen pesos en texto plano, ni código Python de modelo o kernels, ni PTX legible.

El repositorio agrupa dos paquetes de modelos: `packages/qwen3.8-27b-v1.4/`, descrito como "Dense Flagship" empaquetado a 2.4116 BPW (7.90 GiB), y `packages/qwen4-35b-a3b/`, descrito como "MoE Flagship" a 3.00 BPW con un cartucho quirúrgico `w293d`. También incluye contenedores sellados y cubins SASS para cinco arquitecturas (`sm_86`, `sm_87`, `sm_89`, `sm_90`, `sm_120`), con 0 PTX.

Su relevancia es limitada desde el punto de vista de la evaluación técnica abierta: la licencia `outrcore-proprietary-eula-1.0` (citada como `OC-EULA-1.0-2026-12`) es no transferible, prohíbe ingeniería inversa y redistribución, y el acceso a los pesos queda vinculado al hardware del usuario. La información pública disponible no permite verificar arquitectura, datos de entrenamiento ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio menciona dos paquetes: "Dense Flagship" para `qwen3.8-27b` y "MoE Flagship" para `qwen4-35b-a3b`) |
| Parametros totales | No disponible (los nombres del paquete sugieren 27B y 35B con ~3B activos, dato no confirmado por el autor) |
| Parametros activos | No disponible (el paquete MoE indica 35b-a3b en su nombre; cifra no confirmada) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el texto cita 2.4116 BPW y 3.00 BPW |
| Idiomas soportados | No disponible |
| Licencia | `outrcore-proprietary-eula-1.0` (referida en el texto como `OC-EULA-1.0-2026-12`), no transferible, prohibida la ingeniería inversa y la redistribución |
| Formato de pesos | Artefactos cifrados AES-256-GCM (`OCEN-v1`), ligados a UUID de GPU / SoC ID; contenedores Docker `.tar.gz` y cubins SASS |

## Arquitectura y entrenamiento

La information pública no describe arquitectura interna verificable. El repositorio menciona únicamente dos configuraciones empaquetadas: un modelo "Dense Flagship" en `packages/qwen3.8-27b-v1.4/` con 2.4116 BPW (7.90 GiB empaquetado) y un "MoE Flagship" en `packages/qwen4-35b-a3b/` con 3.00 BPW (17.49 GiB activos más un cartucho quirúrgico `w293d`). No se indica tipo de atención, número de capas, cabezas, ni si emplea atención lineal, decodificación especulativa o alguna variante híbrida.

No hay información sobre datos de entrenamiento, número de tokens, composición del dataset, alineación (RLHF/DPO) o proceso de post-entrenamiento. El autor distribuye cubins SASS para `sm_86`, `sm_87`, `sm_89`, `sm_90` y `sm_120` sin PTX asociado, e indica que no se publica código fuente de modelo ni de kernels, lo que impide auditar el pipeline de inferencia o reproducir el entrenamiento.

## Capacidades

- Generación de texto y modelos de lenguaje: el repositorio referencia paquetes denominados `qwen3.8-27b` y `qwen4-35b-a3b`, pero no detalla capacidades concretas ni resultados.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas no está informado).
- Capacidades especiales (modo de pensamiento, visión, audio): no disponibles.
- Ejecución ligada a hardware: el modelo requiere activación mediante UUID de GPU física o SoC ID contra `license.outrcore.com/v1/activate`, lo que condiciona las capacidades a un dispositivo concreto.
- Distribución con cifrado AES-256-GCM (`OCEN-v1`) y derivación de claves Ed25519 + HKDF-SHA256 XOR.

## Casos de uso

- Evaluación de modelos cifrados ligados a hardware: el repositorio sirve para estudiar esquemas de distribución donde los pesos se vinculan a un UUID de GPU mediante Ed25519 + HKDF-SHA256, por ejemplo en mercados de modelos con control de licencia.
- Despliegue en Apple Silicon / DGX Spark / Jetson: el paquete `outrcore-sealed-runtime-linux-arm64.tar.gz` está orientado explícitamente a MacBook con Apple Silicon, DGX Spark y Jetson ARM64.
- Despliegue en ASUS ROG Flow Z13 (AMD x86_64) y WSL2: el paquete `outrcore-sealed-runtime-linux-amd64.tar.gz` está destinado a ese entorno de ejecución.
- Uso del paquete Dense 27B a 2.4116 BPW en GPUs NVIDIA de 12-16+ GB: el autor indica que está pensado para 32 GB de MacBook, ASUS ROG de 128 GB y GPUs NVIDIA de 12-16 GB o más.
- Uso del paquete MoE 35B-A3B a 3.00 BPW en GPUs de 24-32+ GB: el autor indica 128 GB de ASUS ROG y GPUs NVIDIA de 24-32 GB o más; advierte que está bloqueado en MacBook de 32 GB para evitar cuelgues.
- Demostración de contenedores sellados con cubins SASS para cinco arquitecturas (`sm_86`, `sm_87`, `sm_89`, `sm_90`, `sm_120`): útil para evaluar empaquetado de kernels sin PTX en pipelines de distribución cerrados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: 7.90 GiB para el paquete `qwen3.8-27b-v1.4` (2.4116 BPW) y 17.49 GiB activos para `qwen4-35b-a3b` (3.00 BPW) más el cartucho `w293d`, según las cifras indicadas por el autor.
- GPU indicadas por el autor: NVIDIA con 12-16+ GB (paquete 27B) y 24-32+ GB (paquete 35B-A3B); también ASUS ROG de 128 GB y MacBook Apple Silicon de 32 GB.
- Compatibilidad consumer GPU: el paquete Dense 27B cabe en GPUs de 12-16+ GB; el MoE 35B-A3B en 24-32+ GB. El autor señala que el MoE está bloqueado en MacBook de 32 GB para evitar cuelgues.
- Arquitecturas de cubins SASS incluidas: `sm_86` (Ampere), `sm_87` (Jetson Orin), `sm_89` (Ada), `sm_90` (Hopper) y `sm_120` (Blackwell consumer).
- Opciones de despliegue: contenedores Docker sellados `outrcore-sealed-runtime-linux-arm64.tar.gz` y `outrcore-sealed-runtime-linux-amd64.tar.gz`, más el paquete de cubins `outrcore-sealed-sass-cubins-5sm.tar.gz`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Nota: el paquete completo ocupa 26.6 GB en el repositorio de Hugging Face.

## Comparativa con modelos similares

No disponible. Los paquetes se presentan como versiones "qwen3.8-27b" y "qwen4-35b-a3b", pero no hay datos públicos del autor (parámetros confirmados, contexto, licencia, benchmarks) que permitan compararlos de forma rigurosa con modelos abiertos equivalentes como Qwen2.5-32B, Qwen3-30B-A3B o Llama 3.3 70B.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OutrCore `qwen3.8-27b-v1.4` (paquete sellado) | No disponible (nombre sugiere 27B dense) | No disponible | `outrcore-proprietary-eula-1.0` | Repositorio cerrrado con cifrado AES-256-GCM y activación por UUID de GPU |
| OutrCore `qwen4-35b-a3b` (paquete sellado) | No disponible (nombre sugiere 35B MoE con ~3B activos) | No disponible | `outrcore-proprietary-eula-1.0` | Igual que el anterior, con bloqueo adicional en MacBook de 32 GB |
| Qwen2.5-32B / Qwen3-30B-A3B | 32B dense / 30B MoE | No aplica como referencia en esta ficha | Apache 2.0 (según versiones publicadas) | Hugging Face público |
| Llama 3.3 70B | 70B dense | No aplica como referencia en esta ficha | Llama Community License | Hugging Face público |

## Limitaciones y advertencias

- Licencia propietaria `outrcore-proprietary-eula-1.0` (`OC-EULA-1.0-2026-12`): no transferible, prohíbe ingeniería inversa y redistribución. Revisar compatibilidad con uso comercial antes de adoptar.
- Pesos y kernels cifrados con AES-256-GCM y ligados a UUID de GPU / SoC ID: el modelo no es portable entre dispositivos sin reactivación en `https://license.outrcore.com/v1/activate`.
- Ausencia de código fuente del modelo y de kernels (sin Python, sin PTX legible): no es posible auditar la arquitectura, el pipeline de inferencia ni el comportamiento en producción.
- No hay datos públicos de idiomas, contexto, benchmarks ni datasets de entrenamiento; cualquier evaluación de calidad queda condicionada a pruebas propias del usuario.
- Riesgo de dependencia del servicio de licencias externo: una caída de `license.outrcore.com` puede impedir la activación o el arranque del runtime.
- El propio autor indica que el paquete MoE está bloqueado en MacBook de 32 GB por riesgo de cuelgue, lo que supone una restricción explícita de plataforma.
- El repositorio acumula 0 descargas y 0 likes: no hay evidencia pública de uso ni de validación por terceros.
- No se describen sesgos conocidos ni riesgos de alucinación específicos por falta de información.

## Enlaces

- Hugging Face: https://huggingface.co/OutrCore/outrcore-marketplace-sealed-packages
- Servicio de activación de licencias: https://license.outrcore.com/v1/activate
- Paper, blog y repositorio de código: no disponibles en la información proporcionada.
