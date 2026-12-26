# WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102

## Resumen
Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102 es un núcleo de inferencia cuantizado y empaquetado para el runtime Flare, derivado del modelo base meta-models/Muse-Glimmer-1.5-30B (transformer denso de 52 capas, 39 con SWA-2048 RoPE y 13 globales NoPE, GQA 16:1). Lo publica WynnD y su propósito es servir el modelo de 30.000 millones de parámetros en una única GPU de 24 GiB de la arquitectura Ampere GA102 (RTX 3090, 3090 Ti, RTX A6000), manteniendo una ventana de contexto nativa de 1.048.576 tokens.

El artefacto parte de un checkpoint EXL3 de 2,60 bits por peso optimizado con cuantización consciente de cuantización (QAD) y re-cuantización posterior de la atención, y se exporta como core firmado con Ed25519 (ga102-tp1, TP=1) para el runtime Flare. Incluye cache KV FP8 E4M3FN en memoria de GPU y embeddings BF16 sin pérdidas en RAM host mapeada, con lo que 8,53 GiB de pesos cargados más 14,7 GiB de cache KV residente dejan espacio para más de 2 millones de tokens en caché.

Su relevancia está en que permite ejecutar un modelo de 30B con contexto de 1M en hardware de consumo profesional de gama alta (Ampere) sin recurrir a GPUs de centro de datos, con velocidades de decodificación planas de unos 38-39 tok/s hasta 61K tokens de prompt. No obstante, es un formato específico del runtime Flare, no un GGUF/safetensors genérico, y el repertorio de tareas evaluadas es reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 52 capas: 39 con attention de ventana deslizante SWA-2048 + RoPE y 13 globales NoPE; GQA 16:1 |
| Parametros totales | 30B en el modelo base (recuento del nombre; no verificado para este checkpoint) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M nativo); los tags indican 1M de contexto y la model card reporta 2.351.104 tokens de KV residente |
| Tipos de cuantizacion | EXL3 2,60 bpw (2,598 bpw en texto lineal), QAD, cache KV FP8 E4M3FN, embeddings BF16 sin pérdidas en RAM host |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (core Flare firmado con Ed25519; librería flare, no GGUF) |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de 52 capas con una mezcla híbrida de atención: 39 capas usan atención de ventana deslizante de 2.048 tokens con RoPE y 13 capas son globales sin posición (NoPE), combinando atención local de bajo coste con capacidad de recuperación de largo alcance. El grupo de query es 16:1 (GQA), lo que reduce el tamaño del cache KV. La ventana de contexto nativa es de 1.048.576 tokens.

El checkpoint publicado aquí es un artefacto de cuantización, no un entrenamiento nuevo. Según la model card, se construye a partir de WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD, una cuantización EXL3 `mul1` a 2,60 bpw obtenida con QAD (atención en BF16 con doble GPU y DDP) y re-cuantización posterior de la atención. Sobre ese checkpoint se aplica un export de receta `ga102-tp1` (HyperFlare) para Ampere `sm_86`, con cache KV FP8 E4M3FN (de-cuantización FP8 por software en FlashInfer FA2 con escritor KV en uint8 bit-exacto), embeddings BF16 en RAM host mapeada (`--host-embed`) y un core firmado con Ed25519. Las bases de entrenamiento originales del modelo base (tokens, composición del dataset, RLHF/DPO) no se detallan en la model card.

## Capacidades
- Generación de texto en inglés con contexto nativo de hasta 1.048.576 tokens y recuperación exacta en pruebas needle-in-a-haystack a 7.677 y 61.390 tokens (4x y 30x más allá de la ventana SWA-2048).
- Razonamiento en modo extendido (`reasoning_effort`) indicado en las pruebas de rendimiento del autor; modo `low` usado en las mediciones de velocidad.
- Atención global NoPE FP8 KV para recuperación precisa en contexto largo.
- Servicio concurrente de hasta 2 peticiones simultáneas (`decode2`, 12 grafos CUDA).
- No se documentan capacidades de tool calling, agentes, visión, audio, matemáticas avanzadas ni código. Si se desean, deben validarse expresamente.

