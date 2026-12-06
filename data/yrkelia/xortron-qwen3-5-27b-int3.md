# Yrkelia/XORTRON-Qwen3.5-27B-int3

## Resumen

XORTRON-Qwen3.5-27B-int3 es un ajuste fino del modelo Qwen3.5-27B de Alibaba, desarrollado por el usuario Yrkelia, que combina dos transformaciones sobre la base: una destilación de razonamiento a partir de datos generados por Claude Opus 4.6 (vía el modelo intermedio TeichAI/Qwen3.5-27B-Claude-Opus-4.6-Distill) y un proceso de "abliteration" con la herramienta Heretic v1.2.0 para eliminar los mecanismos de rechazo del modelo original. El resultado es un modelo multimodal (image-text-to-text) de 27.000 millones de parámetros orientado a conversación, código, escritura creativa y comprensión visual, sin las restricciones de contenido típicas de los modelos alineados.

La relevancia de esta ficha radica en que documenta un caso de "decensoring" técnico sobre un modelo reciente de la familia Qwen3.5, con métricas explícitas de reducción de rechazos (de 92/100 a 3/100) y una divergencia KL de 0,0238 respecto al modelo destilado original, lo que permite evaluar el coste de la abliteración en términos de degradación de comportamiento. El repositorio, sin embargo, presenta señales de escasa madurez: cero descargas, cero likes, tamaño de repo de 0,0 GB y ausencia de datos de idiomas, lo que obliga a tratar muchas especificaciones como no disponibles.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, pero su naturaleza "uncensored" y la falta de validación independiente exigen precaución en despliegues de producción. La etiqueta int3 en el nombre sugiere una cuantización a 3 bits, aunque no se aporta documentación técnica que la respalde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 27.000 millones (27B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El nombre indica int3 (3 bits); no se documentan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Qwen3.5-27B, un transformer multimodal nativo de la familia Qwen3.5 que procesa texto e imágenes. Sobre esa base se aplicó un ajuste fino con LoRAs proporcionados por EclipseMist, entrenados con el dataset crownelius/Opus-4.6-Reasoning-2100x-formatted y datos personales de Claude aportados por el mismo colaborador, dando lugar al modelo intermedio TeichAI/Qwen3.5-27B-Claude-Opus-4.6-Distill. Según la model card, el entrenamiento se realizó con Unsloth y la librería TRL de Hugging Face, con una aceleración declarada de 2x respecto al entrenamiento convencional. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset.

La innovación principal es el proceso de abliteration con Heretic v1.2.0, que modifica direcciones de activación en las capas de atención (attn.o_proj) y en el MLP (mlp.down_proj) mediante parámetros de peso máximo y mínimo con posiciones y distancias concretas (por ejemplo, direction_index 54,87; attn.o_proj.max_weight 1,15 en posición 42,46). El resultado declarado es una reducción de rechazos de 92/100 a 3/100 con una divergencia KL de 0,0238 frente al modelo destilado, lo que indica una alteración moderada de la distribución de salida. No se documentan técnicas de RLHF o DPO adicionales, ni detalles sobre decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, orientada a usos generales.
- Razonamiento destilado a partir de trazas de Claude Opus 4.6, según el dataset de entrenamiento.
- Generación de código, uno de los casos de uso declarados por el autor.
- Escritura creativa, incluyendo narrativa y contenido sin restricciones de contenido.
- Comprensión visual: el pipeline image-text-to-text indica soporte de entrada de imágenes.
- Comportamiento "uncensored": reducción drástica de rechazos (3/100 frente a 92/100 del original).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente.
- Capacidades multilingües: no disponibles.
- Modo thinking: la model card no detalla etiquetas think ni modo de razonamiento explícito.

## Casos de uso

- Generación de código en entornos controlados: el modelo declara soporte para coding y puede integrarse en asistentes de desarrollo o pipelines de revisión, aunque la ausencia de benchmarks de HumanEval impide cuantificar su calidad real.
- Escritura creativa sin restricciones: útil para ficción, guiones o contenido editorial donde los filtros de seguridad de modelos alineados resultan limitantes, gracias a la abliteración aplicada.
- Análisis de imágenes con descripción textual: el pipeline image-text-to-text permite construir herramientas de captioning, extracción de información de capturas o asistencia visual, siempre que se valide la calidad multimodal de forma empírica.
- Prototipado de asistentes conversacionales: su naturaleza conversacional y licencia Apache 2.0 facilitan experimentación interna y despliegues piloto sin coste de licencia.
- Investigación sobre alineación y abliteration: el modelo sirve como caso de estudio para medir el impacto de la eliminación de rechazos (KL 0,0238) en la calidad y seguridad de las respuestas.
- Destilación de razonamiento estilo Claude: puede emplearse para generar trazas de razonamiento en dominios donde se busca imitar el estilo de Opus 4.6, con la cautela de que los benchmarks MMLU reportados son muy bajos (0,233).
- Fine-tuning posterior: al estar en safetensors y transformers, es una base para ajustes específicos de dominio, aunque la cuantización int3 puede complicar el entrenamiento adicional.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo destilado original con la base unsloth/Qwen3.5-27B. No se aportan resultados del modelo abliterado XORTRON en sí, salvo las métricas de rechazos y KL.

| Benchmark | TeichAI/Qwen3.5-27B-Claude-Opus-4.6-Distill | unsloth/Qwen3.5-27B |
|---|---|---|
| arc_challenge | 0,461 | 0,435 |
| gpqa_diamond_zeroshot | 0,283 | 0,283 |
| hellaswag | 0,613 | 0,574 |
| mmlu | 0,233 | 0,230 |
| truthfulqa_mc2 | 0,610 | 0,599 |
| winogrande | 0,769 | 0,749 |

Métricas de abliteración declaradas:

| Métrica | XORTRON (este modelo) | Modelo destilado original |
|---|---|---|
| Divergencia KL | 0,0238 | 0 (por definición) |
| Rechazos | 3/100 | 92/100 |

Los valores de MMLU (0,233) son anómalamente bajos para un modelo de 27B, lo que sugiere posibles problemas en la metodología de evaluación o en la configuración del harness; deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27B parámetros en int3, el peso ronda los 10-11 GB, pero los overheads de activaciones y contexto pueden elevar el consumo a 14-18 GB según longitud de contexto.
- GPU recomendadas: A100 40/80 GB o H100 para despliegues de producción con contexto largo; RTX 4090 (24 GB) para inferencia en int3 con contexto moderado.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 y RTX 3090 (24 GB) en int3; en RTX 4080 (16 GB) el margen es ajustado.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag presente), vLLM y llama.cpp no confirmados para esta cuantización int3 concreta; Ollama no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| XORTRON-Qwen3.5-27B-int3 | 27B | no disponible | Apache 2.0 | Abliterado, multimodal, int3 |
| TeichAI/Qwen3.5-27B-Claude-Opus-4.6-Distill | 27B | no disponible | no disponible | Modelo destilado original, alineado |
| unsloth/Qwen3.5-27B | 27B | no disponible | no disponible | Base multimodal de Qwen3.5 |
| Qwen3.5-27B (oficial) | 27B | no disponible | no disponible | Modelo original de Alibaba |

