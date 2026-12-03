# nvidia/Nemotron-4-340B-Instruct

## Resumen

Nemotron-4-340B-Instruct es un modelo de lenguaje de gran escala desarrollado por NVIDIA, publicado en junio de 2024 como la versión afinada para instrucciones del modelo base Nemotron-4-340B-Base. Se trata de un transformer decoder-only de 340.000 millones de parámetros, entrenado con una longitud de secuencia de 4.096 tokens y diseñado principalmente para la generación de datos sintéticos de alta calidad que permitan a investigadores y empresas construir y personalizar sus propios modelos. El modelo se alinea mediante SFT, DPO y una técnica propia denominada RPO (Reward-aware Preference Optimization), usando aproximadamente 20.000 anotaciones humanas y más del 98% de datos sintéticos.

La relevancia del modelo radica en su enfoque: NVIDIA lo posiciona como una herramienta para crear pipelines de datos sintéticos y para el ajuste posterior con el framework NeMo, más que como un asistente conversacional de propósito general. Su licencia, la NVIDIA Open Model License, permite uso comercial y la creación y distribución de modelos derivados, lo que lo hace atractivo para empresas que necesitan un modelo grande de referencia sobre el que construir.

No obstante, la propia model card advierte de que es un modelo legacy de 2024 y que ya no representa el estado del arte, con un sucesor (Nemotron 4 Super) anunciado para principios de 2027. Su ventana de contexto de 4.096 tokens es reducida frente a los estándares actuales, y su despliegue en BF16 requiere múltiples nodos con GPUs de数据中心 (H200, H100 o A100 de 80 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only auto-regresivo con Grouped-Query Attention (GQA) y Rotary Position Embeddings (RoPE) |
| Parámetros totales | 340.000 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantización | No disponible en la información proporcionada |
| Idiomas soportados | Multilingüe (entrenado con más de 50 lenguajes naturales); uso previsto principal: inglés |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | No disponible (repositorio NeMo, 682 GB) |

## Arquitectura y entrenamiento

Nemotron-4-340B-Instruct es un transformer decoder-only estándar, entrenado con una longitud de secuencia de 4.096 tokens, que emplea Grouped-Query Attention (GQA) y Rotary Position Embeddings (RoPE). El modelo base fue preentrenado sobre un corpus de 9 billones de tokens compuesto por textos diversos en inglés, más de 50 lenguajes naturales y más de 40 lenguajes de programación, con un corte de datos de junio de 2023. El entrenamiento del modelo se realizó entre diciembre de 2023 y mayo de 2024.

Tras el preentrenamiento, el modelo pasó por un proceso de alineación en tres etapas: Supervised Fine-Tuning (SFT), Direct Preference Optimization (DPO) y Reward-aware Preference Optimization (RPO), una técnica de alineación interna de NVIDIA. Un aspecto técnico destacable es que solo se usaron aproximadamente 20.000 datos anotados por humanos, mientras que el pipeline de generación sintética produjo más del 98% de los datos empleados en SFT y en el ajuste por preferencias (DPO y RPO). El modelo puede personalizarse posteriormente con NeMo Framework (P-tuning, adapters, LoRA) y NeMo-Aligner (SFT, SteerLM, RLHF).

## Capacidades

- Generación de texto en inglés para casos de chat de un solo turno y multi-turno.
- Razonamiento matemático mejorado mediante el proceso de alineación.
- Generación de código, con cobertura de más de 40 lenguajes de programación en el preentrenamiento.
- Seguimiento de instrucciones alineado con preferencias humanas de conversación.
- Generación de datos sintéticos de alta calidad para entrenamiento de otros modelos, que es su caso de uso principal declarado.
- Capacidad multilingüe derivada del preentrenamiento en más de 50 lenguajes naturales, aunque el uso previsto es el inglés.
- Personalización y ajuste fino mediante NeMo Framework y NeMo-Aligner (LoRA, P-tuning, adapters, SFT, RLHF, SteerLM).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Generación de datos sintéticos para entrenamiento: el modelo puede producir grandes volúmenes de texto y pares de instrucción-respuesta de calidad que sirvan para el ajuste supervisado o el ajuste por preferencias de modelos más pequeños, aprovechando su pipeline de alineación basado en datos sintéticos.
- Construcción de datasets de preferencias: gracias a su alineación con DPO y RPO, puede generar respuestas candidatas que luego se filtran o comparan para crear datos de preferencias para otros modelos.
- Ajuste fino con NeMo para dominios específicos: una empresa puede partir del modelo y aplicar LoRA o P-tuning con NeMo Framework para especializarlo en su vertical (legal, financiero, sanitario) sin entrenar desde cero.
- Asistente conversacional en inglés de un solo turno o multi-turno: su formato de prompt con tokens especiales (`<extra_id_0>`, `<extra_id_1>`) permite integrarlo en aplicaciones de chat con historial de conversación dentro de la ventana de 4.096 tokens.
- Generación de código asistida en pipelines internos: su entrenamiento en más de 40 lenguajes de programación lo hace adecuado para tareas de completado y explicación de código en entornos controlados.
- Investigación en alineación y evaluación de modelos: sirve como modelo de referencia de gran escala para estudiar técnicas como RPO o para comparar estrategias de alineación con datos mayoritariamente sintéticos.
- Destilación de conocimiento: al ser un modelo de 340B, puede emplearse para generar respuestas que sirvan de profesor en procesos de destilación hacia modelos más pequeños desplegables en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en BF16: 8x H200 (un nodo H200), 16x H100 (dos nodos H100) o 16x A100 de 80 GB (dos nodos A100 de 80 GB), según la model card.
- El repositorio ocupa 682 GB, lo que refleja el tamaño de los pesos en precisión completa.
- No cabe en GPUs de consumo (RTX 4090, etc.) en BF16; se requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Despliegue recomendado mediante NeMo Framework: servidor de inferencia con script Python de cliente, script Bash de arranque y job Slurm para distribuir el modelo en dos nodos.
- También disponible para prueba en build.nvidia.com.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de benchmarks ni comparativas con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo legacy: la propia model card lo declara obsoleto y no puntero, con un sucesor anunciado para 2027.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para muchos casos de uso actuales con documentos largos o conversaciones extensas.
- Uso previsto centrado en inglés; el rendimiento en otros idiomas, aunque soportados en el preentrenamiento, no está garantizado ni documentado.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en la información disponible.
- Sesgos: no se documentan sesgos conocidos en la información proporcionada, pero el corpus de preentrenamiento (textos en inglés y web) puede introducir sesgos.
- Corte de conocimiento en junio de 2023; no dispone de información posterior.
- Licencia NVIDIA Open Model License: permite uso comercial y modelos derivados, pero conviene revisar el texto completo del acuerdo para obligaciones adicionales.
- El despliegue requiere infraestructura multi-nodo con GPUs de数据中心, lo que limita su uso a organizaciones con recursos considerables.
- Se recomienda mantener el system prompt vacío según la model card, lo que restringe la personalización del comportamiento vía prompt de sistema.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-4-340B-Instruct
- Prueba en build.nvidia.com: https://build.nvidia.com/nvidia/nemotron-4-340b-instruct
- Informe técnico: https://research.nvidia.com/publication/2024-06_nemotron-4-340b
- Paper (arXiv): https://arxiv.org/abs/2406.08673
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Documentación de NeMo Framework para Nemotron: https://docs.nvidia.com/nemo-framework/user-guide/latest/llms/nemotron/index.html
- NeMo-Aligner (repositorio): https://github.com/NVIDIA/NeMo-Aligner
- Nota de prensa sobre Nemotron 4 Super: https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries
