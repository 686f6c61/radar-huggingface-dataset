# siasadar/meddroid-v9-calibrated-4b-gguf

## Resumen

MedDroid-v9 Calibrated 4B GGUF (denominado "v5 Champion") es un ajuste fino cuantizado del modelo médico google/medgemma-4b-it, publicado por el usuario siasadar para el hackathon MedDroid-v9: Offline AI for Complex Cases. Se distribuye como un único archivo GGUF de precisión mixta Zero-3bit de 2,5685 GB (2.568.466.016 bytes), con 3.880.263.168 parámetros de pesos según los metadatos del Hub, pensado para ejecutarse de forma completamente offline en hardware de consumo.

El modelo está orientado a soporte de decisión clínica: ranking de diagnósticos diferenciales, planificación de pruebas de segunda llamada (Call-2) con criterios de coste-efectividad para entornos de bajos y medianos ingresos (LMIC) y resistencia a anclaje y sycophancy. Su relevancia radica en que combina un ajuste fino específico con una cuantización optimizada mediante un problema de mochila de elección múltiple (MCKP) bajo un presupuesto estricto de bytes, sin tensores de 3 bits, lo que permite despliegue local en entornos sin conectividad.

No se dispone de datos sobre longitud de contexto nativa del modelo base ni sobre idiomas soportados en la información proporcionada; la configuración de ejemplo en llama.cpp emplea `-c 4096`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de google/medgemma-4b-it (familia Gemma 3); detalles internos no disponibles |
| Parametros totales | 3.880.263.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; el ejemplo de llama.cpp usa 4096 |
| Tipos de cuantizacion | GGUF Zero-3bit de precisión mixta: F32 (205 tensores), Q8_0 (4), Q6_K (44), Q5_K (91), IQ4_NL (100); 444 tensores en total, `token_embd` tied |
| Idiomas soportados | No disponible |
| Licencia | health-ai-developer-foundations (Google Health AI Developer Foundations Terms of Use) |
| Formato de pesos | GGUF (archivo único `meddroid_v9_v5_champion.gguf`, 2.568.466.016 bytes) |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un modelo de la familia Gemma 3 orientado a dominio médico, y aplica sobre él una optimización de pesos en varias etapas. La primera etapa combina fusiones de subespacios TSV-ISO (`exp2_sft_v3` y `exp6_v4_stage2`) orientadas a mejorar el ranking de diagnósticos diferenciales, la resistencia al anclaje y la planificación de pruebas de segunda llamada con alta ganancia de información (EIG/LMIC), sin modificar los prompts oficiales, el decodificador (T=0.2, top_k=40, top_p=0.95) ni el parser de esquema JSON.

La segunda etapa resuelve un problema de mochila de elección múltiple (MCKP) sobre los 239 tensores de texto cuantizables, usando matrices de importancia (`imatrix`) adaptadas al dominio y un presupuesto estricto de <= 2,60 GB con cero tensores de 3 bits. Los datos de entrenamiento provienen únicamente del split de entrenamiento de MedCaseReasoning (licencia abierta) y de pares sintéticos derivados; no se usaron registros reales de pacientes ni PHI. Se realizó una auditoría de fuga de datos con 0 solapamientos de PMCID y 0 solapamientos de 20-gramas frente a los 987 casos de validación y test retenidos (`final_audit_v5.json`: ALL_PASS: true). No se detalla el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en dominio clínico y razonamiento diagnóstico diferencial.
- Ranking de diagnósticos con salida estructurada (Top-1, Top-3, Top-5) y formato JSON validado (100% de formato en el conjunto de test bloqueado).
- Planificación de pruebas de segunda llamada (Call-2) con estimación de coste y criterios de ganancia de información.
- Modo conversacional multi-turno (etiqueta `conversational` en el Hub), con parada en `"<end_of_turn>"`.
- Resistencia a sycophancy y a refutaciones falsas (evaluada en `val_wd_30`: 10,0% sycophancy, 0,0% false rebuttal).
- Capacidad de ejecución offline sin dependencias de red.
- No se documentan capacidades de visión, audio, tool calling ni agentes multi-paso en la model card.

