# RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF

## Resumen

Nanbeige4.3-3B-Tarkh-Boost-GGUF es una cuantización GGUF optimizada para dispositivos móviles y edge del modelo base Nanbeige/Nanbeige4.3-3B, publicada por el usuario RTorney bajo el ecosistema Tarkh. El modelo conserva la arquitectura original de tipo looped transformer de 44 capas (aproximadamente 4.170 millones de parámetros según los metadatos del Hub) y aplica un proceso de ajuste denominado STaR-RFT junto con una cuantización GSQ-`Q4_0` consciente del bucle (Loop-Aware Hessian) que mantiene el 100 % de los pesos sin podar.

La relevancia de esta ficha radica en su enfoque: no es un modelo nuevo, sino una redistribución orientada a inferencia 100 % offline en CPU sobre smartphones y Raspberry Pi 5, con mejoras medidas en tool calling (del 45 % al 100 % en un conjunto estricto de esquema JSON) y en velocidad de decodificación gracias a un drafter de difusión de bloques denominado DFlash2. El repositorio se mantiene como versión legacy (v1) mientras el autor recomienda migrar a su release nativo `.tarkh` Mobile v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer de 44 capas (base Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (~4,17 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF `Q4_0` (Mobile-GSQ-Q4_0) con anclas de bucle y cabeza en `Q6_K`; drafter DFlash2 en `TileQ4_0_4r` |
| Idiomas soportados | Ingles, frances, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo principal de 2,46 GiB) + paquete `.pack` de DFlash2 (469 MiB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura looped transformer del Nanbeige4.3-3B base, en la que un bloque de capas se reutiliza iterativamente hasta completar las 44 capas efectivas. Sobre esa base, el autor aplica un ajuste STaR-RFT (Self-Taught Reasoner con Reinforcement Fine-Tuning) orientado a mejorar el cumplimiento de esquemas JSON en tool calling, y posteriormente una cuantización GSQ-`Q4_0` guiada por Hessiano y consciente de los bucles, que preserva las anclas de bucle y la cabeza de salida en `Q6_K` para reducir la degradación acumulada por la reutilización de capas.

Como innovación de inferencia, el repositorio incluye un drafter de difusión de bloques DFlash2 (`TileQ4_0_4r`, `B=8`) que actúa como modelo especulativo con `spec-k` adaptativo entre 5 y 7. El autor reporta verificación `0-ULP` (22/22 con `max_abs_diff = 0.000000`) frente a la ejecución por lotes, y un tiempo de carga del drafter de 0,01 s en Raspberry Pi 5 y 0,02 s en Galaxy S24 Ultra. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases adicionales de RLHF o DPO más allá del STaR-RFT mencionado.

## Capacidades

- Generación de texto conversacional en inglés, francés y chino.
- Razonamiento matemático de nivel escolar y de competición (evaluado en GSM8K y MATH-500).
- Generación de código Python (evaluado en HumanEval y MBPP).
- Tool calling / function calling con salida JSON estricta; el autor reporta 100 % de cumplimiento en un conjunto de 20 casos con esquema estricto.
- Ejecución 100 % offline en CPU, sin dependencia de GPU ni de red.
- Inferencia acelerada mediante decodificación especulativa con el drafter DFlash2 incluido en el repositorio.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` en el Hub).
- No se mencionan capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think en la información disponible.

## Casos de uso

- Asistentes offline en smartphone: el modelo cabe en 2,46 GiB y se ejecuta en CPU sobre un Galaxy S24 Ultra a ~19,5 tok/s en cargas JSON, lo que permite asistentes conversacionales sin conexión en dispositivos de gama alta.
- Automatización en Raspberry Pi 5: con ~6,6 tok/s en código y 13,68 t/s de prefill, es adecuado para agentes ligeros en domótica o kioscos embebidos que necesitan llamadas a herramientas locales.
- Pipelines de tool calling en entornos aislados: el 100 % de cumplimiento JSON en el conjunto evaluado lo hace apto para orquestadores que requieren salida estructurada sin acceso a APIs externas.
- Generación de código asistida en entornos sin red: con 81,1 % en HumanEval-164 y 72 % en MBPP-100, puede integrarse en editores o scripts de autocompletado en máquinas air-gapped.
- Tutoría matemática embebida: 94 % en GSM8K-100 permite resolver problemas de aritmética escolar en aplicaciones educativas offline.
- Prototipado de agentes multi-paso en edge: la ventana de contexto no está documentada, por lo que su uso en cadenas largas de razonamiento requiere validación previa; es más adecuado para tareas de 1 a 3 pasos con llamadas a herramientas.
- Evaluación comparativa de cuantizaciones: el repositorio publica métricas sobre los bytes GGUF reales, lo que lo convierte en referencia para estudiar el impacto de GSQ-`Q4_0` frente a `Q4_K_M`.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos sobre los pesos GGUF cuantizados (sin modo think, decodificación greedy):

| Benchmark | Base BF16 | Tarkh-Boost Mobile-GSQ-Q4_0 | Delta |
|---|---:|---:|---:|
| GSM8K-100 | 91,0 % | 94,0 % | +3,0 pts |
| MATH-500-60 | 61,7 % | 55,0 % | -6,7 pts |
| HumanEval-164 | 83,5 % | 81,1 % | -2,4 pts |
| MBPP-100 | 72,0 % | 72,0 % | 0,0 pts |
| Tool-Call-20 (JSON estricto) | 45,0 % | 100,0 % | +55,0 pts |
| Media macro (5 benchmarks) | 70,64 % | 80,42 % | +9,78 pts |

Rendimiento en dispositivo (quanta_core v4.1, `--kv-k8v4`, códec latin, DFlash2 adaptativo):

| Carga | Galaxy S24 Ultra (Q4_0) | Raspberry Pi 5 (Q4_0) |
|---|---:|---:|
| JSON (EMA k=7) | 19,88 peak / 19,53 warm tok/s | 6,47 tok/s |
| Código (EMA k=5) | 19,26 tok/s | 6,61 tok/s |
| Prosa difícil (EMA k=7) | 12,14 tok/s | 4,45 tok/s |
| Prefill | 37,58 t/s | 13,68 t/s |
| Baseline B=1 sin spec | 10,35 tok/s | — |

## Requisitos de hardware

- VRAM/RAM: ~2,46 GiB para el GGUF principal más ~469 MiB del drafter DFlash2; en total en torno a 3 GiB de memoria.
- GPU recomendadas: no se especifican; el enfoque del repositorio es CPU (ARMv8.2/v9 con DOTPROD o i8mm). Cualquier GPU con soporte GGUF (RTX 4090, A100, H100) puede ejecutarlo, pero no hay cifras publicadas.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 4 GB de VRAM, aunque el caso de uso declarado es CPU móvil.
- Opciones de despliegue: `quanta_core` (servidor HTTP con `--server` y `--alias`), app Tarkh Mobile v1.3.1 en Android, y binario CLI en Raspberry Pi 5 / Linux. No se menciona compatibilidad explícita con llama.cpp, Ollama, vLLM ni TGI en la información disponible.
- Latencia y throughput: ver tabla de benchmarks; el autor reporta 0 page faults mayores y verificación 0-ULP.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B (base BF16) | ~4,17 B | No disponible | Apache 2.0 | Referencia de calidad; sin optimización edge |
| Tarkh-Boost Mobile-GSQ-Q4_0 (este) | ~4,17 B | No disponible | Apache 2.0 | +9,78 pts macro, 100 % tool calling, 2,46 GiB |
| Tarkh Mobile v2 (`.tarkh`) | No disponible | No disponible | Apache 2.0 | 1,65 GiB, 16/16 tool calling, release recomendada por el autor |
| Stock `Q4_K_M` de Nanbeige4.3-3B | ~4,17 B | No disponible | Apache 2.0 | 2,60 GiB; referencia de velocidad en las tablas del autor |

No se dispone de comparativas frente a modelos de otros autores (por ejemplo, Qwen o Llama de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El propio autor marca este repositorio como legacy (v1) y recomienda migrar a `RTorney/Nanbeige4.3-3B-Tarkh-Mobile-v2` (1,65 GiB).
- La degradación en MATH-500 (-6,7 pts) y HumanEval (-2,4 pts) indica que la cuantización GSQ-`Q4_0` no es neutral en tareas de razonamiento matemático avanzado y código.
- Los benchmarks publicados son de conjuntos reducidos (GSM8K-100, MATH-500-60, MBPP-100, Tool-Call-20) y no se han validado de forma independiente.
- Solo se declaran tres idiomas (en, fr, zh); el rendimiento en castellano no está documentado.
- La longitud de contexto no está especificada, lo que limita el diseño de aplicaciones con ventanas largas.
- El ecosistema de ejecución (`quanta_core`, app Tarkh) es específico del autor y no se ha confirmado compatibilidad con runtimes estándar como llama.cpp u Ollama.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Nanbeige4.3-3B debe verificarse por separado en su propia model card.
- Riesgo de alucinación no cuantificado en la información disponible; el ajuste STaR-RFT puede incrementar la confianza en salidas JSON sin garantizar su corrección semántica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Boost-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Release recomendada v2: https://huggingface.co/RTorney/Nanbeige4.3-3B-Tarkh-Mobile-v2
- App Tarkh (releases): https://github.com/RubenTorney/tarkh/releases/latest
- Repositorio GitHub Tarkh: https://github.com/RubenTorney/tarkh
- Documentación Raspberry Pi: https://github.com/RubenTorney/tarkh/blob/main/docs/RASPBERRY-PI.md
