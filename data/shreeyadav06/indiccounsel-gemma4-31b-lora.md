# shreeyadav06/IndicCounsel-Gemma4-31B-LoRA

## Resumen

IndicCounsel-Gemma4-31B-LoRA es un adaptador LoRA publicado por Shree Yadav (usuario `shreeyadav06`) sobre el modelo base `google/gemma-4-31B-it`. Su proposito es especializar un modelo de lenguaje grande en el asesoramiento sobre admisiones universitarias en India: cortes de notas (cutoffs) del KCET, COMEDK, JEE JoSAA y NEET-UG, gestion de reservas por categoria, normas de eleccion de plazas y desbloqueo de cuotas estatales. El adaptador se entrena con PEFT/LoRA (`r=16`, `alpha=32`, `all-linear`, `n_epochs=2.0`) y se distribuye en formato safetensors con un tamano de repositorio de 1.0 GB.

El modelo forma parte del proyecto IndicCounsel-LLM, que incluye tambien un conjunto de datos (IndicCounsel-Data) y una aplicacion web en produccion llamada SeatSathi. El adaptador busca resolver el problema de las alucinaciones en consultas de admision: el modelo base, segun la model card, obtiene un 0/25 en el benchmark propio de cortes exactos, mientras que el adaptador entrenado aplica una politica de "zero-hallucination cutoff" que cita rangos oficiales verificados o rechaza responder emitiendo una llamada a herramienta estructurada.

