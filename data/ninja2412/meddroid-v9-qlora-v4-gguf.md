# NINJA2412/meddroid-v9-qlora-v4-GGUF

## Resumen

MedDroid-v9 QLoRA v4 (GGUF, Q4_K_M) es un ajuste fino continuado mediante QLoRA sobre CryptoGod97/meddroid-v9-lora, un adaptador LoRA de MedGemma 4B, publicado por el usuario NINJA2412 en formato GGUF listo para inferencia con llama.cpp. El modelo resuelve la tarea de razonamiento sobre casos clínicos complejos del hackathon MedDroid-v9: producir un diagnóstico diferencial estructurado y rankeado con códigos ICD-10, hechos citados del caso, preguntas de seguimiento, pruebas solicitadas y señales de alarma (red flags).

Es relevante ahora porque demuestra el patrón de trabajo actual en IA médica open source: adaptadores LoRA pequeños sobre modelos base de dominio (MedGemma 4B), cuantización a Q4_K_M para despliegue en GPU de consumo o T4, y evaluación con un arnés reproducible (meddroid_eval.py) en 80 casos del conjunto de test de MedCaseReasoning. El salto observable respecto a la versión v3 está en la consistencia del formato (1 salida malformada de 80 frente a 35 en la línea meddroid-v9) y en la recuperación de red flags útiles (27 de 80 casos), no en la precisión diagnóstica, donde las diferencias no son estadísticamente significativas. Su licencia Health AI Developer Foundations (HAI-DEF) restringe los usos a investigación y educación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de MedGemma 4B); ajuste LoRA/QLoRA en 4 bits |
| Parametros totales | 4B (modelo base MedGemma 4B; recuento de parámetros no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens (n_ctx usado en evaluación); entrenamiento con max sequence length de 4.096 |
| Tipos de cuantizacion | Q4_K_M (único archivo publicado) |
| Idiomas soportados | Inglés (en) |
| Licencia | other / health-ai-developer-foundations (HAI-DEF) |
| Formato de pesos | GGUF (meddroid-v9-qlora_v4.Q4_K_M.gguf, 2.489.893.920 bytes) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino continuado con QLoRA usando Unsloth sobre el adaptador CryptoGod97/meddroid-v9-lora (medgemma-4b-it), entrenado en 4 bits con learning rate 1e-4 y longitud máxima de secuencia 4.096. Tras el entrenamiento se fusionó y exportó a Q4_K_M con `save_pretrained_gguf` de Unsloth (cuantizador de llama.cpp). El entrenamiento se ejecutó en una única Google Colab L4. El proyector de visión del modelo base no se incluyó: el modelo es solo texto.

Los datos provienen exclusivamente del split de entrenamiento de MedCaseReasoning (licencia MIT). Los objetivos de diagnóstico diferencial se anclaron en el diagnóstico final de cada caso y se mapearon a ICD-10-CM (305 objetivos), repitiendo dos veces los diferenciales de 4-5 entradas. Las respuestas a preguntas y pruebas son salidas del propio meddroid-v9 sobre casos de entrenamiento, filtradas por un filtro estricto de formato. Los red flags son hallazgos urgentes extraídos del caso (hasta 3), excluyendo nombres de diagnóstico sin más y hallazgos normales o de historia. La reproducibilidad es limitada: dos reentrenamientos completos conservaron el arreglo de formato (2 salidas con problemas) pero no los red flags (12 de 80 con semilla 42 y 1 de 80 con semilla 43, frente a 27 del archivo publicado); una receta alternativa con objetivos de red flag triplicados tampoco alcanzó el umbral en dos semillas.

## Capacidades

- Generación de texto conversacional orientada a razonamiento clínico y diagnóstico diferencial estructurado.
- Salida en formato específico: diferencial rankeado con códigos ICD-10, hechos citados del caso, preguntas de seguimiento, pruebas solicitadas y red flags.
- Devolución explícita de señales de alarma urgentes cuando el caso las contiene (de forma inconsistente; ver limitaciones).
- Razonamiento de un solo turno con casos clínicos extensos dentro de una ventana de 8.192 tokens.
- Solo texto en inglés; no hay visión, audio ni soporte multimodal en el paquete GGUF.
- No se documenta soporte de tool calling, function calling ni uso agéntico en la model card.
- No se menciona modo de pensamiento ni etiquetas think en la model card.

## Casos de uso

- Investigación académica sobre razonamiento clínico: construir baselines reproducibles sobre MedCaseReasoning usando el arnés del organizador (meddroid_eval.py) en GPU T4 o equivalentes.
- Evaluación y comparación de adaptadores LoRA en el dominio médico: el modelo sirve como referencia para medir el efecto de receta, datos y cuantización sobre formato y cobertura de red flags.
- Desarrollo de prototipos educativos de diagnóstico diferencial: generar borradores estructurados con ICD-10 y preguntas de seguimiento que un estudiante o clínico revisa manualmente.
- Extracción de hechos citados y formulación de preguntas de seguimiento: el modelo devuelve citas de hechos del caso y pruebas propuestas, útil para prototipos de asistencia a la documentación clínica en investigación.
- Benchmarking de cuantización en entornos con recursos limitados: 2,49 GB de pesos Q4_K_M permiten ejecutar inferencia en una T4 o en GPU de consumo y medir latencia y throughput con llama.cpp.
- Generación sintética de datos de entrenamiento con filtro de formato estricto: el formato consistente (1 salida malformada de 80) permite usarlo para producir borradores de diferenciales que luego se filtran por reglas.
- Validación de pipelines de despliegue GGUF: integrar el modelo en servicios de texto con endpoints compatibles y verificar el comportamiento con top_k 40, top_p 0,95 y temperatura 0,2.

## Benchmarks y rendimiento

Evaluación con el arnés del organizador (meddroid_eval.py) mediante llama.cpp en una Kaggle T4, con temperatura 0,2, top_k 40, top_p 0,95, n_ctx 8.192 y sin system prompt, sobre 80 casos de test de MedCaseReasoning (semilla 42, sin solapamiento con entrenamiento ni validación).

| Medida (80 casos) | meddroid-v9 | v3 (anterior) | v4 (este modelo) |
|---|---|---|---|
| Salidas con problemas de formato | 35 | 1 | 1 |
| Diagnóstico correcto en 1.ª posición | 14 | 16 | 19 |
| Diagnóstico correcto en top 3 | 27 | 27 | 30 |
| Diagnóstico correcto en top 5 | 29 | 28 | 30 |
| Casos con red flags útiles | 21 | 10 | 27 |
| Segundos por caso (T4) | 25,4 | 10,9 | 9,7 |

Notas de la evaluación: frente a v3, v4 gana 5 casos y pierde 2 en top 1, y gana 4 y pierde 2 en top 5; las diferencias de precisión no son estadísticamente significativas con 80 casos. El único problema de formato restante es un código ICD-10 mal formado (`I.63`). Con un recuento más estricto (red flag citado del caso y nombrando un hallazgo urgente de la lista del autor, que también construyó los objetivos de entrenamiento), los casos son 3 para meddroid-v9, 7 para v3 y 12 para v4. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q4_K_M ocupan 2,49 GB; el total con caché KV para 8.192 tokens en un modelo de 4B requiere aproximadamente 3,5-5 GB en llama.cpp, aunque el valor exacto no está documentado en la model card.
- GPU recomendadas: funciona en Kaggle T4 (rendimiento medido: 9,7 s por caso con 8.192 de contexto). GPU inferiores a ~6 GB de VRAM no tienen garantía documentada.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM (p. ej., gama media con 8 GB) para Q4_K_M y contexto reducido; el throughput en esas tarjetas no está documentado.
- Opciones de despliegue: llama.cpp (comando `llama-cli` documentado con `--temp 0.2 --top-k 40 --top-p 0.95 -c 8192`); el tag `endpoints_compatible` indica compatibilidad con endpoints de Hugging Face. No se documenta vLLM, TGI ni Ollama.
- Latencia y throughput estimados: 9,7 s por caso en T4 con 80 casos de evaluación; throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea (80 casos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 QLoRA v4 (este) | 4B (base MedGemma 4B) | 8.192 (usado en eval) | Top 1: 19/80; top 5: 30/80; red flags útiles: 27/80 | HAI-DEF (other) | GGUF en HF |
| meddroid-v9 (base del adaptador) | 4B | No disponible | Top 1: 14/80; top 5: 29/80; red flags útiles: 21/80; 35 formatos malos | No disponible en esta ficha | Adaptador en HF |
| MedDroid-v9 QLoRA v3 | 4B | No disponible | Top 1: 16/80; top 5: 28/80; red flags útiles: 10/80 | No disponible en esta ficha | No disponible |
| MedGemma 4B IT (modelo base) | 4B | No disponible | No evaluado en esta ficha | HAI-DEF | Disponible en HF |

No se dispone de comparativas contra otros modelos médicos de tamaño similar (p. ej., modelos de 7B o 8B) en la información proporcionada.

## Limitaciones y advertencias

- No es un dispositivo médico: usos educativos y de investigación únicamente; no debe emplearse para diagnóstico, tratamiento ni triaje. Las salidas pueden ser erróneas.
- Precisión diagnóstica limitada: acierta en top 5 en 30 de 80 casos; falla la mayoría de diagnósticos en informes de caso publicados difíciles.
- Códigos ICD-10: pueden ser incorrectos incluso cuando el nombre del diagnóstico es correcto (se observó `I.63` mal formado).
- Red flags incompletos: 53 de 80 respuestas no contienen ningún red flag útil; una lista vacía no implica que el caso sea seguro.
- Reproducibilidad frágil: dos reentrenamientos conservaron el arreglo de formato pero no los red flags (12 y 1 de 80 frente a 27 del archivo publicado); hay que revalidar los red flags tras cualquier reentrenamiento.
- Solo inglés y solo texto: sin multimodalidad (el proyector de visión del base no se incluye) y sin datos de otros idiomas.
- Evaluación restringida: solo sobre informes de caso en inglés con los prompts del organizador; el comportamiento fuera de ese formato no está caracterizado.
- Licencia HAI-DEF con política de uso prohibido: restringe usos comerciales y clínicos; verificar los términos antes de cualquier despliegue. No está afiliado ni respaldado por Google.
- Sesgos: no documentados en la model card; el dataset de entrenamiento (MedCaseReasoning) introduce su propio sesgo de selección de casos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NINJA2412/meddroid-v9-qlora-v4-GGUF
- Adaptador base: https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Modelo base original: google/medgemma-4b-it (referencia en la model card, sin URL explícita)
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset de entrenamiento: MedCaseReasoning (split train, licencia MIT; sin URL explícita en la información disponible)
