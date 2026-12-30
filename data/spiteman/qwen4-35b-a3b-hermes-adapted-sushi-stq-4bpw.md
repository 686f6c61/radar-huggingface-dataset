# Spiteman/Qwen4-35B-A3B-Hermes-Adapted-Sushi-STQ-4bpw

## Resumen

Qwen4-35B-A3B Hermes Adapted Sushi STQ 4bpw es un empaquetado cuantizado del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Spiteman en Hugging Face. Se construye en tres pasos: fusion del LoRA de agente Hermes (harness-hub/Qwen4-35B-A3B-hermes-adapted, entrenado con AsyncGRPO para Hermes Agent con distintos niveles de esfuerzo de razonamiento), cuantización con Bento de los expertos enrutados a 4 bpw (formato STQ PAIR1 W16) y del tronco a STQ de 6 bits (SPEC1), y empaquetado en formato Sushi, con el head MTP y la torre de visión conservados del modelo original.

El modelo es un transformer de tipo MoE (tag `qwen4_moe`) orientado a Apple Silicon mediante el runtime Sushi, con soporte para tool calling, modo agente y visión. La relevancia actual está en que permite ejecutar un modelo de 35B de parámetros totales con unos 3B activos en un M1 Max de 64 GB a 64,8–71,6 tok/s en decodificación, lo que lo hace útil para agentes locales en portátiles sin GPU dedicada.

