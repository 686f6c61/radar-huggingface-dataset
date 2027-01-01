# Qtensor/gemma-4-12b-it-qtensor-GGUF

## Resumen

QTensor Gemma 4 12B IT GGUF es una familia de cuantizaciones GGUF de precisión mixta generadas mediante cuantización post-entrenamiento (PTQ) sin reentrenamiento, basadas en el modelo multimodal `google/gemma-4-12B-it`. El autor, Qtensor, aplica una asignación de precisión por capas guiada por una técnica de mochila 0-1 ponderada por información de Fisher, con dos variantes principales: `QTensor-6G-IQ3_XXS`, orientada a portátiles con 6 GB de VRAM, y `QTensor-8G-IQ3_S`, orientada a GPU Windows de 8 GB. Ambas se distribuyen junto a un proyector de visión cuantizado (`mmproj-Q8_0.gguf`) que preserva el peso `v.patch_embd.weight` en F32.

El modelo base tiene 11.907.350.576 parámetros (aproximadamente 12B) y pipeline `image-text-to-text`, lo que permite inferencia de texto e imagen en local con `llama.cpp`, LM Studio y Ollama. La propuesta diferencial es conseguir un volcado completo a GPU (49/49 capas) en tarjetas de 6 GB y 8 GB, sin capas FFN en 2 bits, y con una ventana de contexto operativa de 8K tokens mediante KV cache cuantizada (`q8_0`) o sin compresión (`f16`). El repositorio ocupa 9,7 GB e incluye trazas de evaluación verificadas de 2.945 filas en el dataset `Qtensor/gemma-4-edge-benchmarks`.

Es relevante ahora porque demuestra que un modelo multimodal de 12B puede ejecutarse íntegramente en GPU en hardware de consumo de gama media, con métricas de calidad publicadas (KLD, PPL, MATH-500, HumanEval) y comparación directa frente a cuantizaciones de referencia como Unsloth `UD-IQ3_XXS`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text de la familia Gemma 4) |
| Parametros totales | 11.907.350.576 (aproximadamente 12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de despliegue usan 8.192 tokens (`-c 8192`) |
| Tipos de cuantizacion | IQ3_XXS (variante 6G) e IQ3_S (variante 8G), con asignacion mixta por capas: cero FFN en 2 bits, claves globales Q6_K/Q8_0, embeddings atados en Q3_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de vision en `mmproj-Q8_0.gguf` |

## Arquitectura y entrenamiento

No se dispone de detalles arquitectonicos del modelo base en la información proporcionada (ni tipo de transformer, ni número de capas, ni composición del dataset de entrenamiento, ni si hubo RLHF o DPO). Los metadatos del Hub indican 49 capas en el grafo de inferencia (`49/49 layers`), un pipeline multimodal `image-text-to-text` y una variante de audio nativa Gemma 4 (`gemma4ua`) que en el momento de la publicación se describe como experimental en `llama.cpp`.

La innovación técnica del repositorio está en el proceso de cuantización: una PTQ sin entrenamiento con asignación de precisión por capas resuelta como problema de mochila 0-1 con pesos derivados de la información de Fisher (Fisher-weighted 0-1 Knapsack PTQ). El resultado es una mezcla de precisión que evita capas FFN en 2 bits, mantiene claves globales en Q6_K/Q8_0 y embeddings atados en Q3_K, y conserva el proyector de visión con `v.patch_embd.weight` en F32 exacto dentro de `mmproj-Q8_0.gguf` para evitar saturación y NaNs en la salida visual.

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `conversational`, compatible con endpoints).
- Comprensión de imagen y texto (`image-text-to-text`) mediante el proyector `mmproj-Q8_0.gguf`.
- Razonamiento con cadena de pensamiento extensa: se reportan pruebas de cierre de CoT a 4K tokens (3/5 en IQ3_XXS, 2/5 en IQ3_S).
- Resolución de problemas matemáticos: 67% estricto / 70% SymPy en MATH-500 para IQ3_XXS; 67% / 71% para IQ3_S.
- Generación de código: 96,0% (48/50) en HumanEval para IQ3_XXS; 94,0% (47/50) para IQ3_S.
- Inferencia local en `llama.cpp` con soporte de plantilla Jinja (`--jinja`) y cuantización de KV cache (`q8_0` / `f16`).
- Modo de audio nativo Gemma 4 (`gemma4ua`) mencionado como experimental upstream en `llama.cpp`; esta release no lo cubre.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes ni multilingüismo explícito.

