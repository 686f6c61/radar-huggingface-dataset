# Saucee/saphire-2.6b

## Resumen

Saphire-2.6B es un modelo de lenguaje de 2.600 millones de parámetros desarrollado por Saucee, construido como adaptación del modelo abierto LiquidAI/LFM2.5-2.6B mediante ajuste fino supervisado (SFT) con adaptadores LoRA y destilación de profesores frontera. Su enfoque es de investigación: el autor lo presenta como un modelo "hecho para ser medido", con evaluaciones ciegas y selladas sobre un panel de 518 ítems que cubre rompecabezas lógicos tipo ZebraLogic, problemas matemáticos GSM8K, simulación de máquinas de estado, acertijos de caballeros y escuderos, y preguntas de juicio y toma de decisiones.

El checkpoint más reciente es SFT v2 "TESSERACT" (21 de diciembre de 2026), entrenado sobre una mezcla de 212.000 filas con currículo verificable, trazas de razonamiento de dos profesores frontera (GLM-5.3 y DeepSeek-v4.1-flash) y un bloque de "ensayo de juicio" para evitar el olvido catastrófico de esa capacidad. El modelo está orientado exclusivamente al inglés y se distribuye bajo la licencia LFM Open License, con pesos en formato safetensors compatibles con transformers.

