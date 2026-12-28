# Xylolabs/Pine-1-Preview-MLX-8bit

## Resumen

Pine-1-Preview-MLX-8bit es la cuantización en 8 bits para MLX del modelo Pine-1-Preview de Xylolabs, un modelo multimodal de tipo mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, afinado a partir de Qwen/Qwen4-35B-A3B para razonamiento, programación y uso de herramientas, con soporte añadido de coreano.

El modelo resuelve la necesidad de ejecutar un MoE multimodal de 35B en hardware Apple Silicon mediante pesos MLX de 8 bits compatibles con `mlx-lm` y `oMLX`. Según la tarjeta del modelo, esta cuantización presenta un KL medio un 21 % inferior al de la línea base RTN del mismo tamaño, con un KL medio de 0,0123 y una coincidencia Top-1 del 96,0 % frente a los pesos BF16.

Es relevante ahora porque permite desplegar localmente un modelo de razonamiento y visión con decodificación especulativa nativa (MTP), offload de la tabla PLE a SSD y soporte de agentes de programación en equipos con memoria unificada, sin depender de GPUs dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal derivada de Qwen4-35B-A3B: 40 capas híbridas (Gated DeltaNet + Sparse Attention), 256 expertos, tabla n-gram de 20B, codificador de visión y MTP nativo |
| Parametros totales | 35B (35B-A3B, dato del modelo base) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (MLX); el modelo base dispone también de GGUF y MLX-4bit |
| Idiomas soportados | no disponible en la ficha; la tarjeta del modelo base menciona soporte de coreano además del inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8 bits; 61,153 GB) |

## Arquitectura y entrenamiento

Pine-1-Preview parte de Qwen/Qwen4-35B-A3B y conserva su estructura MoE de 35B parámetros totales con 3B activos por token. El bloque principal combina 40 capas híbridas de Gated DeltaNet y atención dispersa (Sparse Attention), con 256 expertos enrutados, una tabla n-gram de 20B parámetros y un codificador de visión para entradas multimodales. Incluye además decodificación especulativa nativa mediante MTP (multi-token prediction).

El afinado del modelo base se orientó a razonamiento, generación de código y uso de herramientas, con soporte añadido de coreano. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La versión MLX-8bit es una cuantización de Pine-1-Preview realizada con el método de Xylolabs (tensix-bfp-gptq), que según la tarjeta reduce el KL medio un 21 % respecto a la cuantización RTN de referencia del mismo tamaño.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso.
- Generación y finalización de código, con resultados destacados en HumanEval+ (92,1 %) y LiveCodeBench v6 (53,7 %).
- Razonamiento matemático y científico (AIME 2026: 83,3 %; GPQA Diamond: 86,4 %).
- Capacidades multimodales de visión mediante codificador de visión integrado (requiere `oMLX >= 0.8.6rc1` para visión).
- Seguimiento de instrucciones en inglés (IFEval EN: 90,4 %; IFBench: 50,9 %).
- Soporte de coreano (CLIcK: 79,8 %; KMMLU-Pro: 70,2 %; KoBALT: 55,1 %).
- Decodificación especulativa nativa con MTP (activando `mtp_enabled = true` en `oMLX`).
- Offload de la tabla PLE a SSD para checkpoints que superen el 70 % de la memoria unificada.

## Casos de uso

- Asistente de programación local en Mac: el modelo puede integrarse en flujos de agentes de código (la tarjeta incluye una instrucción lista para agentes de programación) ejecutándose íntegramente en Apple Silicon con pesos MLX de 8 bits.
- Atención al cliente multilingüe: combina buen seguimiento de instrucciones en inglés (90,4 % en IFEval) con soporte de coreano, adecuado para equipos de soporte con usuarios de ambos idiomas.
- Automatización de flujos de trabajo con herramientas: aunque su puntuación en AutomationBench (26,7 %) queda por debajo de Qwen4-35B-A3B (46,7 %), supera a Solar Mini 4.5 (13,3 %) y Mi:dm K 3.0 Pro (1,7 %), por lo que es utilizable en automatizaciones sencillas tipo Zapier.
- Análisis de documentos con imágenes: el codificador de visión permite extraer información de capturas, diagramas o documentos escaneados en local usando `oMLX`.
- Razonamiento matemático y técnico asistido: con un 83,3 % en AIME 2026 y 86,4 % en GPQA Diamond, sirve para tutoría o verificación de problemas científicos en entornos sin conexión.
- Desarrollo de herramientas de evaluación de cuantizaciones: el checkpoint publica métricas de KL y Top-1 frente a BF16, útil como referencia para comparar métodos de cuantización en MLX.

## Benchmarks y rendimiento

Resultados publicados en la tarjeta del modelo base (Pine-1-Preview en BF16; la cuantización MLX-8bit conserva un 96,0 % de coincidencia Top-1 y KL medio de 0,0123 frente a BF16):