## Casos de uso

- Asistencia multimodal en portátil de 6 GB: ejecutar `llama-server` con `IQ3_XXS`, `-ngl 99 --fit off -c 8192 -ctk q8_0 -ctv q8_0 --ubatch-size 512 --jinja` y visión en GPU con un pico de 5,3378 GiB, para tareas de descripción de imágenes, extracción de texto de capturas o análisis de diagramas sin salir del equipo.
- Análisis de documentos con imagen y texto en GPU de 8 GB: usar `IQ3_S` con KV `f16` y visión en GPU (5,8947 GiB de pico a 8K, 109,3 tok/s) para revisar capturas, gráficos o páginas escaneadas junto a preguntas en lenguaje natural.
- Generación y revisión de código en local: HumanEval de 96,0% en IQ3_XXS permite integrar el modelo como asistente de autocompletado y revisión en entornos sin conexión, con 110,0 tok/s de decodificación a 8K en una RTX 5080.
- Resolución de problemas matemáticos con verificación simbólica: MATH-500 de 70-71% en modo SymPy lo hace apto para tutores locales que resuelven ejercicios paso a paso y validan la expresión final.
- Despliegue en LM Studio u Ollama para equipos de desarrollo: carga directa con `ollama run hf.co/Qtensor/gemma-4-12b-it-qtensor-GGUF:IQ3_XXS` o selección en LM Studio con GPU Offload 49/49, contexto 8192 y KV Q8_0 en tarjetas de 6 GB.
- Evaluación comparativa de cuantizaciones: el dataset `Qtensor/gemma-4-edge-benchmarks` con 2.945 filas de trazas verificadas permite reproducir KLD, PPL, MATH-500 y HumanEval frente a otras cuantizaciones del mismo modelo base.
- Prototipado de asistentes con razonamiento largo en hardware de consumo: el cierre de CoT a 4K tokens (3/5 en IQ3_XXS) sirve para experimentar con razonamiento extendido en entornos con 6-8 GB de VRAM.

## Benchmarks y rendimiento

| Metrica | QTensor-6G-IQ3_XXS | QTensor-8G-IQ3_S | Referencia |
|---|---|---|---|
| KLD vs BF16 | 1,2570 | 1,0392 | no disponible |
| Perplejidad (PPL) | no disponible | 75,81 | no disponible |
| Top-1 agreement | no disponible | 68,13% | no disponible |
| MATH-500 (estricto / SymPy) | 67% / 70% | 67% / 71% | no disponible |
| HumanEval (50) | 96,0% (48/50) | 94,0% (47/50) | no disponible |
| Cierre CoT a 4K | 3/5 (4/5 salida limpia) | 2/5 (4/5 salida limpia) | no disponible |
| Tamano en disco (GiB / GB) | 4,2997 / 4,6168 | 4,5997 / 4,9389 | 4,3211 GiB (Unsloth UD-IQ3_XXS) |
| Pico VRAM a 8K (q8_0 KV + vision GPU) | 5,3378 GiB | no disponible | no disponible |
| Pico VRAM a 8K (f16 KV + vision GPU) | 5,5934 GiB | 5,8947 GiB | no disponible |
| Pico VRAM a 8K (sin mmproj offload) | 5,0312 GiB | 5,3317 GiB | no disponible |
| Velocidad de decodificacion a 8K | 110,0 tok/s (q8_0), 114,2 tok/s (f16) | 109,3 tok/s (f16), 105,5 tok/s (q8_0 sin mmproj offload) | no disponible |

El autor afirma mejoras de +5% a +6% en MATH-500 y de +6% a +8% en HumanEval frente a Unsloth `UD-IQ3_XXS`, en una comparación con el mismo `llama-server` (CUDA 13.5, RTX 5080, Windows 11), `--ubatch-size 512`, `mmproj-Q8_0.gguf`, decodificación greedy determinista (`temperature=0.0`, `top_k=1`, `seed=42`, `cache_prompt=false`) y paridad 1:1 con `/tokenize`. No se desglosan en la información disponible los resultados absolutos de la referencia Unsloth para todas las métricas.

## Requisitos de hardware

