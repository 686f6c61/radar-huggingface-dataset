# tensorninja2/qwen4-35b-a3b-decision-1

## Resumen

qwen4-35b-a3b-decision-1 es un adaptador LoRA de tipo cabezal de decisión (pointer head) construido sobre el modelo base Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35 mil millones de parámetros totales y aproximadamente 3 mil millones activos por token. Lo desarrolla el usuario tensorninja2 y su función no es generar texto, sino leer un estado y un conjunto de preguntas tipadas para devolver una probabilidad calibrada por cada opción. Es, por tanto, un modelo de clasificación y decisión, no un modelo conversacional.

El adaptador se entrenó desde cero (cold start) sobre la misma mezcla de datos que su predecesor qwen3.8-27b-decision-2, con el objetivo de trasladar el mismo paradigma de decisión calibrada a la familia Qwen4. Su relevancia radica en que ofrece probabilidades con calibración explícita (temperatura ajustada de 1,823) y una métrica de abstención medida sobre registros no respondibles, lo que lo hace útil en pipelines donde se necesita una señal de confianza fiable antes de actuar.

El artefacto es un fichero `.ninfer` de 44,5 MB que solo puede cargarse con el runtime NInfer-4090 del mismo autor, junto con el artefacto Qwen4-35B-A3B NInfer. No es compatible con PEFT, Transformers ni cargadores GGUF, lo que limita su uso al ecosistema propietario del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA con cabezal de decisión (pointer head) sobre Qwen4-35B-A3B (transformer MoE con Gated DeltaNet) |
| Parametros totales | 21.166.080 (LoRA) + 1.049.088 (cabezal) en el adaptador; base Qwen4-35B-A3B: 35B |
| Parametros activos | Aproximadamente 3B en el modelo base (MoE) |
| Longitud de contexto | 32.768 tokens (configuración de servido en el ejemplo) |
| Tipos de cuantizacion | Base servida con expertos en 4-bit (gate/up) y 5-bit (down); KV en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (44.533.399 bytes; SHA-256 `1c6062ada499c5dbc62903d3cbee43f19283b5d17733b51f49ffeb191c763084`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre los 13 puntos de Qwen4: proyecciones de atención (query, output gate, key, value y output), las proyecciones del bloque Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`) y las del experto compartido (gate, up y down). Sobre la salida del último mixer se añade un cabezal de decisión con proyecciones query y key de 256 dimensiones y anchura 2.048, que produce una probabilidad por opción sin generar texto. La temperatura de calibración es 1,823, con intervalo de confianza al 90% de 1,66 a 2,00.

El entrenamiento partió de un adaptador a cero y un cabezal nuevo, con el modelo base congelado en los pesos del artefacto servido (expertos en 4-bit y 5-bit). Se entrenó durante una época, 3.318 pasos con tasa de aprendizaje 5e-5 y semilla 1, en 12,9 horas sobre una RTX 4090. El conjunto de entrenamiento consta de 26.539 registros que combinan los splits de entrenamiento documents-v1, hard-v1 y devtools-v1 de kev (ronda 18) con 10.000 registros de replay de decision-v7. Cada estado se abre con el token `<|fim_prefix|>` y el preámbulo de sistema de Qwen4 con effort-off, tal como lo sirve NInfer.

## Capacidades

- Clasificación binaria y multiclase mediante preguntas tipadas (por ejemplo, predicados como "¿es sobre facturación?"), devolviendo una probabilidad por opción en lugar de texto.
- Lectura de estados con contexto largo: el servidor admite hasta 32.768 tokens con KV en BF16.
- Calibración de probabilidades: temperatura ajustada y métricas ECE, Brier y NLL reportadas por panel.
- Abstención ante información no determinable: en los 110 registros no respondibles de transfer-v9, la probabilidad máxima media fue 0,52 y ninguna respuesta alcanzó 0,9.
- Integración con la API OpenAI Decisions (SDK de Python 3.26.0 o superior) y con TypeSafe System One (`POST /typesafe/v1/systemone`, SDK 0.6 o 0.7).
- Soporte de múltiples adaptadores simultáneos en el servidor (`--lora-slots 2`), restringido a adaptadores del mismo modelo base.
- No genera texto, no soporta tool calling ni razonamiento multi-paso por sí mismo; su función es exclusivamente la lectura de decisiones.

## Casos de uso

- Triaje de tickets de soporte: el adaptador recibe el texto del ticket como estado y preguntas tipadas (por ejemplo, "¿es sobre facturación?", "¿requiere reembolso?") y devuelve probabilidades que permiten enrutar automáticamente al equipo adecuado con un umbral de confianza configurable.
- Moderación de contenido con umbral calibrado: al disponer de ECE bajo (0,018-0,041 según panel), las probabilidades pueden usarse directamente como umbral de decisión sin recalibración adicional en producción.
- Enrutamiento en agentes: antes de que un agente ejecute una acción, el adaptador evalúa predicados sobre el estado actual y la confianza de cada opción, evitando acciones cuando la probabilidad no supera el umbral.
- Verificación de documentos: sobre el panel documents-v1 alcanza 0,913 de accuracy con ECE 0,021, por lo que es adecuado para clasificar y validar campos o cláusulas en flujos documentales.
- Detección de casos no determinables: en pipelines donde es preferible abstenerse a responder mal, el adaptador reduce la probabilidad máxima ante registros no respondibles (media 0,52 frente a 0,96 en controles respondibles), lo que permite derivar a revisión humana.
- Clasificación de intenciones en asistentes: con preguntas tipadas sobre el estado de la conversación, permite decidir la siguiente acción del asistente sin coste de generación de texto.
- Evaluación comparativa de modelos base: al ser un adaptador de decisión sobre Qwen4-35B-A3B, sirve para medir la calidad de representación del modelo base en tareas de clasificación frente a alternativas como Qwen3.8-27B.

## Benchmarks y rendimiento

Resultados de desarrollo (lectura del 2026-12-11, RTX 4090, KV en BF16, temperatura 1,823):

| Panel de desarrollo | Preguntas | Accuracy | Brier | NLL | ECE | Cambio en accuracy vs qwen3.8-27b-decision-2 (pp) |
|---|---:|---:|---:|---:|---:|---:|
| decision-v7 | 1.264 | 0,872 | 0,199 | 0,380 | 0,041 | −0,9 [−2,1; +0,4] |
| hard-v1 | 1.083 | 0,890 | 0,157 | 0,286 | 0,030 | +2,7 [+0,6; +4,8] |
| devtools-v1 | 772 | 0,823 | 0,263 | 0,443 | 0,027 | −2,7 [−4,9; −0,5] |
| documents-v1 | 920 | 0,913 | 0,131 | 0,249 | 0,021 | 0,0 [−1,6; +1,6] |
| transfer-v4 short states | 576 | 0,879 | 0,169 | 0,291 | 0,033 | −0,9 [−3,3; +1,4] |
| breadth-v1 | 2.475 | 0,806 | 0,268 | 0,476 | 0,018 | −1,4 [−2,6; −0,1] |

En hard-v1 y devtools-v1 combinados la diferencia fue +0,4 pp [−1,1; +1,9]. En el índice de amplitud estilo Decision-Index, este adaptador obtuvo 48,1 frente a 49,4 de qwen3.8-27b-decision-2 (−1,3 [−4,5; +1,9]).

Tests bloqueados (una lectura el 2026-12-11; filas de qwen3.8-27b-decision-2 del 2026-11-23):

| Split bloqueado | Adaptador | Preguntas | Accuracy | Brier | NLL | ECE |
|---|---|---:|---:|---:|---:|---:|
| decision-v7 | qwen4-35b-a3b-decision-1 | 1.200 | 0,851 | 0,203 | 0,384 | 0,036 |
| decision-v7 | qwen3.8-27b-decision-2 | 1.200 | 0,870 | 0,187 | 0,352 | 0,030 |
| breadth-v1 | qwen4-35b-a3b-decision-1 | 2.489 | 0,804 | 0,278 | 0,487 | 0,018 |
| breadth-v1 | qwen3.8-27b-decision-2 | 2.489 | 0,815 | 0,265 | 0,474 | 0,028 |

## Requisitos de hardware

- El adaptador en sí ocupa 44,5 MB, pero requiere el modelo base Qwen4-35B-A3B servido con NInfer-4090 y expertos cuantizados en 4-bit (gate/up) y 5-bit (down).
- GPU de referencia: RTX 4090, sobre la que se entrenó y se evaluó el adaptador con KV en BF16.
- No cabe en GPUs de consumo con menos VRAM que una RTX 4090; no se dispone de estimaciones para A100 o H100 en la información proporcionada.
- Despliegue exclusivamente mediante NInfer-4090 (`ninfer-serve`), con flags `--kv-dtype bf16`, `--max-context 32768`, `--max-concurrency 4`, `--lora-dir lora/qwen4-35b-a3b` y `--lora-slots 2`.
- No compatible con vLLM, llama.cpp, Ollama, TGI ni PEFT/Transformers.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Accuracy (decision-v7 bloqueado) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| qwen4-35b-a3b-decision-1 | 35B MoE (~3B activos) | 32.768 | 0,851 | Apache 2.0 | Solo NInfer |
| qwen3.8-27b-decision-2 | 27B (denso, según nombre) | No disponible | 0,870 | No disponible | No disponible |
| Qwen4-35B-A3B (base, sin adaptador) | 35B MoE (~3B activos) | No disponible | No aplica (no es clasificador) | Apache 2.0 (según base) | NInfer y ecosistema Qwen |

## Limitaciones y advertencias

- El adaptador solo carga con NInfer-4090 y el artefacto Qwen4-35B-A3B NInfer; PEFT, Transformers y GGUF no pueden usarlo. Esto crea una dependencia fuerte del runtime del autor.
- Los resultados reportados usan KV en BF16; redondear el residual stream a BF16 ya altera el enrutamiento de expertos de Qwen4, por lo que las probabilidades servidas pueden desviarse de las reportadas.
- El adaptador rinde peor que qwen3.8-27b-decision-2 en decision-v7 (−0,9 pp), devtools-v1 (−2,7 pp) y breadth-v1 (−1,4 pp), y mejor en hard-v1 (+2,7 pp); el balance global es ligeramente desfavorable.
- El repositorio no registra descargas ni likes y fue creado el 2026-12-11, por lo que no hay evidencia de uso en producción ni validación externa.
- No se dispone de información sobre sesgos, idiomas soportados ni comportamiento fuera del dominio de entrenamiento (documentos, hard, devtools y decision-v7).
- La licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime NInfer-4090 debe verificarse por separado.
- No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas reportadas son específicas de los paneles del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/qwen4-35b-a3b-decision-1
- Modelo predecesor: https://huggingface.co/tensorninja2/qwen3.8-27b-decision-2
- Artefacto Qwen4-35B-A3B NInfer: https://huggingface.co/tensorninja2/Qwen4-35B-A3B-NInfer
- Runtime NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Documentación de servido (System One Decisions): https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#system-one-decisions
- kev: https://github.com/jaredpalmer/kev
