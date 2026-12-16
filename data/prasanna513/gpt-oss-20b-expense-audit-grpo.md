# prasanna513/gpt-oss-20b-expense-audit-grpo

## Resumen

`gpt-oss-20b-expense-audit-grpo` es un adaptador LoRA publicado por el usuario `prasanna513` sobre el modelo base `unsloth/gpt-oss-20b-BF16` (una version de `openai/gpt-oss-20b`), entrenado para auditar de forma automatizada extractos de gastos corporativos. El adaptador se ha ajustado con Halo 1.3.0 Offline GRPO (un metodo de optimizacion por politica con recompensas verificables) sobre un benchmark deterministico de 8 reglas antifraude basadas en controles reales de auditoria (IRS, MCC y T&E).

El modelo no es un modelo completo, sino un adaptador PEFT (LoRA) de rango 32 y alpha 64 que debe cargarse sobre el modelo base. Su relevancia radica en que demuestra una mejora sustancial frente al modelo base en una tarea concreta de auditoria: el F1 global pasa de 0,4798 a 0,7647 (+59,4 %) en un conjunto de evaluacion retenido de 100 extractos, con mejoras especialmente marcadas en los casos de dificultad media (2,06x) y alta (+85,0 %).

El contexto de entrenamiento incluye 287 grupos disjuntos y 2.295 completions calificadas con la plantilla de chat OpenAI Harmony, combinando intentos on-policy del modelo de 20B con intentos de contraste de un profesor `openai/gpt-oss-120b`. El repositorio ocupa aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptador LoRA (PEFT) sobre `unsloth/gpt-oss-20b-BF16` |
| Parametros totales | No disponible (adaptador LoRA r=32, alpha=64; el modelo base `gpt-oss-20b` tiene 20B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/gpt-oss-20b-BF16 |
| Libreria | peft |
| Pipeline | text-generation |
| Etiqueta de version | @v1-grpo-r32-ep2 (rama main) |

## Arquitectura y entrenamiento

El adaptador se ha entrenado sobre `openai/gpt-oss-20b` en su variante `unsloth/gpt-oss-20b-BF16` mediante LoRA con rango 32 y alpha 64, manteniendo los attention sinks congelados (`reset_sinks: false`) y usando Flash Attention 4 junto con la plantilla de chat OpenAI Harmony (`gpt-oss-harmony.jinja`). El ajuste se ha realizado con Halo 1.3.0 Offline GRPO en una instancia Modal 1x B200.

El procedimiento es un GRPO offline con asistencia de profesor. El conjunto de entrenamiento `prasanna513/expense-audit-offline-grpo` (`@v1-300x8`) contiene 287 grupos disjuntos y 2.295 completions calificadas: 6 intentos on-policy de `openai/gpt-oss-20b` via OpenRouter y 2 intentos de contraste del profesor `openai/gpt-oss-120b` via Nebius Token Factory. La tarea es verificable de forma determinista: 8 reglas de fraude en politicas de gasto, ancladas a controles de auditoria reales (IRS, MCC, T&E) mediante Firecrawl. El conjunto de evaluacion retenido `prasanna513/expense-audit-eval` (`@v1-100-heldout`) contiene 100 extractos disjuntos con semillas `20000000..20000099`.

## Capacidades

- Generacion de texto orientada a auditoria de extractos de gastos corporativos.
- Deteccion de fraude mediante 8 reglas deterministicas de politica de gasto.
- Clasificacion y calificacion de extractos en tres niveles de dificultad (facil, medio, dificil).
- Razonamiento multi-paso dentro de la plantilla de chat OpenAI Harmony.
- Capacidad conversacional (pipeline `text-generation` con tags `conversational`).
- No se documentan capacidades de vision, audio, tool calling ni function calling.
- No se documenta soporte multilingue explicito.
- No se documenta modo de pensamiento (thinking mode) ni etiquetas think.

## Casos de uso

- Auditoria automatizada de informes de gastos: el adaptador aplica las 8 reglas antifraude entrenadas sobre extractos de gasto y devuelve una calificacion; es adecuado porque el entrenamiento se ha realizado directamente sobre esta tarea con recompensas verificables y mejora el F1 del modelo base en +59,4 %.
- Revision de cumplimiento en departamentos financieros: puede integrarse como primer filtro sobre los extractos antes de la revision humana, priorizando los casos marcados como sospechosos.
- Deteccion de gastos fuera de politica (MCC no autorizados, limites T&E): el adaptador ha sido anclado a controles reales IRS/MCC/T&E y muestra mejoras notables en casos de dificultad media y alta.
- Clasificacion por niveles de dificultad: util para enrutar extractos a revisiones humanas de distinta profundidad segun la dificultad detectada.
- Generacion de informes de auditoria estructurados: el modelo produce completions en formato Harmony que pueden parsearse para extraer resultados por regla.
- Evaluacion comparativa de modelos de auditoria: el repositorio incluye un benchmark retenido (100 extractos, semillas 42-44) que sirve como referencia reproducible para comparar otros adaptadores.
- Filtrado previo en pipelines de revision de gastos en produccion: al ser un adaptador LoRA pequeno (0,1 GB) sobre un modelo base de 20B, puede desplegarse junto al base con vLLM sin duplicar el peso completo.

## Benchmarks y rendimiento

Resultados en el conjunto retenido de 100 extractos disjuntos (semillas 42, 43 y 44, Modal 1x B200 con vLLM):

| Metrica | Base `openai/gpt-oss-20b` | Entrenado (`@v1-grpo-r32-ep2`) | Delta |
|---|---:|---:|---:|
| F1 global (headline) | 0,4798 ± 0,0114 | 0,7647 ± 0,0128 | +0,2849 (+59,4 %) |
| F1 facil (24 extractos) | 0,7949 | 0,8412 | +0,0463 |
| F1 medio (35 extractos) | 0,3761 | 0,7759 | +0,3998 (2,06x) |
| F1 dificil (41 extractos) | 0,3839 | 0,7103 | +0,3264 (+85,0 %) |
| Precision | 0,5187 | 0,8396 | +0,3209 |
| Recall | 0,4853 | 0,7421 | +0,2568 |
| Tasa de extractos perfectos | 27,0 % | 41,0 % | +14,0 puntos |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Depende del modelo base `gpt-oss-20b` (20B parametros) mas el adaptador LoRA de 0,1 GB; en BF16 el base requiere del orden de 40 GB, y en cuantizacion de 4 bits del orden de 10-12 GB.
- GPU recomendadas: el entrenamiento se realizo en Modal 1x B200; para inferencia se menciona vLLM en B200. No se documentan otras GPU.
- Cabe en GPU consumer: no disponible; no se documenta soporte en RTX 4090 ni similares.
- Opciones de despliegue: vLLM (usado en la evaluacion), PEFT para carga del adaptador; no se documenta llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gpt-oss-20b-expense-audit-grpo` (este) | 20B (base) + LoRA r=32 | No disponible | F1 global 0,7647 | apache-2.0 | Hugging Face |
| `openai/gpt-oss-20b` (base) | 20B | No disponible | F1 global 0,4798 | apache-2.0 | Hugging Face |
| `openai/gpt-oss-120b` (profesor) | 120B | No disponible | No disponible en el conjunto retenido | apache-2.0 | Hugging Face |

No se dispone de datos de otros adaptadores o modelos comparables en la misma tarea de auditoria de gastos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el autor no documenta analisis de sesgos.
- Riesgo de alucinacion: no documentado; al ser un modelo generativo, existe riesgo de falsos positivos y negativos en la deteccion de fraude, con una precision de 0,8396 y un recall de 0,7421, lo que implica que aproximadamente un 26 % de los casos fraudulentos no se detectan.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto ni los idiomas soportados; el entrenamiento se ha realizado sobre un benchmark en ingles presumiblemente, aunque no se confirma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base `unsloth/gpt-oss-20b-BF16`, cuya licencia tambien es Apache 2.0 segun los tags.
- Es un adaptador LoRA, no un modelo autonomo: requiere cargar el modelo base para funcionar.
- Entrenado para una tarea muy especifica (auditoria de gastos con 8 reglas); su rendimiento fuera de ese dominio no esta evaluado.
- El benchmark de evaluacion es propio del autor y no ha sido validado de forma independiente.
- Tasa de extractos perfectos del 41 %: casi seis de cada diez extractos contienen al menos un error en la clasificacion.
- No se documenta soporte de tool calling, vision ni agentes, lo que limita su integracion en pipelines que requieran esas capacidades.
- El repositorio tiene solo 20 descargas y 0 likes, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prasanna513/gpt-oss-20b-expense-audit-grpo
- Espacio de demo y writeup: https://huggingface.co/spaces/prasanna513/expense-audit-halo-demo
- Dataset de entrenamiento: `prasanna513/expense-audit-offline-grpo` (`@v1-300x8`)
- Dataset de evaluacion: `prasanna513/expense-audit-eval` (`@v1-100-heldout`)
- Repositorio de Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
