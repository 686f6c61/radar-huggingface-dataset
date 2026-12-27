# SlayerLab/Wrobel-Cwir-2.5B-v0.3

## Resumen

Wrobel-Cwir-2.5B-v0.3 es un modelo de lenguaje causal de 2.458.992.896 parámetros (2,46B) desarrollado por SlayerLab (Fabryka AI, Arkadiusz Słota) y orientado a funcionar como agente autónomo de ingeniería de software dentro de arneses de herramientas multi-turno (Oh-My-Pi / OMP y runtimes compatibles con tool calling de OpenAI). Su idioma principal es el polaco, con inglés como secundario.

El modelo parte de la familia LFM3 de LiquidAI y aplica un escalado en profundidad (depth up-scaling) desde un checkpoint de 1,7B y 24 capas hasta 36 capas, con inicialización identitaria de bloques para preservar la función, seguido de preentrenamiento continuado y SFT multi-turno verificado por ejecución. La arquitectura es híbrida: 36 capas que combinan convolución de corto alcance con compuerta (`ShortConv`) y atención con consultas agrupadas (GQA), con RoPE hasta 128.000 y contexto de entrenamiento de 32.768 tokens.

Es relevante porque no se evalúa en chat de un solo turno, sino en decisiones multi-paso de herramientas: emisión de parches unificados, orquestación de subagentes (`task`/`wait`), preguntas de aclaración estructuradas (`ask`) y contención del uso de herramientas en diálogo plano en polaco. El checkpoint previo de 1,7B obtenía un 24,64% (17/69) en turnos de decisión retenidos de OMP v19.7.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Lfm3ForCausalLM`: híbrida de 36 capas, hidden size 2048, `ShortConv` con compuerta + GQA, RoPE 128.000, embeddings de entrada/salida atados |
| Parametros totales | 2.458.992.896 (2,46B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens en SFT; RoPE escalado a 128.000 |
| Tipos de cuantizacion | GGUF con `Q4_K_M` (huella citada de 1,43 GiB) y `Q8_0` (2,44 GiB) en el repo hermano `Wrobel-Cwir-2.5B-v0.3-GGUF`; pesos bf16 en el repo principal |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (`license: other`, `license_name: lfm1.0`) |
| Formato de pesos | safetensors (repo de 4,9 GB), GGUF en el repo cuantizado hermano |

Datos adicionales: SHA256 de los pesos bf16 `661d86fa8dbfdb27ccc428e141c8a8760b37282e2eb6ee10e406e7a1055939b1`; librería `transformers` con `custom_code`; pipeline `text-generation`; 231 descargas y 0 likes en el momento de la consulta; creado y actualizado el 24 de diciembre de 2026.

## Arquitectura y entrenamiento

La arquitectura `Lfm3ForCausalLM` combina 36 capas híbridas de convolución de corto alcance con compuerta (`ShortConv`) y atención con consultas agrupadas (GQA), con tamaño oculto de 2048 y RoPE hasta 128.000. Cada rama residual aplica normalización posterior (`post_operator_norm`, `post_ffn_norm`). Se aplicó escalado en profundidad de 24 a 36 capas duplicando 12 capas interiores con el diseño de bloques `A:0-17,A:6-23`, siguiendo SOLAR (Kim et al., 2023) y LLaMA Pro (Wu et al., 2024). En una ablación de etapa 1 con 20,04M de tokens empaquetados, poner a cero únicamente las proyecciones de salida daba una norma de gradiente en el paso 1 de 4,4161; poner a cero también `post_operator_norm` y `post_ffn_norm` imponía identidad funcional exacta en el paso 0, reduciendo la norma a 1,3659 y la bits-per-byte de validación de 0,7340 a 0,7197.

Antes del SFT se ejecutó un control de preentrenamiento continuado pareado por cómputo (mismos FLOPs acumulados `6ND`, margen de equivalencia preregistrado de ±0,0050 bpb) entre el modelo de 36 capas (50.081.792 tokens empaquetados, secuencia 4096) y un control plano de 24 capas y 1,73B entrenado con 71.237.632 tokens sobre un superconjunto estricto de documentos de la misma mezcla bilingüe descontaminada (65% web y PDF educativos en polaco, 20% DynaWord polaco, 15% web educativa en inglés; 0 coincidencias de contaminación n-grama sobre 43.255 comprobaciones en 13 conjuntos de evaluación). Los resultados bpb fueron 0,7182 frente a 0,7167 (Δ = +0,0015 bpb, dentro del margen), por lo que el checkpoint de 2,46B pasó la puerta de no inferioridad y entró en el SFT v0.3.

El SFT v0.3 se aplicó con hiperparámetros idénticos a ambos tamaños: longitud máxima 32.768, secuencias de episodio único sin empaquetado entre episodios (evitando sangrado de estado de `ShortConv`), pérdida de entropía cruzada enmascarada exclusivamente a spans de decisión del asistente y llamadas a herramientas (0,31M tokens con pérdida de 3,30M tokens totales por época), 2 épocas (30 pasos de optimizador, batch global 16, LR pico 2e-5, decaimiento coseno, warmup 0,10, bf16) sobre 1× NVIDIA H200 de 141 GB. El conjunto congelado (N = 266: 239 episodios de entrenamiento y 27 de validación estratificada) se generó localmente con un profesor denso de pesos abiertos de 27,85B (`Muse-Glimmer-1.0-30B`, Apache-2.0) y se filtró por verificación ejecutable.

## Capacidades

- Generación de texto y conversación multi-turno en polaco (idioma principal) e inglés.
- Uso de herramientas y function calling estructurado, orientado a 12 esquemas concurrentes (`read`, `bash`, `edit`, `ask`, `eval`, `glob`, `grep`, `task`, `wait`, `todo`, `web_search`, `write`).
- Emisión de parches unificados con bloques de contexto `@@` en la herramienta `edit` y campos obligatorios de intención (`i`).
- Orquestación de subagentes: delegación con `task`, sincronización con `wait` y verificación local posterior.
- Preguntas de aclaración estructuradas mediante `ask` cuando la especificación está incompleta.
- Contención en el uso de herramientas durante diálogo plano en polaco.
- Bucles de ejecución de herramientas multi-paso sostenidos en contextos de 11K a 32K tokens.
- Razonamiento de agente dentro de arneses compatibles con OpenAI y con `oh-my-pi` (OMP v19.7.1).
- Capacidad de visión, audio o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Agente de codificación local en estación de trabajo: con 1,43–2,44 GiB en `Q4_K_M`/`Q8_0`, el modelo puede ejecutarse en GPU de consumo o CPU y gestionar bucles de edición-verificación dentro de OMP sobre repositorios locales sin coste de API.
- Automatización de refactorizaciones con parches unificados: emite bloques `@@` en `edit` con campos de intención, lo que permite integrar sus cambios en pipelines de revisión de código que aplican parches de forma determinista.
- Orquestación de subagentes en tareas largas: la combinación `task` + `wait` + verificación local cubre flujos de dividir un problema de ingeniería, delegar subtareas y consolidar resultados con comprobación ejecutable.
- Atención y asistencia técnica en polaco: el modelo fue entrenado con SFT sobre diálogo plano además de agentes, por lo que sirve para interacciones en polaco donde se requiere que no dispare herramientas innecesariamente.
- Integración en runtimes compatibles con OpenAI (endpoints_compatible): puede sustituir a modelos propietarios en herramientas de desarrollo que consumen la API de chat completions con tool calling.
- Evaluación de agentes y arneses de investigación: al publicarse junto a un hermano de 24 capas entrenado con el mismo dataset supervisado, permite comparar recetas de escalado en profundidad con presupuesto de tokens controlado (50,08M frente a 71,24M tokens empaquetados y FLOPs acumulados equivalentes).
- Definición de interfaces antes de implementar: el uso de `ask` permite que el agente solicite aclaraciones estructuradas cuando el requisito está poco especificado, reduciendo ediciones erróneas en producción.

## Benchmarks y rendimiento

La información disponible no incluye resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Se reportan métricas propias de preentrenamiento y de evaluación del arnés OMP:

| Experimento | Parametros | Tokens empaquetados | Ratio FLOP acumulado | `val_bpb` (`wiki_val`) | `bpb/fw2-pl` | `bpb/en` | Comparacion preregistrada (±0,0050 bpb) |
|---|---:|---:|---:|---:|---:|---:|---|
| 2,46B depth-expanded (36L) | 2,459B | 50.081.792 | 0,999960 | 0,7182 | 0,9756 | 0,7482 | Δ = +0,0015 bpb (dentro del margen) |
| 1,73B flat control (24L) | 1,729B | 71.237.632 | 1,000000 | 0,7167 | 0,9684 | 0,7475 | Referencia |

Resultado cualitativo: con 50,08M de tokens y FLOPs acumulados iguales, la receta de 36 capas iguala al control de 24 capas dentro del margen de equivalencia, sin ganancia de perplejidad ni degradación en ese horizonte de tokens.

Punto de partida del linaje en el arnés OMP v19.7.1: el checkpoint `Wrobel-Cwir-1.7B-v0.2` puntuaba 24,64% (17/69) en turnos de decisión retenidos. No se ha publicado la cifra correspondiente de la versión 2.5B-v0.3 en la información disponible.

## Requisitos de hardware

- Inferencia bf16: los pesos del repo suman 4,9 GB, por lo que se requieren aproximadamente 5–6 GB de VRAM para los pesos, más el overhead de contexto. Encaja con comodidad en una RTX 4090 (24 GB) o RTX 3090 (24 GB).
- Inferencia cuantizada: `Q4_K_M` en unos 1,43 GiB y `Q8_0` en unos 2,44 GiB según la model card. Ambas opciones caben en GPU de consumo media (RTX 3060 12 GB, RTX 4060 8 GB) y `Q4_K_M` está dentro del alcance de despliegue en CPU.
- GPU recomendadas: cualquier GPU con 6 GB o más para bf16; para el SFT de referencia se usó 1× NVIDIA H200 de 141 GB, aunque ese dato corresponde al entrenamiento y no a la inferencia.
- Opciones de despliegue: `transformers` (el modelo requiere `custom_code`), llama.cpp/Ollama mediante los GGUF del repo `Wrobel-Cwir-2.5B-v0.3-GGUF`, y runtimes con tool calling compatibles con OpenAI (el repo está marcado como `endpoints_compatible`). vLLM y TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles.
- Aviso: el repo está marcado como `endpoints_compatible`, por lo que se espera integración con endpoints de texto; el detalle de latencia dependerá del backend elegido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.3 | 2,46B | 32K en SFT (RoPE 128K) | Δ = +0,0015 bpb frente al control de 24 capas en cómputo equivalente | LFM Open License v1.0 | Repos bf16 y GGUF publicados |
| Wrobel-Cwir-1.7B-v0.3 | 1,73B | 32K (mismo dataset supervisado) | 24,64% (17/69) en turnos de decisión OMP v19.7.1 para la versión 0.2 del linaje | LFM Open License v1.0 | Publicado; es el hermano de 24 capas de la misma receta |
| Wrobel-Cwir-1.7B-v0.2 | 1,73B | No disponible | 24,64% (17/69) en turnos de decisión retenidos de OMP v19.7.1 | LFM Open License v1.0 | Publicado; checkpoint del que parte la v0.3 |
| LiquidAI/LFM3-1.7B-Base | 1,7B | No disponible | No disponible | LFM Open License v1.0 | Público; base del linaje |

No se han proporcionado datos comparativos frente a alternativas polacas de tamaño similar o frente a agentes de código de otros fabricantes.

## Limitaciones y advertencias

- Alcance lingüístico restringido: polaco como idioma principal e inglés como secundario; el rendimiento fuera de esos idiomas no está documentado.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad ni de tasas de alucinación; el modelo está optimizado para decidir y ejecutar herramientas, no para chat genérico, por lo que su calidad en conversación abierta puede ser inferior.
- Especialización estrecha: el SFT se hizo sobre 266 episodios (239 de entrenamiento, 27 de validación) de un único arnés (`oh-my-pi` / OMP v19.7.1) con 12 herramientas concretas. El comportamiento con otros esquemas de herramientas o nombres de campos puede degradarse.
- Dependencia de `custom_code` en `transformers`: la carga en backends que no soportan código personalizado puede fallar; para GGUF hay que usar el repo cuantizado hermano.
- El SFT cubre exclusivamente spans de decisión y llamadas a herramientas (0,31M de 3,30M tokens por época), de modo que la parte puramente conversacional del entrenamiento es minoritaria.
- El escalado en profundidad no mostró ganancia de perplejidad sobre el control plano a igualdad de FLOPs en el horizonte de 50,08M tokens; cualquier beneficio observado proviene del SFT posterior y debe verificarse en el arnés objetivo.
- Licencia LFM Open License v1.0: no es Apache-2.0 ni MIT; antes de uso comercial es necesario revisar los términos del fichero `LICENSE` del repo, ya que la licencia figura como `other`.
- La huella de memoria citada (1,43–2,44 GiB) corresponde solo a los pesos; el contexto de 32K añade consumo por la caché KV de 36 capas que no está cuantificado en la información disponible.
- El modelo es de diciembre de 2026 y cuenta con 231 descargas y 0 likes: existe poca validación externa independiente de su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Repo cuantizado GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3-GGUF
- Hermano de 24 capas con el mismo dataset supervisado: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.3
- Modelo base (v0.2): https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.2
- Referencias citadas en la model card: Kim et al., 2023 (SOLAR) y Wu et al., 2024 (LLaMA Pro); sin enlaces directos en la información disponible.