## Casos de uso
- Procesamiento de documentos legales o técnicos de extrema longitud: el modelo puede ingerir hasta 1M de tokens en una sola pasada, lo que permite resumir o responder preguntas sobre libros completos, expedientes o repositorios enteros sin trocear, gracias a las 13 capas globales NoPE y al cache KV FP8 que soporta más de 2,3 millones de tokens residentes.
- Recuperación de información en contexto largo (needle-in-a-haystack): la verificación del autor muestra recuperación exacta a 7.677 y 61.390 tokens, por lo que es adecuado para sistemas de búsqueda aumentada sobre corpus extensos, código de proyecto o actas de reunión acumuladas.
- Despliegue en estación de trabajo de desarrollador con una única RTX 3090/A6000: el core `ga102-tp1` arranca en 12,8 s y ocupa 8,53 GiB de pesos más 14,7 GiB de KV, lo que permite ofrecer el endpoint en un servidor local sin infraestructura de centro de datos.
- Servicio interactivo de baja concurrencia: con decodificación sostenida de ~38-39 tok/s hasta 61K de prompt y 46,9-58,6 tok/s agregados con dos peticiones, es viable para asistentes de redacción o análisis en un equipo pequeño.
- Prellenado de prompts largos en pipelines offline: con 739 tok/s a 7.677 tokens y 692 tok/s a 61.390 tokens, puede usarse para análisis batch de documentos y generación de resúmenes en lotes durante la noche.
- Evaluación e investigación de métodos de cuantización QAD y de contextos de 1M: la tarjeta incluye métricas de fidelidad KLD frente al teacher BF16, lo que facilita estudios de degradación y comparativas de cuantización.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card señala expresamente que benchmarks posteriores (GPQA-Diamond, etc.) no se han ejecutado sobre este core. Sí se reportan métricas de fidelidad frente al teacher BF16 y telemetría de rendimiento:

| Metrica | Valor |
|---|---|
| Assistant KLD (64 doc / 262K tokens, FP64 OOD) | 0,01675 nats Eq / 0,01564 nats Wtd (-19,0% vs PTQ 0,02067) |
| Coincidencia Top-1 | 95,89% |
| Answer KLD | 0,01066 nats |
| Hard-token (H >= 1,0) Asst KLD | 0,03704 nats (-22,0% vs PTQ 0,04748), Top-1 87,46% |
| All-token KLD / p99.9 | 0,10773 nats (-18,6%) / 7,152 -> 4,691 (-34,4%) |
| Arranque en frío (RTX 3090) | 12,8 s |
| VRAM de pesos cargados | 8,53 GiB (8,38 GiB de mapeos fijos) |
| Cache KV residente | 14,7 GiB (2.351.104 tokens, 373 slots compartidos) |
| Decodificacion C=1 (`reasoning_effort=low`) | 39,0 tok/s (prompt 172 tok) · 38,3 tok/s (7.677 tok) · 38,2 tok/s (61.390 tok) |
| Prellenado en frio C=1 | 739 tok/s (7.677 tok) · 692 tok/s (61.390 tok) |
| Decodificacion en lote C=2 | 46,9-58,6 tok/s agregados |

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 8,53 GiB de pesos cargados más 14,7 GiB de cache KV en una RTX 3090 de 24 GiB; los embeddings BF16 (2,50 GiB) residen en RAM host mapeada con coste 0 en VRAM. El tamaño total del core en disco es de ~10,6 GiB.
- GPU recomendadas: NVIDIA GA102 `sm_86` de 24 GiB o más, es decir, RTX 3090, RTX 3090 Ti o RTX A6000. El artefacto está encapsulado para `ga102-tp1` (TP=1); otras arquitecturas (Ampere `sm_80` como A100, Ada, Hopper) no están cubiertas por este core.
- Uso en GPU de consumo: sí, en RTX 3090/3090 Ti de 24 GiB; no cabe en tarjetas de 8, 12 o 16 GiB con este core.
- Opciones de despliegue: exclusivamente el runtime Flare (`flare run WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102`), con inspección previa mediante `flare inspect`. No es directamente compatible con vLLM, llama.cpp, Ollama ni TGI. El export se reproduce con `ignition-ampere-ada export` en CUDA 13.2, torch 2.14.1+cu132, flashinfer-python 0.7.3 y exllamav3 1.7.6.
- Latencia y rendimiento: ~39 tok/s de decodificación a C=1 y 38,2 tok/s con 61.390 tokens de prompt (decodificación plana); prellenado de ~692-739 tok/s; arranque en frío de 12,8 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Disponibilidad GPU |
|---|---|---|---|---|---|
| WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102 (este) | 30B (base) | 1.048.576 | Apache-2.0 | Core Flare firmado, EXL3 2,60 bpw | GA102 24 GiB, TP=1 |
| WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD | 30B (base) | no disponible | Apache-2.0 | Checkpoint EXL3 2,60 bpw | Requiere exportación adicional |
| meta-models/Muse-Glimmer-1.5-30B | 30B | no disponible (el artefacto informa de 1M) | no disponible en la informacion | Safetensors BF16 (implícito) | Múltiples GPUs de centro de datos |