Su relevancia radica en la transparencia metodológica: publica tarjetas de puntuación por checkpoint, reconoce explícitamente los resultados nulos (el bloque de bucle y el giro de Möbius no aportan ganancia sobre el SFT plano) y documenta un toolkit de edición de pesos (Weight Surgeon, WT-0, WT-1, AUGMENT). Es un caso de estudio útil para quienes investigan currículos verificables, RLVR/GRPO y destilación de profesores en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en LFM2 (LiquidAI), con extensiones experimentales de looped transformers y "Möbius twist" |
| Parametros totales | 2.600 millones (2.6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | LFM Open License (license: other, license_name: lfm-open-license) |
| Formato de pesos | safetensors (transformers); adaptadores LoRA en adapters/ y pesos completos fusionados en full-weights/ |

## Arquitectura y entrenamiento

Saphire-2.6B parte del modelo donante LiquidAI/LFM2.5-2.6B, una arquitectura transformer de la familia LFM2 de LiquidAI. Sobre esa base, el autor aplica ajuste fino supervisado con LoRA (r32, alpha 64) y explora modificaciones estructurales experimentales: bloques de bucle (looped transformers) con repetición K=2 en las capas 10–17 y un "Möbius twist" mediante intercambio (`swap`). El entrenamiento del checkpoint SFT v2 se realizó en 1.990 pasos sobre una única RTX 3090.

La mezcla de datos de SFT v2 "TESSERACT" comprende 212.000 filas a una época: 122.000 del currículo v1 (rompecabezas ZebraLogic de 2×2 a 3×4 con trazas de propagación de restricciones, problemas matemáticos, conversión de unidades, cadenas y bits), 83.000 del currículo v2 con dificultad superior (zebra 3×5, 4×4, matemáticas más duras), 3.000 trazas verificadas de dos profesores frontera (GLM-5.3 con 1.460 y DeepSeek-v4.1-flash con 1.540) y 4.000 filas de "ensayo de juicio" basadas en trazas de Ruby-1.5B (250 únicas × 16) para mitigar el olvido de esa capacidad. El dataset está publicado como Saucee/saphire-curriculum. El autor menciona además RLVR con GRPO y un toolkit de edición de pesos (Weight Surgeon, WT-0 weight_trainer, WT-1 knowledge_editor con ediciones de hechos tipo ROME, AUGMENT con 40 métodos y AutoTune), aunque no se detalla su contribución cuantitativa al checkpoint publicado.

## Capacidades

- Generación de texto en inglés con modo de razonamiento por cadena de pensamiento (chain-of-thought).
- Resolución de rompecabezas lógicos de rejilla tipo ZebraLogic con trazas de propagación de restricciones; precisión exacta de rejilla del 95,0 % en 2×2, 80,0 % en 2×3, 65,0 % en 2×4, 70,0 % en 3×2, 45,0 % en 3×3 y 22,5 % en 3×4 (precisión por celda de 98,8 / 94,6 / 90,6 / 85,8 / 72,5 / 61,7 respectivamente).
- Problemas matemáticos de enunciado (GSM8K) con un 62,0 % de acierto en el checkpoint SFT v2 plano.
- Simulación de máquinas de estado ("regmachine") con un 83,3 % de acierto.
- Preguntas de juicio y toma de decisiones: 15/18 en el canario de 18 ítems (resultado respaldado por ensayo, no una afirmación de generalización; el holdout fresco de 72 ítems está pendiente).
- Razonamiento multi-paso mediante trazas de cadena de pensamiento destiladas de profesores frontera.
- Capacidad débil de transferencia a acertijos de caballeros y escuderos (16,7 %).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni capacidades multilingües más allá del inglés.

## Casos de uso

- Evaluación de currículos verificables en investigación: el modelo sirve como banco de pruebas para medir cómo un currículo procedural (zebra, matemáticas, cadenas, bits) y la destilación de profesores afectan a un modelo de 2,6B, con tarjetas de puntuación ciegas y comparables entre checkpoints.
- Resolución asistida de rompecabezas lógicos de rejilla pequeña: para puzzles 2×2 y 2×3 el modelo alcanza precisiones del 95,0 % y 80,0 %, lo que lo hace utilizable en demos interactivas de deducción por restricciones donde el tamaño de la rejilla está acotado.
- Simulación y verificación de máquinas de estado: con un 83,3 % en "regmachine", puede emplearse para trazar transiciones de autómatas finitos en ejercicios de docencia o en pruebas de razonamiento secuencial.
- Clasificación y respuesta a preguntas de juicio en dominios acotados: el bloque de ensayo de juicio eleva el resultado del 61,1 % del donante al 83,3 % en el canario de 18 ítems, útil para prototipos de decisión con dominios cerrados y validación posterior en holdout.
- Generación de trazas de razonamiento para destilación: al estar entrenado con trazas de profesores frontera, puede usarse como generador de cadenas de pensamiento de bajo coste en pipelines de aumento de datos para modelos mayores o para otros dominios.
- Investigación en edición de pesos y aumento de pesos: el repositorio incluye Weight Surgeon, WT-0, WT-1 (ediciones de hechos tipo ROME) y AUGMENT (40 métodos), por lo que el modelo actúa como sujeto de experimentos de edición selectiva y ajuste sin gradiente completo.
- Despliegue en hardware de consumo para pruebas: con 5,39 GB en bf16 y entrenamiento realizado en una RTX 3090, es viable ejecutar inferencias locales en GPUs de gama alta de consumo para experimentación.

## Benchmarks y rendimiento

Panel ciego y sellado de 518 ítems por ejecución. K es el índice compuesto relativo a Ruby-1.5B (K = 1,18 en el mejor checkpoint; la puerta compuesta K ≥ 2,0 queda en FAIL).

| Ejecución | K ×Ruby | zebra mean | GSM8K | judgment | knights | regmachine |
|---|---:|---:|---:|---:|---:|---:|
| SFT v1 (2026-12-20) | 0,99 | 65,4 % | 70,5 % | 22,2 % (4/18) | 6,7 % | 80,0 % |
| idloop — loop-aware (K=2) | 0,99 | 67,5 % | 71,5 % | 11,1 % (2/18) | 0,0 % | 93,3 % |
| SFT v2 — loop-aware | 1,13 | 64,2 % | 62,0 % | 66,7 % (12/18) | 10,0 % | 90,0 % |
| SFT v2 — flat | 1,18 | 62,9 % | 62,0 % | 83,3 % (15/18) | 16,7 % | 83,3 % |
| Donante (sin adaptador) | — | — | 72/100* | 61,1 % (11/18) | — | — |

\*El dato del donante en GSM8K aparece como "72/100" en la model card; no se especifica la métrica exacta.

Desglose de zebra por tamaño en SFT v2 plano (precisión exacta de rejilla / precisión por celda): 2×2 95,0 % (98,8) · 2×3 80,0 % (94,6) · 2×4 65,0 % (90,6) · 3×2 70,0 % (85,8) · 3×3 45,0 % (72,5) · 3×4 22,5 % (61,7).

El adaptador J* de solo juicio (conjunto limpio de 176 filas) obtiene 66,7 % (12/18), con geometría de delta concentrada en FFN (81 %) y capas tardías 21–29, y coseno frente a v1/v2 de aproximadamente 0,00–0,05. El autor declara explícitamente que el bucle y el giro no aportan ganancia sobre el SFT plano (K loop-aware 1,13 frente a 1,18).

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,4 GB en bf16 para los pesos completos fusionados (v0.1, 5,39 GB); el repositorio completo ocupa 5,8 GB.
- GPU recomendadas: el entrenamiento del SFT v2 se realizó en una única RTX 3090; para inferencia en bf16 cabe en GPUs de consumo de gama alta con 16 GB o más (RTX 4080/4090, RTX 3090). Para servidores, A100 o H100 son suficientes con holgura, aunque no se han publicado cifras de latencia ni throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 8–12 GB de VRAM en bf16 o con cuantización adicional (no se publican pesos cuantizados, por lo que la cuantización habría que generarla localmente).
- Opciones de despliegue: transformers con AutoModelForCausalLM y AutoTokenizer (subcarpetas full-weights/v0.1-20261220 o adapters/sft-v1-20261220); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere uso con Inference Endpoints de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saphire-2.6B (SFT v2 flat) | 2,6B | no disponible | K=1,18 ×Ruby; zebra 2×2 95,0 %; GSM8K 62,0 %; judgment 15/18 | LFM Open License | Hugging Face (Saucee/saphire-2.6b) |
| LiquidAI/LFM2.5-2.6B (donante) | 2,6B | no disponible | GSM8K 72/100*; judgment 11/18 (61,1 %) | LFM Open License | Hugging Face (LiquidAI/LFM2.5-2.6B) |
| Ruby-1.5B | 1,5B | no disponible | Referencia del índice compuesto (K=1,00) | no disponible | no disponible |
| Saphire-V3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (Saucee/saphire-v3) |

La comparación directa más relevante es con el donante LFM2.5-2.6B: Saphire mejora el juicio del 61,1 % al 83,3 % en el canario de 18 ítems, pero empeora GSM8K (62,0 % frente a 72/100 del donante), lo que sugiere un compromiso entre capacidades tras el ajuste. Ruby-1.5B actúa como referencia normalizadora del índice compuesto. Saphire-V3 es la iteración posterior del mismo autor, publicada en un repositorio propio.

## Limitaciones y advertencias

- El resultado de juicio (15/18) está respaldado por ensayo y el autor lo califica explícitamente como no generalizable; el holdout fresco de 72 ítems está pendiente de publicación.
- La puerta compuesta K ≥ 2,0 queda en FAIL (K = 1,18), y el bloque de bucle y el giro de Möbius no aportan ganancia sobre el SFT plano (resultado nulo admitido).
- Capacidad débil en acertijos de caballeros y escuderos (16,7 %) y caída acusada en zebra 3×4 (22,5 %), lo que limita su uso a rejillas pequeñas.
- El modelo solo está entrenado y evaluado en inglés; no hay evidencia de capacidades multilingües.
- No se documentan longitud de contexto, cuantizaciones ni soporte de tool calling o agentes, por lo que no es apto para producción sin validación previa en esos frentes.
- Riesgo de alucinación inherente a un modelo de 2,6B con razonamiento por cadena de pensamiento; las trazas pueden ser plausibles sin ser correctas en dominios fuera del currículo.
- La licencia LFM Open License impone condiciones específicas para uso comercial; hay que revisar sus términos antes de desplegar.
- Sesgos conocidos: no se han publicado análisis de sesgo en la información disponible.
- El repositorio contiene múltiples checkpoints y adaptadores (v0.1 fusionado, sft-v1, sft-v2, J*, loop_adapter.pt); es necesario seleccionar explícitamente la subcarpeta correcta para evitar cargar pesos no deseados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Saucee/saphire-2.6b
- Dataset de currículo: https://huggingface.co/datasets/Saucee/saphire-curriculum
- Modelo donante: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Saphire-V3: https://huggingface.co/Saucee/saphire-v3
- Tarjetas de puntuación (rutas dentro del repositorio): `evals/sft-v2-flat.scorecard.md`, `evals/sft-v2-loopaware.scorecard.md`, `evals/sft-v1.scorecard.md`, `evals/sft-v1-idloop.scorecard.md`, `evals/donor-judgment.scorecard.md`
- Documentación del toolkit (rutas dentro del repositorio): `docs/` (Weight Surgeon, WT-0 weight_trainer, WT-1 knowledge_editor, Weight Handbook, AUGMENT, AutoTune)
