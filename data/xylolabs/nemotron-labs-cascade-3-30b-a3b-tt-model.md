# Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model

## Resumen

Este repositorio es un bundle autocontenido de tipo `tt-model-manager` para ejecutar en hardware Tenstorrent Blackhole el modelo `Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix`, una adaptación a Tensix del modelo `nvidia/Nemotron-Labs-Cascade-3-30B-A3B`. El paquete incluye una carpeta de pesos `bfp4-packed/` de 19,55 GB fijada al commit `f8bdc3e482`, junto con manifiesto y scripts, y expone un servidor HTTP compatible con la API de OpenAI para generación de texto e inferencia conversacional.

La relevancia de este bundle es que traslada un modelo de lenguaje de ~30B parámetros totales con arquitectura híbrida `nemotron_h` al ecosistema Tenstorrent (Tensix/Blackhole) mediante `tt-metal`, `ttnn`, `tensix-runner` y `tensix-kernels`, con cuantización propietaria `bfloat4_b` empaquetada en formato `bfp4-packed/`. Permite servir el modelo sobre una única tarjeta P150/p300c con `max_seq=4224` en decodificación trazada y un OpenAPI-compatible endpoint local (`/health`, `/v1/models`, `/v1/chat/completions`).

El proyecto es una iniciativa comunitaria independiente de Xylolabs, no afiliada ni patrocinada por Tenstorrent. Los scripts del bundle están bajo Apache 2.0, pero los pesos derivados de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` permanecen bajo OpenMDW-1.1, una restricción importante a tener en cuenta para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (arquitectura base nvidia/Nemotron-Labs-Cascade-3-30B-A3B; adaptada y trazada en Tensix) |
| Parámetros totales | ~30B (indicado por el nombre 30B-A3B del modelo base) |
| Parámetros activos | ~3B (indicado por el sufijo A3B; el modelo base es MoE) |
| Longitud de contexto | 4224 tokens (`max_seq=4224` en el bundle) |
| Tipos de cuantización | `bfloat4_b` (formato empaquetado `bfp4-packed/`) |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 para scripts/manifiesto del bundle; pesos NVIDIA bajo OpenMDW-1.1 |
| Formato de pesos | `bfp4-packed/` (19,55 GB, pinned a `f8bdc3e482`); sin safetensors ni GGUF publicados en el bundle |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia NVIDIA Nemotron-Labs-Cascade-3, identificada en los tags como arquitectura `nemotron_h` y con denominación `30B-A3B` que sugiere un diseño Mixture-of-Experts con aproximadamente 30B parámetros totales y ~3B activos por token. La adaptación de Xylolabs traduce las operaciones del modelo a kernels Tensix (`tensix-kernels`) y las ejecuta mediante `tensix-runner` sobre el SDK `tt-metal`/`ttnn`, manteniendo la paridad entre ejecución eager y trazada (`eager==traced 32/32`). La cuantización es una variante propia de bloque flotante `bfloat4_b` empaquetada en `bfp4-packed/`.

No se dispone de información en el bundle sobre el número de tokens de entrenamiento del modelo base, composición del dataset, etapas de RLHF/DPO ni innovaciones de entrenamiento. La model card solo describe el proceso de empaquetado, kernelización y validación numérica (paridad 32/32) en hardware Blackhole. El bundle reporta que la decodificación opera en modo trazado con batch 1, `MTP` desactivado y `--kernels` habilitado.

## Capacidades

- Generación de texto en un único endpoint compatible con OpenAI (`/v1/chat/completions`).
- Ejecución local sobre una sola tarjeta Tenstorrent Blackhole (P150/p300c) con `max_seq=4224`.
- Inferencia en cuantización `bfloat4_b` empaquetada (`bfp4-packed/`), optimizada para tensores Tensix.
- Paridad de ejecución eager y trazada (32/32 casos verificados), útil para depuración y validación.
- Despliegue reproducible mediante `tt-model-manager` (`info`, `pull`, `serve`).
- No se detallan en la información disponible capacidades de tool calling, agentes, visión, audio, razonamiento extendido ni modo thinking.

## Casos de uso

- Servicio conversacional local en un TT-QuietBox 2 (1 chip Blackhole p300c): el endpoint `/v1/chat/completions` permite integrar el modelo en un chat interno sin depender de GPUs convencionales.
- Evaluación de rendimiento en hardware alternativo: útil para comparar throughput y latencia de un modelo ~30B en Tenstorrent frente a A100/H100/RTX, con `pp512=890,19 tok/s` y `tg128 d0=92,14 tok/s` como referencia.
- Prototipado de aplicaciones LLM en entornos con restricción de hardware NVIDIA: el bundle autocontenido reduce el trabajo de integración con `tt-metal`.
- Investigación sobre cuantización `bfloat4_b`: la carpeta `bfp4-packed/` sirve como caso de estudio para evaluar la calidad de salida con pesos 4-bit empaquetados.
- Benchmarks reproducibles sobre Blackhole: el script `tt-model serve` con `--port 8000` y `max_seq=4224` permite ejecutar pruebas de estrés controladas.
- Pipelines de generación de texto corto (contextos de hasta 4224 tokens) donde el coste energético y la plataforma hardware son un criterio de selección.
- Docencia y demostración: `tt-model pull` y `tt-model serve` ofrecen un flujo reproducible para mostrar inferencia LLM en aceleradores Tensix.

## Benchmarks y rendimiento

Mediciones publicadas en la model card para una única tarjeta Blackhole p300c (TT-QuietBox 2, 180 W TDP, batch 1, traced decode, MTP off, `--kernels`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | Paridad |
|---|---:|---:|---:|---:|---|
| `bfp4-packed/` | 1 | 890,19 | 92,14 | 90,06 | eager==traced 32/32 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM / memoria del acelerador: los pesos `bfp4-packed/` ocupan 19,55 GB; se ejecuta en 1 chip Blackhole con 180 W TDP.
- GPU/acelerador recomendado: Tenstorrent Blackhole P150 o p300c (1 chip). El bundle se anuncia para TT-QuietBox 2.
- No compatible con GPU NVIDIA/AMD ni con GPU de consumo como RTX 4090 en este paquete (los pesos están en formato `bfp4-packed/`, no safetensors ni GGUF).
- Ventana de contexto operativa: `max_seq=4224` en la configuración reportada.
- Despliegue: `tt-model-manager` (`tt-model pull`, `tt-model serve --port 8000`), con `tensix-runner` y `tensix-kernels` por debajo. Endpoint OpenAI-compatible en `/v1/chat/completions`.
- Throughput y latencia medidos: prompt processing 890,19 tok/s (pp512); generación 92,14 tok/s con contexto nulo y 90,06 tok/s con 4096 tokens de contexto (tg128), batch 1.
- vLLM, llama.cpp, Ollama y TGI no aparecen como vías de despliegue soportadas en la información proporcionada.

## Comparativa con modelos similares

No disponible en la información proporcionada. No se han publicado comparativas de este bundle frente a otros despliegues del mismo modelo base (`nvidia/Nemotron-Labs-Cascade-3-30B-A3B`) ni frente a alternativas en GPUs convencionales. Como referencia interna, el propio bundle reporta únicamente la paridad eager/traced (32/32) y las cifras de throughput en Blackhole indicadas arriba.

## Limitaciones y advertencias

- Restricción de hardware: solo se ejecuta en Tenstorrent Blackhole (P150/p300c); no hay versión lista para GPUs convencionales en este paquete.
- Ventana de contexto limitada a 4224 tokens en la configuración reportada, muy inferior a los contextos estándar de modelos comparables (~32k-128k).
- Idiomas soportados no disponibles en la información; el modelo base es de NVIDIA y su cobertura multilingüe no está detallada aquí.
- Licencia mixta: scripts y manifiesto del bundle son Apache 2.0, pero los pesos derivados de `nvidia/Nemotron-Labs-Cascade-3-30B-A3B` permanecen bajo OpenMDW-1.1; hay que revisar esa licencia antes de uso comercial.
- Riesgo de alucinación no evaluado en la información proporcionada; no hay benchmarks de calidad (MMLU, HumanEval, GSM8K) publicados en este bundle.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El bundle está fijado al commit `f8bdc3e482`; cambios aguas arriba en `tensix-runner`, `tensix-kernels` o en el modelo base pueden romper la reproducibilidad.
- No hay evidencia en la información disponible de soporte para tool calling, function calling, agentes multi-paso, visión o audio; asumir ausencia salvo verificación empírica.
- La carpeta `bfp4-packed/` usa cuantización `bfloat4_b` no estándar; integraciones externas (servidores, frameworks) que esperen safetensors/GGUF no podrán cargarlos directamente.

## Enlaces

- Hugging Face (bundle): https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-tt-model
- Pesos Tensix: https://huggingface.co/Xylolabs/Nemotron-Labs-Cascade-3-30B-A3B-Tenstorrent-Tensix
- Modelo base NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Gestor de modelos Tenstorrent: https://github.com/tenstorrent/tt-model-manager
- Runner Tensix: https://github.com/XylolabsInc/tensix-runner
- Kernels Tensix: https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Perfil/autor: https://huggingface.co/Xylolabs