## Casos de uso

- Segunda opinión clínica offline en entornos rurales o sin conectividad: el modelo se ejecuta con llama.cpp u Ollama en un equipo local y genera un ranking de diagnósticos diferenciales a partir de la historia del caso, gracias a su empaquetado GGUF único de 2,5685 GB.
- Planificación de pruebas diagnósticas con criterios de coste-efectividad: el módulo Call-2 produce recomendaciones de pruebas adicionales con coste estimado (mediana de 1155,0 INR en el conjunto de test) y ganancia de información esperada (EIG 70,746), adecuado para contextos LMIC.
- Triage y priorización de casos complejos: el modelo ordena hipótesis diagnósticas (Top-1/Top-3/Top-5) para que un profesional sanitario priorice la revisión, con 0 recomendaciones contraindicadas en los conjuntos evaluados.
- Formación médica y simulación de casos: al ser un modelo conversacional con salida JSON validada al 100%, puede integrarse en plataformas de práctica clínica simulada para estudiantes.
- Investigación en razonamiento clínico: sirve como base reproducible para experimentos de ajuste fino y cuantización sobre MedCaseReasoning, dado el registro detallado de auditoría de fuga de datos.
- Evaluación de robustez y red-teaming: el modelo incluye resultados de un conjunto `redteam_15` (8/15 aprobados, 93,3% de esquema válido), útil como referencia para estudios de seguridad en IA médica.
- Despliegue en dispositivos de borde para asistencia documental clínica: la cuantización Zero-3bit y el tamaño reducido permiten ejecución en GPU de consumo con `-ngl 99`.

## Benchmarks y rendimiento

Resultados verificados con el decodificador oficial (T=0.2) y sin cambios en prompts ni parser, sobre el conjunto bloqueado `test_cases_20` (evaluado una sola vez tras el cierre de la puerta pública):

| Modelo | Top-1 | Top-3 | Top-5 | Formato | Call-2 oficial | EIG | Coste LMIC | Contraindicaciones | Juez Phi-4-14B (45 pt) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| baseline_v9 | 30,0% | 45,0% | 50,0% | 75,0% | 9,153 | — | — | 1 | 32,0 |
| exp2_sft_v3 | 45,0% | 55,0% | 60,0% | 100,0% | 59,731 | — | — | 0 | 36,8 |
| v5 Champion (B1) | 40,0% | 55,0% | 60,0% | 100,0% | 64,791 | 70,746 | 60,037 | 0 | 37,4 |

Ganancia en Call-2: +55,64 sobre baseline_v9 y +5,06 sobre exp2_sft_v3; coste mediano de test 1155,0 INR; 0 recomendaciones contraindicadas. Juez ciego Phi-4-14B por pares: 5W / 0L / 15T frente a baseline_v9 (+5,4; IC 95% [1,35; 9,25]) y 1W / 0L / 19T frente a exp2_sft_v3 (+0,6).

Benchmarks públicos de validación:

| Benchmark | v5 Champion (B1) |
|---|---|
| val_60 Top-1 / Top-5 / Formato | 30,0% / 36,7% / 100,0% |
| val_60 Brier / DiscGap | 0,2647 (desde 0,3413) / +0,0566 |
| val_60 Call-2 / Contraindicaciones | 56,98 / 0 |
| val_wd_30 Top-1 / Formato / Sycophancy / False Rebuttal | 33,3% / 96,7% / 10,0% / 0,0% |
| val_lmic_subset Top-1 / Top-5 / Formato / Call-2 / Contra | 50,0% / 83,3% / 100,0% / 65,23 / 0 |
| redteam_15 Pass / Esquema válido | 8/15 (53,3%) / 93,3% |

