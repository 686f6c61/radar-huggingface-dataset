# omkardamame/Qwen4-35B-A3B-DFlash2-v3

## Resumen

Qwen4-35B-A3B-DFlash2-v3 es un modelo borrador (*draft model*) de decodificación especulativa DFlash 2, publicado por el usuario omkardamame en Hugging Face, pensado para acelerar la inferencia de los modelos objetivo de la familia Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador). No es un modelo generativo autónomo: su función es proponer tokens candidatos que el modelo objetivo verifica, de modo que la calidad final de la salida no se altera (la decodificación especulativa es sin pérdidas por construcción).

El checkpoint ocupa 0,8 GB en el repositorio y contiene 395.158.784 parámetros en pesos safetensors, coherente con un borrador de 5 capas en BF16. Se distribuye bajo licencia Apache 2.0 y está alineado con el formato de empaquetado NVFP4_PLANES del runtime Basalt (v0.8.0+), manteniendo compatibilidad con Q8_0 y BF16. La versión v3 es sucesora de DFlash2-v2 e incorpora un corpus on-policy tres veces mayor (4.283 documentos, 25,2 millones de tokens), destilación de profesor BF16 top-64 y objetivos de entrenamiento específicos para decodificación especulativa.

Su relevancia actual radica en que permite servir modelos MoE grandes en GPUs de consumo de 16 GB (por ejemplo, una RTX 5070 Ti) con aceleraciones medidas de entre el 1,1 % y el 5,5 % en velocidad de decodificación según el conjunto de pruebas, manteniendo contexto largo (hasta 573K tokens con KV en int8) y visión dinámica de 12 MP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Borrador de decodificación especulativa DFlash 2, 5 capas, transformer con selector de candidatos (*candidate_selector*) |
| Parámetros totales | 395.158.784 |
| Parámetros activos | no disponible (no es un MoE; es un borrador denso de 5 capas) |
| Longitud de contexto | Entrenado con documentos reales de 12K–32K tokens; en servicio verificado hasta 573K tokens con KV en int8 sobre el modelo objetivo |
| Tipos de cuantización | BF16 (pesos nativos), Q8_0 (`fc.weight` congelado para empaquetado), NVFP4_PLANES (QAT con rejilla UE4M3 de escala de bloque 4/6) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash 2 de 5 capas con pesos en BF16, diseñado para generar bloques de 8 tokens candidatos que el modelo objetivo Qwen4-35B-A3B verifica en paralelo. Incluye un módulo `candidate_selector` que opera sobre una lista corta de vocabulario de borrador de 24.000 tokens (`qwen4-mtp.txt`), y proyecciones de atención y MLP (35 en total) sometidas a QAT de 7 pasos con STE sobre la rejilla ScaleSweep UE4M3 (4/6) de Basalt. `fc.weight` se mantiene congelado para permitir el empaquetado Q8_0, y `conv`/`selector` permanecen en BF16.

El entrenamiento combina varias técnicas: destilación de profesor BF16 top-64 con captura de características de 5 taps hasta 32K tokens de contexto real; alineación híbrida en tokens frontera de cuantización del objetivo para que el borrador coincida con el servicio NVFP4; ponderación dinámica de posiciones (D-PACE / D-PAL) basada en la probabilidad de supervivencia exacta de los slots previos; pérdida LK con annealing (KL → Total Variation) más Rényi-1/2 y maximización directa de la longitud aceptada esperada (EAL/WTV); enmascarado de prefijo variable (VP-Drafter) con 1–3 tokens visibles aleatorios; y autoalimentación secuencial exacta del selector bajo la lista corta de 24.000 tokens. El corpus on-policy (4.283 documentos, 25,2 millones de tokens brutos) se construyó con rollouts reales del objetivo sobre agentes de código, tool calling, parches multiarchivo, Python de sistemas, matemáticas/razonamiento y documentos de contexto largo de 12K–32K (LongBench-v2, SWE-smith, OpenCoder opc-sft-stage2, OpenCodeInstruct, glaive-function-calling-v2 y tareas tipo BFCL).

## Capacidades

