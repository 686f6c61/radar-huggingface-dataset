# shreeyadav06/IndicCounsel-Gemma4-31B-SFT

## Resumen

IndicCounsel-Gemma4-31B-SFT es un ajuste fino por supervisión completa (SFT) del modelo base `google/gemma-4-31B-it`, desarrollado por Shree Yadav en el contexto del reto HackCulture x Adaption Labs. Está especializado en orientación sobre admisiones universitarias en India: cálculo de cortes (cutoffs), interpretación de reservas por categoría, normativa de organismos como KEA (Karnataka Examinations Authority), JoSAA y MCC, y consulta de plazas por rango de mérito en exámenes como KCET, COMEDK, JEE y NEET-UG.

El modelo resuelve un problema muy concreto: los asistentes generalistas alucinan cifras de cortes y confunden categorías de reserva, lo que en este dominio tiene consecuencias prácticas graves para el estudiante. La propuesta es un modelo que o bien cita cortes oficiales verificados extraídos de 37 PDFs gubernamentales y de los ficheros `collegeData.json` (267 colleges KCET) y `comedkData.json` (161 colleges COMEDK), o bien rechaza responder y emite una llamada estructurada a herramienta en formato `<tool_call>` compatible con la aplicación SeatSathi.

Se distribuye con licencia Apache 2.0, soporta ocho idiomas (inglés, hindi, canarés, tamil, telugu, marathi, bengalí y malabar, además de hinglish), y se publica junto a un adaptador LoRA hermano (`IndicCounsel-Gemma4-31B-LoRA`) y un corpus de datos de entrenamiento y evaluación (`IndicCounsel-Data`). El modelo tiene un uso muy limitado en descargas (13 en el momento de la consulta), por lo que debe tratarse como un artefacto de investigación más que como un servicio en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de `google/gemma-4-31B-it`, multimodal texto/visión según la model card base) |
| Parametros totales | 31B (según el nombre del modelo base; no se detalla en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican presumiblemente en safetensors; no se confirman GGUF ni otras variantes) |
| Idiomas soportados | en, hi, kn, ta, te, mr, bn, ml (más hinglish según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | no disponible (no se especifica en la información proporcionada) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y se somete a un ajuste fino completo (Full SFT) durante 2 épocas, con `lr=3e-6` y `batch_size=8`. El conjunto de entrenamiento principal es `v3_indic_counsel_sft_1500.jsonl` (1.500 filas curadas), combinado con 12.000 filas de dominio y 10.000 de propósito general. El adaptador LoRA hermano usa `r=16, alpha=32`, `all-linear` y 2 épocas sobre `v5_apex_1500_sft.jsonl` (1.500 filas, media de 236,5 palabras por ejemplo), con remapeo de claves tensoriales a `model.language_model.layers.*` para compatibilidad con el VLM base.

El pipeline declara el uso de Adaption Labs AutoScientist y Adaptive Data. El SFT reporta una win rate del 73,96 % en 4 iteraciones del evaluador automático; el LoRA reporta 71,04 % en 5 iteraciones y una mejora del +87 % en calidad de completado. El corpus de datos incluye además 12.000 pares de preferencia para DPO (`v3_dpo_12k_seat_sathi.jsonl`), 3.000 filas multilingües para voz y OCR de scorecards, 2.500 filas con trazas de razonamiento explícitas y 26.346 filas limpias de counseling multilingüe. La innovación técnica más destacable no es arquitectónica sino de política: el "Zero-Hallucination Cutoff Policy", que obliga al modelo a citar cortes oficiales verificados o a rechazar la respuesta emitiendo una llamada a herramienta estructurada.

## Capacidades

- Generación de texto y razonamiento especializado en admisiones universitarias indias (KCET, COMEDK, JEE JoSAA, NEET-UG).
- Consulta y cita de cortes oficiales por año y ronda, con política explícita de rechazo cuando el dato no está verificado.
- Tool calling / function calling: emite JSON estructurado en etiquetas `tool_call` compatible con `toolsDeclaration` de SeatSathi.
- Distinción estricta de categorías de reserva: GM, 2AG, 2AK, 2AR, 3BG, SCG, STG, SNQ, KKR/HKR (Artículo 371J).
- Manejo de normativa KEA (Choice 1–4), JoSAA (Float/Slide/Freeze) y la descalificación por cuota estatal en la ronda 3 de MCC.
- Capacidades multilingües en ocho idiomas, preservando términos legales oficiales de KEA en su forma original.
- Soporte declarado para voz de baja latencia y OCR de scorecards (según el conjunto `v3_voice_9lang_3000.jsonl`).
- Trazas de razonamiento paso a paso para aritmética de mérito y verificación de normativa.

## Casos de uso

- Orientación de admisiones en Karnataka (KCET): un estudiante introduce su rango de mérito y categoría de reserva y el modelo devuelve los colleges compatibles citando el corte oficial del año y ronda correspondientes, o bien rechaza si el dato no está en su base verificada.
- Asistencia para COMEDK: consulta de plazas por college y rama con segregación exacta de categorías (GM, 2AG, 3BG, SCG, etc.), útil para comparar opciones antes del cierre de elecciones.
- Soporte JoSAA para JEE: interpretación de las opciones Float/Slide/Freeze y recomendación de estrategia de elección según el rango del candidato.
- Atención al cliente automatizada en la aplicación SeatSathi: conversaciones multi-turno en hinglish o en cualquiera de los ocho idiomas soportados, con derivación a herramienta cuando se requiere un dato que el modelo no tiene verificado.
- Verificación de normativa y detección de trampas: el modelo identifica cuándo una consulta cae en una zona de riesgo (por ejemplo, la descalificación por cuota estatal en la ronda 3 de MCC) y lo advierte explícitamente.
- Procesamiento de scorecards: extracción de datos de documentos de resultados mediante OCR y respuesta estructurada con el rango de mérito y la categoría detectados.
- Generación de informes comparativos para orientadores educativos: dado un conjunto de rangos y categorías, el modelo produce comparativas de colleges con cortes citados y trazabilidad de la fuente.

## Benchmarks y rendimiento

| Benchmark | Modelo | Resultado |
|---|---|---|
| IndicCounsel-Bench-250 (25 ítems de corte exacto) | `gemma-4-31b-it` base | 0/25 (0,0 %) |
| IndicCounsel-Bench-250 (25 ítems de corte exacto) | `IndicCounsel-Gemma4-31B-SFT` | no disponible en la información proporcionada |
| AutoScientist win rate (SFT) | `IndicCounsel-Gemma4-31B-SFT` | 73,96 % (4/4 iteraciones) |
| AutoScientist win rate (LoRA) | `IndicCounsel-Gemma4-31B-LoRA` | 71,04 % (5/5 iteraciones) |
| Mejora de calidad de completado (LoRA) | `IndicCounsel-Gemma4-31B-LoRA` | +87 % |
| Adaption score (DPO) | `v3_dpo_12k_seat_sathi` | 8,2/10 (+17,1 %, 4.800 trampas detectadas) |

No se han publicado resultados completos del modelo SFT sobre el benchmark IndicCounsel-250 en la información disponible; solo se documenta el 0/25 del modelo base en el subconjunto de 25 ítems de corte exacto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Para un modelo de 31B en precisión completa (bf16) se requieren aproximadamente 62 GB de VRAM; en cuantización de 8 bits, unos 31 GB; en 4 bits, unos 16-18 GB. Estas cifras son estimaciones por tamaño y no están confirmadas por el autor.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 o RTX 3090 con cuantización de 4 bits, siempre que se disponga de una build GGUF o AWQ; el autor no publica dichas variantes en la información disponible.
- Opciones de despliegue: no se documentan en la model card. El script de evaluación asume un endpoint compatible con la API de OpenAI (`/v1`), por lo que vLLM o TGI serían opciones naturales, pero no están confirmadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndicCounsel-Gemma4-31B-SFT | 31B | no disponible | Admisiones India (KCET, COMEDK, JoSAA, NEET) | Apache 2.0 | Hugging Face (13 descargas) |
| `google/gemma-4-31B-it` | 31B | no disponible | Generalista, multimodal | Gemma Terms | Hugging Face |
| `IndicCounsel-Gemma4-31B-LoRA` | 31B + LoRA r=16 | no disponible | Admisiones India, adaptador ligero | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos especializados en admisiones indias con los que comparar directamente. La comparación más relevante es frente al modelo base, que obtiene 0/25 en el subconjunto de cortes exactos frente a la especialización declarada del ajuste.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo está entrenado para admisiones universitarias indias; su rendimiento fuera de ese ámbito no está evaluado y probablemente sea inferior al del modelo base.
- Riesgo de alucinación mitigado pero no eliminado: la política de rechazo depende de que la base de cortes verificados esté actualizada; cortes de años o rondas no cubiertos pueden provocar rechazos o, en el peor caso, respuestas incorrectas.
- Cobertura geográfica limitada: la base de datos principal cubre Karnataka (KCET, COMEDK) y los exámenes nacionales (JEE, NEET); no cubre otros estados ni organismos.
- Idiomas: aunque se declaran ocho idiomas, la calidad relativa por idioma no está cuantificada; el hinglish se menciona en la model card pero no aparece en la lista de tags de idioma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base `gemma-4-31B-it` está sujeto a los Gemma Terms of Use, que imponen restricciones adicionales (uso prohibido, obligaciones de atribución) que prevalecen sobre la licencia del ajuste.
- Artefacto de investigación: 13 descargas y 0 likes en el momento de la consulta; no hay evidencia de despliegue en producción más allá de la demo SeatSathi.
- No se documentan sesgos específicos, pero al operar sobre categorías de reserva y cuotas sociales existe riesgo de sesgo en las recomendaciones si los datos de entrenamiento no están balanceados.
- Los resultados de benchmarks publicados son parciales: no hay comparación completa del SFT frente al modelo base en los 250 ítems del IndicCounsel-Bench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-SFT
- Adaptador LoRA hermano: https://huggingface.co/shreeyadav06/IndicCounsel-Gemma4-31B-LoRA
- Dataset IndicCounsel-Data: https://huggingface.co/shreeyadav06/IndicCounsel-Data
- Repositorio fuente: https://github.com/shreeyadav06/IndicCounsel-LLM
- Aplicación SeatSathi: https://seat-sathi.vercel.app/
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Adaption Labs: https://adaptionlabs.ai/ (referenciado en la model card como proveedor del pipeline AutoScientist)
