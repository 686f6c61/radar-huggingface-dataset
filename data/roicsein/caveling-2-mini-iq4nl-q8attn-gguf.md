# roicsein/caveling-2-mini-iq4nl-q8attn-gguf

## Resumen

Caveling-2-Mini (IQ4_NL + Q8_0-attention GGUF) es una cuantización comunitaria no oficial del modelo `caveman-so/caveling-2-mini`, que a su vez es un fine-tune del Inkling-2-Mini de Thinking Machines. Se trata de un modelo de arquitectura MoE con bucles de iteración (looped MoE) de 26.070 millones de parámetros totales y aproximadamente 3.400 millones de parámetros activos por token. Esta build concreta, publicada por el usuario `roicsein`, está optimizada para hardware AMD RDNA (en concreto Radeon AI PRO R9700, gfx1201) y utiliza cuantización mixta: IQ4_NL para los expertos MoE y Q8_0 para las proyecciones de atención.

El modelo resuelve el problema de ejecutar un razonador MoE de 26B en GPUs de consumo profesional con 32 GiB de VRAM, manteniendo una ventana de contexto de 262.144 tokens. La innovación principal de esta build es preservar en Q8_0 (8 bits) las 168 proyecciones de atención, que son precisamente los tensores que Caveling fine-tuneó respecto al modelo base, mientras que el resto de pesos se comprimen a 4 bits. Esto reduce el error de cuantización en atención a un 0,57 % medio (0,71 % máximo), un orden de magnitud inferior al error de los expertos (~6,4-9,4 %).

Es relevante ahora porque demuestra que las cuantizaciones selectivas por tipo de tensor permiten mantener la paridad de precisión con builds de referencia en hardware AMD, aunque con un coste medible en eficiencia de tokens (+35 % de tokens de finalización frente a la referencia LuceLoop). El archivo GGUF ocupa 15.357.634.848 bytes (~14,3 GiB) y es compatible con llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (`inkling2_loop`), transformer con atención y expertos dispersos |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | ~3.400 millones (3,4 B) |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantizacion | IQ4_NL (expertos MoE, output head), Q8_0 (atención, token embedding); normas en F32/F16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF v3 (llama.cpp), 704 tensores, 14,3 GiB |

## Arquitectura y entrenamiento

El modelo base es Inkling-2-Mini de Thinking Machines, una arquitectura MoE con bucles de iteración que activa aproximadamente 3,4 B de parámetros de un total de 26 B por token. Caveling-2-Mini es un fine-tune de ese modelo realizado por caveman-so, cuyo ajuste se concentró en las proyecciones de atención. Esta build GGUF preserva esas proyecciones en Q8_0 (BF16 original → Q8_0, error medio 0,57 %) y cuantiza el resto a IQ4_NL con una matriz de importancia (imatrix), manteniendo tokenizador, plantilla de chat y metadatos byte-idénticos al GGUF Q4_K_M de origen.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en la información proporcionada. La model card menciona que el modelo upstream afirma "menos tokens, misma calidad", pero esa claim no se reprodujo en esta build según las mediciones del autor de la cuantización.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso (modo thinking con tokens de razonamiento).
- Razonamiento matemático (evaluado en GSM8K) y conocimiento general (MMLU, ARC-C).
- Generación y verificación de código (prueba ejecutada de `fib`, gate de código `min_window`).
- Cumplimiento de formato exacto y trampas de cadena (string traps).
- Recuperación en contexto largo (needle-in-a-haystack a 110K y 216K tokens, 4/4 correctas).
- Capacidad multilingüe: limitada a inglés según la model card.
- No se menciona soporte explícito de tool calling o function calling en la información disponible.
- No se menciona soporte de visión ni audio.

## Casos de uso

- Razonamiento con contexto masivo: análisis de repositorios de código completos o documentación técnica de hasta 216K tokens, con recuperación de agujas verificada (4/4 correctas) y prefill de ~116 s a contexto completo en R9700.
- Sustitución de workflows anclados a upstream: si un pipeline ya está fijado a Caveling-2-Mini y se necesita una build GGUF compatible con llama.cpp en AMD, esta cuantización replica el comportamiento del checkpoint de referencia (375/400 vs 376/400 en GSM8K/MMLU/ARC-C).
- Evaluación de cuantizaciones selectivas: sirve como caso de estudio de cuantización mixta por tipo de tensor (Q8_0 en atención, IQ4_NL en expertos) para investigadores que comparan estrategias de compresión.
- Despliegue en GPUs AMD de 32 GiB: el modelo cabe en una Radeon AI PRO R9700 con ROCm 7.16 y decodifica a 33-47 tok/s a 86K de contexto, lo que permite servir un razonador de 26B en hardware no-NVIDIA.
- Procesamiento de documentos largos con PFlash: a 110K tokens el motor pagina a ~34,8K tokens efectivos y logra 102,5 tok/s de decodificación, adecuado para pipelines de extracción sobre corpus extensos.
- Verificación de código en CI: el modelo ejecuta pruebas de código (test `fib`) y cumplimiento de formato exacto, útil como gate automático en pipelines de integración continua, aunque con una falla conocida en el gate `min_window`.

