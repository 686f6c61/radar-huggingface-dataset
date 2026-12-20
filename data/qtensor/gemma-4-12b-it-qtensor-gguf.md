# Qtensor/gemma-4-12b-it-qtensor-GGUF

## Resumen

QTensor Gemma 4 12B Edge GGUFs es un conjunto de cuantizaciones GGUF de `google/gemma-4-12B-it` publicadas por el usuario Qtensor, orientadas a ejecución local en hardware de gama baja (portátiles con 6 GB de VRAM y GPUs Windows de 8 GB). El modelo es multimodal image-text-to-text, con un proyector de visión separado (`mmproj-Q8_0.gguf`) que preserva el peso `v.patch_embd.weight` en F32 para evitar artefactos de saturación en visión.

La propuesta técnica es una cuantización post-entrenamiento (PTQ) sin reentrenamiento basada en Fisher-weighted 0-1 Knapsack, con asignación mixta de precisión por capas (sin FFNs en 2 bits, claves globales en Q6_K/Q8_0 y embeddings atados en Q3_K). Se ofrecen dos niveles: `QTensor-6G-IQ3_XXS` (4,2997 GiB) para 6 GB y `QTensor-8G-IQ3_S` (4,5997 GiB) para 8 GB. El modelo base tiene 11.907.350.576 parámetros de pesos completos.

Su relevancia actual radica en que permite descargar completamente en GPU las 49/49 capas en tarjetas de 6-8 GB con contexto de 8K, manteniendo métricas de razonamiento matemático y código (MATH-500, HumanEval) superiores a la cuantización `UD-IQ3_XXS` de Unsloth según los datos del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con proyector de visión separado; arquitectura interna del base no detallada en la información disponible |
| Parametros totales | 11.907.350.576 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configuración de referencia en los ejemplos de ejecución) |
| Tipos de cuantizacion | GGUF: IQ3_XXS (tier 6G), IQ3_S (tier 8G), asignación mixta por capas con Q6_K/Q8_0 en claves globales y Q3_K en embeddings atados; proyector de visión en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo nuevo: cuantiza `google/gemma-4-12B-it` mediante una técnica de PTQ denominada Fisher-weighted 0-1 Knapsack. El procedimiento asigna precisiones mixtas por capa resolviendo un problema de mochila 0-1 ponderado por la información de Fisher, con la restricción explícita de no usar FFNs en 2 bits y de mantener claves globales en Q6_K/Q8_0 y embeddings atados en Q3_K. El resultado se empaqueta en GGUF con sufijos de tier (`-IQ3_XXS`, `-IQ3_S`) para autodetección en Hugging Face, Ollama y llama.cpp.

El componente de visión se distribuye aparte como `mmproj-Q8_0.gguf` (0,1481 GiB). Según el autor, los proyectores `F16` upstream cuantizan `v.patch_embd.weight` a F16, lo que provoca saturación y overflow en visión (salidas tipo "white" o `<unused32>`); este proyector conserva ese peso en F32 exacto con 0 NaN en pruebas con imágenes azules, rojas y multicolor. No se detallan en la información disponible el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline `conversational`, `endpoints_compatible`).
- Razonamiento matemático: MATH-500 con 67% en modo estricto y 70-71% con verificación SymPy según el tier.
- Generación de código: HumanEval con 96,0% (48/50) en el tier 6G y 94,0% (47/50) en el tier 8G.
- Razonamiento de cadena larga: prueba de cierre de CoT a 4K con 3/5 en 6G y 2/5 en 8G (4/5 con salida limpia en ambos).
- Capacidad multimodal image-text-to-text mediante el proyector `mmproj-Q8_0.gguf`.
- Soporte de plantilla Jinja (`--jinja`) para chat y tool calling según el ecosistema llama.cpp.
- Ejecución con offload completo en GPU (49/49 capas) en tarjetas de 6-8 GB.
- Modo de cuantización de KV cache configurable (`q8_0` o `f16`).

## Casos de uso

- Asistente de código en portátil de 6 GB: con `QTensor-6G-IQ3_XXS` y KV cache en `q8_0` se mantienen 49/49 capas en GPU con 5,34 GiB de pico a 8K de contexto, lo que permite autocompletado y generación de funciones HumanEval-grade (96% en la evaluación del autor) sin depender de la nube.
- Análisis de documentos e imágenes en equipo de oficina: el pipeline image-text-to-text con `mmproj-Q8_0.gguf` permite extraer texto, describir capturas o responder preguntas sobre diagramas desde LM Studio u Ollama en una GPU de 8 GB.
- Razonamiento matemático asistido: MATH-500 con 70-71% en modo SymPy lo hace adecuado para tutores de matemáticas de nivel secundaria y primeros cursos universitarios, con verificación simbólica posterior.
- Automatización de atención al cliente multi-turno: la ventana de 8K tokens y el formato conversacional permiten mantener historiales largos de conversación en local, sin coste por token y con la licencia Apache-2.0.
- Prototipado de agentes con tool calling: la compatibilidad con `--jinja` y `endpoints_compatible` permite integrar el modelo en flujos de agentes que invocan funciones locales (ficheros, shell, APIs) en entornos con GPU modesta.
- Evaluación y benchmarking reproducible en CI: el autor publica 2.945 filas de trazas crudas en `Qtensor/gemma-4-edge-benchmarks`, lo que permite reproducir comparativas entre cuantizaciones con paridad 1:1 de tokenización.
- Despliegue edge en Windows con GPU de 8 GB: el tier `IQ3_S` con KV `f16` y visión en GPU alcanza 5,89 GiB de pico a 8K y 109,3 tok/s, suficiente para aplicaciones de escritorio con requisitos de privacidad.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluación secuencial en el mismo `llama-server`, CUDA 13.5, RTX 5080 con Windows 11, `--ubatch-size 512`, `mmproj-Q8_0.gguf`, decodificación greedy con `temperature=0.0`, `top_k=1`, `seed=42`, `cache_prompt=false`):

