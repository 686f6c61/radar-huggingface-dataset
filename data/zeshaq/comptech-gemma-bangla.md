# zeshaq/comptech-gemma-bangla

## Resumen

comptech-gemma-bangla es un ajuste fino de google/gemma-4-31B-it, el modelo instructivo multimodal de Google con 31.273 millones de parámetros. Lo desarrolla Zahid Eshaque (Comptech Network Systems) con el objetivo de adaptar el registro lingüístico del modelo al bangla de Bangladés, en concreto al habla de Daca, frente al bangla de Bengala Occidental que domina en los corpus de entrenamiento habituales.

El problema que aborda es concreto: el modelo base tiende a producir léxico de Calcuta (জল, কাকিমা, মাসি) en lugar del léxico bangladesí (পানি, চাচি, খালা). El ajuste entrena ese estilo y registro sobre 9.214 ejemplos, con 4.959 de ellos sintéticos escritos por el propio modelo base, y preserva la arquitectura multimodal texto-imagen del original.

La relevancia es doble: por un lado, demuestra una técnica de alineación dialectal de bajo coste mediante LoRA sobre proyecciones de atención y MLP del modelo de lenguaje; por otro, distribuye los pesos completos fusionados en safetensors con cuantización FP8-dynamic mediante compressed-tensors, lo que reduce el peso del repositorio a 33,3 GB. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto e imagen), base Gemma 4 |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8-dynamic (compressed-tensors) en capas lineales del modelo de lenguaje; encoder de vision, embeddings y cabeza en mayor precision |
| Idiomas soportados | bn (bengali); el modelo base es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint FP8-dynamic) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it (revision 842da379) y conserva su arquitectura multimodal texto-imagen. El ajuste consistió en adaptadores LoRA de baja dimensión entrenados sobre las proyecciones de atención y MLP del modelo de lenguaje, con la función de pérdida aplicada únicamente a los tokens del asistente. Posteriormente los adaptadores se fusionaron en los pesos completos, y el resultado se guardó como checkpoint FP8-dynamic: las capas lineales del modelo de lenguaje se cuantizan a FP8, mientras que el encoder de visión, los embeddings de tokens y la cabeza del modelo de lenguaje se mantienen en mayor precisión.

El conjunto de entrenamiento consta de 9.214 ejemplos más 188 de validación. De los ejemplos de entrenamiento, 4.959 son instrucciones sintéticas de estilo bangladesí escritas por el modelo base. Las fuentes declaradas incluyen CohereLabs/aya_dataset y md-nishat-008/Bangla-Instruct. El entrenamiento se realizó con el modo de razonamiento desactivado (enable_thinking=False), y así debe invocarse en inferencia. No se reentrenó ni se volvió a evaluar la capacidad de imagen y vídeo tras el ajuste.

## Capacidades

- Generación de texto en bangla con registro bangladesí: preferencia por léxico de Daca frente al de Bengala Occidental.
- Respuesta a instrucciones, resumen, traducción y redacción en bangla.
- Traducción inglés-bangla con control de elección léxica regional.
- Reescritura de texto en estilo de Bengala Occidental hacia estilo bangladesí.
- Manejo de "Banglish" (bangla escrito con caracteres latinos o mezclado con inglés).
- Capacidad multimodal texto-imagen heredada del modelo base, aunque no reevaluada tras el ajuste.
- Plantilla de chat oficial de Gemma 4 Instruct, con soporte de mensajes de sistema.
- Modo de razonamiento desactivado de forma nativa (enable_thinking=False).

## Casos de uso

- Atención al cliente en bangla para el mercado de Bangladés: el modelo emplea el léxico y registro que los usuarios bangladesíes reconocen como propios, lo que reduce la fricción en conversaciones multi-turno.
- Localización de contenidos: traducción de material inglés a bangla con variante bangladesí, adecuada para webs, aplicaciones y documentación dirigidas a Bangladés.
- Normalización editorial: reescritura de textos redactados en bangla de Bengala Occidental hacia el registro de Daca, útil para medios y editoriales que publican para ambos mercados.
- Generación de documentación técnica y administrativa en bangla: resúmenes, actas y comunicaciones internas con terminología local.
- Procesamiento de consultas ciudadanas o formularios: extracción y respuesta sobre textos en bangla, con la mejora observada en IndicQA (F1 de 76,4 a 79,1 y exact match de 49,0 a 57,0).
- Asistente conversacional con entrada de imagen: al conservar la arquitectura multimodal, puede recibir capturas o fotos junto a preguntas en bangla, aunque esta capacidad no se ha validado tras el ajuste.
- Investigación en alineación dialectal: sirve como caso de estudio reproducible de ajuste de registro mediante LoRA y cuantización FP8.

## Benchmarks y rendimiento

Datos de la evaluación registrada del checkpoint FP8 fusionado frente a una ejecución del baseline Gemma 4 31B Instruct del mismo tamaño:

| Metrica | Baseline | Fine-tune | Cambio |
|---|---:|---:|---|
| Belebele-bn (n=400) | 91,0 | 90,7 | −0,3 (1 item) |
| Global-MMLU-bn (n=400) | 75,5 | 74,8 | −0,7 (dentro del ruido) |
| MMMLU-bn-BD (n=400) | 75,5 | 74,8 | −0,7 (dentro del ruido) |
| TituLLM bnMMLU / Bangla MMLU (n=200) | 68,0 | 66,5 | −1,5 (3 items, dentro del ruido) |
| IndicQA F1 / exact match (n=200) | 76,4 / 49,0 | 79,1 / 57,0 | +2,7 / +8 |
| Respuestas de opción múltiple no parseables (peor de 4 tests) | 4,5% | 0,3% | mejor |
| Sondas de registro retenidas: respuestas con palabra de Bengala Occidental (180 respuestas) | 45 (25,0%) | 6 (3,3%) | −87% |
| 40 prompts personalizados: hechos obligatorios incluidos | 94,4% | 100% | +5,6 |
| 40 prompts personalizados: proporción de letras bangla | 96,0% | 97,7% | — |
| Mediana / media de palabras por respuesta (set personalizado) | 164 / 170 | 117 / 139 | ~25% más cortas |

El conjunto de sondas consta de 45 prompts escritos después de elegir el modelo base: traducciones inglés-bangla que fuerzan una elección léxica, reescrituras de texto de Bengala Occidental, escritura abierta y Banglish. Cada uno se ejecutó cuatro veces (una greedy y tres a baja temperatura), totalizando 180 respuestas, excluidas del entrenamiento por coincidencia de n-gramas. Los fallos cayeron en todas las categorías (baseline → fine-tune): reescritura 16/20 → 4/20, escritura abierta 19/76 → 1/76, traducción 7/64 → 1/64, Banglish 3/20 → 0/20. Las palabras de fallo más frecuentes del baseline fueron জল (53), তেষ্টা (15), স্নান (14), পিসি (14) y কাকিমা (8). Tras el ajuste quedan seis aciertos automáticos: লুচি cuatro veces (un alimento, no una palabra regional, por lo que son falsos positivos) e ঈশ্বর y দাদু una vez cada uno.

Un juez ciego con escala 1-5 (el propio modelo base puntuando las respuestas de ambos modelos a los 40 prompts personalizados) otorgó 4,97 a ambos, puntuaciones saturadas que no evidencian superioridad. Los cambios en opción múltiple están dentro del ruido estadístico.

## Requisitos de hardware

- Peso del repositorio: 33,3 GB en safetensors con cuantización FP8-dynamic, lo que reduce los requisitos frente a un checkpoint en BF16 de 31B (unos 62 GB).
- VRAM estimada para inferencia: aproximadamente 34-40 GB con los pesos FP8 y overhead de activaciones y caché KV; no disponible una cifra oficial medida.
- GPU recomendadas: A100 40 GB o 80 GB, H100, L40S; en consumer, una RTX 4090 (24 GB) no es suficiente para los pesos FP8 completos sin offloading.
- No cabe en GPU de consumo de 24 GB o menos sin descarga parcial a CPU o cuantización adicional.
- Opciones de despliegue: transformers con compressed-tensors (patrón soportado según la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados para este checkpoint FP8 concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| comptech-gemma-bangla | 31,27B | no disponible | Bangla de Bangladés, multimodal | Apache 2.0 | Hugging Face |
| google/gemma-4-31B-it | 31,27B | no disponible | Multimodal general, multilingue | Apache 2.0 | Hugging Face |
| TituLLM (referenciado en benchmarks) | no disponible | no disponible | Bangla | no disponible | no disponible |

La comparación directa con el modelo base es la más significativa: mismo tamaño y licencia, con una mejora del 87% en la reducción de léxico de Bengala Occidental y una mejora de IndicQA, a costa de descensos de 0,3 a 1,5 puntos en pruebas de opción múltiple dentro del ruido. No se dispone de datos de otros modelos bangla comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste se centró en estilo y registro; no se reevaluaron las capacidades de imagen y vídeo tras el entrenamiento, por lo que su rendimiento multimodal es incierto.
- Riesgo de alucinación inherente al modelo base, no mitigado por el ajuste.
- El modo de razonamiento debe permanecer desactivado (enable_thinking=False); usarlo de otro modo puede degradar la calidad.
- Los descensos en benchmarks de opción múltiple (hasta 1,5 puntos) se declaran dentro del ruido, pero no hay garantía de que no afecten a tareas específicas.
- El juez ciego con escala 1-5 está saturado (4,97 en ambos modelos) y no constituye evidencia de mejora general.
- La evaluación se realizó sobre un checkpoint FP8; el comportamiento en otras precisiones no está documentado.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- Uso comercial permitido por Apache 2.0, con las condiciones heredadas del modelo base de Google.
- El repositorio registra 0 descargas y 0 likes, sin validación independiente por parte de la comunidad.
- La model card advierte de que el fragmento de código es la convención de llamada soportada, no una transcripción en vivo de esta subida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zeshaq/comptech-gemma-bangla
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Artículo del autor: https://zeteq.com/gemma-31b-bangladeshi-finetune/
- Página de datasets y licencias: https://zeteq.com/datasets/
- Dataset CohereLabs/aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset md-nishat-008/Bangla-Instruct: https://huggingface.co/datasets/md-nishat-008/Bangla-Instruct