La licencia es Apache-2.0 tanto para el modelo base como para el adaptador. El autor advierte explícitamente de que el pack no es compatible con llama.cpp ni con MLX sin reempaquetado, por lo que su uso queda restringido al runtime Sushi.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`, 40 capas convertidas) con head MTP nativo y torre de visión |
| Parámetros totales | 35B (según el nombre e ID del modelo; no verificable en la ficha) |
| Parámetros activos | 3B (según el nombre e ID del modelo; no verificable en la ficha) |
| Longitud de contexto | 192k tokens probados en mediciones; longitud máxima nominal no disponible |
| Tipos de cuantización | Expertos enrutados STQ PAIR1 W16 a 4 bpw; tronco STQ SPEC1 W15 a 6 bits; etiquetas `4-bit` y `8-bit` en la ficha |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Sushi (safetensors), tamaño del pack ≈ 57 GB (53 GiB + tablas n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es un MoE. Este pack aplica encima el LoRA del adaptador Hermes, de rango r=32 y alpha=64, limitado únicamente a las proyecciones de atención (q/k/o), entrenado con AsyncGRPO para Hermes Agent con distintos niveles de esfuerzo de razonamiento. El LoRA se fusionó en los pesos BF16 del base, revisión 849378c8, shard a shard, antes de la cuantización.

La cuantización se hizo en dos pasadas con Bento: una primera para los expertos enrutados a 4 bpw (`--experts-k 4`) y el tronco a 8 bits con GPTQ (`--trunk gptq --trunk-bits 8`), y una segunda para llegar al tronco STQ a 6 bits (`--trunk stq --trunk-k 6`). La calibración usó 65 536 tokens, mitad WikiText-103 y mitad código. Se conservan el head MTP nativo, con tasa de aceptación de ~0,84–0,87 por ronda en las pruebas, y la torre de visión. El runtime recomienda decodificación especulativa vía MTP (`--mtp`) y cuantización KV de 6 bits (`--kv-quant 6`).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Tool calling y function calling, con integración orientada a agentes Hermes Agent.
- Razonamiento en modo agente con distintos niveles de esfuerzo de razonamiento, configurables (el autor cita `low reasoning` en sus mediciones).
- Decodificación especulativa con head MTP nativo, con tasa de aceptación de ~0,84–0,87 por ronda.
- Capacidad de visión mediante la torre de visión conservada; superó el test de imagen del autor.
- Contexto largo de hasta 192k tokens probados.
- Ejecución nativa en Apple Silicon mediante el runtime Sushi, con cuantización de KV a 6 bits.

## Casos de uso

- Agentes locales para desarrollo en portátil: el modelo soporta tool calling y razonamiento encadenado de varios pasos, y se ejecuta en un M1 Max 64 GB con 21,4 GB de RSS residente, lo que permite trabajar sin GPU dedicada.
- Automatización de atención al cliente: la ventana de 192k tokens admite conversaciones multi-turno con contexto largo sin recortes agresivos, y el LoRA de agente añade comportamiento de uso de herramientas para consultar bases de datos o APIs.
- Asistente de código en local: el pipeline de cuantización se calibró con un 50 % de código, lo que favorece el rendimiento en tareas de programación sin salir del equipo.
- Análisis de imágenes y documentos escaneados: la torre de visión conservada permite describir o extraer información de imágenes dentro del mismo modelo que responde en texto.
- Pipelines de agentes con función de llamada: el adaptador Hermes fue entrenado con AsyncGRPO para Hermes Agent, por lo que es adecuado para integrarse en bucles de ejecución de herramientas con distintos niveles de esfuerzo de razonamiento.
- Investigación y evaluación de cuantización: el pack incluye métricas comparativas frente a un pack de referencia de Qwen4 STQ 4bpw (decodificación, TTFT, RSS, tests de visión y tool-call), lo que lo convierte en un punto de referencia reproducible para medir el impacto del LoRA de agente sobre el modelo cuantizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las únicas mediciones publicadas son de inferencia, en Apple M1 Max de 64 GB con macOS, runtime Sushi, KV a 6 bits, contexto de 192k, MTP activado y nivel de razonamiento bajo:

| Métrica | Este pack | Referencia Qwen4 STQ 4bpw |
|---|---:|---:|
| Decodificación | 64,8–71,6 tok/s | 70,3–75,0 tok/s |
| TTFT (prompt de 45 tokens) | ~0,50 s | ~0,51 s |
| Respuesta de 345 tokens | 4,8–5,3 s | 5,0–5,3 s |
| Test de visión (imagen) | superado | superado |
| Test de tool-call | superado | superado |
| RSS residente | 21,4 GB | 20,2 GB |

El autor advierte de que son pruebas de una sola ejecución y no un benchmark de calidad, y de que la longitud de salida difiere entre ambos (345 frente a 363 tokens).

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~57 GB de pack en disco; 21,4 GB de RSS residente en las pruebas con KV a 6 bits y MTP activado.
- GPU/equipo recomendado: Apple Silicon con memoria unificada suficiente; medido en Apple M1 Max de 64 GB.
- No cabe en GPU de consumo típica con la totalidad de los pesos cargados en memoria dedicada, dado el tamaño del pack; el autor no documenta despliegue en GPUs NVIDIA.
- Opciones de despliegue: únicamente runtime Sushi (repositorio `beamivalice/sushi`), con opciones `--kv-quant 6` y `--mtp`.
- Incompatible con llama.cpp y con MLX sin reempaquetado.
- Latencia y throughput observados: TTFT ~0,50 s con prompt de 45 tokens; decodificación de 64,8–71,6 tok/s; respuesta de 345 tokens en 4,8–5,3 s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Qwen4-35B-A3B Hermes Sushi STQ 4bpw) | 35B totales, 3B activos (según nombre) | 192k probados | 64,8–71,6 tok/s en M1 Max 64 GB | Apache-2.0 | Hugging Face, runtime Sushi |
| Referencia Qwen4 STQ 4bpw (pack original) | 35B totales, 3B activos (según nombre) | 192k probados | 70,3–75,0 tok/s en M1 Max 64 GB | Apache-2.0 (base) | Disponible como pack de referencia citado por el autor |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales, 3B activos (según nombre) | No disponible | No disponible | Apache-2.0 | Hugging Face |
| harness-hub/Qwen4-35B-A3B-hermes-adapted (LoRA) | Adaptador r=32, alpha=64 sobre atención q/k/o | No disponible | No disponible | Apache-2.0 | Hugging Face |

No hay otros modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- Solo es ejecutable en el runtime Sushi; no hay soporte para llama.cpp ni MLX sin reempaquetado, lo que limita el ecosistema de herramientas de despliegue.
- No hay resultados de benchmarks de calidad publicados; las únicas métricas son de velocidad y tests funcionales de una sola ejecución.
- El rendimiento en decodificación es inferior al del pack de referencia (64,8–71,6 frente a 70,3–75,0 tok/s) y el consumo de memoria es mayor (21,4 frente a 20,2 GB de RSS).
- La ficha y el autor no publican la lista de idiomas soportados, por lo que el comportamiento multilingüe es desconocido.
- El LoRA solo adapta las proyecciones de atención q/k/o; no se documenta a qué tareas específicas del agente afecta ni cuánto degrada otras capacidades.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo ni robustez en la información disponible.
- Licencia Apache-2.0, permisiva para uso comercial; el autor aclara que la disponibilidad del servicio no está garantizada.
- El identificador de revisiones del modelo base (849378c8) es la referencia utilizada para fusionar el LoRA; mezclar otras revisiones puede alterar el resultado.
- El recuento de parámetros de la ficha no está verificado por el autor y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Spiteman/Qwen4-35B-A3B-Hermes-Adapted-Sushi-STQ-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA Hermes: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted
- Runtime Sushi: https://github.com/beamivalice/sushi
