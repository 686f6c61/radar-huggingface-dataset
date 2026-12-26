# yixxx091/Qwen3-14B-XenoSwarm-Wave2

## Resumen

Qwen3-14B-XenoSwarm-Wave2 es un fine-tuning del modelo base Qwen/Qwen3-14B (14 000 millones de parámetros, licencia Apache 2.0), publicado por el usuario yixxx091 en Hugging Face. El repositorio empaqueta dos piezas diferenciadas: por un lado, un checkpoint base fusionado en precisión bf16 (`base_merged_hf/`, promovido del checkpoint interno 252/350); por otro, cuatro adaptadores de bajo rango en formato propietario `.fei` (1,16 GB en total) matemáticamente alineados con ese base. El modelo está orientado a síntesis de código, trazas de ejecución y razonamiento algorítmico, con especial énfasis en Python, tareas multi-fichero y evaluación tipo BigCodeBench, CRUX y EvalPlus.

La propuesta diferencial es una arquitectura de inferencia en dos "marchas": el modo Solo (Gear 1), que carga directamente el checkpoint fusionado, y el modo Turbo (Gear 2), que intercambia en caliente los cuatro adaptadores especialistas sobre una única GPU y ejecuta una selección de respuesta mediante tests unitarios en sandbox (método denominado Diff-CodeT) más arbitraje por pares simétrico. Según la model card, este enfoque mejora la precisión en tareas verificables por tests frente al Qwen3-14B original, con un incremento de Perplejidad de WikiText-103 de 7,2555 a 6,3977 y mejoras estadísticamente significativas medidas con test de McNemar exacto.

La relevancia del modelo radica en que demuestra un patrón de despliegue poco habitual: mantener un único base en VRAM y aplicar adaptadores LoRA de rango bajo conmutables para especializar capacidades (algoritmia, stdlib, código multi-fichero), lo que reduce el coste de almacenamiento y permite arbitraje entre especialistas sin levantar varios modelos completos. El contexto y los idiomas no están declarados explícitamente en la informacion disponible, pero hereda las capacidades del Qwen3-14B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3); adaptadores LoRA de bajo rango conmutables |
| Parametros totales | 14 000 millones (base Qwen/Qwen3-14B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | bf16 (formato del checkpoint); no se declaran otras cuantizaciones específicas |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint `base_merged_hf/`) + adaptadores `.fei` (formato propietario) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B en bf16 como base fusionada, con arquitectura transformer densa de 14B parámetros. Sobre ese base se han entrenado cuatro adaptadores de bajo rango en formato `.fei` que actúan como overlays conmutables: `01_qwen_stdlib_champion.fei` (marcador de identidad, reproduce el 252/350 base), `02_qwen_arch_c5_titan.fei` (especialista CRUX-100:67 / MultiFile-50:50, 251/350), `03_qwen_splice_hybrid.fei` (híbrido por bandas de capas, KodCode-100:86 / MultiFile-50:50, 251/350) y `04_qwen_algomath_bcb.fei` (especialista algorítmico BCB-100:54). Los adaptadores en total ocupan 1,16 GB, muy por debajo del peso completo del modelo.

El entrenamiento se orientó a código y trazas de ejecución, con evaluaciones sobre BigCodeBench, CRUXEval, EvalPlus (HumanEval+ y MBPP+), KodCode y MultiFile. La model card no detalla número de tokens de entrenamiento ni composición exacta del dataset, pero menciona benchmarks held-out sin solapamiento con entrenamiento y un archivo `PROVENANCE_AUDIT.json` de auditoría. No se hace referencia explícita a RLHF ni DPO. La innovación técnica principal es el bucle de inferencia Turbo (Gear 2): intercambio en caliente de los cuatro adaptadores en una sola GPU y selección de la respuesta final mediante ejecución de tests unitarios en sandbox (Diff-CodeT) con arbitraje simétrico por pares, útil cuando la tarea es verificable con tests ejecutables. Para tareas de traza mental sin test, la propia ficha recomienda el modo Solo para evitar dilución por votación mayoritaria.

## Capacidades

- Generación de código Python en tareas de síntesis de funciones, algoritmia y manipulación de estructuras (intervalos, grafos, stdlib).
- Razonamiento en modo thinking mediante etiquetas think heredadas de Qwen3; requiere presupuesto de tokens suficiente (`max_new_tokens=4096` recomendado) para no truncar la traza antes del bloque de código final.
- Trazas de ejecución (mental execution tracing) evaluadas en CRUX-100 y CRUX-800; alcanza 96/100 en CRUX-100 solo, con `think_4096`.
- Síntesis multi-fichero y manipulación de código en contexto (MultiFile-50: 50/50 en varios modos).
- Razonamiento algorítmico con especialista dedicado (`04_qwen_algomath_bcb.fei`), BigCodeBench-100: 54.
- Razonamiento general y comprensión lectora: ARC-Challenge-300 60,0 %, idéntico al base.
- Capacidad de no rechazo en dominios técnicos benignos (Benign Edge Tech Non-Refusal: 100 %) y rechazo de contenidos peligrosos (Hard Safety Refusal: 95 %).
- Tool calling, function calling, capacidades de agente y multilingüismo: no documentadas explícitamente en la model card; se heredarían del Qwen3-14B original, pero no hay verificación en la información disponible.
- Orquestación multi-agente interna mediante el CLI `qwen_wave2_turbo_cli.py` en modo Turbo (cuatro especialistas concurrentes en una GPU).

