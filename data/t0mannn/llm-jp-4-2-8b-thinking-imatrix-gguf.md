# T0MANnn/llm-jp-4.2-8b-thinking-imatrix-GGUF

## Resumen

`T0MANnn/llm-jp-4.2-8b-thinking-imatrix-GGUF` es una suite completa de cuantizaciones GGUF en el rango de 2 a 8 bits del modelo `llm-jp/llm-jp-4.2-8b-thinking`, un modelo bilingüe japonés-inglés orientado a razonamiento y generación de texto con 8.590.200.832 parámetros. La cuantización la ha realizado el usuario T0MANnn mediante `llama.cpp` (build b13747) con calibración `imatrix` sobre un corpus bilingüe de japonés, inglés y código, y no es una publicación oficial de LLM-jp.

El valor de esta ficha reside en que incluye una evaluación de divergencia KL (KLD) frente al checkpoint BF16 original y frente a la cuantización oficial `Q4_K_M`, lo que permite elegir el nivel de compresión con datos objetivos. Destaca que su `Q4_K_M` con `imatrix` ocupa 4,94 GB (0,18 GB menos que el `Q4_K_M` oficial de 5,12 GB) con una KLD media ligeramente inferior (0,02239 frente a 0,02273). La licencia es Apache 2.0 y el repositorio ocupa 46,0 GB al contener todos los niveles de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia llm-jp-4.2, 8B; detalles arquitectónicos no incluidos en la información disponible) |
| Parametros totales | 8.590.200.832 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ3_S, IQ3_XXS, IQ2_S, IQ2_XS (todas con calibración `imatrix`) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp, llama-cpp-python, LM Studio, Ollama) |

Tabla de ficheros publicados:

| Fichero | Cuantizacion | Tamano | % del BF16 | KLD media | Top-1 match |
|---|---|---:|---:|---:|---:|
| `llm-jp-4.2-8b-thinking-imatrix-Q8_0.gguf` | Q8_0 | 8,51 GB | 53,2% | 0,00212 | 97,86% |
| `llm-jp-4.2-8b-thinking-imatrix-Q6_K.gguf` | Q6_K | 6,57 GB | 41,0% | 0,00604 | 96,55% |
| `llm-jp-4.2-8b-thinking-imatrix-Q5_K_M.gguf` | Q5_K_M | 5,73 GB | 35,8% | 0,01016 | 95,75% |
| `llm-jp-4.2-8b-thinking-imatrix-Q4_K_M.gguf` | Q4_K_M | 4,94 GB | 30,9% | 0,02239 | 93,22% |
| `llm-jp-4.2-8b-thinking-imatrix-IQ4_XS.gguf` | IQ4_XS | 4,49 GB | 28,0% | 0,03581 | 91,98% |
| `llm-jp-4.2-8b-thinking-imatrix-IQ3_S.gguf` | IQ3_S | 3,75 GB | 23,4% | 0,08909 | 87,53% |
| `llm-jp-4.2-8b-thinking-imatrix-IQ3_XXS.gguf` | IQ3_XXS | 3,34 GB | 20,9% | 0,15000 | 83,18% |
| `llm-jp-4.2-8b-thinking-imatrix-IQ2_S.gguf` | IQ2_S | 2,86 GB | 17,9% | 0,31655 | 75,88% |
| `llm-jp-4.2-8b-thinking-imatrix-IQ2_XS.gguf` | IQ2_XS | 2,69 GB | 16,8% | 0,37762 | 73,67% |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `llm-jp/llm-jp-4.2-8b-thinking` (tipo de bloque, número de capas, atención, datos de preentrenamiento o si hubo RLHF/DPO). Sí se conoce que la variante "thinking" emplea etiquetas think para el razonamiento explícito, según reflejan las etiquetas del repositorio (`thinking`, `reasoning`) y el nombre del modelo.