| Benchmark | Pine-1-Preview | Solar Mini 4.5 | Mi:dm K 3.0 Pro | Qwen4-35B-A3B |
|---|---:|---:|---:|---:|
| Parámetros | 35B-A3B | 34B-A3B | 120B-A12B | 35B-A3B |
| AIME 2026 / GPQA Diamond | 83,3 % / 86,4 % | 90,0 % / 86,9 % | 93,3 % / 80,3 % | 93,3 % / 85,1 % |
| MMLU-Pro / SuperGPQA | 83,6 % / 64,8 % | 82,7 % / 59,8 % | 80,4 % / 59,8 % | 84,6 % / 66,5 % |
| LiveCodeBench v6 / HumanEval+ | 53,7 % / 92,1 % | 71,4 % / 94,5 % | 55,4 % / 95,1 % | 56,6 % / 91,8 % |
| IFEval (EN) / IFBench | 90,4 % / 50,9 % | 96,3 % / 86,9 % | 86,7 % / 81,1 % | 89,6 % / 45,9 % |
| CLIcK / KMMLU-Pro / KoBALT | 79,8 % / 70,2 % / 55,1 % | 90,8 % / 75,6 % / 65,4 % | 84,9 % / 72,5 % / 58,9 % | 82,7 % / 72,2 % / 60,1 % |
| AutomationBench (Zapier 60Q) | 26,7 % | 13,3 % | 1,7 % | 46,7 % |
| KoBALT-700 CJK Leak (menor es mejor) | 8,7 % | 13,7 % | 28,1 % | 59,4 % |

Rendimiento de la cuantización MLX (según la tarjeta de este repositorio):

| Pesos | Tamaño (GB) | KL medio | Top-1 medio |
|---|---:|---:|---:|
| Xylolabs MLX 4-bit | 36,148 | 0,0353 | 92,9 % |
| Xylolabs MLX 8-bit | 61,153 | 0,0123 | 96,0 % |

Notas de la tarjeta: las puntuaciones de Qwen4-35B-A3B se corrigieron el 2026-12-22 por límites de respuesta desiguales; HumanEval+ y LiveCodeBench se recalificaron el 2026-12-24, y en LiveCodeBench Pine-1-Preview baja de 57,7 % a 53,7 %. En el examen CSAT 2027 (358 preguntas de texto), Pine-1-Preview obtiene 271,4 frente a 327,7 de Solar, 304,4 de Qwen4 y 303,7 de Mi:dm.

## Requisitos de hardware

- Tamaño del repositorio: 61,2 GB (pesos MLX de 8 bits, 61,153 GB).
- Requiere Apple Silicon con memoria unificada; si el checkpoint supera el 70 % de la memoria unificada, la tarjeta recomienda activar `qwen4_ple_ssd_offload` para descargar la tabla PLE a SSD.
- Para el modelo base en BF16, la tarjeta indica vLLM 0.36.0 o nightly, o Transformers 5.27.
- Para texto en MLX: `mlx >= 0.32.5` y la build de `mlx-lm` de la PR 2140 (`pip install "mlx-lm @ git+https://github.com/ml-explore/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17"`).
- Para visión, offload PLE o Lightning MTP: `oMLX >= 0.8.6rc1` (`omlx serve --model-dir ./models`).
- GPUs dedicadas compatibles: no disponible (formato exclusivo MLX; para CUDA usar la versión GGUF o el checkpoint BF16).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Licencia | Disponibilidad | Rendimiento (referencia) |
|---|---|---|---|---|
| Pine-1-Preview-MLX-8bit | 35B-A3B | Apache 2.0 | MLX (este repo); base con GGUF, MLX-4bit y vLLM | Hereda las cifras de Pine-1-Preview con 96,0 % Top-1 frente a BF16 |
| Qwen4-35B-A3B | 35B-A3B | no disponible | Hugging Face (modelo base) | MMLU-Pro 84,6 %, AutomationBench 46,7 %, KoBALT-700 leak 59,4 % |
| Solar Mini 4.5 | 34B-A3B | no disponible | no disponible | AIME 2026 90,0 %, IFEval 96,3 %, CLIcK 90,8 % |
| Mi:dm K 3.0 Pro | 120B-A12B | no disponible | no disponible | AIME 2026 93,3 %, HumanEval+ 95,1 %, AutomationBench 1,7 % |

## Limitaciones y advertencias

- La cuantización MLX-8bit solo es ejecutable en el ecosistema MLX (Apple Silicon); no se puede desplegar en GPUs NVIDIA sin recurrir a los otros formatos del modelo base.
- Requiere versiones concretas y builds no estándar de `mlx-lm` (PR 2140) u `oMLX >= 0.8.6rc1`; fuera de esas versiones pueden fallar la visión, MTP o el offload PLE.
- La pérdida de precisión frente a BF16 es medible (KL medio 0,0123, Top-1 96,0 %): en tareas sensibles a exactitud conviene validar con evaluaciones propias o usar el checkpoint BF16.
- El rendimiento en razonamiento (AIME 2026 83,3 %), LiveCodeBench v6 (53,7 %), coreano (CLIcK 79,8 %) y automatización (AutomationBench 26,7 %) queda por debajo de Qwen4-35B-A3B y de Solar Mini 4.5 en varios de esos ejes; la propia tarjeta advierte de correcciones recientes de puntuaciones.
- La tarjeta reporta una puntuación de 271,4 en CSAT 2027, por debajo de los competidores (303,7–327,7).
- Riesgo de alucinación y sesgos: no se han publicado análisis específicos en la información disponible.
- Idiomas soportados oficialmente: no disponible; el soporte documentado se limita a inglés y coreano.
- La licencia Apache 2.0 permite uso comercial, pero la tarjeta remite a NOTICE para atribución.

## Enlaces

- Repositorio MLX-8bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-8bit
- Modelo base: https://huggingface.co/Xylolabs/Pine-1-Preview
- Versión GGUF: https://huggingface.co/Xylolabs/Pine-1-Preview-GGUF
- Versión MLX-4bit: https://huggingface.co/Xylolabs/Pine-1-Preview-MLX-4bit
- Modelo origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/pine-1-preview-mlx-8bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- PR 2140 de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio del método de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Web de Xylolabs: https://xylolabs.com/en/
