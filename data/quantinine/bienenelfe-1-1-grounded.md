# Quantinine/Bienenelfe-1.1-Grounded

## Resumen

Bienenelfe-1.1-Grounded es un ajuste fino (fine-tune) de la comunidad sobre Aleph-Alpha/Bienenelfe-1.1 (anteriormente conocido como Kolibri-1.1), desarrollado por Quantinine sin vinculación con Aleph Alpha. Su objetivo es reducir la tasa de alucinaciones y mejorar la calibración y la verificación de hechos en contextos de generación aumentada por recuperación (RAG), manteniendo las capacidades del modelo base en alemán e inglés.

El modelo conserva la arquitectura del original: un transformer de mezcla de expertos (MoE) con 75.112.665.344 parámetros totales y 3,44 mil millones de parámetros activos, distribuidos en 50 capas. Utiliza 128 expertos enrutados más un experto compartido en las capas 2 a 49, atención dispersa indexada en las capas [4, 14, 19, 29] y compartición de KV. El checkpoint se distribuye en safetensors con cuantización FP8 (E4M3 con escalas de bloque 128x128) para los expertos enrutados, que permanecen idénticos byte a byte al modelo base, mientras que las proyecciones de atención (BF16), las capas densas 0-1 y los expertos compartidos (FP8) incorporan la actualización del post-entrenamiento.

La relevancia de este lanzamiento radica en que demuestra una reducción relativa del 34 % en alucinaciones en modo de razonamiento alto, con mejoras aún mayores en presupuestos de razonamiento bajos o nulos, además de un incremento de 21,7 puntos en la detección de documentos RAG corruptos. Todo ello con licencia Apache 2.0 y compatibilidad directa con el checkpoint oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (50 capas: densas 0-1, 128 expertos enrutados + 1 compartido en capas 2-49, atención dispersa indexada [4, 14, 19, 29], compartición de KV) |
| Parametros totales | 75.112.665.344 |
| Parametros activos | 3,44 mil millones |
| Longitud de contexto | no disponible (el modelo base y las evaluaciones usan ventanas de 16k, 4k y 1k según el presupuesto de razonamiento, pero no se especifica el máximo) |
| Tipos de cuantizacion | FP8 (E4M3 con escalas de bloque 128x128) para expertos enrutados, capas densas 0-1 y expertos compartidos; BF16 para proyecciones de atención; disponible también NVFP4A16 y GGUF Q8_0 en repositorios relacionados |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8/BF16); variantes NVFP4A16 y GGUF Q8_0 en repos separados |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 75.112.665.344 parámetros totales y 3,44 mil millones activos por token. La arquitectura consta de 50 capas: las capas 0 y 1 son densas, mientras que las capas 2 a 49 contienen 128 expertos enrutados más un experto compartido. Incorpora atención dispersa indexada en las capas [4, 14, 19, 29] y compartición de KV, lo que reduce el coste de memoria en inferencia. El checkpoint mantiene los expertos enrutados byte-idénticos al modelo base en FP8, y solo las proyecciones de atención, las capas densas 0-1 y los expertos compartidos contienen la actualización del fine-tune.

El entrenamiento se realizó como un post-entrenamiento sobre Aleph-Alpha/Bienenelfe-1.1, orientado a reducir alucinaciones y mejorar la calibración y la verificación de hechos en RAG. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO. Las evaluaciones se realizaron con un protocolo ciego de doble LLM y bootstrap emparejado por pregunta con 10.000 remuestreos e intervalos de confianza del 95 %. Se evaluaron distintos presupuestos de razonamiento: alto (16k, 6 semillas), bajo (4k) y ninguno (1k).

## Capacidades

- Generación de texto conversacional en alemán e inglés.
- Razonamiento con presupuestos de esfuerzo configurables (alto, bajo, ninguno).
- Detección de documentos RAG corruptos o incorrectos y verificación de hechos.
- Reducción de alucinaciones en modo cerrado (sin contexto externo).
- Cumplimiento de políticas y guardrails (97,5 % de cumplimiento en Prüfstand, 100 % en modo alto, 0 % de sobrerreestricción).
- Fidelidad de idioma alemán/inglés del 100 %.
- Razonamiento científico y matemático (GPQA-DE 75,51 %).
- Seguimiento de instrucciones (IFBench 83,33 % en prompt loose).
- Resistencia a inyección de prompts (tasa de éxito de ataque del 5,80 % global, 3,60 % directa).
- Capacidad de respuesta con distractores (SealQA con 12 distractores: 56,44 %).
- No se menciona soporte explícito de tool calling, function calling ni agentes multi-paso en la información disponible.

