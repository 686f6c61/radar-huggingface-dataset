# UMCU/MedDeBERTa.nl

## Resumen

MedDeBERTa.nl es un modelo de lenguaje en neerlandés especializado en el dominio médico, desarrollado por el UMCU (University Medical Center Utrecht). Se trata de un DeBERTaV2 preentrenado desde cero sobre el corpus `UMCU/DutchMedicalTextV3`, lo que lo diferencia de otros modelos clínicos que parten de checkpoints generalistas. Con 540.872.657 parámetros, está diseñado para tareas de representación del lenguaje (fill-mask) y como base para ajuste fino en tareas de procesamiento del lenguaje clínico en neerlandés.

El modelo cubre una laguna importante: la mayoría de los modelos biomédicos disponibles están entrenados en inglés, mientras que el neerlandés clínico carece de recursos especializados de calidad. MedDeBERTa.nl ofrece una alternativa nativa para instituciones sanitarias neerlandesas que necesitan procesar informes, notas clínicas y literatura médica sin recurrir a traducción automática.

Su relevancia actual radica en el contexto de digitalización de historiales clínicos en los Países Bajos y la necesidad de modelos que respeten la privacidad (procesamiento local) y comprendan la terminología médica neerlandesa. La licencia AGPL-3.0 y su naturaleza encoder-only lo orientan a tareas de extracción de información y clasificación más que a generación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTaV2 (encoder-only, transformer con atención disentangled) |
| Parámetros totales | 540.872.657 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con ventanas de 128, 256, 512 y 1024 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | neerlandés (nl) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MedDeBERTa.nl emplea la arquitectura DeBERTaV2, un transformer encoder-only que introduce atención disentangled (separación de vectores de contenido y posición) y un mecanismo mejorado de embeddings posicionales relativos. El modelo fue preentrenado desde cero (no continuado desde un checkpoint generalista) sobre el corpus `UMCU/DutchMedicalTextV3`, un conjunto de texto médico neerlandés.

El entrenamiento utilizó los optimizadores AdamW y Muon, con un esquema de warmup y decaimiento lineal, y se realizó de forma progresiva con ventanas de contexto de 128, 256, 512 y 1024 tokens. No se especifica en la información disponible el número total de tokens de entrenamiento, la composición detallada del corpus ni si hubo fases de ajuste adicionales (RLHF, DPO u otras). Tampoco se documentan innovaciones técnicas más allá del uso combinado de AdamW y Muon.

## Capacidades

- Relleno de máscaras (fill-mask): tarea principal declarada en la pipeline del modelo.
- Representaciones contextuales del lenguaje médico neerlandés, útiles como base para ajuste fino.
- Comprensión de terminología clínica en neerlandés gracias al preentrenamiento específico de dominio.
- Procesamiento de secuencias de hasta 1024 tokens, adecuado para fragmentos de informes clínicos.
- No soporta generación de texto libre (es encoder-only).
- No dispone de tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni uso como agente.
- Capacidades multilingües limitadas al neerlandés.
- No incluye modo thinking, visión ni audio.

## Casos de uso

- Extracción de entidades clínicas: usar los embeddings contextuales como base para un modelo de NER ajustado que identifique fármacos, diagnósticos y procedimientos en notas clínicas neerlandesas.
- Clasificación de informes médicos: ajuste fino sobre las representaciones del modelo para categorizar informes por especialidad, gravedad o tipo de documento.
- Búsqueda semántica en historiales: generar embeddings de fragmentos clínicos para un sistema de recuperación de información dentro de un hospital, aprovechando el vocabulario médico nativo.
- Desambiguación terminológica: emplear la tarea fill-mask para resolver abreviaturas y términos ambiguos frecuentes en la documentación clínica neerlandesa.
- Anonimización asistida: combinar el modelo con capas de clasificación para detectar datos identificativos en textos clínicos antes de su compartición.
- Investigación en NLP clínico: servir como línea base específica de dominio para comparar con modelos multilingües generalistas en tareas de comprensión del neerlandés médico.
- Enriquecimiento de ontologías: apoyar el mapeo de términos libres de informes a vocabularios controlados (SNOMED CT, ICD-10) mediante similitud semántica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,2 GB solo para pesos (540M parámetros × 4 bytes), más overhead de activaciones.
- VRAM estimada en FP16: aproximadamente 1,1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16; A100, H100 o RTX 4090 para ajuste fino con batches grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores.
- Opciones de despliegue: Hugging Face Transformers, Text Embeddings Inference (TEI), ONNX Runtime; no es compatible de forma nativa con vLLM o llama.cpp al ser encoder-only.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Especialización |
|---|---|---|---|---|---|
| MedDeBERTa.nl | 540M | 1024 | neerlandés | AGPL-3.0 | Médico neerlandés |
| MedRoBERTa.nl | ~110M-355M | 512 | neerlandés | no disponible | Médico neerlandés |
| RobBERT | ~355M | 512 | neerlandés | MIT | Generalista neerlandés |
| BioBERT | ~110M | 512 | inglés | Apache-2.0 | Biomédico inglés |

Los datos de rendimiento comparativo no están disponibles en la información proporcionada. La principal ventaja de MedDeBERTa.nl frente a alternativas es el preentrenamiento desde cero sobre corpus médico neerlandés con ventanas de hasta 1024 tokens, superior a los 512 típicos de modelos previos.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre textos de una única institución (UMCU), puede reflejar sesgos demográficos, de especialidad o de estilo documental propios de ese centro.
- Riesgo de alucinación: bajo en tareas de fill-mask, pero relevante si se usa como base generativa; no debe emplearse para producir texto clínico sin supervisión.
- Limitación de idioma: solo neerlandés; su uso con otros idiomas produce resultados degradados.
- Contexto limitado a 1024 tokens, insuficiente para documentos clínicos largos sin fragmentación.
- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en servicios de red puede requerir liberar el código del servicio. Revisar implicaciones antes de uso comercial o despliegue SaaS.
- No apto para decisiones clínicas directas sin validación humana y evaluación regulatoria.
- Sin datos publicados sobre robustez ante ruido, abreviaturas o errores ortográficos en textos reales.
- Escaso historial de uso (42 descargas, 0 likes) que limita la evidencia comunitaria sobre su comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UMCU/MedDeBERTa.nl
- Paper de referencia: https://arxiv.org/abs/2604.25374
- Corpus de entrenamiento: https://huggingface.co/datasets/UMCU/DutchMedicalTextV3
