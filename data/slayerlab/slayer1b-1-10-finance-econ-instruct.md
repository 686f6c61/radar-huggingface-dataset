# SlayerLab/Slayer1B-1.10-Finance-Econ-Instruct

## Resumen

Slayer1B 1.10 Finance & Economics Instruct es un ajuste fino supervisado (SFT) de parámetros completos del modelo base SlayerLab/Slayer1B-1.10-checkpoints, publicado por SlayerLab. Está especializado en conversación bilingüe inglés/polaco sobre temática financiera y económica, y emplea el formato de chat ChatML. Con 1.073.912.832 parámetros, se posiciona en la gama de modelos compactos de aproximadamente mil millones de parámetros, lo que facilita su despliegue en hardware modesto.

El modelo parte del checkpoint step-15490 del modelo base y se entrena mediante ajuste fino completo (no LoRA) con pérdida calculada únicamente sobre los turnos del asistente. Para la generación de datos de entrenamiento se emplearon dos modelos docentes: Qwen3-8B para el inglés y Bielik-11B-v2.3-Instruct para el polaco. La mezcla de datos combina preguntas y respuestas financieras con licencia comercial segura y una réplica de conversación abierta, sin datos de entrenamiento con restricciones no comerciales.

Su relevancia radica en dos factores: por un lado, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales; por otro, su tamaño reducido lo hace viable en entornos con recursos limitados. No obstante, los resultados de evaluación publicados muestran mejoras moderadas respecto al modelo base, con avances claros en formato de chat y clasificación de sentimiento financiero, pero sin ganancias sustanciales en conocimiento de opción múltiple.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Slayer1B-1.10; no se detalla en la información proporcionada) |
| Parámetros totales | 1.073.912.832 |
| Parámetros activos | no aplica (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en, pl |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Slayer1B-1.10-checkpoints. Se sabe que el ajuste fino se realizó sobre el checkpoint step-15490 mediante un entrenamiento de parámetros completos (full fine-tune), no mediante LoRA, con pérdida calculada exclusivamente sobre los tokens del asistente (assistant-only loss). El formato de conversación empleado es ChatML.

La mezcla de datos de entrenamiento combina preguntas y respuestas financieras con licencia comercial segura y una réplica de conversación abierta, sin datos de entrenamiento con restricciones no comerciales (no NC training data). Los datos se generaron con dos modelos docentes: Qwen3-8B para el inglés y Bielik-11B-v2.3-Instruct para el polaco. La ejecución de entrenamiento se identifica como `sft_v3_commercial_safe_step15490`. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés y polaco, con formato de chat ChatML.
- Respuesta a preguntas sobre finanzas y economía, ámbito para el que fue específicamente ajustado.
- Clasificación de sentimiento financiero, con mejora significativa medida en Financial PhraseBank (macro-F1 de 15,39% a 18,37%).
- Razonamiento de opción múltiple sobre economía y finanzas, con rendimiento similar al modelo base.
- Soporte de conversación multi-turno según el formato ChatML empleado en el entrenamiento.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Atención al cliente en entidades financieras: el modelo puede gestionar conversaciones multi-turno en inglés y polaco sobre productos bancarios, gracias a su ajuste específico en dominio financiero y su formato ChatML.
- Análisis de sentimiento en noticias financieras: la mejora medida en Financial PhraseBank (macro-F1 18,37%) lo hace adecuado para tareas de clasificación de tono en textos económicos, aunque con margen de mejora.
- Asistente interno para consultas económicas: puede responder preguntas de empleados o analistas sobre conceptos financieros básicos en entornos corporativos, con la ventaja de su licencia Apache 2.0 para uso comercial.
- Generación de respuestas en centros de soporte bilingües: su soporte de inglés y polaco permite atender a usuarios de ambos idiomas con un único modelo de ~1B de parámetros desplegable en infraestructura modesta.
- Prototipado rápido de aplicaciones financieras: su tamaño reducido (2,1 GB en safetensors) permite iterar rápidamente en entornos de desarrollo con GPU de consumo.
- Filtrado y clasificación de documentos económicos: puede emplearse como clasificador de opción múltiple o de sentimiento en pipelines de procesamiento de textos financieros, si bien su rendimiento en conocimiento (MMLU ~35%) limita la complejidad de las tareas.
- Educación financiera básica: generación de explicaciones introductorias sobre conceptos económicos en inglés y polaco, con la advertencia de que su precisión en conocimiento factual es limitada.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando el modelo Instruct con el base (prompt plano):

| Benchmark | Base | Instruct | Δ |
|---|---:|---:|---:|
| MMLU econ/finance EN (`acc_norm`) | 34,29% | 35,11% | +0,82 pp |
| MMLU econ/finance PL (`acc`) | 29,36% | 29,09% | −0,27 pp |
| BoolQ | 63,58% | 64,16% | +0,58 pp |
| ARC-Easy PL | 53,45% | 53,87% | +0,42 pp |
| Financial PhraseBank (`macro-F1`) | 15,39% | 18,37% | +2,98 pp (significativo) |

El autor indica que el formato de chat mejoró, mientras que el conocimiento de opción múltiple se mantuvo aproximadamente plano. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de ~1,07B de parámetros en fp16 se requieren aproximadamente 2,1 GB solo para los pesos, más memoria para el contexto y el runtime.
- GPU recomendadas: no especificadas en la información disponible. Por tamaño, cabría en GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en fp16, y menos con cuantización (aunque no se documentan tipos de cuantización).
- Opciones de despliegue: no documentadas en la información disponible; al ser un modelo safetensors con formato ChatML, sería compatible con frameworks estándar (transformers, vLLM, TGI), pero no se confirma en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada. Se indica a continuación una comparación estructural con alternativas de tamaño similar, marcando los datos no disponibles.

| Modelo | Parámetros | Contexto | Licencia | Idiomas | Rendimiento |
|---|---|---|---|---|---|
| Slayer1B 1.10 Finance & Economics Instruct | 1,07B | no disponible | Apache 2.0 | en, pl | MMLU econ/finance EN 35,11%; Financial PhraseBank F1 18,37% |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos comparables concretos de la misma categoría (especializados en finanzas, ~1B de parámetros, bilingües en/pl) con datos de rendimiento publicados.

## Limitaciones y advertencias

- Rendimiento limitado en conocimiento factual: MMLU econ/finance en inglés se sitúa en 35,11% y en polaco en 29,09%, lo que indica una precisión baja en preguntas de opción múltiple sobre el dominio.
- Rendimiento en polaco ligeramente inferior al base en MMLU (Δ −0,27 pp), lo que sugiere que el ajuste no mejoró el conocimiento en ese idioma.
- Financial PhraseBank con macro-F1 de 18,37% sigue siendo un valor bajo en términos absolutos, pese a la mejora significativa respecto al base.
- Riesgo de alucinación: no se documentan medidas específicas de mitigación; en un modelo de ~1B especializado en dominio financiero, la generación de datos incorrectos es un riesgo relevante para producción.
- Sesgos conocidos: no documentados en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está especificada, lo que impide evaluar su idoneidad para documentos largos.
- Idiomas: solo inglés y polaco; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero el autor advierte que la mezcla de entrenamiento es "commercial-safe" (sin datos NC), lo que es una garantía declarada por el autor, no verificable de forma independiente.
- El modelo está diseñado para conversación financiera; su uso en dominios ajenos (código, matemáticas avanzadas, medicina) no está validado y probablemente sea deficiente.
- No se documentan tipos de cuantización ni opciones de despliegue, lo que limita la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Slayer1B-1.10-Finance-Econ-Instruct
- Modelo base: https://huggingface.co/SlayerLab/Slayer1B-1.10-checkpoints
- Modelo docente EN: https://huggingface.co/Qwen/Qwen3-8B
- Modelo docente PL: https://huggingface.co/speakleash/Bielik-11B-v2.3-Instruct