| Metrica | QTensor-6G-IQ3_XXS | QTensor-8G-IQ3_S | UD-IQ3_XXS (Unsloth) |
|---|---|---|---|
| Tamano en disco (GiB / GB) | 4,2997 / 4,6168 | 4,5997 / 4,9389 | 4,3211 GiB (referencia citada) |
| KLD vs BF16 | 1,2570 | 1,0392 | no disponible |
| PPL | no disponible | 75,81 | no disponible |
| Top-1 agreement | no disponible | 68,13% | no disponible |
| MATH-500 (estricto / SymPy) | 67% / 70% | 67% / 71% | +5% a +6% inferior según el autor |
| HumanEval (50) | 96,0% (48/50) | 94,0% (47/50) | +6% a +8% inferior según el autor |
| Cierre de CoT a 4K | 3/5 (4/5 salida limpia) | 2/5 (4/5 salida limpia) | no disponible |
| Pico VRAM a 8K (q8_0 KV + visión GPU) | 5,3378 GiB | no disponible | no disponible |
| Pico VRAM a 8K (f16 KV + visión GPU) | 5,5934 GiB | 5,8947 GiB | no disponible |
| Velocidad de decodificación a 8K | 110,0 tok/s (q8_0) / 114,2 tok/s (f16) | 109,3 tok/s (f16) / 105,5 tok/s (q8_0 con CPU mmproj) | no disponible |

## Requisitos de hardware

- VRAM estimada: 5,03-5,59 GiB de pico a 8K para el tier 6G; 5,33-5,89 GiB para el tier 8G, según configuración de KV cache y offload del proyector de visión.
- GPU recomendadas: cualquier GPU con 6 GB o más para el tier 6G (portátiles de 6 GB) y 8 GB o más para el tier 8G (GPUs Windows de 8 GB). El autor midió en una RTX 5080 con Windows 11 y CUDA 13.5.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 6 GB y 8 GB con offload completo (49/49 capas). El proyector de visión puede descargarse a CPU con `--no-mmproj-offload` si el margen de VRAM es ajustado.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama (vía `hf.co/Qtensor/gemma-4-12b-it-qtensor-GGUF:IQ3_XXS` o `:IQ3_S`).
- Banderas recomendadas: `--ubatch-size 512` (el valor 2048 añade +0,4073 GiB de buffer CUDA0 sin ganancia en 6 GB), `-c 8192`, `-ctk q8_0 -ctv q8_0`, `--jinja`, `-ngl 99 --fit off` o `--fit on`.
- Latencia y throughput: 110,0 tok/s (6G, q8_0 KV), 114,2 tok/s (6G, f16 KV), 109,3 tok/s (8G, f16 KV) y 105,5 tok/s (8G, q8_0 KV con CPU mmproj), medidos en RTX 5080.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QTensor-6G-IQ3_XXS (este) | 11,9 B | 8192 | GGUF | Apache-2.0 | Tier 6G, KLD 1,2570, HumanEval 96% |
| QTensor-8G-IQ3_S (este) | 11,9 B | 8192 | GGUF | Apache-2.0 | Tier 8G, KLD 1,0392, PPL 75,81 |
| Unsloth UD-IQ3_XXS | 12 B (base Gemma 4 12B) | no disponible | GGUF | Apache-2.0 | 4,3211 GiB; el autor reporta MATH-500 y HumanEval inferiores en 5-8 puntos |
| QTensor gemma-4-26b-a4b-it | 26 B (MoE) | no disponible | GGUF | no disponible | Variante MoE de la misma serie, orientada a 16 GB |

## Limitaciones y advertencias

- La cuantización IQ3_XXS/IQ3_S introduce distorsión medible respecto a BF16 (KLD de 1,0392 a 1,2570); no es apta para tareas que requieran fidelidad numérica alta sin verificación posterior.
- La modalidad de audio nativa de Gemma 4 (`gemma4ua`) está marcada como experimental en llama.cpp upstream; esta release cubre solo texto y visión.
- El proyector de visión debe ser el `mmproj-Q8_0.gguf` incluido; usar proyectores F16 upstream provoca saturación en visión según el autor.
- No se han publicado datos de idiomas soportados en la información disponible; el rendimiento multilingüe no está verificado en esta ficha.
- Riesgo de alucinación propio de modelos de 12 B en modo conversacional; se recomienda validar salidas matemáticas con SymPy y código con tests ejecutables.
- El cierre de CoT a 4K es limitado (2/5 en 8G, 3/5 en 6G), lo que puede afectar a razonamientos largos sin truncamiento.
- Los benchmarks son del autor y se midieron en una única RTX 5080; no hay verificación independiente en la información disponible.
- Licencia Apache-2.0 en el repositorio de cuantización; deben respetarse además los términos del modelo base `google/gemma-4-12B-it`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de benchmarks: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Variante MoE 26B: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Colección QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