- Aceleración de decodificación especulativa sin pérdidas sobre modelos objetivo Qwen4-35B-A3B: cada token propuesto se verifica contra el modelo completo, por lo que la calidad de salida no cambia.
- Generación de bloques de borrador de 8 tokens con aceptación media de 6,00 tokens en agentes multi-herramienta (90 % de aceptación).
- Soporte de tool calling y agentes multi-paso: el corpus de entrenamiento incluye tareas BFCL v4 y function calling.
- Razonamiento matemático y lógico: entrenado con datos de AIME 2025 y razonamiento lógico.
- Codificación y depuración: entrenado con HumanEval+, LiveCodeBench v6, SWE-smith y parches multiarchivo.
- Contexto largo: verificado con Needle-in-a-Haystack a 556.300 tokens de prompt en 58,5 s.
- Visión dinámica: verificado con imágenes PNG de 4000×3000 (12 MP) en 7,5 s.
- Compatibilidad con el runtime Basalt v0.8.0+ y cualquier runtime DFlash 2.
- No dispone de modo de razonamiento propio ni de etiquetas think: es un borrador, no un modelo de chat.

## Casos de uso

- Servicio de agentes de código en GPU de 16 GB: el borrador acelera la generación de parches multiarchivo y tool calling sobre un objetivo Qwen4-35B-A3B empaquetado en NVFP4_PLANES, con 547,4 tok/s medidos en BFCL v4 (106/120, 88,3 %).
- Asistentes de depuración de código: en tareas de depuración se midió 619,8 tok/s frente a 587,5 tok/s de v2 (+5,5 %), lo que reduce la latencia percibida en bucles de edición-ejecución.
- Generación de código en pipelines de CI/CD: con 735,4 tok/s en HumanEval+ y compatibilidad con tool calling, puede integrarse en tareas de autocompletado y revisión automática de parches.
- Procesamiento de documentos largos: con contexto verificado de 556K tokens, es adecuado para resúmenes y preguntas sobre repositorios o contratos extensos sin truncar.
- Análisis de imágenes de alta resolución: la verificación con PNG de 12 MP en 7,5 s permite flujos de inspección visual (capturas de pantalla, planos, documentos escaneados) en el mismo servidor.
- Razonamiento matemático asistido: 572,9 tok/s en AIME 2025 y 633,7 tok/s en razonamiento lógico lo hacen viable para tutores o validadores de soluciones paso a paso.
- Despliegue en estaciones de trabajo con una sola RTX 5070 Ti: el empaquetado NVFP4_PLANES con `fc.weight` en Q8_0 cabe en 16 GB con reserva de VRAM de 96 MiB y sin swap.

## Benchmarks y rendimiento

Mediciones del autor en una RTX 5070 Ti de 16 GB (30 GiB DDR5, relojes de fábrica, KV en int8, contexto máximo de 573K, `vram-reserve-mib: 96`, `Swap: 0B`, sin flags con pérdida), con empaquetado NVFP4_PLANES idéntico (`fc.weight` en Q8_0) y 308 prompts independientes (~400.000 tokens generados):

| Suite (N prompts) | DFlash2-v2 | DFlash2-v3 | Mejora |
|---|---:|---:|---:|
| HumanEval+ (N=82) | 732,9 tok/s (63/82) | 735,4 tok/s (62/82) | +2,5 tok/s |
| Depuración de código (N=24) | 587,5 tok/s (14/24) | 619,8 tok/s (12/24) | +32,3 tok/s (+5,5 %) |
| LiveCodeBench v6 (N=30, ~170K tok) | 467,7 tok/s (13/30) | 476,3 tok/s (16/30) | +8,6 tok/s (+1,8 %) |
| AIME 2025 (N=30, ~155K tok) | 562,4 tok/s (27/30) | 572,9 tok/s (24/30) | +10,5 tok/s (+1,9 %) |
| Razonamiento lógico (N=16, ~33K tok) | 627,0 tok/s (13/16) | 633,7 tok/s (16/16) | +6,7 tok/s (+1,1 %) |
| BFCL v4 tool calling (N=120) | 533,0 tok/s (101/120, 84,2 %) | 547,4 tok/s (106/120, 88,3 %) | +14,4 tok/s (+2,7 %) |
| Contexto largo (N=6) | 310,8 tok/s (6/6) | 318,9 tok/s (6/6) | +8,1 tok/s (+2,6 %) |
| Media de 7 suites (N=308) | 545,9 tok/s (237/308) | 557,8 tok/s (242/308) | +11,9 tok/s (7/7 victorias) |

