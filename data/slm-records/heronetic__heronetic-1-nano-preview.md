# SLM-Records/Heronetic__heronetic-1-nano-preview

## Resumen
Heronetic 1 Nano Preview es un modelo de lenguaje de 218,1 millones de parámetros totales, de los que solo 37,0 millones se multiplican por cada token, desarrollado por Heronetic. Es un modelo base causal (sin post-entrenamiento) orientado a inferencia de baja latencia en tareas de generación y clasificación en inglés. Su rasgo diferencial es una arquitectura híbrida que combina capas de atención local y global con tablas de embeddings llamadas DeepEmbed y tablas de búsqueda de n-gramas, lo que reduce el coste computacional por token manteniendo un recuento total de parámetros alto.

El modelo tiene 16 capas, dimensión oculta de 384, 6 cabezas de atención y una ventana de contexto de 2.048 tokens, con ventana de atención local de 256 tokens en 11 de las 16 capas. Usa un tokenizador TokenMonster con vocabulario de 16K, embeddings no atados y MLP SwiGLU con dimensión intermedia de 1.280.

Al ser una versión preview, no dispone de ajuste por instrucciones (RLHF, DPO o similares), por lo que se comporta como un modelo de continuación de texto y puntuación de etiquetas. Su licencia Apache 2.0 y su tamaño lo hacen relevante para prototipos de clasificación y generación en CPU o GPU modestas, aunque sus puntuaciones en benchmarks publicados son moderadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con atención local/global híbrida, DeepEmbed (6 tablas, escalado MLP por token) y tablas de n-gramas |
| Parametros totales | 218.550.636 (218,1M) |
| Parametros activos | 37,0M multiplicados por token |
| Longitud de contexto | 2.048 tokens (ventana local de 256 en 11 capas; 5 capas de atención global) |
| Tipos de cuantizacion | No disponible (cuantizaciones anunciadas como "coming soon") |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con código personalizado (trust_remote_code requerido); librería suelta heronetic_nano.py |

Datos adicionales: 16 capas, dimensión oculta 384, 6 cabezas de atención, tokenizador TokenMonster con vocabulario de 16K, embeddings no atados, MLP SwiGLU con dimensión intermedia de 1.280, 325K bigramas y 82,5K trigramas en las tablas de búsqueda. Tamaño del repositorio: 0,4 GB. Modelo base declarado: Heronetic/heronetic-1-nano-preview.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con dos innovaciones principales. Por un lado, la atención se reparte entre capas de atención local (11 capas con ventana de 256 tokens) y capas de atención global (5 capas), lo que reduce el coste cuadrático en ventanas de 2.048 tokens. Por otro, los parámetros no activos se almacenan en dos estructuras de acceso barato: DeepEmbed (6 tablas con escalado de MLP por token) y tablas de búsqueda de n-gramas (325K bigramas y 82,5K trigramas). El resultado es un recuento de 218,1M parámetros con solo 37,0M multiplicados por token.

El preentrenamiento cubrió 20B posiciones (aproximadamente 50B tokens) usando los optimizadores MuonEq-R y AdamW. El proceso comenzó con TST (training stage técnico propio del autor), continuó con predicción estándar del siguiente token y terminó con una fase de cooldown. La mezcla de datos incluye Nemotron/ClimbMix, DCLM-X, IFM 360v2, Cosmopedia y Pretrain-behaviors. No se realizó post-entrenamiento (no hay instrucciones, RLHF ni DPO); el modelo es exclusivamente base.

## Capacidades

- Generación de texto en inglés mediante continuación de prompt (causal LM).
- Clasificación de texto puntuando etiquetas como continuaciones del input (método `classify` en la librería heronetic_nano).
- Inferencia de baja latencia con KV cache en `generate()` y streaming token a token.
- Ejecución sin dependencias de Transformers mediante el archivo único `heronetic_nano.py` (solo requiere torch y safetensors).
- Soporte de CLI para generación rápida y medición de velocidad (`--speed`).
- Sin soporte declarado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (visión, audio) ni modo de razonamiento explícito.
- Multilingüe: únicamente inglés.

## Casos de uso

- Clasificación de sentimiento y moderación ligera: la API `classify` puntúa etiquetas como continuaciones, adecuada para filtrar comentarios o reseñas en inglés en entornos con presupuesto de cómputo reducido.
- Generación de texto en edge o CPU: con 37M parámetros activos por token y 0,4 GB de pesos, canjea en portátiles y dispositivos sin GPU dedicada para prototipos de autocompletado o expansión de frases.
- Autocompletado y asistencia de escritura en inglés: continuación de contexto de hasta 2.048 tokens para sugerencias en editores o formularios.
- Pipeline de datos sintéticos o aumentación: generación masiva de continuaciones en inglés para aumentar datasets de entrenamiento (limitado a 2.048 tokens de contexto).
- Evaluación comparativa de arquitecturas eficientes: su diseño híbrido con DeepEmbed y n-gramas sirve como banco de pruebas para medir el impacto de tablas de búsqueda en latencia y perplejidad.
- Demos y pruebas de integración en Hugging Face: al requerir `trust_remote_code`, es útil como caso de estudio de modelos con código personalizado y de la librería heronetic_nano sin Transformers.

