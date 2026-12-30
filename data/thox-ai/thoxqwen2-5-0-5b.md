# Thox-ai/ThoxQwen2.5-0.5B

## Resumen

ThoxQwen2.5-0.5B es un ajuste fino (SFT) de Qwen/Qwen2.5-0.5B-Instruct desarrollado por Thox-ai, orientado a responder preguntas sobre los productos y la informacion corporativa de THOX en dispositivos de borde. El modelo conserva la arquitectura Qwen2 de 494.032.768 parametros totales y se distribuye en tres formatos: safetensors en bf16 (988 MB), GGUF Q8_0 (531 MB) y GGUF Q4_K_M (398 MB), este ultimo empaquetado tambien como modelo de Ollama.

El entrenamiento se realizo sobre el dataset propio Thox-ai/thox-factory-sft-v5 mediante un adaptador LoRA en bf16 que posteriormente se fusiono con el modelo base (`merge_and_unload`). El objetivo declarado es un asistente local-first de respuestas cortas y consistentes, no un modelo de proposito general: el propio autor advierte que el ajuste degrada el rendimiento en matematicas, razonamiento y coincidencia exacta de llamadas a herramientas frente al base.

Su relevancia actual radica en el despliegue en hardware muy limitado: con cuantizacion Q4_K_M ocupa 398 MB y el autor reporta un pico de RAM medido de 732 MB en un Allwinner A733 de 4 GB con contexto de 8.192 tokens, y 1.021 MB con contexto de 32.768 en equipos de 12 GB. La licencia Apache-2.0 heredada del base permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (heredada de Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir, 4 GB); 32.768 tokens (ThoxMini, ThoxClip, ThoxKey) |
| Tipos de cuantizacion | bf16 (safetensors), Q8_0, Q4_K_M |
| Idiomas soportados | Ingles (unico idioma declarado en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF (Q4_K_M, Q8_0), Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B-Instruct, un transformer denso de 0,5B parametros con atencion causal estandar y RoPE. Sobre ese base se entreno un adaptador LoRA en bf16 con datos de SFT propios (Thox-ai/thox-factory-sft-v5), que posteriormente se fusiono mediante `merge_and_unload` para producir pesos bf16 independientes. El repositorio de construccion del adaptador se conserva en Thox-ai/ThoxQwen2.5-0.5B-WaveC2 y el estado fusionado en Thox-ai/ThoxQwen2.5-0.5B-WaveC2-Merged.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles. La unica innovacion tecnica destacable es el proceso de fusion de pesos y la publicacion de artefactos verificados con hash SHA256, ademas de una evaluacion estandarizada propia ("THOX standard evaluation") con 146 prompts de function calling y 100 preguntas sin herramienta aplicable. El autor indica que el modelo no emplea modo de razonamiento explicito ni etiquetas think en su configuracion evaluada.

## Capacidades

- Generacion de texto conversacional en ingles con respuestas deliberadamente cortas (mediana de 86 tokens en GSM8K frente a 260 del base).
- Respuesta a preguntas sobre hechos de productos y empresa THOX (gate de desarrollo con 47 de 49 aciertos, no re-medido en la evaluacion final).
- Soporte de function calling nativo: 95,2% de llamadas nativas emitidas en 146 prompts retenidos.
- Capacidad de abstenerse de llamar a herramientas cuando ninguna aplica: 88,0% frente al 64,0% del base.
- Razonamiento matematico basico y de niveles 1-4 de MATH, aunque con rendimiento inferior al base.
- Ejecucion local en dispositivos de borde mediante llama.cpp y Ollama.
- No se declaran capacidades de vision, audio, agentes multi-paso ni multilingues.

## Casos de uso

- Asistente de producto en dispositivos THOX: responde preguntas sobre especificaciones de ThoxAir, ThoxMini, ThoxClip y ThoxKey en local, sin conexion, con 398 MB de huella y 732 MB de RAM pico en un Allwinner A733 de 4 GB.
- Atencion al cliente automatizada de bajo coste: conversaciones multi-turno con contexto de hasta 32.768 tokens en equipos de 12 GB, adecuado porque el ajuste prioriza respuestas breves y consistentes sobre hechos corporativos.
- Integracion en pipelines de function calling: el 95,2% de emision de llamadas nativas permite enrutar peticiones a APIs internas; conviene validar el esquema en el cliente dado el 11,6% de coincidencia exacta.
- Filtrado y absto de llamadas innecesarias: su 88,0% de no-llamada cuando ninguna herramienta encaja lo hace util como primera capa de un router de herramientas antes de invocar un modelo mayor.
- Prototipado offline en portatiles: con Q4_K_M y Ollama (`ollama run Thox-ai/thoxqwen2.5-0.5b`) se puede levantar un asistente local en minutos sin GPU dedicada.
- Generacion de respuestas cortas en interfaces con latencia critica: la mediana de 86 tokens frente a 260 del base reduce el tiempo hasta el primer token completo, util en paneles de estado o notificaciones.
- Base para nuevos ajustes LoRA: al ser Apache-2.0 y con pesos safetensors bf16 disponibles, sirve como punto de partida para especializaciones adicionales sobre dominio corporativo.

## Benchmarks y rendimiento

Evaluacion estandar THOX, 150 items por conjunto, Ollama 0.40.26, sin modo de razonamiento, una ejecucion el 2026-12-29 en Apple M4 Pro; margen aproximado de ±4 puntos.

| Prueba | Base (Qwen2.5-0.5B-Instruct) | ThoxQwen2.5-0.5B |
|---|---|---|
| GSM8K accuracy | 32,0% | 22,0% |
| MATH niveles 1-4 accuracy | 43,3% | 40,0% |
| ARC-Challenge accuracy | 44,7% | 40,7% |
| Tool calls: llamada nativa emitida | 93,2% | 95,2% |
| Tool calls: coincidencia exacta | 24,7% | 11,6% |
| No llamar cuando ninguna herramienta aplica | 64,0% | 88,0% |
| Mediana de tokens de respuesta en GSM8K | 260 | 86 |
| Mediana de tokens de respuesta en MATH | 346 | 282 |
| Mediana de tokens de respuesta en ARC | 10 | 10 |

| Cuantizacion | Archivo | GSM8K | MATH L1-4 | ARC-C | Tool calls (nativa / exacta) |
|---|---|---|---|---|---|
| Q4_K_M | 398 MB | 22,0% | 40,0% | 40,7% | 95% / 11,6% |
| Q8_0 | 531 MB | No disponible | No disponible | No disponible | No disponible |

No hay datos publicados de MMLU, HumanEval ni otros benchmarks fuera de la evaluacion THOX descrita.

## Requisitos de hardware

- Memoria en disco: 398 MB (Q4_K_M), 531 MB (Q8_0) y 988 MB (safetensors bf16). Repositorio completo: 1,9 GB.
- RAM pico medida por el autor: 732 MB con contexto de 8.192 en ThoxAir (Allwinner A733, 4 GB); 1.021 MB con contexto de 32.768 en ThoxMini y ThoxClip (Allwinner A733, 12 GB) y en host PC para ThoxKey (8 GB asumidos).
- GPU dedicada: no requerida; el autor no reporta requisitos de VRAM para CUDA.
- Compatibilidad con GPU de consumo: si cabe en cualquier GPU con 1 GB o mas disponible para pesos en bf16; no se publican mediciones especificas en RTX 4090, A100 ni H100.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxqwen2.5-0.5b`), llama.cpp con GGUF, transformers con safetensors, text-generation-inference (etiqueta en el Hub) y endpoints compatibles.
- Latencia y throughput: no disponibles; el autor solo reporta la ubicacion de la medicion (Apple M4 Pro) sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxQwen2.5-0.5B | 494 M | 8.192 / 32.768 segun dispositivo | GSM8K 22,0%; MATH L1-4 40,0%; ARC-C 40,7%; tool calls exactas 11,6% | Apache-2.0 | Hugging Face, Ollama |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | No disponible en la informacion proporcionada | GSM8K 32,0%; MATH L1-4 43,3%; ARC-C 44,7%; tool calls exactas 24,7% | Apache-2.0 | Hugging Face (base) |
| Qwen2.5-1.5B-Instruct | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |
| SmolLM2-360M / 1.7B | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa se limita al modelo base, que supera a ThoxQwen2.5-0.5B en GSM8K (+10,0 puntos), MATH L1-4 (+3,3), ARC-C (+4,0) y coincidencia exacta de tool calls (+13,1), mientras que el ajuste mejora la emision de llamadas nativas (+2,0) y la abstenccion correcta (+24,0 puntos). Para alternativas de la misma categoria no hay datos en la informacion disponible.

## Limitaciones y advertencias

- El rendimiento en matematicas, razonamiento y coincidencia exacta de tool calls es inferior al del modelo base; el propio autor recomienda usar el base para esas tareas.
- Riesgo alto de alucinacion fuera del dominio THOX: el ajuste SFT sobre hechos corporativos estrecha la distribucion de respuestas y reduce la generalidad.
- Solo ingles declarado; no hay soporte verificado para castellano ni otros idiomas.
- La coincidencia exacta de argumentos en tool calls es del 11,6%, por lo que en produccion conviene validar y normalizar el esquema en el cliente antes de ejecutar acciones.
- El "gate" de 47 de 49 es un conjunto de desarrollo medido antes de la evaluacion final y no re-medido; no debe presentarse como metrica independiente.
- Las metricas se obtuvieron con una sola ejecucion de 150 items por conjunto y margen de ±4 puntos; diferencias inferiores a ese margen deben tratarse como empates.
- No se publican datos de sesgos, composicion del dataset de entrenamiento ni evaluaciones de seguridad.
- Licencia Apache-2.0: uso comercial permitido con atribucion; el modelo base tambien es Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B
- Repositorio del adaptador: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2
- Repositorio de construccion fusionada: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B-WaveC2-Merged
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Imagenes citadas en la model card: https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B/resolve/main/hero-thoxair.png , https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B/resolve/main/assets/thoxqwen2.5-0.5b-badges.svg , https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B/resolve/main/assets/thoxqwen2.5-0.5b-stack.svg , https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B/resolve/main/assets/devices.svg , https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B/resolve/main/assets/thoxqwen2.5-0.5b-accuracy.svg , https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B/resolve/main/assets/thoxqwen2.5-0.5b-tools.svg , https://huggingface.co/Thox-ai/ThoxQwen2.5-0.5B/resolve/main/assets/thoxqwen2.5-0.5b-tokens.svg
