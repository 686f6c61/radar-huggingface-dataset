# shreeyadav06/IndicCounsel-Gemma4-31B-LoRA

## Resumen

IndicCounsel-Gemma4-31B-LoRA es un adaptador LoRA de PEFT sobre el modelo base `google/gemma-4-31B-it`, desarrollado por Shree Yadav (`shreeyadav06`) en el marco del reto HackCulture x Adaption Labs Adaptive Intelligence Challenge. Su proposito es especializar un modelo de lenguaje generalista de 31B parametros en el dominio del asesoramiento sobre admisiones universitarias en India, cubriendo examenes y procesos como KCET, COMEDK, JEE JoSAA y NEET UG, con enfasis en la gestion de cupos de reserva y normativa oficial.

El adaptador se entrena con LoRA (`r=16`, `alpha=32`, `all-linear`, `n_epochs=2.0`) sobre un conjunto SFT de 1.500 filas curadas (`v5_apex_1500_sft.jsonl`) mas 15.000 filas de dominio y 12.000 de aumento generalista generadas con AutoScientist. El resultado declarado por el autor es una tasa de victoria del 71,04% en 5 iteraciones de AutoScientist, con una mejora de calidad de completado del +87%.

Su relevancia radica en que el modelo base obtiene 0/25 en el protocolo de evaluacion offline `exact_cutoff_lookup` sin recuperacion (RAG), mientras que el adaptador alcanza 30/40 (75,0%) en una ejecucion preliminar en Kaggle T4 x2 en 4 bits. El modelo esta orientado a una aplicacion en produccion llamada SeatSathi y cubre nueve idiomas indigenas/indicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base `google/gemma-4-31B-it`, VLM/texto) |
| Parametros totales | 31B (modelo base); parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (usado en evaluacion preliminar en Kaggle T4 x2); no se detallan otros formatos |
| Idiomas soportados | en, hi, kn, ta, te, mr, bn, ml (ingles, hindi, kannada, tamil, telugu, marathi, bengali, malayo, mas hinglish) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors`), libreria peft |
| Modelo base | google/gemma-4-31B-it |
| Configuracion LoRA | r=16, alpha=32, all-linear, n_epochs=2.0 |
| Tamano del repo | 1,0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `google/gemma-4-31B-it`, un transformer de 31.000 millones de parametros con capacidad de vision y lenguaje. El entrenamiento se realiza mediante PEFT/LoRA con rango 16, alpha 32 y aplicacion a todas las capas lineales (`all-linear`), durante 2 epocas. Las claves de tensor se remapean a `model.language_model.layers.*` para mantener compatibilidad completa con el modelo base VLM/texto.

El dataset de entrenamiento combina 1.500 filas SFT curadas y verificadas contra un "Blueprint" (`v5_apex_1500_sft.jsonl`, con una media de 236,5 palabras por fila), 15.000 filas de dominio y 12.000 de aumento generalista generadas con AutoScientist. El proceso de adaptacion con AutoScientist reporta un 71,04% de tasa de victoria en 5 iteraciones y una mejora del +87% en calidad de completado. Existen tambien datasets adicionales del proyecto: 12.000 pares de preferencia DPO (`v3_dpo_12k_seat_sathi.jsonl`), 3.000 filas de voz multilingue, 2.500 filas de razonamiento explicito y 26.346 filas limpias multilingues de dominio. No se detallan innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento en el dominio de admisiones universitarias en India (KCET, COMEDK, JEE JoSAA, NEET UG).
- Politica de corte por cero alucinaciones: cita rangos de corte oficiales verificados de 37 PDFs gubernamentales y de examenes, o rechaza explicitamente y emite un JSON estructurado de llamada a herramienta (`tool_call`) coincidente con el esquema `toolsDeclaration` de SeatSathi.
- Segregacion estricta de reservas y normativa: distingue cupos `GM`, `2AG`, `2AK`, `2AR`, `3BG`, `SCG`, `STG`, `SNQ`, `KKR/HKR` (articulo 371J), `Choice 1-4` de KEA, `Float/Slide/Freeze` de JoSAA y la descalificacion por cuota estatal en la ronda 3 de MCC.
- Fidelidad de voz y texto en nueve idiomas (ingles, hinglish, hindi, kannada, tamil, telugu, marathi, bengali, malayo), manteniendo terminos legales oficiales de KEA literalmente.
- Soporte de tool calling mediante JSON estructurado.
- Capacidad de vision heredada del modelo base VLM (OCR de boletas de notas, segun el dataset de voz/OCR).
- Razonamiento paso a paso con trazas de razonamiento explicitas (dataset `v3_reasoning_sft_2500.jsonl`).
- Prediccion cuantitativa de merito.

## Casos de uso

- Atencion al cliente automatizada en portales de admisiones: el modelo gestiona conversaciones multi-turno sobre cupos, rangos de corte y normativa, citando rangos oficiales verificados y usando tool calling para consultar datos cuando no dispone de ellos.
- Asistente de eleccion de cupos para estudiantes: interpreta la categoria de reserva del estudiante (`GM`, `2AG`, `2AK`, etc.) y recomienda opciones de KEA o JoSAA aplicando las reglas de `Choice 1-4`, `Float/Slide/Freeze` y descalificacion de cuota estatal.
- Generacion de respuestas multilingues: atiende consultas en hindi, kannada, tamil, telugu, marathi, bengali, malayo y hinglish manteniendo terminos legales oficiales en su idioma original, util para poblaciones estudiantiles diversas.
- Verificacion de documentos y boletas: a partir de la capacidad VLM heredada del modelo base, extrae datos de boletas de notas y puntuaciones para alimentar el calculo de merito.
- Pipeline de evaluacion de politicas de corte: integrado en un backend que consulta `collegeData.json` (267 colegios KCET) y `comedkData.json` (161 colegios COMEDK) para responder sin alucinar rangos.
- Automatizacion de soporte en la aplicacion SeatSathi: el modelo emite llamadas a herramienta estructuradas que el backend ejecuta, reduciendo respuestas incorrectas en consultas sensibles de admision.
- Simulacion de merito cuantitativo: predice posiciones y probabilidades de admision a partir de puntuaciones y categorias, segun la capacidad de `quant_merit_prediction` evaluada.

## Benchmarks y rendimiento

| Evaluacion | Modelo | Resultado |
|---|---|---|
| `exact_cutoff_lookup` offline (25 items) | Base `google/gemma-4-31B-it` | 0/25 (0,0%) |
| `IndicCounsel-Bench-250` preliminar, 4 bits, Kaggle T4 x2 (40 items, version #3) | IndicCounsel-Gemma4-31B-LoRA | 30/40 (75,0%) global |
| `bylaws_and_traps` (10 items) | IndicCounsel-Gemma4-31B-LoRA | 10/10 |
| `multilingual_consistency` (10 items) | IndicCounsel-Gemma4-31B-LoRA | 10/10 |
| `quant_merit_prediction` (10 items) | IndicCounsel-Gemma4-31B-LoRA | 10/10 |
| `tool_calling_accuracy` (10 items) | IndicCounsel-Gemma4-31B-LoRA | 0/10 (registrado antes de anadir el prompt de esquema `SEATSATHI_TOOL_SYS`) |
| AutoScientist win rate (LoRA) | IndicCounsel-Gemma4-31B-LoRA | 71,04% (5/5 iteraciones) |
| AutoScientist win rate (SFT) | IndicCounsel-Gemma4-31B-SFT | 73,96% (4/4 iteraciones) |

No se han publicado resultados de benchmarks generalistas (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de tool calling corresponden a una ejecucion preliminar sin el prompt de esquema, por lo que no reflejan el rendimiento actual del adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 31B en 4 bits requiere del orden de 16-20 GB de VRAM, segun cuantizacion y overhead.
- GPU recomendadas: en la evaluacion preliminar se uso Kaggle T4 x2 (dos T4 de 16 GB). Para el modelo base de 31B se recomiendan GPU con al menos 24 GB (por ejemplo A10G, L4 o RTX 4090) en cuantizacion 4 bits, o A100/H100 para precision completa.
- Cabe en consumer GPU: si, en cuantizacion 4 bits en GPU consumer con 24 GB o en configuraciones multi-GPU como T4 x2.
- Opciones de despliegue: PEFT con el modelo base `google/gemma-4-31B-it`; el autor indica pasar `use_kernels=False` al cargar el modelo base y acotar `PeftConfig.target_modules` a las proyecciones de `language_model.layers` (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicCounsel-Gemma4-31B-LoRA | 31B (base) + LoRA | No disponible | 75,0% en IndicCounsel-Bench-250 (40 items, 4 bits) | Apache 2.0 | Hugging Face, peft |
| google/gemma-4-31B-it (base) | 31B | No disponible | 0/25 en `exact_cutoff_lookup` offline | Segun licencia de Gemma | Hugging Face |
| IndicCounsel-Gemma4-31B-SFT | 31B (base) | No disponible | 73,96% win rate AutoScientist (4/4 iteraciones) | Apache 2.0 | Solo metadatos de config/tokenizer, no ejecutable |

No se dispone de datos de modelos alternativos de la misma categoria (asesoria de admisiones en India) ni de comparativas con modelos generalistas de 31B en benchmarks estandar.

## Limitaciones y advertencias

- El adaptador esta especializado en un dominio muy concreto (admisiones universitarias en India); su rendimiento fuera de ese dominio no esta documentado.
- La puntuacion de `tool_calling_accuracy` fue 0/10 en la ejecucion preliminar, registrada antes de anadir el prompt de esquema `SEATSATHI_TOOL_SYS`; el rendimiento actual de tool calling no esta verificado.
- La evaluacion preliminar se realizo con 40 items (no los 250 completos del benchmark) y en 4 bits, por lo que los resultados pueden variar con otros formatos de cuantizacion y en el conjunto completo.
- La model card menciona etiquetas think en el contexto de razonamiento, pero no se detalla su comportamiento en produccion.
- El repo `IndicCounsel-Gemma4-31B-SFT` contiene solo metadatos de config/tokenizer; para inferencia debe usarse el adaptador LoRA.
- El modelo base `google/gemma-4-31B-it` tiene su propia licencia (Gemma), que debe respetarse ademas de la licencia Apache 2.0 declarada para el adaptador.
- Riesgo de alucinacion: el modelo esta disenado para rechazar cuando no dispone de rangos verificados, pero no hay evaluacion exhaustiva de fidelidad fuera de los items del benchmark.
- Requiere configuracion especifica de carga (`use_kernels=False`, `target_modules` acotados) para funcionar en entornos 4 bits.
- Los datos de benchmark son escasos y preliminares; no hay resultados en benchmarks generalistas que permitan comparar con modelos de 31B de referencia.
- Sesgos conocidos: no se documentan sesgos especificos, pero el modelo hereda los del base y los del corpus de dominio (normativa KEA/JoSAA/MCC).

## Enlaces

- Hugging Face: https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-LoRA
- Repositorio GitHub: https://github.com/shreeyadav06/IndicCounsel-LLM
- Aplicacion en vivo SeatSathi: https://seat-sathi.vercel.app/
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Dataset IndicCounsel-Data: https://huggingface.co/shreeyadav06/IndicCounsel-Data
- Modelo SFT (metadatos): https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-SFT