La relevancia actual del modelo reside en su enfoque de dominio muy verticalizado (asesoria educativa en India) combinado con soporte multilingue para nueve idiomas (ingles, hinglish, hindi, kannada, tamil, telugu, marathi, bengali y malayo) y una capa de cumplimiento estricto de normativa de reservas y eleccion de plazas. El autor reporta una tasa de victoria del 71,04 % en el sistema AutoScientist de Adaption Labs y una mejora del 87 % en calidad de completado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer multimodal/texto `google/gemma-4-31B-it` |
| Parametros totales | 31B (modelo base); adaptador LoRA con `r=16`, `alpha=32` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, kn, ta, te, mr, bn, ml (y hinglish segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-31B-it`, un modelo de la familia Gemma 4 con capacidad VLM/texto. El entrenamiento usa LoRA con rango `r=16`, `alpha=32`, aplicado a todas las capas lineales (`all-linear`), durante 2 epocas. Las claves de tensor se remapean a `model.language_model.layers.*` para garantizar compatibilidad con el modelo base completo (WarmStart VLM/texto). El repositorio incluye una variante de SFT completo (`IndicCounsel-Gemma4-31B-SFT`) entrenada con `lr=3e-6` y `batch_size=8`.

Los datos de entrenamiento proceden del dataset IndicCounsel-Data, con varios splits: `v5_apex_1500_sft.jsonl` (1.500 filas verificadas por Blueprint, 236,5 palabras de media), `v3_indic_counsel_sft_1500.jsonl` (1.500 filas), `v3_dpo_12k_seat_sathi.jsonl` (12.000 pares de preferencia para DPO), `v3_voice_9lang_3000.jsonl` (3.000 filas para voz, OCR de scorecard y tool calling), `v3_reasoning_sft_2500.jsonl` (2.500 filas con trazas de razonamiento explicito) y `seatsathi_kcet_clean_multilingual.jsonl` (26.346 filas limpias). El entrenamiento combina datos de dominio con aumentacion general mediante AutoScientist de Adaption Labs. La innovacion tecnica destacable es la "Blueprint Enforcement": una politica que obliga al modelo a citar cortes oficiales verificados (extraidos de 37 PDFs gubernamentales y ficheros `collegeData.json` con 267 colleges KCET y `comedkData.json` con 161 colleges COMEDK) o a rechazar la respuesta emitiendo un `<tool_call>` JSON estructurado.

## Capacidades

- Generacion de texto y razonamiento especializado en admisiones universitarias indias (KCET, COMEDK, JEE JoSAA, NEET-UG).
- Consulta de cortes de notas (cutoffs) por ano, ronda, categoria y rama, con politica de cero alucinaciones.
- Aplicacion estricta de normativa de reservas: `GM`, `2AG`, `2AK`, `2AR`, `3BG`, `SCG`, `STG`, `SNQ`, `KKR/HKR` (articulo 371J).
- Gestion de reglas de eleccion de plazas: KEA `Choice 1-4`, JoSAA `Float/Slide/Freeze`, y debarment de cuota estatal en la ronda 3 de MCC.
- Tool calling / function calling: emite `<tool_call>` JSON compatible con `toolsDeclaration` de SeatSathi cuando no puede verificar un dato.
- Soporte multilingue en nueve idiomas (en, hi, kn, ta, te, mr, bn, ml, hinglish), manteniendo terminos legales oficiales de KEA textualmente.
- Capacidades de voz y OCR de scorecard (segun el split `v3_voice_9lang_3000.jsonl`).
- Razonamiento multi-paso con trazas explicitas (`reasoning_trace`) para aritmetica y verificacion de normativa.
- Prediccion de merito cuantitativo (`quant_merit_prediction`) y consistencia multilingue.

## Casos de uso

- Asesoria de admisiones personalizada: el modelo responde consultas de estudiantes sobre que colleges y ramas son alcanzables con su puntuacion en KCET o COMEDK, citando cortes oficiales verificados y evitando inventar rangos.
- Automatizacion de atencion al estudiante en la web SeatSathi: gestiona conversaciones multi-turno en varios idiomas indios, derivando a tool calling cuando falta informacion oficial.
- Orientacion sobre reservas y cuotas: ayuda a familias a entender que categoria (`2AG`, `3BG`, `SCG`, etc.) aplica a su caso y como afecta a la eleccion de plazas, con segregacion estricta de normas.
- Verificacion de elegibilidad para JoSAA y NEET-UG: explica las opciones Float/Slide/Freeze y las consecuencias de cada eleccion, reduciendo errores costosos en el proceso de asignacion.
- Soporte por voz en movil: el split de voz en nueve idiomas permite desplegar un asistente telefonico de bajo coste para estudiantes en zonas con baja alfabetizacion digital.
- OCR y lectura de scorecards: extrae puntuaciones de tarjetas de resultados y las cruza con los cortes para dar recomendaciones inmediatas.
- Generacion de informes de elegibilidad: produce resumenes estructurados con las opciones realistas de un estudiante, utiles para orientadores escolares.
- Integracion via API en portales educativos: el adaptador puede servirse como endpoint compatible con OpenAI (`/v1`) y evaluarse con `eval_indic_bench.py`.

## Benchmarks y rendimiento

| Benchmark / Metrica | Resultado | Contexto |
|---|---|---|
| AutoScientist win rate (LoRA) | 71,04 % (5/5 iteraciones) | Adaption Labs, adaptador LoRA |
| AutoScientist win rate (SFT completo) | 73,96 % (4/4 iteraciones) | Variante SFT completa |
| Mejora de calidad de completado | +87 % | Durante `datasets.adapt` |
| Score DPO | 8,2/10 (+17,1 % de ganancia, 4.800 trampas detectadas) | Dataset `v3_dpo_12k_seat_sathi.jsonl` |
| IndicCounsel-Bench-250 (base gemma-4-31b-it, 25 items) | 0/25 (0,0 %) | Fallos: `missing_cutoff`, `missing_band`, `missing_year_or_round` |
| IndicCounsel-Bench-250 (adaptador) | no disponible como cifra agregada | El autor no publica el resultado completo del adaptador |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de 31B en precision completa se requieren del orden de 62 GB, y en cuantizacion de 4 bits en torno a 18-20 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: A100 80 GB o H100 para el modelo base sin cuantizar; RTX 4090 (24 GB) o A6000 (48 GB) para versiones cuantizadas.
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantizacion de 4 bits, aunque no hay confirmacion oficial.
- Opciones de despliegue: el adaptador se sirve con PEFT sobre el modelo base; para produccion se sugiere vLLM o TGI con soporte de adaptadores LoRA, o llama.cpp/Ollama si se fusiona y cuantiza.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repositorio ocupa 1,0 GB, correspondiente solo al adaptador; es necesario descargar por separado el modelo base `google/gemma-4-31B-it`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicCounsel-Gemma4-31B-LoRA | 31B (base) + LoRA | no disponible | Admisiones India (KCET, COMEDK, JoSAA, NEET) | apache-2.0 | Hugging Face (61 descargas) |
| google/gemma-4-31B-it | 31B | no disponible | Proposito general, VLM/texto | Gemma license | Hugging Face |
| IndicCounsel-Gemma4-31B-SFT | 31B | no disponible | Admisiones India (SFT completo) | apache-2.0 | Hugging Face (mismo autor) |
| Modelos de dominio educativo indio | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicos de benchmarks estandar para comparar directamente con alternativas genericas de 30B; la comparativa se limita a las variantes del propio proyecto y al modelo base.

## Limitaciones y advertencias

- El adaptador esta altamente especializado en admisiones indias; su rendimiento fuera de ese dominio no esta evaluado y probablemente degrade capacidades generales del modelo base.
- Riesgo de alucinacion en cortes y normativa si la informacion no esta en los ficheros `collegeData.json`/`comedkData.json` o en los PDFs de referencia; la politica de rechazo mitiga pero no elimina el riesgo.
- El modelo base `google/gemma-4-31B-it` tiene su propia licencia (Gemma), que puede imponer restricciones adicionales al uso comercial aunque el adaptador declare apache-2.0.
- Solo 61 descargas y 0 likes: proyecto muy reciente (creado en diciembre de 2026) sin validacion independiente de la comunidad.
- Los resultados de benchmarks provienen del propio autor mediante AutoScientist de Adaption Labs; no hay evaluacion externa ni comparacion con benchmarks estandar (MMLU, HumanEval).
- No se especifican sesgos conocidos ni datos demograficos del corpus de entrenamiento.
- La variante SFT completa reporta mejor win rate (73,96 %) que el adaptador LoRA (71,04 %); conviene evaluar ambas antes de elegir.
- El repositorio solo contiene el adaptador (1,0 GB); el despliegue requiere descargar el modelo base de 31B, con el coste de hardware asociado.
- No hay informacion sobre longitud de contexto efectiva ni sobre comportamiento en conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-LoRA
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio fuente: https://github.com/shreeyadav06/IndicCounsel-LLM
- Aplicacion en produccion (SeatSathi): https://seat-sathi.vercel.app/
- Dataset IndicCounsel-Data: https://huggingface.co/shreeyadav06/IndicCounsel-Data
- Variante SFT completa: https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-SFT
- Adaption Labs (AutoScientist): https://adaptionlabs.ai/
- Script de evaluacion: https://github.com/shreeyadav06/IndicCounsel-LLM/blob/main/scripts/eval_indic_bench.py
