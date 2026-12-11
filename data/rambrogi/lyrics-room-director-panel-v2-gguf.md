# rambrogi/lyrics-room-director-panel-v2-GGUF

## Resumen
Lyrics Room Director-Panel V2 es un ajuste fino (LoRA + DPO) del modelo Mistral-Small-3.2-24B-Instruct-2506, empaquetado en cuantización GGUF Q5_K_M por el usuario rambrogi. No es un modelo de propósito general: es un especialista de "panel de dirección creativa" para un sistema de composición de letras de canciones llamado Lyrics Room, donde desempeña cinco roles simultáneos (director creativo, doctor de estribillos, crítico de humanidad, entrenador de cantabilidad y juez productor). Su función es emitir críticas estructuradas en JSON y briefs de dirección creativa que guían a otros dos modelos del pipeline (un escritor de toplines y un director de Suno).

La relevancia del modelo es acotada pero clara: demuestra una receta de especialización sobre un modelo base de 24B con datos muy reducidos (2.200 filas de SFT y 667 pares de DPO) y con métricas de validación internas detalladas. La arquitectura subyacente es la de Mistral Small 3.2 (transformer denso de 23.572 millones de parámetros), con una ventana de contexto que el autor fija en 16.384 tokens para el servicio.

El repositorio tiene 16,8 GB y una única cuantización publicada (Q5_K_M, 5,6867 bits por peso). No se han publicado datos de benchmarks estándar (MMLU, HumanEval, GSM8K); las métricas disponibles son internas del pipeline Lyrics Room.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda de Mistral-Small-3.2-24B-Instruct-2506); ajuste fino con LoRA SFT + DPO |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (max_seq_length configurado por el autor); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q5_K_M (5,6867 BPW, 16.764.513.280 bytes); no se publican otras cuantizaciones |
| Idiomas soportados | no disponible (la model card no declara idiomas; el modelo base es multilingue, pero no se detalla cobertura) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo director-panel-v2-mistral-small-3.2-24b-Q5_K_M.gguf) |

## Arquitectura y entrenamiento
El modelo parte de Mistral-Small-3.2-24B-Instruct-2506, un transformer denso de 24B parámetros, y se especializa mediante dos etapas. La primera es un SFT con LoRA nativo en BF16 sobre 2.200 filas balanceadas (440 por cada uno de los cinco roles, con un 45,9% de casos de aceptación previa como prior), usando el tokenizador Tekken de Mistral 3.2 vía MistralCommonBackend, con enmascaramiento de tokens de prompt verificado en el 100% de las filas (2.200/2.200), learning rate 8e-5, rango 32, alpha 64 y 2 épocas. El autor indica explícitamente que no se usaron pistas marcadas como favoritas o descargadas en Suno como objetivos de letra o formato.

La segunda etapa es un DPO desacoplado en BF16 (denominado stage2d1_v2_onpolicy) sobre 667 pares de entrenamiento y 69 de validación, disjuntos por artista, con rpo_alpha=1.25, beta=0.1, learning rate 9,5e-6, rango 32, alpha 64, mejor paso 110 y precisión de evaluación 1,0000. Incluye 31 pares reales on-policy de falsos rechazos del rol producer-judge, extraídos solo de filas de entrenamiento. No se documentan innovaciones arquitectónicas propias (sin decodificación especulativa ni atención lineal); la novedad está en la receta de especialización multi-rol y en el esquema de crítica estructurada.

## Capacidades
- Generación de críticas estructuradas en JSON con orden de claves causal verificado (100% en el holdout de 224 filas).
- Emisión de briefs de dirección creativa con nueve claves, incluyendo stylePrompt de solo lectura, negativeTags sin conflictos y sunoRegime.
- Cinco roles especializados: creative-director, hook-doctor, humanity-critic, singability-coach y producer-judge (con comprobación de continuidad absorbida; el rol continuity-editor se activa dinámicamente cuando storyBibleStatus es "contract").
- Discriminación positivo/negativo medida con ROC-AUC de 0,9673 en el holdout interno.
- Detección de trampas de calidad lírica (trap recall del 87,5% en A y B, 100% en S y D, 75% en C) y baja tasa de falsos rechazos en casos humanos discretos (0/32, Trap E).
- Ortogonalidad semántica entre asientos (max|r| = 0,2168, por debajo del umbral 0,35) y tasa de no contaminación entre asientos del 90,0% (54/60).
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito; la configuración de servicio fija enable_thinking = false.

