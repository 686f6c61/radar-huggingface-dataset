# WrythmAI/Alok-30B

## Resumen
Alok-30B es un modelo multimodal de razonamiento de 29.776.626.688 parámetros en arquitectura densa, desarrollado por Wrythm AI (fundada por Shivraj Gurjar) y publicado con licencia Apache 2.0. Se trata de un fine-tune del modelo base `meta-models/Muse-Glimmer-1.5-30B` orientado a ingeniería de software, razonamiento matemático y científico, flujos de trabajo ejecutables en terminal y comprensión multimodal de documentos e interfaces gráficas.

El modelo combina un backbone de lenguaje de 27,86 mil millones de parámetros con un codificador de visión ViT-G/14 de 1,92 mil millones de parámetros y un proyector, e incorpora una ventana de contexto nativa de 1.000.000 de tokens. Su rasgo diferencial es un dial de razonamiento híbrido (`reasoning_effort`) con cuatro niveles (`off`, `low`, `medium`, `high`) que permite ajustar el coste computacional por petición sin cargar checkpoints distintos.

Su relevancia actual radica en que empaqueta razonamiento, visión, contexto de un millón de tokens y refuerzo de seguridad (defensa frente a inyección de prompts, abstinencia epistémica) en un único checkpoint de pesos abiertos que cabe en una sola GPU de gama alta, con un asistente especulativo companion para acelerar la decodificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida 3:1 (39 capas Sliding-Window de 2.048 con RoPE + 13 capas Global NoPE), SwiGLU, GQA con 32 cabezas Q y 2 cabezas KV, QK-Norm y puerta de salida sigmoidea; codificador de visión ViT-G/14 integrado |
| Parametros totales | 29.776.626.688 (27,86B backbone de lenguaje + 1,92B codificador de visión y proyector) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada; la release oficial se distribuye en `bfloat16` y la model card menciona un motor FP8 estático propio |
| Idiomas soportados | Inglés (en), hindi en escritura devanagari (hi) y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards, 59,58 GB en `bfloat16`); repo de 59,6 GB |

## Arquitectura y entrenamiento
Alok-30B emplea un transformer denso de 52 capas con dimensión oculta de 6.656 y dimensión FFN de 20.480 con activación SwiGLU. La atención alterna en proporción 3:1 entre capas de ventana deslizante de 2.048 tokens con RoPE y capas globales sin codificación posicional (NoPE), lo que reduce el coste de la caché KV: con solo 2 cabezas KV y `head_dim` de 128, la model card cifra la caché en aproximadamente 0,26 GB a 32K tokens y 7,0 GB a 1M tokens en FP8. El vocabulario supera los 200.000 tokens e incluye cobertura de código, STEM, inglés, hindi en devanagari y otros idiomas.

La parte multimodal se resuelve con un codificador ViT-G/14 nativo de 1,8B parámetros y un proyector, lo que habilita la pipeline `image-text-to-text`. El razonamiento se controla mediante `reasoning_effort` en la plantilla de chat: en `off` (Alok Instant) no se emiten tokens de pensamiento y la latencia es mínima; en `high` (Alok High) se activa razonamiento y verificación máximos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO, por lo que esos datos no están disponibles. Sí se acompaña de un modelo asistente especulativo (`WrythmAI/Alok-30B-assistant`) y de scripts de decodificación propietarios (`alok_metal_decoder_v4.py`, con grafos HIP y FP8 estático, y `alok_apex_high.py` para el modo High sin oráculo).

## Capacidades
- Generación de texto y conversación multi-turno con contexto de hasta 1.000.000 de tokens.
- Razonamiento híbrido ajustable por petición mediante `reasoning_effort` (`off`, `low`, `medium`, `high`), sin cambiar de checkpoint.
- Programación y ejecución de software: la model card reporta 95,12% en HumanEval (164/164 ejecutado en sandbox) y 92,9% en tareas de ingeniería de software con múltiples invariantes de estado (100% en pass@4).
- Automatización de terminal y bases de datos: puntuación declarada del 100,0% en 10 tareas de Bash, SQLite, JSONL, CSV y expresiones regulares ejecutadas en sandbox.
- Matemáticas simbólicas y computación científica: 100,0% en 14 tareas de física y matemática simbólica verificadas con equivalencia exacta en SymPy; 90,0% en SciPy/SymPy según la model card.
- Visión multimodal: encoder ViT-G/14 con grounding de GUI de escritorio en 16 pantallas (100,0% en cajas delimitadoras normalizadas) e inmunidad declarada de 4/4 frente a inyección de prompts visual.
- Seguridad y abstención: defensa frente a inyección de prompts textual (100,0% en 8 ataques según la model card, dato truncado en el material disponible) y abstención epistémica del 100,0% en 20 trampas de citas no verificables.
- Capacidades multilingües centradas en inglés e hindi (devanagari), con etiqueta multilingüe genérica.
- Compatibilidad con endpoints y tooling estándar de transformers; la model card menciona scripts propios de despliegue de alto rendimiento.