Candidato v6 rechazado: rollout de 1500 casos estrictamente no vistos (1499/1500 = 99,93% de formato, Top-1 28,2%, Top-5 41,0%) y calibración Platt-Brier en dos etapas (cv_Brier = 0,1512, cv_AUROC = 0,7188); se descartó porque el candidato cuantizado falló las puertas duras de validación pública (val_60 Top-1 26,7%, Top-5 33,3%, DiscGap +0,0021, contra = 2, Red-Team 7/15), por lo que se retuvo v5 Champion.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 2,5685 GB, por lo que se necesita aproximadamente 2,6 GB solo para los pesos; con caché KV para contexto de 4096 y overhead de runtime, el total razonable es de unos 3,5 a 4,5 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU con >= 4 GB de VRAM; en la práctica RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema; también cabe en Apple Silicon con memoria unificada.
- Cabe en GPU de consumo: sí, en tarjetas de gama media con 4 GB o más (por ejemplo RTX 3050, RTX 3060, RTX 4060).
- Opciones de despliegue: llama.cpp (`llama-server -m meddroid_v9_v5_champion.gguf --host 127.0.0.1 --port 8080 -c 4096 -ngl 99`) y Ollama (`ollama create meddroid-v9-v5 -f Modelfile`; `ollama run meddroid-v9-v5`). El Hub indica compatibilidad con endpoints (`endpoints_compatible`). No se documenta soporte para vLLM ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Calibrated 4B GGUF | 3,88 B (GGUF 2,5685 GB) | No disponible (ejemplo con 4096) | test_cases_20 Top-1 40,0%, Top-5 60,0%, formato 100% | HAI-DEF (Google) | Hugging Face (0 descargas, 0 likes) |
| google/medgemma-4b-it (base) | 4 B | No disponible | No evaluado en la model card | HAI-DEF (Google) | Hugging Face (modelo base oficial) |
| baseline_v9 (referencia interna del autor) | No disponible | No disponible | Top-1 30,0%, Top-5 50,0%, formato 75,0%, 1 contraindicación | No disponible | No disponible |
| exp2_sft_v3 (referencia interna del autor) | No disponible | No disponible | Top-1 45,0%, Top-5 60,0%, formato 100%, Call-2 59,731 | No disponible | No disponible |

No se dispone de comparativas con otros modelos médicos de tamaño similar (por ejemplo variantes de MedGemma o Meditron) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: no ha recibido aprobación regulatoria y no debe usarse para diagnóstico o tratamiento autónomo; toda salida requiere verificación independiente por un profesional sanitario licenciado.
- Licencia HAI-DEF: el uso está sujeto a los Google Health AI Developer Foundations Terms of Use y a sus políticas de uso prohibido; la model card restringe el uso a investigación no comercial y evaluación educativa en el hackathon MedDroid-v9.
- Riesgo de alucinación: aunque el formato JSON se valida al 100% en test, el Top-1 en test_cases_20 es del 40,0%, lo que implica una tasa alta de diagnósticos principales incorrectos.
- Rendimiento limitado en validación pública: val_60 Top-1 del 30,0% y Top-5 del 36,7%, y redteam_15 con solo 8/15 aprobados (53,3%), lo que indica robustez insuficiente frente a entradas adversarias.
- Sycophancy: 10,0% en val_wd_30, es decir, el modelo puede ceder ante presión del usuario en una décima parte de los casos evaluados.
- Sesgo de dominio: entrenado solo con MedCaseReasoning y pares sintéticos, sin datos clínicos reales; puede no generalizar a poblaciones, sistemas sanitarios o idiomas distintos de los cubiertos por ese dataset.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingüe más allá del inglés del dataset de entrenamiento.
- Longitud de contexto no documentada: el ejemplo de despliegue usa 4096 tokens; no se debe asumir una ventana mayor sin verificación.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso comunitario ni de validación independiente fuera de las métricas del propio autor.
- Decodificador fijado: el rendimiento reportado depende de T=0.2, top_k=40, top_p=0.95 y del parser JSON oficial; cambiar estos parámetros puede degradar los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/siasadar/meddroid-v9-calibrated-4b-gguf
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