## Casos de uso
- Crítica de letras en pipelines de generación musical: el modelo actúa como juez productor que emite un veredicto JSON estructurado, permitiendo filtrar automáticamente candidatos antes de enviarlos al director de Suno.
- Dirección creativa automatizada: genera briefs de nueve claves con stylePrompt y negativeTags que alimentan a los otros modelos del stack (Hemmingway-1.5 como escritor de toplines y suno-director-v6 como director), manteniendo coherencia de estilo entre canciones.
- Control de calidad de estribillos: el rol hook-doctor evalúa y corrige ganchos melódicos y líricos, útil en flujos de producción donde se generan decenas de variantes por sesión.
- Evaluación de "humanidad" de letras generadas: el rol humanity-critic detecta texto artificial o fórmulas repetitivas, con una tasa de falsos rechazos del 0% sobre 32 casos humanos discretos en la validación interna.
- Asesoría de cantabilidad: el rol singability-coach analiza métrica, prosodia y contraste silábico (contraste de prosodia de 0,5897 frente a 0,5774 del modelo único de referencia en la prueba end-to-end).
- Verificación de continuidad narrativa: cuando el estado del story bible es "contract", el modelo activa el rol continuity-editor para comprobar coherencia entre versos y estrofas de una misma canción.
- Integración en un stack local de tres GGUF: el autor valida el despliegue completo en una RTX 5090 de 24 GB con 19.503 MiB de VRAM pico, sin errores de ciclo de vida, lo que permite montar el pipeline entero en hardware de consumo.

## Benchmarks y rendimiento
Los datos disponibles son métricas internas del pipeline Lyrics Room sobre 224 filas de holdout disjuntas, no benchmarks estándar.

| Metrica | Director-Panel V2 (Q5_K_M) | HF definitive (Q4_K_M) | Hemmingway-1.5 (Q4_K_M) |
|---|---:|---:|---:|
| JSON de critica y orden causal de claves | 100,0% / 100,0% | 100,0% / 100,0% | 99,5% / 99,5% |
| ROC-AUC positivo vs negativo | 0,9673 | 0,9202 | 0,9218 |
| Trap recall (A / B / S / C / D) | 87,5 / 87,5 / 100 / 75,0 / 100% | 87,5 / 0,0 / 100 / 0,0 / 100% | 100 / 100 / 100 / 25,0 / 100% |
| Falsos rechazos humanos discretos (Trap E) | 0/32 (0,0%) | 4/32 (12,5%) | 6/32 (18,8%) |
| Ortogonalidad semantica entre asientos (max\|r\|) | 0,2168 | 0,3890 | 0,3540 |
| Tasa de no contaminacion entre asientos | 90,0% (54/60) | 38,3% | 55,0% |
| Esquema CD / sunoRegime / Style Box | 100% / 100% / 96,9% | linea base V1 | no disponible |
| CD leave-one-family-out cloud BT | 100,0% (32/32, 0 flips) | linea base | no disponible |