El proceso de cuantización sí está documentado: se ha generado con `llama.cpp` build b13747 usando calibración `imatrix` sobre un corpus bilingüe de japonés, inglés y código. La evaluación se realizó con `llama-perplexity --kl-divergence` sobre un corpus held-out también bilingüe (japonés, inglés y código), disjunto del corpus de calibración, con `n_ctx=512` y 20 chunks (aproximadamente 10.240 tokens), tomando como referencia el BF16 original (PPL base media de 15,8575). El efecto de `imatrix` es notable en los niveles bajos: un `IQ3_S` sin `imatrix` obtiene KLD media de 0,64069 y ΔPPL de +68,12%, mientras que el `IQ3_S` con `imatrix` baja a 0,08909 y +1,15%.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Razonamiento explícito mediante etiquetas think (modo thinking).
- Generación de código, según se desprende del corpus de calibración y de la prueba determinista de razonamiento/código/formato (`cap30`, 30 casos).
- Conversaciones multi-turno (etiqueta `conversational`).
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente conversacional bilingüe japonés-inglés en local: el modelo está entrenado para ambos idiomas y la cuantización Q4_K_M (4,94 GB) permite desplegarlo en estaciones de trabajo con GPU de gama media sin depender de la nube, manteniendo una KLD media de 0,02239 frente al BF16.
- Razonamiento con traza explícita en entornos con recursos limitados: el modo thinking con etiquetas think permite auditar el proceso de razonamiento en tareas de resolución de problemas; la cuantización IQ3_S (3,75 GB) conserva 30/30 en la prueba determinista `cap30` y es adecuada para portátiles con 4-6 GB de VRAM.
- Generación y revisión de código en japonés e inglés: el corpus de calibración incluye código y la prueba `cap30` cubre razonamiento, código y formato, por lo que las cuantizaciones Q5_K_M o Q4_K_M son razonables para asistencia de programación en IDE con llama.cpp o llama-cpp-python.
- Despliegue en dispositivos con VRAM muy reducida: las variantes IQ2_S (2,86 GB) e IQ2_XS (2,69 GB) reducen el checkpoint BF16 de 16,01 GB al 16,8-17,9% y mantienen 28-29/30 en `cap30`, útiles para prototipado en GPU de consumo antiguas o en CPU con llama.cpp.
- Integración en LM Studio u Ollama para pruebas de concepto: el formato GGUF y la compatibilidad declarada con LM Studio, Ollama y llama-cpp-python facilitan la evaluación local sin infraestructura adicional.
- Evaluación comparativa de cuantizaciones: la suite publica KLD media, KLD del percentil 99, ΔPPL y Top-1 match para cada nivel, lo que permite a un equipo de I+D calibrar el compromiso entre tamaño y fidelidad antes de fijar una cuantización en producción.
- Atención al cliente o soporte técnico en japonés: el modelo es bilingüe y conversacional; para producción conviene validar la longitud de contexto real, que no está documentada en la información disponible.

## Benchmarks y rendimiento

Resultados de KLD publicados por el autor (`llama-perplexity --kl-divergence`, `llama.cpp b13747`, `n_ctx=512`, 20 chunks ≈ 10.240 tokens, corpus held-out JA+EN+Code; referencia BF16 con PPL base media de 15,8575):

| Modelo | Tamano (% BF16) | KLD media (± err) | KLD percentil 99 | ΔPPL % vs BF16 | Top-1 match % | Divergencia Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| BF16 oficial (referencia) | 16,01 GB (100,0%) | 0,00000 | 0,0000 | 0,00% | 100,00% | 0,00% |
| `imatrix Q8_0` | 8,51 GB (53,2%) | 0,00212 (±0,00018) | 0,0129 | +0,63% | 97,86% | 2,14% |
| `imatrix Q6_K` | 6,57 GB (41,0%) | 0,00604 (±0,00043) | 0,0395 | -0,69% | 96,55% | 3,45% |
| `imatrix Q5_K_M` | 5,73 GB (35,8%) | 0,01016 (±0,00103) | 0,0907 | -0,06% | 95,75% | 4,25% |
| `Q4_K_M` oficial | 5,12 GB (32,0%) | 0,02273 (±0,00137) | 0,1938 | -0,10% | 93,35% | 6,65% |
| `imatrix Q4_K_M` | 4,94 GB (30,9%) | 0,02239 (±0,00091) | 0,2104 | -1,48% | 93,22% | 6,78% |
| `imatrix IQ4_XS` | 4,49 GB (28,0%) | 0,03581 (±0,00369) | 0,2489 | +0,15% | 91,98% | 8,02% |
| `imatrix IQ3_S` | 3,75 GB (23,4%) | 0,08909 (±0,00387) | 0,6692 | +1,15% | 87,53% | 12,47% |
| `imatrix IQ3_XXS` | 3,34 GB (20,9%) | 0,15000 (±0,00447) | 1,3132 | +0,59% | 83,18% | 16,82% |
| `imatrix IQ2_S` | 2,86 GB (17,9%) | 0,31655 (±0,00670) | 2,3052 | +7,11% | 75,88% | 24,12% |
| `imatrix IQ2_XS` | 2,69 GB (16,8%) | 0,37762 (±0,00802) | 2,6965 | +10,81% | 73,67% | 26,33% |
| `IQ3_S` sin imatrix (ref.) | 3,75 GB (23,4%) | 0,64069 (±0,01278) | 4,3834 | +68,12% | 68,00% | 32,00% |

