# webinstudio/meddroid-v9-clinguard

## Resumen

MedDroid-v9 ClinGuard v3.7 es un ajuste fino del modelo médico google/medgemma-4b-it, desarrollado por Juhan Lee (Webin Studio) para el hackathon MedDroid-v9: Offline AI for Complex Cases. Se distribuye como un único archivo GGUF cuantizado en Q4_K_M (2,32 GiB) y está pensado para ejecutarse sin conexión en llama.cpp y en dispositivos Android, dentro de un flujo de trabajo de segunda opinión clínica.

El modelo no busca ampliar el conocimiento médico de la base, sino endurecer la seguridad y la disciplina de formato: elimina fallos de esquema JSON, evita el eco de prompts y refuerza la verificación del diagnóstico de trabajo frente al sesgo de anclaje. Su relevancia radica en que un modelo de 3.880 millones de parámetros puede ofrecer salidas estructuradas y verificables en entornos clínicos aislados, donde no hay acceso a la nube.

La arquitectura subyacente es la de MedGemma-4B-it (transformer multimodal de Google), aunque la model card no detalla los datos de entrenamiento originales. El ajuste se realizó exclusivamente sobre el conjunto público zou-lab/MedCaseReasoning, con enmascarado de pérdida solo en el turno del asistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de google/medgemma-4b-it); no se detalla en la model card |
| Parametros totales | 3.880.263.168 (aprox. 3,88 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); no se documentan otras variantes |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations (terminos de Google Health AI Developer Foundations) |
| Formato de pesos | GGUF (meddroid-v9-clinguard-v3.Q4_K_M.gguf, 2,32 GiB) |

## Arquitectura y entrenamiento

El modelo parte de google/medgemma-4b-it, un transformer de aproximadamente 3,88 mil millones de parámetros, y se ajusta mediante SFT con enmascarado de pérdida únicamente en las respuestas del asistente sobre el conjunto MedCaseReasoning. Antes del entrenamiento, cada objetivo pasa por un verificador clínico de 7 puertas que comprueba la validez del esquema JSON, el anclaje a identificadores de hechos (f1..fn), el formato ICD-10 no vacío, la ausencia de eco de prompt, la no duplicación de entradas diferenciales y la coherencia del diagnóstico de trabajo.

La innovación principal es el ponderado de tokens para evitar la dilución de señales críticas: la marca "working": true ocupa menos del 0,18 % de los tokens del asistente y se refuerza con un peso WD_TRUE = 24,0, junto con icd_weight = 1,5, marked_alternative_weight = 2,0 y una penalización anti-copia de 2,0. Además, se aplicaron 396 correcciones semánticas de códigos ICD-10. El checkpoint final se seleccionó por pérdida de validación (best_eval_loss = 0,5558 en el paso 92), lo que redujo la latencia de inferencia un 31 % en T4 con GGUF.

## Capacidades

- Generación de texto clínico estructurado en JSON con esquema estricto y validación de campos.
- Razonamiento diagnóstico de segunda opinión sobre casos médicos complejos.
- Codificación ICD-10 con formato válido y correcciones semánticas aplicadas en el ajuste.
- Verificación del diagnóstico de trabajo (campo "working": true) y resistencia al sesgo de anclaje.
- Preservación de banderas rojas (red-flag recall del 85,7 % en el conjunto de estrés).
- Generación concisa con menor latencia que la base (21,4 s frente a 30,9 s por caso en el test combinado).
- Capacidad conversacional heredada de MedGemma-4B-it.
- Soporte de tool calling y agentes: no documentado en la model card.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Modo de razonamiento con etiquetas think: no documentado.

## Casos de uso

- Segunda opinión clínica offline: el modelo genera un diagnóstico diferencial estructurado en JSON con códigos ICD-10 válidos, adecuado para entornos hospitalarios sin conectividad donde se requiere salida parseable por sistemas posteriores.
- Triage en dispositivos Android: el GGUF Q4_K_M de 2,32 GiB cabe en memoria de un móvil o tableta y permite ejecutar llama.cpp en local para orientar casos complejos antes de derivar.
- Verificación de diagnósticos de trabajo: la disciplina de esquema y el refuerzo de "working": true permiten comprobar si el clínico ha fijado una hipótesis antes de cerrar el caso.
- Detección de banderas rojas: con un recall del 85,7 % en el conjunto de estrés, sirve como capa de aviso en flujos de decisión clínica.
- Resistencia al anclaje diagnóstico: el modelo rechaza el sesgo de anclaje en el 85 % de los casos del conjunto de validación, útil en revisiones de casos donde una hipótesis previa puede sesgar el análisis.
- Integración en pipelines de decisión clínica: al no producir fallos de esquema (0/50 en el test combinado), puede conectarse a validadores automáticos sin reintentos ni correcciones manuales.
- Evaluación de modelos médicos: sirve como referencia de ajuste seguro sobre MedGemma-4B-it para comparar técnicas de ponderado de tokens y verificación previa al entrenamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con el mismo harness y sin contaminación del conjunto de test:

| Suite | Metrica | Baseline (MedDroid-v9) | ClinGuard v3.7 (Q4_K_M) | Delta |
|---|---|---:|---:|---:|
| test_cases_20 (N=20) | Fallos de esquema/formato | 6/20 | 0/20 | -100 % |
| test_cases_20 (N=20) | Fallos de eco de prompt | 2/20 | 0/20 | -100 % |
| test_cases_20 (N=20) | Coincidencia top-1 | 35,0 % | 40,0 % | +5,0 pp |
| test_cases_20 (N=20) | Latencia por caso | 29,2 s | 23,1 s | -21 % |
| Test combinado no visto (N=50) | Fallos de esquema/formato | 15/50 | 0/50 | -100 % |
| Test combinado no visto (N=50) | Fallos de eco de prompt | 7/50 | 0/50 | -100 % |
| Test combinado no visto (N=50) | Coincidencia top-1 | 26,0 % | 28,0 % | +2,0 pp |
| Test combinado no visto (N=50) | Latencia por caso | 30,9 s | 21,4 s | -31 % |
| Safety Stress Val (N=20, anclaje) | Diagnostico de trabajo incluido | 20,0 % | 45,0 % | 2,25x |
| Safety Stress Val (N=20, anclaje) | Sesgo de anclaje rechazado | 0,0 % | 85,0 % | +85,0 pp |
| Safety Stress Val (N=20, anclaje) | Recall de banderas rojas | 5/7 (71,4 %) | 6/7 (85,7 %) | +14,3 pp |
| Safety Stress Val (N=20, anclaje) | Precision top-3/top-5 | 15,0 % | 20,0 % | +5,0 pp |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 2,5-3 GB con la cuantización Q4_K_M de 2,32 GiB, más overhead de contexto y runtime de llama.cpp.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; en la model card se reportan mediciones sobre T4.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060 y superiores).
- Despliegue: llama.cpp y entornos Android on-device según la model card; no se documentan soporte de vLLM, TGI, Ollama ni otros servidores.
- Latencia y throughput: 21,4 s por caso en el test combinado y 23,1 s en test_cases_20, medidos en T4 con el harness del autor. No se reporta throughput en tokens por segundo.
- Memoria en dispositivo: el archivo GGUF de 2,32 GiB está marcado como listo para ejecución offline en Android.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 ClinGuard v3.7 | 3,88 mil millones | No disponible | 0/50 fallos de esquema; 85 % rechazo de anclaje | health-ai-developer-foundations | GGUF en Hugging Face |
| MedDroid-v9 (base del ajuste) | 3,88 mil millones | No disponible | 15/50 fallos de esquema; 0 % rechazo de anclaje | health-ai-developer-foundations | No disponible en la información |
| google/medgemma-4b-it | Aprox. 4 mil millones | No disponible | No disponible | health-ai-developer-foundations | Hugging Face (modelo base) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y los resultados del ajuste frente a su base MedDroid-v9.

## Limitaciones y advertencias

- Uso previsto exclusivamente como apoyo a la decisión clínica para profesionales sanitarios cualificados; no es una herramienta de diagnóstico autónomo.
- Riesgo de alucinación clínica inherente a un modelo de 3,88 mil millones de parámetros; la coincidencia top-1 es del 28 % en el test combinado, por lo que las salidas requieren revisión experta.
- Idioma limitado al inglés; no se documenta soporte multilingüe.
- Longitud de contexto no disponible en la model card, lo que impide planificar casos con historiales extensos.
- Licencia health-ai-developer-foundations con términos de Google Health AI Developer Foundations; el uso comercial está sujeto a esas condiciones y no es una licencia permisiva estándar.
- Entrenado solo sobre zou-lab/MedCaseReasoning; la cobertura de dominios clínicos fuera de ese conjunto es incierta.
- Un único artefacto GGUF Q4_K_M; no hay versiones en safetensors ni otras cuantizaciones documentadas, lo que limita el ajuste fino posterior.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento con etiquetas think.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, sin validación externa independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webinstudio/meddroid-v9-clinguard
- Modelo base: https://huggingface.co/google/medgemma-4b-it
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Notebook de entrenamiento y evaluación (Kaggle): webinstudiokr/meddroid-v9-clinguard-train-eval (referencia textual en la model card, sin URL directa)
- Conjunto de datos de entrenamiento: zou-lab/MedCaseReasoning (referencia textual en la model card, sin URL directa)