Prueba end-to-end del stack de tres GGUF (RTX 5090 local + leave-one-family-out cloud BT):
- Frente a Hemmingway-1.5 en solitario (30 prompts): 92,0% de win-rate en cloud BT (23-2, BT 3,39 frente a 0,29; unánime en openai 6/6, google 7/7, xai 6/6, anthropic 4/6), 100% de validez JSON (30/30 frente a 29/30), 0/30 de deriva de palabras cantadas en Suno, 0/30 de colapso de saltos de línea o etiquetas, 86,8 frente a 85,8 en sensación humana, 0,5897 frente a 0,5774 en contraste de prosodia y 19.503 MiB de VRAM pico sin OOM.
- Frente al stack heredado de cuatro GGUF (7 prompts emparejados): 66,7% de win-rate (4-2, BT 1,41 frente a 0,71), 100% frente a 57,1% de validez JSON, 87,0 frente a 81,3 en sensación humana y 188 s (117 s en pipeline por etapas) frente a 315 s de media por canción.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM para inferencia: el archivo Q5_K_M ocupa 15,613 GiB; con caché KV en q8_0 y contexto de 16.384 tokens, el autor reporta 19.503 MiB de VRAM pico en el stack completo de tres GGUF.
- GPU recomendadas: RTX 5090 de 24 GB validada por el autor; por tamaño, cabría también en RTX 4090 (24 GB), A100 40/80 GB, H100 y L40S. No se han publicado pruebas en estas GPU.
- GPU de consumo: sí cabe en tarjetas de 24 GB con la configuración indicada; en tarjetas de 16 GB requeriría reducir contexto o usar cuantizaciones menores no publicadas.
- Opciones de despliegue: el formato es GGUF, por lo que es compatible con llama.cpp, Ollama y servidores compatibles con endpoints (tag endpoints_compatible). No se documenta soporte de vLLM ni TGI para este artefacto.
- Ajustes de servicio recomendados: temperature 0.0, top_p 0.95, min_p 0.05, enable_thinking false, max_seq_length 16384, cache_type_kv q8_0, n_parallel 1.
- Latencia y throughput: 188 s por canción en el stack completo (117 s con pipeline por etapas) en RTX 5090; no se publica throughput aislado del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Lyrics Room Director-Panel V2 (este) | 23,57B | 16.384 (configurado) | Especialista multi-rol de critica lirica | apache-2.0 | GGUF Q5_K_M en HF |
| Hemmingway-1.5 (run6-human, Q4_K_M) | no disponible | no disponible | Escritor de toplines del mismo pipeline | no disponible | GGUF en HF |
| suno-director-v6-ministral3-14b (Q8_0) | ~14B | no disponible | Director de Suno del mismo pipeline | no disponible | GGUF en HF |
| Mistral-Small-3.2-24B-Instruct-2506 (base) | 23,57B | no disponible | Modelo generalista de instrucciones | apache-2.0 | safetensors en HF |

La comparación relevante es interna al ecosistema Lyrics Room: el modelo se evalúa contra Hemmingway-1.5 y contra el stack heredado de cuatro GGUF, con los resultados de la sección anterior. Frente al modelo base Mistral Small 3.2 no hay comparación publicada; el ajuste está orientado a la tarea y no a capacidades generales.

## Limitaciones y advertencias
- Especialización estrecha: el modelo está entrenado para cinco roles concretos de crítica lírica y dirección creativa; su rendimiento fuera de ese dominio no está evaluado y probablemente degrade respecto al modelo base.
- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento usa 2.200 filas y 667 pares, un volumen reducido que puede sobrerrepresentar los estilos presentes en el dataset.
- Riesgo de alucinación: no evaluado con benchmarks estándar; la validez JSON es alta en el holdout interno (100%), pero no hay garantía fuera de la distribución de entrenamiento.
- Dependencia del pipeline: los roles y el esquema de nueve claves están diseñados para el stack concreto (Hemmingway-1.5 y suno-director-v6, con final_refiner_enabled false); usarlo aislado o con otros modelos puede romper supuestos del formato.
- Idiomas: no se declaran idiomas soportados; no hay evidencia de calidad multilingüe en la información disponible.
- Licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Mistral-Small-3.2-24B-Instruct-2506 antes de desplegar en producción.
- Madurez: el repositorio tiene 0 descargas y 0 likes, creado el 2026-12-10; no hay evidencia de uso comunitario ni validación independiente.
- Una de las métricas internas (Trap C, 75%) queda por debajo de la referencia congelada; el autor lo documenta como decisión transparente, pero es un punto débil declarado.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rambrogi/lyrics-room-director-panel-v2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Paper, blog, repositorio de código o demo: no disponible en la información proporcionada.
