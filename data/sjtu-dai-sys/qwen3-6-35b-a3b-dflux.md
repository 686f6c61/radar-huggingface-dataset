# SJTU-DAI-Sys/Qwen3.6-35B-A3B-DFlux

## Resumen

Qwen3.6-35B-A3B-DFlux es un modelo borrador (draft model) de decodificación especulativa desarrollado por SJTU-DAI-Sys para acelerar la inferencia de Qwen/Qwen3.6-35B-A3B, un modelo MoE de 35B parámetros totales con 3B activos. No es un modelo generativo autónomo: se carga junto al modelo objetivo y propone bloques de tokens candidatos que el modelo grande verifica mediante rejection sampling, preservando exactamente la distribución del objetivo.

La arquitectura DFlux combina un backbone híbrido SWA-GQA (5 capas de sliding-window attention seguidas de 1 capa de atención completa GQA) con convoluciones locales por bloque, un módulo R-Corrector que aplica correcciones residuales paralelas sobre los 16 candidatos principales y supervisión jerárquica (KL forward en el backbone y pérdida D-PAL en la salida final). El checkpoint ocupa 2,1 GB y contiene 526 millones de parámetros, muy por debajo de los 35B del modelo objetivo.

Su relevancia práctica es el aumento de throughput: con SGLang y rejection sampling, alcanza aceleraciones de hasta 4,57x sobre el modelo autorregresivo puro en GSM8K con batch size 1, y mantiene 1,59x–2,67x en batch 64, con longitudes medias de aceptación de 3,85–6,66 tokens según tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlux: backbone híbrido SWA-GQA (5 capas SWA + 1 capa GQA densa) con convolución local por bloque y módulo R-Corrector |
| Parametros totales | 526.253.056 (dato de safetensors) |
| Parametros activos | no disponible (el modelo objetivo Qwen3.6-35B-A3B declara 3B activos; el borrador no es MoE) |
| Longitud de contexto | no disponible (evaluado con entradas de 32K–64K tokens en benchmarks de contexto largo) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

DFlux es un modelo borrador para decodificación especulativa con verificación por rejection sampling. El backbone alterna 5 capas de sliding-window attention con 1 capa de atención completa con GQA, y cada capa incorpora una convolución agrupada de ámbito local por bloque para preservar dependencias intra-bloque tanto en contexto corto como largo, acotando el crecimiento del KV cache histórico. Sobre las logits del vocabulario completo se aplica un R-Corrector que calcula correcciones residuales predecesor-sucesor en paralelo sobre los 16 candidatos principales, manteniendo intacta la distribución del modelo objetivo bajo rejection sampling.

El entrenamiento usa 1,4 millones de muestras: 900K de Open-PerfectBlend, 300K de Nemotron-Post-Training-Dataset-v2 y 200K de WildChat. Los prompts se conservan y las respuestas se regeneran con Qwen3.6-35B-A3B a temperatura 1. La supervisión es jerárquica: KL forward en el backbone para cobertura de candidatos y pérdida D-PAL en la salida final para optimizar directamente la longitud de aceptación por bloque. Se entrenó en 16 GPU NVIDIA H800 con batch global 128, usando Adam (lr 6e-4) y Muon (lr 0,01). El framework LEGOSpec gestiona el diseño y entrenamiento del borrador.

## Capacidades

- Decodificación especulativa: propone bloques de tokens candidatos verificados por Qwen3.6-35B-A3B, sin alterar la distribución de salida del modelo objetivo.
- Aceleración de generación autorregresiva en texto general, matemáticas, código y contexto largo.
- Soporte de rejection sampling con preservación exacta de la distribución del objetivo.
- Integración con SGLang para serving de alta concurrencia (batch 1 a 64).
- No genera texto de forma autónoma: requiere el modelo objetivo para embeddings compartidos, cabeza de salida y verificación.
- Capacidades multilingües: no disponibles de forma explícita; heredadas del modelo objetivo solo en la medida en que el borrador las aproxime.
- Sin soporte declarado de tool calling, agentes, visión ni audio por sí mismo.

## Casos de uso

- Serving de Qwen3.6-35B-A3B con SGLang: cargar el borrador junto al objetivo para reducir latencia por token en producción; en GSM8K con batch 1 pasa de 132 a 602 TPS (4,57x).
- Generación de código asistida: en MBPP alcanza 532 TPS con batch 1 (4,04x) y longitud media de aceptación 5,88, adecuado para autocompletado e IDE integrado.
- Razonamiento matemático por lotes: en GSM8K con batch 64 sostiene 16.013 TPS (2,67x), útil para pipelines de evaluación o generación masiva de soluciones.
- Chat multi-turno de propósito general: en Alpaca logra 353 TPS con batch 1 (2,69x) y 9.712 TPS con batch 64 (1,59x), apropiado para atención al cliente automatizada.
- Procesamiento de contexto largo: evaluado en LongBench-v2 (MD-QA, L-ICL, SD-QA) con entradas de 32K–64K tokens y aceptación de 3,58–4,16, útil para análisis de documentos extensos.
- Agentes sobre repositorios (SWE-bench): aceptación media de 3,98 en tareas de ingeniería de software, útil para pipelines de CI/CD que ejecutan el modelo objetivo con latencia reducida.
- Reducción de coste en clústeres GPU: al compartir pesos con el objetivo, el borrador añade 2,1 GB y multiplica el throughput sin reentrenar el modelo grande.