## Benchmarks y rendimiento

Mediciones del autor de la cuantización en AMD Radeon AI PRO R9700 (gfx1201, 32 GiB), ROCm 7.16, temperatura 0, 2026-12-02. Muestras pequeñas (n=100/200/100), de una sola máquina.

| Benchmark | Esta build | Referencia LuceLoop IQ4_NL | Notas |
|---|---|---|---|
| GSM8K/MMLU/ARC-C (agregado) | 375/400 correctas | 376/400 correctas | Paridad de precisión |
| Tokens de finalización totales | 64.124 | 47.506 | +35,0 % |
| Tokens de razonamiento | 54.650 | 38.702 | +41,2 % |
| Tiempo wall-clock (suite) | 595 s | 447 s | ~33 % más lento |
| Prefill (86K tokens) | 30,2-30,4 s (~2.830 tok/s) | 30,3-30,5 s | Paridad |
| Decode (86K tokens) | 33,3 / 46,7 / 47,4 tok/s | 42,4 / 48,7 / 49,7 tok/s | Varianza ±25 % |
| Needle 216K | 4/4 correctas | 4/4 correctas | Prefill ~116 s |
| Needle 110K (PFlash) | 4/4 correctas | 4/4 correctas | Prefill 10,8 s |

Comparación con el archivo upstream Q4_K_M descargado: prefill 52,5 s y decode 23,9-25,4 tok/s, frente a 30,4 s y 33-47 tok/s de esta build.

## Requisitos de hardware

- VRAM estimada: ~14,3 GiB para el archivo GGUF más overhead de contexto KV; a 262K de contexto el consumo crece considerablemente.
- GPU medida: AMD Radeon AI PRO R9700 (gfx1201, 32 GiB) con ROCm 7.16.
- Compatibilidad: llama.cpp upstream con ROCm genérico debería cargar el archivo, pero solo está medido en el fork "lucebox" con kernels WMMA para `inkling2_loop` y kernels RDNA4.
- Cabe en GPU de consumo profesional de 32 GiB; no se reportan pruebas en GPUs de consumo de 16-24 GiB.
- Despliegue: llama.cpp (familia), endpoints compatibles; no se mencionan vLLM, TGI ni Ollama.
- Throughput: prefill ~2.830 tok/s a 86K; decode 33-47 tok/s a 86K; 102,5 tok/s con PFlash a 110K; 35,8 tok/s a 216K.
- Las variantes con atención en BF16 decodifican a ~24 tok/s y el autor recomienda evitarlas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Esta build (Caveling-2-Mini IQ4_NL+Q8_0) | 26,07 B | 3,4 B | 262.144 | Apache 2.0 | GGUF 14,3 GiB | Atención Q8_0, expertos IQ4_NL |
| LuceLoop-26B-Fast-IQ4_NL-16GB (referencia) | 26 B | 3,4 B | 262.144 | no disponible | GGUF | Mejor eficiencia de tokens y wall-clock |
| Caveling-2-Mini Q4_K_M (upstream) | 26,07 B | 3,4 B | 262.144 | Apache 2.0 | GGUF | Prefill 52,5 s, decode ~24 tok/s |
| Inkling-2-Mini IQ4_NL (referencia del autor) | 26 B | 3,4 B | no disponible | no disponible | GGUF | Recomendado por el autor como opción más rápida |

## Limitaciones y advertencias

- Cuantización no oficial: no está afiliada ni respaldada por caveman-so ni por Thinking Machines.
- Eficiencia de tokens degradada: consume un 35 % más de tokens de finalización y un 41,2 % más de tokens de razonamiento que la referencia para la misma precisión.
- ~33 % más lento en wall-clock que la referencia en la suite estándar.
- Una falla dura en el gate de código `min_window`, divulgada por el autor.
- Solo inglés; sin capacidades multilingües declaradas.
- Mediciones de una sola máquina y muestras pequeñas (n=3 por brazo en A/B, ±25 % de varianza en decode); tratar como indicativas.
- Solo medido en Radeon AI PRO R9700 con el fork lucebox; el rendimiento en otras GPUs o con llama.cpp upstream no está verificado.
- El motor declinó la generación a 216K con PFlash (`no_generation_prompt`), con prefill de ~116 s sin paginación.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación fuera del hardware medido supone un riesgo para producción.

## Enlaces

- Hugging Face: https://huggingface.co/roicsein/caveling-2-mini-iq4nl-q8attn-gguf
- Modelo base: https://huggingface.co/caveman-so/caveling-2-mini