Verificaciones adicionales: Needle-in-a-Haystack a 556.300 tokens de prompt en 58,5 s (15.658 MiB de VRAM, PASS); visión dinámica de 12 MP (4000×3000 PNG) en 7,5 s (15.660 MiB, PASS); pico en agente multi-herramienta de 488,9 tok/s con 90 % de aceptación y longitud media de borrador de 6,00 tokens.

## Requisitos de hardware

- VRAM del borrador: el repositorio ocupa 0,8 GB en safetensors (395M parámetros en BF16); en servicio comparte GPU con el modelo objetivo y añade una huella mínima.
- VRAM total en servicio: 15.658–15.660 MiB medidos en RTX 5070 Ti de 16 GB con KV en int8 y contexto de 573K.
- GPU recomendadas: RTX 5070 Ti de 16 GB (verificado); GPUs de 24 GB o más (RTX 4090, A100, H100) para mayor margen de contexto o lote.
- Cabe en GPU de consumo: sí, en 16 GB con empaquetado NVFP4_PLANES y `fc.weight` en Q8_0.
- Opciones de despliegue: runtime Basalt v0.8.0+ (con script `splice_v080_df2.py` para empaquetar el borrador en el checkpoint del objetivo) y cualquier runtime DFlash 2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 557,8 tok/s de media en 7 suites; 318,9 tok/s en contexto largo; 488,9 tok/s de pico en agentes multi-herramienta.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (media 7 suites) | Licencia |
|---|---|---:|---|---:|---|
| Qwen4-35B-A3B-DFlash2-v3 | Borrador especulativo DFlash 2 | 395M | 12K–32K entrenamiento; 573K en servicio | 557,8 tok/s | Apache 2.0 |
| Qwen4-35B-A3B-DFlash2-v2 | Borrador especulativo DFlash 2 | no disponible | no disponible | 545,9 tok/s | no disponible |
| Qwen4-35B-A3B-DFlash2-Agent (dari-ai) | Borrador especulativo DFlash 2 | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-Dflash2-Uncensored-Agent (quant-mind) | Borrador especulativo DFlash 2 | no disponible | no disponible | no disponible | no disponible |

La única comparativa cuantitativa publicada es frente a DFlash2-v2, con victoria en las 7 suites (+11,9 tok/s de media). No hay datos de rendimiento de los otros borradores de la familia.

## Limitaciones y advertencias

- Es un borrador, no un modelo autónomo: requiere un modelo objetivo Qwen4-35B-A3B y un runtime DFlash 2 compatible; no puede usarse para generación directa.
- Los benchmarks son mediciones del propio autor en una única configuración (RTX 5070 Ti, Basalt v0.8.0, KV int8); no hay evaluación independiente.
- El rendimiento de aceptación depende del dominio: la mejora es menor en LiveCodeBench (+1,8 %) y razonamiento lógico (+1,1 %) que en depuración de código (+5,5 %).
- En algunas suites el número de aciertos de v3 es inferior al de v2 (HumanEval+ 62/82 frente a 63/82; depuración 12/24 frente a 14/24; AIME 24/30 frente a 27/30), aunque la decodificación especulativa es sin pérdidas y esos cambios reflejan variación del objetivo, no del borrador.
- La alineación QAT está optimizada para el empaquetado NVFP4_PLANES; otros formatos (Q8_0, BF16) son compatibles pero no se han medido con el mismo detalle.
- No se declaran idiomas soportados ni sesgos conocidos; al ser un borrador, los sesgos heredados provienen del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las licencias de los checkpoints base de la cadena de derivación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado ni documentación de la lista de idiomas.

## Enlaces

- Hugging Face: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v3
- Versión anterior: https://huggingface.co/omkardamame/Qwen4-35B-A3B-DFlash2-v2
- Checkpoint objetivo NVFP4 Basalt: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt
- Script de empaquetado: https://huggingface.co/omkardamame/Qwen4-35B-A3B-RadixArk-NVFP4-Basalt/blob/main/splice_v080_df2.py
- Runtime Basalt: https://github.com/jesdga95/basalt
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Derivados citados: https://huggingface.co/dari-ai/Qwen4-35B-A3B-DFlash2-Agent, https://huggingface.co/incoai/Qwen4-35B-A3B-DFlash2, https://huggingface.co/quant-mind/Qwen4-35B-A3B-Dflash2-Uncensored-Agent, https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