## Benchmarks y rendimiento

Longitud media de aceptación (τ) a T=1, block size 8, máximo 1.024 tokens, media de 5 semillas:

| Metodo | Alpaca | MT-Bench | GSM8K | MATH-500 | MBPP | LCB | MD-QA | L-ICL | SD-QA | SWE |
|---|---|---|---|---|---|---|---|---|---|---|
| DFlash | 3,26 | 3,82 | 5,77 | 5,82 | 5,66 | 4,55 | 3,25 | 3,65 | 3,09 | 3,15 |
| DFlash2 | 3,45 | 4,00 | 6,06 | 5,99 | 5,88 | 4,66 | 3,48 | 4,05 | 3,34 | 3,62 |
| DSpark | 3,39 | 3,75 | 5,66 | 5,85 | 4,97 | 4,11 | 3,14 | 3,76 | 3,17 | 2,84 |
| DFlux | 4,13 | 4,59 | 6,89 | 6,54 | 6,24 | 5,09 | 3,60 | 4,16 | 3,58 | 3,98 |

Throughput con SGLang (T=0), TPS y speedup sobre autorregresivo (AR):

| Tarea | Metodo | BS=1 | BS=8 | BS=32 | BS=64 | Avg. τ |
|---|---|---|---|---|---|---|
| Alpaca | AR | 131 / 1,00x | 1033 / 1,00x | 3740 / 1,00x | 6113 / 1,00x | — |
| Alpaca | DFlux | 353 / 2,69x | 2336 / 2,26x | 7125 / 1,91x | 9712 / 1,59x | 3,85 |
| GSM8K | AR | 132 / 1,00x | 1033 / 1,00x | 3740 / 1,00x | 5988 / 1,00x | — |
| GSM8K | DFlux | 602 / 4,57x | 3994 / 3,86x | 12058 / 3,22x | 16013 / 2,67x | 6,66 |
| MBPP | AR | 132 / 1,00x | 1033 / 1,00x | 3565 / 1,00x | 5677 / 1,00x | — |
| MBPP | DFlux | 532 / 4,04x | 3533 / 3,42x | 10136 / 2,84x | 13120 / 2,31x | 5,88 |

## Requisitos de hardware

- VRAM del borrador: 2,1 GB en bfloat16; se suma a la del modelo objetivo Qwen3.6-35B-A3B.
- Entrenamiento de referencia: 16 GPU NVIDIA H800 con batch global 128.
- GPU recomendadas para serving: H100/H800 o A100 para el objetivo de 35B; el borrador añade una carga marginal.
- Consumer GPU: el borrador cabe en cualquier GPU con 4 GB libres, pero el objetivo de 35B requiere cuantización agresiva o múltiples GPU; no se documentan configuraciones consumer.
- Despliegue: SGLang (soportado vía LEGOSpec); vLLM, llama.cpp, Ollama y TGI no están documentados para este checkpoint.
- Throughput medido: 131–6113 TPS (AR) frente a 353–16013 TPS (DFlux) según tarea y batch.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | τ media (GSM8K) | Speedup max (BS=1) | Licencia |
|---|---|---|---|---|---|
| DFlux (este) | 526M | Híbrido SWA-GQA + R-Corrector | 6,89 | 4,57x | no disponible |
| DFlash2 | no disponible | Borrador especulativo | 6,06 | 3,92x | no disponible |
| DSpark | no disponible | Borrador especulativo | 5,66 | 3,82x | no disponible |
| DFlash | no disponible | Borrador especulativo | 5,77 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: sin Qwen3.6-35B-A3B no puede generar salidas válidas; requiere embeddings, cabeza de salida y verificación del objetivo.
- Licencia no disponible: no se puede confirmar el uso comercial; verificar con el autor antes de desplegar en producción.
- Idiomas soportados no declarados; el rendimiento multilingüe depende de la cobertura del dataset de entrenamiento (mayoritariamente inglés).
- Riesgo de alucinación heredado del modelo objetivo; el borrador no corrige errores semánticos, solo acelera.
- La longitud de contexto del borrador no está especificada; los benchmarks de contexto largo usan 32K–64K tokens de entrada, pero no se garantiza más allá.
- Dependencia del framework LEGOSpec y de SGLang; no hay soporte documentado en vLLM, llama.cpp u Ollama.
- Solo 127 descargas y 0 likes en el momento de la ficha: ecosistema y validación comunitaria muy limitados.
- Los speedups caen con el batch (de 4,57x a 2,67x en GSM8K de BS=1 a BS=64), por lo que el beneficio es mayor en baja concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SJTU-DAI-Sys/Qwen3.6-35B-A3B-DFlux
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio LEGOSpec: https://github.com/SJTU-DAI-Sys/LEGOSpec
- Paper LEGOSpec: https://arxiv.org/abs/2611.33004
- Dataset Open-PerfectBlend: https://huggingface.co/datasets/mlabonne/open-perfectblend
- Dataset Nemotron-Post-Training-Dataset-v2: https://huggingface.co/datasets/nvidia/Nemotron-Post-Training-Dataset-v2
- Dataset WildChat: https://huggingface.co/datasets/allenai/WildChat