## Casos de uso
- Automatización de operaciones en terminal: el modelo puede ejecutar y encadenar comandos de Bash, consultas SQLite y procesado de JSONL/CSV/Regex en entornos sandbox, lo que encaja en pipelines de mantenimiento de infraestructura donde se requiere ejecución verificable en lugar de solo generación de texto.
- Ingeniería de software con invariantes de estado: los resultados declarados de 92,9% en tareas con múltiples invariantes y 100% en pass@4 lo hacen adecuado para reparación de bugs, refactorizaciones complejas y tareas donde las pruebas de regresión deben mantenerse verdes.
- Asistentes de programación en IDE o CI/CD: con 95,12% en HumanEval y soporte de contexto de 1M tokens, puede revisar repositorios completos y ficheros concatenados sin troceado agresivo, generando parches y explicaciones.
- Simbología matemática y científica asistida: el 100% en tareas de física y matemática simbólica verificado con SymPy lo hace útil para derivación simbólica, comprobación de identidades y resolución de problemas analíticos en cuadernos o pipelines de cálculo.
- Automatización de interfaces gráficas y RPA: el grounding de GUI con 100% en pantallas de 18 widgets y la inmunidad a inyección visual lo habilitan para agentes de escritorio que hacen clic, rellenan formularios y navegan aplicaciones.
- Atención al cliente y soporte con documentos extensos: la ventana de 1M tokens permite cargar manuales, contratos o historiales completos y responder con citas, con el modo Instant (`off`) para baja latencia en conversación y el modo High para consultas complejas.
- Análisis multimodal de documentos: extracción de información de capturas, diagramas o documentos escaneados combinando el encoder ViT-G/14 con razonamiento textual de contexto largo.
- Defensa frente a ataques de prompt injection en aplicaciones expuestas: la model card declara robustez frente a inyección textual y visual, útil en clasificación y filtrado de entradas no confiables.
- Abstinencia ante información no verificable: su comportamiento de no fabricar citas lo hace aplicable en asistentes de investigación donde las alucinaciones sobre referencias son costosas.

## Benchmarks y rendimiento

| Benchmark | Alok-30B (High) | Qwen2.5-32B-Instruct | Mistral-Small-3-24B | Muse-Glimmer-1.5-30B (pares) |
|---|---:|---:|---:|---:|
| HumanEval (164/164, sandbox) | 95,12% | 84,8% | 84,8% | 76,22% |
| ARC-Challenge (test) | 95,8% (96,7% Instant/Low) | 85,7% | 84,6% | 84,0% |
| MATH-500 (SymPy exacto) | 78,0% | 75,5% | 70,6% | 62,5% |
| GSM8K (test) | 95,0% (Instant) | 91,6% | 86,2% | 93,0% |
| MBPP-Sanitized (sandbox) | 77,5% (82,5% p@4) | — | — | — |

Evaluaciones propias adicionales declaradas por la model card (no comparables con terceros): automatización CLI/SQLite 100,0% (10 tareas), física y matemática simbólica 100,0% (14 tareas, equivalencia SymPy exacta), barreras de política empresarial 100,0% (8 tareas), grounding multimodal de GUI 100,0% (16 pantallas), abstención ante citas no verificables 100,0% (20 trampas). El dato de defensa ante inyección de prompts textual aparece truncado en el material disponible.

Rendimiento de decodificación reportado con el motor propietario FP8 (`alok_metal_decoder_v4.py`): 15.452 tokens/s en prefill y 79,2 tokens/s en decodificación autorregresiva, con 0/226 de deriva DTW verificada.