- VRAM estimada: 4,30 GiB en disco para IQ3_XXS y 4,60 GiB para IQ3_S; pico de 5,03-5,59 GiB a 8K en IQ3_XXS y 5,33-5,89 GiB en IQ3_S según configuración de KV cache y offload del proyector de visión.
- GPU recomendadas: RTX 5080 (entorno de medida del autor); válido para portátiles con GPU de 6 GB y GPU Windows de 8 GB según la guía de tiers.
- Cabe en GPU de consumo: sí, con volcado completo de 49/49 capas en tarjetas de 6 GB (IQ3_XXS) y 8 GB (IQ3_S), y con opción de descargar el proyector de visión a CPU (`--no-mmproj-offload`) para reducir 307 MiB adicionales.
- Opciones de despliegue: `llama-server` y `llama.cpp` con plantilla Jinja (`--jinja`), LM Studio (GPU Offload máximo 49/49, contexto 8192, KV Q8_0 en 6 GB) y Ollama (`ollama run hf.co/Qtensor/gemma-4-12b-it-qtensor-GGUF:IQ3_XXS` o `:IQ3_S`).
- Ajustes recomendados: mantener `--ubatch-size 512` (con 2048 se añaden 0,4073 GiB de buffer CUDA0 sin ganancia en 6 GB); usar `mmproj-Q8_0.gguf` en lugar de proyectores F16 upstream.
- Latencia y throughput: 110,0 tok/s con KV `q8_0` y 114,2 tok/s con KV `f16` en IQ3_XXS a 8K; 109,3 tok/s y 105,5 tok/s en IQ3_S según configuración, medidos en RTX 5080 con Windows 11 y CUDA 13.5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| QTensor-6G-IQ3_XXS (este) | 11,9B | 8K en ejemplos | 67% / 70% | 96,0% | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| QTensor-8G-IQ3_S (este) | 11,9B | 8K en ejemplos | 67% / 71% | 94,0% | Apache 2.0 | Hugging Face, Ollama, LM Studio |
| Unsloth UD-IQ3_XXS | no disponible | no disponible | no disponible (el autor reporta -5/-6% frente a QTensor) | no disponible (el autor reporta -6/-8% frente a QTensor) | no disponible | Hugging Face |
| QTensor gemma-4-26b-a4b-it (MoE) | no disponible (26B/A4B segun nombre) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinación estándar de un modelo de lenguaje: no se publican tasas de alucinación ni evaluaciones de fidelidad en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe sin verificación propia.
- La cuantización IQ3 introduce distorsión medible (KLD 1,2570 en IQ3_XXS frente a 1,0392 en IQ3_S); el modelo dista del BF16 original y las métricas declaradas proceden del autor, no de una evaluación independiente.
- La ventana de contexto no está especificada en la model card; los ejemplos de despliegue usan 8K, y los resultados de CoT solo se reportan a 4K.
- El cierre de cadena de pensamiento a 4K es parcial (3/5 y 2/5), por lo que los modos de razonamiento extenso pueden fallar sin reintento.
- El proyector de visión F16 upstream provoca saturación visual (`"white"` o `<unused32>`); es obligatorio usar `mmproj-Q8_0.gguf` incluido en el repositorio.
- El audio nativo Gemma 4 (`gemma4ua`) es experimental en `llama.cpp` y esta release no lo soporta.
- Licencia Apache 2.0 en el repo de cuantización; conviene verificar los términos del modelo base `google/gemma-4-12B-it` antes de uso comercial.
- Dependencia de versión de `llama.cpp`: los flags recomendados (`--fit`, `--no-mmproj-offload`, `--ubatch-size 512`) asumen una versión moderna; en versiones antiguas puede no existir el mismo comportamiento de offload.
- Los números de VRAM y velocidad fueron medidos en RTX 5080 con Windows 11 y CUDA 13.5; en otras GPU el margen de 6 GB puede ser insuficiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Dataset de benchmarks verificados: https://huggingface.co/datasets/Qtensor/gemma-4-edge-benchmarks
- Variante MoE 26B: https://huggingface.co/Qtensor/gemma-4-26b-a4b-it-qtensor-GGUF
- Coleccion QTensor Gemma 4 Edge Series: https://huggingface.co/collections/Qtensor/qtensor-gemma-4-edge-series-6b1b6179853e784a2346c8a0
- Proyector de vision: https://huggingface.co/Qtensor/gemma-4-12b-it-qtensor-GGUF/blob/main/mmproj-Q8_0.gguf