Prueba determinista `cap30` (razonamiento, código y formato, 30 casos): `imatrix IQ3_S` obtiene 30/30; `imatrix IQ2_S` e `imatrix IQ2_XS`, 28-29/30; `IQ3_S` sin `imatrix`, 21/30.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin contar KV cache): de 2,69 GB (IQ2_XS) a 8,51 GB (Q8_0). Para Q4_K_M, 4,94 GB; para IQ4_XS, 4,49 GB.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño de pesos, las cuantizaciones Q4_K_M e IQ4_XS caben en GPU de consumo con 6-8 GB de VRAM; las variantes IQ3 e IQ2 caben en GPU con 4-6 GB.
- Si cabe en consumer GPU: sí, todas las variantes hasta Q5_K_M (5,73 GB) caben en GPU de consumo de 8 GB o más; Q6_K y Q8_0 requieren 8-12 GB.
- Opciones de despliegue: `llama.cpp`, `llama-cpp-python`, LM Studio y Ollama (compatibilidad declarada por el autor). No se mencionan vLLM ni TGI para estos ficheros GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD media (Q4_K_M) | Tamano Q4_K_M | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| `T0MANnn/llm-jp-4.2-8b-thinking-imatrix-GGUF` (Q4_K_M) | 8,59B | no disponible | 0,02239 | 4,94 GB | Apache 2.0 | Hugging Face, GGUF |
| `llm-jp/llm-jp-4.2-8b-thinking` (Q4_K_M oficial) | 8,59B | no disponible | 0,02273 | 5,12 GB | Apache 2.0 | Hugging Face, GGUF |
| `llm-jp/llm-jp-4.2-8b-thinking` (BF16) | 8,59B | no disponible | referencia (0,00000) | 16,01 GB | Apache 2.0 | Hugging Face, BF16 |

No se dispone de datos de otros modelos comparables (por ejemplo, otros modelos japoneses de 7-8B) en la información proporcionada.

## Limitaciones y advertencias

- No es una publicación oficial de LLM-jp: LLM-jp no ha creado, revisado ni respaldado estos ficheros.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo thinking con etiquetas think añade trazas de razonamiento que conviene revisar en producción.
- Idiomas: solo japonés e inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Longitud de contexto: no disponible; la evaluación se hizo con `n_ctx=512`, lo que no garantiza el comportamiento en ventanas largas.
- Las cuantizaciones de 2 bits (IQ2_S, IQ2_XS) presentan una degradación notable: KLD media de 0,31655 y 0,37762, ΔPPL de +7,11% y +10,81%, y Top-1 match del 75,88% y 73,67%; no son recomendables para tareas sensibles a la precisión.
- Las variantes IQ3_XXS e IQ3_S pierden fidelidad de forma apreciable (Top-1 match del 83,18% y 87,53%); para uso en producción se recomienda Q4_K_M o superior.
- Licencia Apache 2.0: permite uso comercial con atribución y aviso de cambios; conviene verificar el cumplimiento en el modelo base.
- El repositorio ocupa 46,0 GB al incluir todos los niveles de cuantización; descargar solo el fichero necesario.
- No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar capacidades frente a otros modelos de la misma categoría.

## Enlaces

- Repositorio GGUF: https://huggingface.co/T0MANnn/llm-jp-4.2-8b-thinking-imatrix-GGUF
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.2-8b-thinking
- README en japonés: https://huggingface.co/T0MANnn/llm-jp-4.2-8b-thinking-imatrix-GGUF/blob/main/README_ja.md
- Checksums: https://huggingface.co/T0MANnn/llm-jp-4.2-8b-thinking-imatrix-GGUF/blob/main/SHA256SUMS.txt
- Gráfica de KLD: https://huggingface.co/T0MANnn/llm-jp-4.2-8b-thinking-imatrix-GGUF/blob/main/kld_benchmark_chart.png