## Benchmarks y rendimiento

Evaluaciones zero-shot publicadas por el autor:

| Benchmark | Puntuación (%) | Baseline aleatorio (%) |
|---|---:|---:|
| HellaSwag | 35,48 | 25,00 |
| ARC-Easy | 45,45 | ~25,00 |
| ARC-Challenge | 26,71 | ~25,00 |
| PIQA | 63,66 | 50,00 |
| ArithMark-3 | 38,00 | N/A |

Intelligence Index v1 del Open SLM Leaderboard: 18,45. Intelligence Index v2 estimado: 15,7 (ArithMark-4 no es público). Comparativa interna publicada por el autor:

| Modelo | Parámetros totales | Intelligence Index v1 | HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---|---|---:|---:|---:|---:|---:|
| heronetic-1-nano-preview | 218,1M | 18,45 | 35,48 | 45,45 | 26,71 | 63,66 | 38,00 |
| heron1i-flash-lite-v2 | 9,9M | 11,11 | 28,86 | 38,89 | 23,38 | 58,54 | 36,70 |
| heron1i-flash-lite | 9,9M | 10,31 | 28,36 | 36,20 | 24,15 | 58,54 | 35,60 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa 0,4 GB en fp32; con cuantización aún no disponible, la inferencia en fp32 ocupa en torno a 1-2 GB contando activaciones y KV cache para contexto de 2.048 tokens.
- GPU recomendadas: cualquier GPU con más de 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090, A100, H100). No requiere GPU de gama alta.
- Cabe sobradamente en GPU consumer e incluso en CPU: 37M parámetros activos por token permiten inferencia monohilo en portátiles modernos.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, librería propia `heronetic_nano.py` (torch + safetensors) o CLI incluido. No hay soporte documentado de vLLM, Ollama, TGI ni llama.cpp (sin GGUF).
- Latencia y throughput: no se han publicado cifras concretas; el autor incluye el modo `--speed` en la CLI para medirlas. Sin embargo, el diseño con solo 37M parámetros multiplicados por token apunta a tiempos de generación muy bajos en comparación con transformers de 218M estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| heronetic-1-nano-preview | 218,1M totales / 37,0M activos | 2.048 | Apache 2.0 | Hugging Face (preview) |
| heron1i-flash-lite-v2 | 9,9M | No disponible | No disponible | Familia Heronetic |
| heron1i-flash-lite | 9,9M | No disponible | No disponible | Familia Heronetic |
| Modelos SLM comparables (p. ej. Pythia-160M, SmolLM-135M) | No disponible | No disponible | No disponible | No disponible |

La comparación con modelos de otros autores no está documentada en la información disponible; los únicos datos comparativos son los de la tabla interna del autor con heron1i-flash-lite y heron1i-flash-lite-v2, donde el modelo analizado obtiene un Intelligence Index v1 de 18,45 frente a 11,11 y 10,31.

## Limitaciones y advertencias

- Modelo base sin post-entrenamiento: no sigue instrucciones, no es útil como asistente conversacional y no tiene alineamiento de seguridad.
- Sesgos: el autor advierte que el modelo puede reflejar o reforzar sesgos de sus datos de entrenamiento (Nemotron/ClimbMix, DCLM-X, IFM 360v2, Cosmopedia, Pretrain-behaviors).
- Riesgo de alucinación: generación de texto plausible pero incorrecto esperable en un modelo base de este tamaño y con puntuaciones moderadas en ARC-Challenge (26,71%).
- Contexto limitado a 2.048 tokens y únicamente inglés: no apto para tareas multilingües ni documentos largos.
- Restricción de uso comercial: la licencia Apache 2.0 permite uso comercial, pero el autor desaconseja su uso en aplicaciones de alto riesgo o donde una salida inexacta pueda causar daño.
- Requiere `trust_remote_code=True`: ejecuta código del autor al cargar el modelo, lo que implica revisar `heronetic_nano.py` o las clases remotas antes de usarlo en producción.
- Cuantización no disponible todavía; no hay GGUF ni formatos listos para llama.cpp u Ollama.
- Es una versión preview: el autor anuncia una versión futura con cambios previsibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/Heronetic__heronetic-1-nano-preview
- Sitio web del autor: https://heronetic.com
- Página del modelo: https://heronetic.com/models/heronetic-1-nano-preview/
- Artículo de lanzamiento: https://heronetic.com/articles/heronetic-1-nano-preview/
- Repositorio base declarado: https://huggingface.co/Heronetic/heronetic-1-nano-preview
- Repositorio del autor en Hugging Face: https://huggingface.co/Heronetic