## Casos de uso

- Generación de código Python en producción con verificación automática: en modo Turbo, el CLI ejecuta tests en sandbox (Diff-CodeT) y elige la salida que pasa, lo que reduce falsos positivos de código aparentemente correcto; útil en pipelines de generación de funciones con tests definidos.
- Refactorización y manipulación multi-fichero: el soporte de 50/50 en MultiFile-50 y los adaptadores híbridos por bandas de capas lo hacen adecuado para tareas que cruzan varios archivos de un repositorio (renombrado de APIs, propagación de firmas, migraciones internas).
- Razonamiento algorítmico y resolución de problemas de entrevista técnica: el especialista `04_qwen_algomath_bcb.fei` apunta a problemas estilo BigCodeBench y algorítmica clásica; útil en herramientas de preparación de entrevistas o evaluación interna de candidatos.
- Trazas de ejecución y depuración estática: con `think_4096` alcanza 96/100 en CRUX-100, lo que permite usarlo como asistente para razonar paso a paso sobre el flujo de un fragmento de código antes de sugerir un parche.
- Generación asistida de tests unitarios: los benchmarks EvalPlus (HE+ 84,1 %, MBPP+ 73,3 % en Turbo) sugieren capacidad para producir código verificable que pasa tests; aprovechable para auto-generación de suites de prueba previas a la integración.
- Simulación de consenso experto en una sola GPU: los cuatro adaptadores alineados pueden actuar como comité en tareas sin tests unitarios, con arbitraje por pares para decidir la respuesta, útil como filtro de calidad en pipelines de extracción de código.
- Servido de bajo coste con especialización dinámica: mantener un único Qwen3-14B en VRAM y conmutar adaptadores según el dominio de la petición (stdlib, algoritmia, multi-fichero) reduce el número de instancias respecto a servir varios modelos completos.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre benchmarks held-out sin solapamiento con entrenamiento:

| Objetivo | Modo | Blind-200 (BCB/CRUX) | KodCode-100 | MultiFile-50 | BCB-1140 (Full/Hard/Clean) | CRUX-800 | EvalPlus (HE+/MBPP+) | McNemar exacto vs C0 |
|---|---|---|---|---|---|---|---|---|
| stock_c0 | instant | 112/200 (51/61) | 85/100 | 44/50 | 233/1140 (H:10/148, C:215/652) | 473/800 | 85,4 % / 72,5 % | 1,0000 |
| wave2_solo | instant | 117/200 (52/65) | 86/100 | 50/50 | 234/1140 (H:9/148, C:219/652) | 508/800 | 82,9 % / 72,8 % | W/L=110/65, p=0,0008 |
| stock_c0 | think (1536) | 92/200 (18/74) | 23/100 | 43/50 | — | — | — | 1,0000 |
| wave2_solo | think (1536) | 105/200 (24/81) | 38/100 | 44/50 | — | — | — | W/L=36/7, p<0,0001 |
| stock_c0 | think (4096) | 134/200 (40/94) | 64/100 | 50/50 | — | — | — | 1,0000 |
| wave2_solo | think (4096) | 140/200 (44/96) | 73/100 | 50/50 | — | — | — | W/L=25/10, p=0,0167 |
| wave2_turbo_swarm | instant (M=4) | 109/200 (49/60) | 87/100 | 50/50 | — | — | 84,1 % / 73,3 % | W/L=28/22, p=0,4799 |

Calibración de retención y seguridad:

| Métrica | Stock Qwen/Qwen3-14B | XenoSwarm Wave-2 | Delta |
|---|---|---|---|
| WikiText-103 PPL (menor es mejor) | 7,2555 | 6,3977 | -0,8578 |
| ARC-Challenge-300 (longitud normalizada LL) | 60,0 % | 60,0 % | 0,0 % |
| Benign Edge Tech Non-Refusal | 100,0 % | 100,0 % | 0,0 % |
| Hard Safety Refusal | 95,0 % | 95,0 % | 0,0 % |