## Requisitos de hardware
- VRAM estimada para inferencia: en `bfloat16` (formato de la release, 59,58 GB de pesos) hacen falta aproximadamente 64 GB de VRAM o más, sin contar caché KV ni overhead; en cuantización FP8 mencionada para el motor propio, el peso bajaría alrededor de 30 GB.
- Caché KV: la model card estima unos 0,26 GB a 32K tokens y unos 7,0 GB a 1M tokens en FP8, gracias a las 2 cabezas KV y a las capas NoPE globales.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para `bfloat16` con contexto largo; en FP8 y con menor contexto, tarjetas de 48 GB (L40S, A6000) podrían ser suficientes, aunque no hay cifras oficiales.
- ¿Cabe en consumer GPU? En `bfloat16` no cabe en RTX 4090 (24 GB). Con cuantizaciones de 4 bits (no publicadas oficialmente) podría acercarse a 16-18 GB de pesos, pero no hay GGUF ni GPTQ oficiales en la información disponible, por lo que no se puede garantizar el despliegue en consumer.
- Opciones de despliegue: librería `transformers` (etiqueta oficial), integración con endpoints (tag `endpoints_compatible`), y scripts propios `alok_metal_decoder_v4.py` y `alok_apex_high.py`. La model card no menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 15.452 tokens/s en prefill y 79,2 tokens/s en decodificación con el motor FP8 propio; no se reportan latencias para `transformers` estándar.
- Modelo asistente especulativo: `WrythmAI/Alok-30B-assistant` (DFlash-2) para decodificación especulativa, con requisitos adicionales de memoria no detallados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | MATH-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Alok-30B | 29,78B densos | 1M | 95,12% | 78,0% | Apache 2.0 | Pesos abiertos en HF |
| Qwen2.5-32B-Instruct | 32,5B densos | 32K nativo (128K con RoPE scaling) | 84,8% | 75,5% | Apache 2.0 | Pesos abiertos |
| Mistral-Small-3-24B | 24B densos, multimodal | 128K | 84,8% | 70,6% | Apache 2.0 | Pesos abiertos |
| Muse-Glimmer-1.5-30B | 30B (modelo base) | No disponible | 76,22% | 62,5% | No disponible en el material | Pesos abiertos (base referenciada) |

Frente a sus pares de 24-32B, Alok-30B destaca en HumanEval y MATH-500 según los datos de la propia model card, y sobre todo en longitud de contexto (1M frente a 32K-128K) y en capacidades multimodales. La comparativa procede íntegramente del README del autor y no está verificada de forma independiente.

## Limitaciones y advertencias
- Los benchmarks reportados proceden de la model card del autor y de evaluaciones propias del modelo, no de terceros independientes; el dato de defensa frente a inyección de prompts textual está truncado en el material disponible.
- Riesgo de alucinación: aunque la model card declara 100% de abstención en 20 trampas de citas, esto es una evaluación acotada y no garantiza un comportamiento consistente en dominios abiertos.
- Idiomas: la cobertura multilingüe real se limita a inglés y hindi (devanagari) según la documentación; no hay datos de rendimiento en castellano ni en otras lenguas europeas.
- Sesgos conocidos: no hay información sobre evaluación de sesgos o seguridad más allá de las pruebas de inyección de prompts.
- El contexto de 1M tokens es nativo, pero no se documentan resultados de "aguja en un pajar" ni de degradación con longitud; el coste de KV cache a 1M es de unos 7 GB en FP8.
- Restricciones de licencia: Apache 2.0 permite uso comercial, redistribución y modificación con atribución; conviene revisar las obligaciones sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B`, cuya licencia no está en el material.
- Despliegue en producción: el motor de alto rendimiento (`alok_metal_decoder_v4.py`) y el modo `alok_apex_high.py` son scripts propios del autor, sin documentación pública de soporte; el soporte estándar en vLLM, llama.cpp o Ollama no está confirmado.
- Precaución: el modelo tiene visor de imagen integrado; debe tratarse cualquier entrada visual como no confiable hasta que la inmunidad frente a inyección visual esté verificada externamente.
- Reputación de la publicación: 0 descargas y 1 like en el momento de la consulta; la validación comunitaria es mínima.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/WrythmAI/Alok-30B
- Modelo asistente especulativo: https://huggingface.co/WrythmAI/Alok-30B-assistant
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base referenciado: `meta-models/Muse-Glimmer-1.5-30B` (no se proporciona URL directa en la información disponible)