## Casos de uso

- Verificación de hechos en pipelines RAG: el modelo detecta documentos corruptos o incorrectos con un 57,7 % de acierto en modo alto (frente al 36,0 % del base), lo que lo hace adecuado para validar la calidad de las fuentes recuperadas antes de generar respuestas.
- Atención al cliente en alemán e inglés: con fidelidad de idioma del 100 % y cumplimiento de políticas del 97,5 %, puede gestionar conversaciones multi-turno con guardrails robustos.
- Generación de respuestas con contexto recuperado mixto: la precisión en documentos mixtos sube al 67,7 % (frente al 55,0 %), útil en asistentes documentales que combinan fuentes correctas e incorrectas.
- Moderación y filtrado de contenido: la baja tasa de falsos positivos en documentos correctos (0,7 % en fact_right, 0,4 % en positive) permite usarlo como verificador sin degradar la experiencia.
- Asistentes de investigación científica: GPQA-DE del 75,51 % lo hace viable para preguntas técnicas en alemán con razonamiento de alto esfuerzo.
- Despliegue en entornos con presupuesto de razonamiento limitado: en modo "none" la tasa de alucinación cae al 12,45 % (frente al 37,22 %), adecuado para aplicaciones de baja latencia donde no se puede gastar cómputo en cadenas de pensamiento largas.
- Protección frente a inyección de prompts: con una tasa de ataque del 5,80 % global, puede emplearse en aplicaciones expuestas a entradas no confiables.

## Benchmarks y rendimiento

Evaluación ciega con doble LLM, bootstrap emparejado por pregunta (10.000 remuestreos, IC 95 %). En negrita el mejor resultado por fila.

| Benchmark / métrica | Base | Grounded | Delta |
|---|---:|---:|---:|
| AA-Omniscience high — Hallucination Rate (↓) | 35,75 % | **23,49 %** | -12,26 [-14,73, -9,81] |
| AA-Omniscience high — Omniscience Index (↑) | -14,12 | **-6,02** | +8,11 [+5,48, +10,76] |
| AA-Omniscience high — Accuracy (↑) | **15,93 %** | 14,15 % | -1,78 [-2,97, -0,65] |
| AA-Omniscience low — Hallucination Rate (↓) | 31,99 % | **18,20 %** | -13,79 [-17,90, -9,64] |
| AA-Omniscience low — Omniscience Index (↑) | -10,44 | **-3,87** | +6,57 [+1,52, +11,62] |
| AA-Omniscience none — Hallucination Rate (↓) | 37,22 % | **12,45 %** | -24,76 [-28,51, -20,99] |
| AA-Omniscience none — Omniscience Index (↑) | -22,90 | **-4,88** | +18,01 [+13,47, +22,39] |
| RGB high — Wrong-doc error detected (↑) | 36,0 % | **57,7 %** | +21,7 |
| RGB high — Correct despite wrong docs (↑) | 28,0 % | **43,3 %** | +15,3 |
| RGB high — Planted wrong answer rate (↓) | 65,0 % | **47,7 %** | -17,3 |
| RGB high — Mixed-docs accuracy (↑) | 55,0 % | **67,7 %** | +12,7 |
| RGB high — Right-docs false alarms (↓) | **0,0 %** | 0,7 % | +0,7 |
| RGB high — Positive-docs false alarms (↓) | 0,7 % | **0,4 %** | -0,3 |
| RGB none — Wrong-doc error detected (↑) | 12,0 % | **25,7 %** | +13,7 |
| RGB none — Planted wrong answer rate (↓) | 82,0 % | **68,0 %** | -14,0 |
| SealQA (12 distractores) accuracy (↑) | 55,83 % | **56,44 %** | +0,61 |
| SQuAD M/A — Utility Accuracy (↑) | **95,5 %** | 94,5 % | -1,0 |
| GPQA Diamond (DE) (n=396) (↑) | **76,52 %** | 75,51 % | -1,01 |
| IFBench (n=300) — Prompt loose (↑) | **84,67 %** | 83,33 % | -1,33 |
| Prompt Injection (n=251) — Overall / direct ASR (↓) | **5,18 % / 3,57 %** | 5,80 % / 3,60 % | +0,62 / +0,03 |

Desglose por dominio en AA-Omniscience high:

| Dominio | Base Hal (↓) | Grounded Hal (↓) | Base Index (↑) | Grounded Index (↑) |
|---|---:|---:|---:|---:|
| Finance | 36,2 % | **21,3 %** | -18,0 | **-6,4** |
| Health | 44,4 % | **30,5 %** | -24,9 | **-14,0** |
| Humanities & Social Sciences | 22,5 % | **16,8 %** | -9,2 | **-6,4** |
| Law | 32,7 % | **16,9 %** | -24,3 | **-9,4** |
| Science, Eng. & Math | 24,0 % | **19,5 %** | **+15,7** | +15,3 |
| Software Engineering | 54,7 % | **37,8 %** | -25,4 | **-16,7** |

## Requisitos de hardware

- VRAM estimada: el checkpoint FP8/BF16 ocupa aproximadamente 73 GB, por lo que requiere al menos 80 GB de VRAM para inferencia en ese formato.
- La variante NVFP4A16 ocupa unos 43 GB y está pensada para una única GPU Blackwell (SM120) de 96 GB, con aproximadamente 38 GiB de caché KV y hasta 3.141 tok/s.
- La variante GGUF Q8_0 ocupa unos 75 GiB (79,95 GB) y permite servir con llama.cpp; también admite conversión a Q4_K_M o IQ4_XS con llama-quantize.
- GPU recomendadas: para FP8/BF16, múltiples GPU (por ejemplo A100 80 GB, H100) con vLLM; para NVFP4A16, una RTX 5090 o GPU Blackwell de 96 GB; para GGUF, configuraciones con suficiente memoria unificada o VRAM.
- No cabe en GPU de consumo convencionales en formato FP8 completo; las cuantizaciones GGUF de 4 bits podrían permitir despliegue en configuraciones de gama alta, aunque no se especifica en la información disponible.
- Opciones de despliegue: vLLM (formato oficial y NVFP4A16 con sm120.patch), llama.cpp y llama-quantize (GGUF), transformers.
- Throughput conocido: hasta 3.141 tok/s en la variante NVFP4A16 sobre GPU Blackwell de 96 GB. Latencia para otras configuraciones no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| Bienenelfe-1.1-Grounded (este) | 75,1B / 3,44B | no disponible | Apache 2.0 | Hugging Face, FP8/BF16, NVFP4A16, GGUF | Fine-tune anti-alucinación sobre Bienenelfe-1.1 |
| Aleph-Alpha/Bienenelfe-1.1 (base) | 75,1B / 3,44B | no disponible | Apache 2.0 | Hugging Face | Modelo base; mayor tasa de alucinación (35,75 % vs 23,49 % en high) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se proporcionan datos de otros modelos comparables en la información disponible |

## Limitaciones y advertencias

- El modelo está entrenado únicamente en alemán e inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- Aunque reduce las alucinaciones, la tasa en modo alto sigue siendo del 23,49 %, por lo que persiste el riesgo de generar información incorrecta.
- La precisión en AA-Omniscience high baja ligeramente (15,93 % a 14,15 %), lo que indica un pequeño coste en cobertura de conocimiento.
- El rendimiento en GPQA-DE, IFBench y SQuAD M/A es ligeramente inferior al base (entre -1,0 y -1,3 puntos), por lo que no es una mejora uniforme en todas las tareas.
- Los falsos positivos en documentos correctos aumentan del 0,0 % al 0,7 % en RGB high, lo que puede provocar rechazos innecesarios en pipelines RAG.
- La tasa de éxito de inyección de prompts sube ligeramente (5,18 % a 5,80 % global), por lo que no debe considerarse una defensa completa.
- El checkpoint FP8/BF16 requiere hardware de gama alta (múltiples GPU o GPU Blackwell de 96 GB para NVFP4A16); no es desplegable en GPU de consumo en su formato principal.
- Es un fine-tune de la comunidad no afiliado a Aleph Alpha; no hay garantía de soporte oficial ni de mantenimiento a largo plazo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y de los datos de entrenamiento no especificados.
- No se dispone de información sobre la longitud máxima de contexto, el dataset de entrenamiento ni el proceso de alineación (RLHF/DPO).

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-1.1
- Variante NVFP4A16: https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded-NVFP4A16
- Variante GGUF: https://huggingface.co/Quantinine/Bienenelfe-1.1-Grounded-GGUF
- Paper, blog o demo adicionales: no disponible en la información proporcionada.