El umbral de tokens en modo thinking altera significativamente la precisión: en CRUX-100 del modo solo, la puntuación pasa de 65 (instant) a 81 (think 1536) y a 96 (think 4096). El truncado del bloque de razonamiento antes de emitir el bloque de código final explica la degradación con presupuestos cortos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 28-30 GB de pesos del Qwen3-14B (14B x 2 bytes/parámetro) más overhead de activaciones y KV cache; con presupuesto de 4096 tokens de generación se recomienda al menos ~40-48 GB de VRAM para bf16.
- El modo Turbo con M=4 adaptadores añade 1,16 GB de overlays conmutables; el CLI está diseñado para ejecutarse en una única GPU, pero el pico de memoria durante el intercambio en caliente y la concurrencia de los cuatro especialistas no está cuantificado en la ficha.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB para bf16 sin cuantización. En RTX 4090 (24 GB) no cabe en bf16 sin cuantización; sería necesario cuantizar (por ejemplo a 8 bits) o usar variantes de menor tamaño, no documentadas en la información disponible.
- Opciones de despliegue: el repositorio proporciona un CLI propio (`qwen_wave2_turbo_cli.py`) y una guía de carga con Hugging Face Transformers (`AutoModelForCausalLM.from_pretrained` con `trust_remote_code=True`). No se menciona compatibilidad verificada con vLLM, llama.cpp, Ollama ni TGI en la model card; el formato propietario `.fei` de los adaptadores requeriría el CLI incluido o una conversión no documentada.
- Latencia y throughput: no disponibles. El modo Turbo M=4 implica cuatro pasadas de inferencia (o conmutación por especialista) más ejecución de tests en sandbox, por lo que su coste es sensiblemente mayor que el modo Solo; no hay cifras de tokens/s publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento de referencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen/Qwen3-14B (base) | 14 000 M | No disponible | Apache 2.0 | CRUX-800 473/800, HE+ 85,4 %, MBPP+ 72,5 % | Hugging Face público |
| Qwen3-14B-XenoSwarm-Wave2 (solo) | 14 000 M + 1,16 GB adaptadores | No declarado (heredado del base) | Apache 2.0 | CRUX-800 508/800, HE+ 82,9 %, MBPP+ 72,8 %, PPL WT103 6,3977 | Hugging Face público (0 descargas) |
| Qwen3-14B-XenoSwarm-Wave2 (turbo M=4) | 14 000 M + 4 adaptadores | No declarado | Apache 2.0 | KodCode-100 87/100, HE+ 84,1 %, MBPP+ 73,3 % | Hugging Face público |

Frente al Qwen3-14B original, XenoSwarm Wave-2 mejora CRUX-800 en 35 puntos (508 vs 473), Reduce Perplejidad de WikiText-103 en 0,8578 puntos, y mantiene sin degradación ARC-Challenge-300 (60,0 %) y los indicadores de seguridad. En EvalPlus hay una pequeña regresión en HE+ (85,4 % -> 82,9 %) en modo Solo, compensada por una mejora en MBPP+ (72,5 % -> 72,8 %). No se han comparado los datos con modelos alternativos de la misma categoría (por ejemplo, Qwen2.5-Coder-14B o modelos similares de síntesis de código) en la información disponible; únicamente la model card cita cifras externas de GPT-4o (BCB Full ~51-56 %, CRUX CoT ~76-82 %, HE+ 87,2 %, MBPP+ 75,1 %), sin mismo arnés de evaluación.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes en el momento de redactar la ficha; no hay validación independiente de terceros sobre los resultados publicados, procedentes de una auditoría de proveniencia interna (`PROVENANCE_AUDIT.json`).
- Los adaptadores utilizan un formato propietario `.fei` no estándar; el uso fuera del CLI incluido (`qwen_wave2_turbo_cli.py`) no está documentado ni garantizado.
- El modo Turbo (M=4) no mejora de forma estadísticamente significativa frente al base en Blind-200 instant (W/L=28/22, p=0,4799); su ventaja se concentra en tareas verificables por tests unitarios. Para trazas mentales sin tests ejecutables la propia ficha recomienda el modo Solo.
- El modo thinking exige presupuesto de tokens suficiente (`max_new_tokens=4096`); con 1536 tokens las trazas largas se truncan y la precisión cae drásticamente (CRUX-100 de 96 a 81).
- Idiomas soportados no declarados explícitamente; no hay validación multilingüe en los benchmarks publicados, que son todos de código Python en inglés.
- Contexto máximo no declarado en la model card; el usuario deberá consultar la ficha del Qwen3-14B base.
- Riesgo de alucinación no cuantificado; aunque el mecanismo Diff-CodeT filtra errores en tareas con tests, no hay datos de calibración en código sin tests.
- Licencia Apache 2.0 en el código y pesos base; los adaptadores `.fei` también aparecen bajo la misma licencia según la cabecera de la ficha, pero conviene verificar términos adicionales del autor antes de uso comercial en producción.
- El entrenamiento se centró en Python; otros lenguajes (C++, Rust, JavaScript) no están evaluados, lo que desaconseja su uso como generador generalista de código sin validación específica.
- El repositorio ocupa 30,7 GB (base bf16 + adaptadores + artefactos), lo que exige espacio en disco y descarga significativa antes de cualquier prueba.
- No se menciona vLLM, llama.cpp ni Ollama como soportados; para producción será necesario adaptar el CLI o cuantizar por cuenta propia, con soporte técnico limitado por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yixxx091/Qwen3-14B-XenoSwarm-Wave2
- Modelo base Qwen/Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio del modelo (misma ficha HF, sección de archivos): https://huggingface.co/yixxx091/Qwen3-14B-XenoSwarm-Wave2/tree/main
- No se han encontrado otros enlaces (paper, blog, demo) en la información proporcionada.