No se dispone de otros modelos comparables en la información proporcionada. Las cifras de rendimiento de los modelos de la tabla no están publicadas en la búsqueda.

## Limitaciones y advertencias
- Idioma: solo inglés; no se garantiza calidad multilingüe ni se documentan evaluaciones en español.
- Número de parámetros: el recuento de 30B procede del nombre del modelo base y no ha sido verificado para el checkpoint; no se debe inferir tamaño de pesos ni VRAM directamente de él.
- Compatibilidad de runtime: el core es específico de Flare y de Ampere `sm_86` (GA102, TP=1). No se puede cargar en vLLM, llama.cpp, Ollama o TGI ni en GPUs de otras arquitecturas sin re-exportar.
- Concurrencia: el core está exportado para `max_concurrency=2`; cargas mayores requieren re-exportación y pueden degradar el rendimiento o el uso de memoria.
- Benchmarks: no hay resultados en MMLU, HumanEval, GSM8K, GPQA-Diamond ni otros benchmarks estándar; las métricas disponibles son de fidelidad KLD frente al teacher BF16 y needle-in-haystack.
- Riesgo de alucinación: inherente al modelo generativo y agravado por la cuantización a 2,60 bpw; no hay evaluación de tasas de alucinación.
- Sesgos: no se documentan análisis de sesgos del modelo base en la información disponible.
- Licencia: Apache-2.0 declarada por el autor del core, pero no se verifica la licencia del modelo base `meta-models/Muse-Glimmer-1.5-30B`, por lo que conviene confirmarla antes de uso comercial.
- Descargas y actividad: el repositorio muestra 0 descargas y 0 likes en el momento de la consulta, por lo que su validación por la comunidad es inexistente.
- Telemetría y firmas: la model card referencia un archivo `publisher.json` firmado con Ed25519 y un archivo de telemetría externo (`qad.wynndrahorad.com`); conviene verificar los artefactos y el origen de esos datos antes de confiar en las métricas.

## Enlaces
- Hugging Face: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102
- Checkpoint EXL3 fuente: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta de exportación: https://github.com/local-inference-lab/hyperflare-ampere-ada-recipes/pull/4
- Archivo de telemetría QAD: https://qad.wynndrahorad.com/muse-glimmer/
- Licencia local del repo: https://huggingface.co/WynnD/Muse-Glimmer-1.5-30B-exl3-2.60bpw-QAD-FLARE-ga102/blob/main/LICENSE