La comparativa se limita a la familia Qwen3.5-27B porque no se dispone de datos de modelos alternativos de la misma categoría (multimodal abliterado de 27B) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está explícitamente abliterado: elimina mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, ilegal o sexual sin filtros, inadecuado para aplicaciones públicas sin moderación externa.
- Los benchmarks MMLU reportados (0,233) son muy bajos y sugieren posible degradación o error de evaluación; no debe asumirse calidad de razonamiento sin validación propia.
- No se documentan idiomas soportados; el comportamiento multilingüe es incierto.
- La cuantización int3 puede degradar la calidad respecto al modelo en precisión completa; no se aportan comparativas de calidad int3 vs fp16.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni auditoría independiente.
- Tamaño de repo de 0,0 GB: posiblemente los pesos no están completamente subidos o la cuantización no es accesible; verificar antes de integrar.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- Riesgo de alucinación no cuantificado; los datos de truthfulqa_mc2 (0,610) son moderados.
- Ausencia de documentación sobre tool calling, agentes y modo thinking limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Yrkelia/XORTRON-Qwen3.5-27B-int3
- Modelo destilado original: https://huggingface.co/TeichAI/Qwen3.5-27B-Claude-Opus-4.6-Distill
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-27B
- LoRAs de EclipseMist: https://huggingface.co/EclipseMist/Qwen3.5-27b-Opus-4.6-Distill-LoRa
- Heretic (herramienta de abliteration): https://github.com/p-e-w/heretic
- Unsloth: https://github.com/unslothai/unsloth
- Dataset: https://huggingface.co/datasets/crownelius/Opus-4.6-Reasoning-2100x-formatted
