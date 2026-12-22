# NINJA2412/meddroid-v9-qlora-v4-GGUF

## Resumen

MedDroid-v9 QLoRA v4 (GGUF, Q4_K_M) es un ajuste fino mediante QLoRA de CryptoGod97/meddroid-v9-lora, a su vez derivado de MedGemma 4B (google/medgemma-4b-it), orientado a la tarea de casos complejos del hackathon MedDroid-v9. El modelo resuelve un problema muy concreto: generar un diagnostico diferencial estructurado con codigos ICD-10, hechos del caso citados, preguntas de seguimiento, pruebas recomendadas y signos de alarma (red flags), siguiendo el formato de salida exigido por el organizador del hackathon.

Es relevante ahora porque demuestra como un modelo de 4B parametros, cuantizado a Q4_K_M (2,5 GB), puede especializarse en razonamiento clinico estructurado y ejecutarse en una GPU consumer o en una T4 de Kaggle con unos 9,7 segundos por caso. La evaluacion sobre 80 casos de MedCaseReasoning muestra mejoras claras frente al modelo base en formato de salida (de 35 casos con problemas a 1) y en deteccion de red flags (de 21 a 27), aunque la precision diagnostica en top-1 sigue siendo limitada (19 de 80).

Es un modelo solo de texto en ingles, con licencia Health AI Developer Foundations (HAI-DEF) y uso restringido a investigacion y educacion, no apto para diagnostico, tratamiento o triaje reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma, base MedGemma 4B) |
| Parametros totales | 4B (segun la model card: "MedGemma 4B"); no se detalla el recuento exacto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (n_ctx usado en evaluacion); contexto nativo del base no disponible |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | Ingles (en) |
| Licencia | Health AI Developer Foundations (HAI-DEF), licencia "other" con politica de uso prohibido |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del archivo | 2.489.893.920 bytes (~2,5 GB) |
| Modelo base | CryptoGod97/meddroid-v9-lora (derivado de google/medgemma-4b-it) |
| Modalidad | Solo texto (el proyector de vision del base no se incluye) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Gemma, partiendo de MedGemma 4B y continuando el ajuste desde el adaptador LoRA meddroid-v9. El entrenamiento se realizo con QLoRA usando Unsloth, cargando el LoRA anterior en 4 bits, con learning rate 1e-4 y longitud maxima de secuencia de 4096 tokens. Posteriormente se fusiono el adaptador y se exporto a GGUF Q4_K_M mediante `save_pretrained_gguf` (cuantizador de llama.cpp). Todo el entrenamiento se ejecuto en una unica GPU Google Colab L4.

Los datos provienen exclusivamente del split de entrenamiento de MedCaseReasoning (licencia MIT). Los objetivos de diagnostico diferencial se anclaron en el diagnostico final de cada caso y se mapearon a ICD-10-CM (305 objetivos), con diferenciales de 4-5 entradas repetidos dos veces. Las respuestas a preguntas y pruebas son salidas del propio meddroid-v9 sobre casos de entrenamiento, conservadas solo si pasaban un filtro estricto de formato. Los red flags son hallazgos urgentes extraidos del caso (hasta 3), excluyendo nombres de diagnostico desnudos y hallazgos normales o solo de historial.

## Capacidades

- Generacion de texto en ingles con razonamiento clinico estructurado.
- Produccion de diagnostico diferencial rankeado con codigos ICD-10-CM.
- Cita de hechos del caso para respaldar cada hipotesis.
- Generacion de preguntas de seguimiento y pruebas recomendadas.
- Identificacion de signos de alarma (red flags) urgentes.
- Cumplimiento de un formato de salida estricto definido por el organizador del hackathon.
- Capacidad conversacional (tag `conversational`), con prompts de caso.
- Sin soporte de tool calling, agentes, vision ni audio documentado.
- Sin modo de razonamiento explicito (thinking mode) documentado.

## Casos de uso

- Apoyo a la educacion medica: el modelo genera un diferencial estructurado con codigos ICD-10 y hechos citados a partir de un caso escrito, util como material de estudio o para comparar con la resolucion de un estudiante, gracias a su formato consistente y a los 8192 tokens de contexto.
- Investigacion en razonamiento clinico: sirve como linea base reproducible para experimentos sobre diagnostico diferencial en ingles, con un harness de evaluacion publico (`meddroid_eval.py`) y metricas claras (top-1, top-3, top-5, red flags).
- Prototipado de asistentes de documentacion clinica: puede redactar secciones estructuradas de historia clinica (diferencial, pruebas sugeridas, preguntas al paciente) que un profesional revisa y edita, aprovechando su bajo coste de inferencia (9,7 s por caso en T4).
- Generacion de preguntas de seguimiento para entrevistas simuladas: el modelo propone preguntas y pruebas relevantes para un caso dado, util en simulaciones de OSCE o entrenamiento de residentes.
- Deteccion de red flags en textos de caso: con 27 de 80 casos con red flags utiles, puede usarse como filtro preliminar en pipelines de investigacion para senalar hallazgos urgentes que requieran revision humana.
- Benchmarking de modelos medicos pequenos: al ser un GGUF de 2,5 GB ejecutable en llama.cpp, permite comparar rapidamente variantes de cuantizacion y ajustes LoRA en entornos con recursos limitados (T4, L4, GPUs consumer).
- Evaluacion de tecnicas QLoRA: el modelo documenta un flujo completo (LoRA previo en 4 bits, fusion, exportacion a GGUF) replicable para otros dominios especializados.

## Benchmarks y rendimiento

Evaluacion con el harness del organizador (`meddroid_eval.py`) via llama.cpp en una Kaggle T4, con temperature 0.2, top_k 40, top_p 0.95, n_ctx 8192 y sin system prompt. 80 casos del test de MedCaseReasoning (seed 42), sin solapamiento con entrenamiento ni validacion.

| Medida (80 casos) | meddroid-v9 (base) | v3 (anterior) | v4 (este modelo) |
|---|---|---|---|
| Salidas con problemas de formato | 35 | 1 | 1 |
| Diagnostico correcto en posicion 1 | 14 | 16 | 19 |
| Diagnostico correcto en top 3 | 27 | 27 | 30 |
| Diagnostico correcto en top 5 | 29 | 28 | 30 |
| Casos con red flags utiles | 21 | 10 | 27 |
| Segundos por caso (T4) | 25,4 | 10,9 | 9,7 |

El autor indica que las diferencias de precision frente a v3 (gana 5 y pierde 2 en top-1; gana 4 y pierde 2 en top-5) no son estadisticamente significativas con 80 casos. Las mejoras claras frente al base son el formato (35 a 1) y los red flags (21 a 27). El unico problema de formato restante es un codigo ICD-10 mal formado (`I.63`).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para el archivo Q4_K_M, mas overhead de contexto (8192 tokens) y runtime; en torno a 4-5 GB en total es una estimacion razonable, aunque no esta publicada por el autor.
- GPU recomendadas: cualquier GPU con >= 6 GB de VRAM; el autor evaluo en Kaggle T4 (16 GB) y entreno en Colab L4 (24 GB). Tambien cabe en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna con 6 GB o mas.
- Opciones de despliegue: llama.cpp (comando documentado con `llama-cli`), Ollama (formato GGUF compatible), y servidores compatibles con endpoints GGUF; el tag `endpoints_compatible` sugiere compatibilidad con Inference Endpoints.
- Latencia y throughput estimados: 9,7 segundos por caso en una T4 con 8192 tokens de contexto y los ajustes de muestreo indicados (dato del autor). Throughput en tokens por segundo no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 QLoRA v4 (este) | 4B | 8192 (usado) | Diferencial clinico estructurado con ICD-10 | HAI-DEF (uso restringido) | GGUF en HF |
| google/medgemma-4b-it | 4B | no disponible | Modelo medico multimodal base | HAI-DEF | HF |
| CryptoGod97/meddroid-v9-lora | 4B (base) | no disponible | LoRA previo sobre MedGemma 4B | no disponible | HF |
| Modelos medicos de 7B-8B (p. ej. variantes de Llama/Mistral ajustadas) | 7-8B | variable | Razonamiento clinico general | variable | variable |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa de rendimiento. La ventaja diferencial de este modelo es su formato de salida especifico y su tamano reducido (2,5 GB en Q4_K_M).

## Limitaciones y advertencias

- Modelo de 4B parametros: falla la mayoria de diagnosticos en informes de casos dificiles publicados (acierta en top-5 en 30 de 80 casos).
- Los codigos ICD-10 pueden ser incorrectos aunque el nombre del diagnostico sea correcto.
- Evaluado unicamente en informes de casos en ingles y con los prompts del organizador; el rendimiento fuera de ese dominio es desconocido.
- Riesgo de alucinacion en hechos clinicos, pruebas y red flags; el propio autor advierte que las salidas pueden ser erroneas.
- Licencia HAI-DEF con politica de uso prohibido: no es un dispositivo medico y no debe usarse para diagnostico, tratamiento ni triaje reales. Uso solo educativo y de investigacion.
- No incluye el proyector de vision del modelo base; es solo texto.
- Sesgos conocidos: no documentados por el autor; al entrenarse solo con MedCaseReasoning (MIT), la distribucion de casos puede no representar la practica clinica real.
- El modelo no esta afiliado ni respaldado por Google.
- Un problema de formato persiste en la evaluacion (codigo ICD-10 mal formado `I.63`).
- Las mejoras de precision frente a la version anterior no son estadisticamente significativas con 80 casos.

## Enlaces

- Hugging Face: https://huggingface.co/NINJA2412/meddroid-v9-qlora-v4-GGUF
- Modelo base (LoRA): https://huggingface.co/CryptoGod97/meddroid-v9-lora
- Licencia HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Modelo original MedGemma 4B (referenciado en la model card): google/medgemma-4b-it (no se proporciona URL directa en la informacion disponible)
