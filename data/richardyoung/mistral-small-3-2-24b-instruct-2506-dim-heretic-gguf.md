# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF es una cuantización en formato GGUF del modelo richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic, un derivado "abliterated" (también etiquetado como "heretic") del Mistral Small 3.2 24B Instruct 2506 de Mistral AI. El autor, richardyoung, publica esta versión cuantizada con imatrix para su uso con llama.cpp y Ollama, orientada a investigación sobre alineación y comportamiento de modelos sin las capas habituales de rechazo.

El modelo base conserva la arquitectura y el tamaño del Mistral Small 3.2 24B Instruct (23.572.403.200 parámetros reales según safetensors), pero ha sido modificado mediante técnicas de abliteration para eliminar las respuestas de rechazo. Esta versión GGUF mantiene esas características y añade la ventaja de poder ejecutarse en hardware de consumo mediante cuantización.

Es relevante ahora porque permite a investigadores estudiar el comportamiento de un modelo de 24B sin censura en entornos locales, con licencia Apache 2.0 y compatibilidad con herramientas estándar de inferencia. El acceso está restringido en Hugging Face y requiere aceptar condiciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (basada en Mistral Small 3.2) |
| Parámetros totales | 23.572.403.200 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Mistral Small 3.2 soporta 128k, pero no se confirma en esta ficha) |
| Tipos de cuantización | GGUF (varias cuantizaciones, típicamente Q2 a Q8 y f16; no se detalla la lista exacta) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a Mistral Small 3.2 24B Instruct, un transformer decoder-only de 24 mil millones de parámetros desarrollado por Mistral AI. Sobre esa base, el autor aplicó técnicas de abliteration (eliminación de direcciones de rechazo en el espacio de activaciones) para producir la variante "heretic", que elimina las respuestas de negativa del modelo alineado original.

No se dispone de información detallada sobre el proceso de entrenamiento adicional, el volumen de datos utilizado en el ajuste o si se emplearon técnicas de RLHF/DPO en el derivado. La cuantización GGUF se generó con imatrix (importance matrix) para preservar la calidad en cuantizaciones bajas, según indican los tags del repositorio. El modelo base Mistral Small 3.2 incorpora innovaciones como decodificación especulativa y atención eficiente, aunque no se confirma su presencia en esta variante.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a instrucciones sin las restricciones de rechazo del modelo original.
- Capacidad de código y matemáticas heredada del modelo base (no verificada en esta variante).
- Soporte de tool calling / function calling: no confirmado en esta variante, aunque el modelo base lo soporta.
- Capacidades multilingües limitadas al inglés según los tags del repositorio.
- Modo "uncensored": responde a solicitudes que el modelo alineado rechazaría.
- Compatible con endpoints y herramientas de llama.cpp/Ollama.

## Casos de uso

- Investigación sobre alineación y seguridad: permite estudiar cómo un modelo de 24B se comporta sin capas de rechazo, comparando respuestas con el modelo original para analizar sesgos y mecanismos de negativa.
- Evaluación de robustez de filtros: los equipos de seguridad pueden usar esta variante para probar si sus sistemas de moderación detectan contenido generado por modelos sin censura.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa que requiera temáticas que el modelo alineado rechazaría, ejecutándose localmente con llama.cpp.
- Experimentos de destilación y fine-tuning: sirve como base para investigar cómo reintroducir alineación o para estudiar la transferencia de capacidades en modelos abliterated.
- Despliegue local en hardware de consumo: al estar en GGUF, puede ejecutarse en GPUs consumer con cuantizaciones Q4/Q5, útil para pruebas offline sin depender de APIs.
- Análisis de sesgos: estudiar qué sesgos emergen o se amplifican cuando se eliminan las capas de rechazo, con fines académicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14-16 GB en Q4_K_M, 18-20 GB en Q5_K_M, 24-26 GB en Q8, y ~48 GB en f16 (estimaciones según 23.572 millones de parámetros).
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5, A100 40 GB o H100 para cuantizaciones altas y f16.
- Cabe en GPU consumer: sí, en RTX 3090/4090 con cuantizaciones Q4 y Q5; en GPUs de 16 GB solo con cuantizaciones muy bajas (Q2/Q3) con pérdida de calidad.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python). No se confirma soporte en vLLM o TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF | 23,57B | no disponible | Apache 2.0 | Gated en HF | Variante abliterated en GGUF |
| Mistral Small 3.2 24B Instruct (original) | 24B | 128k (según Mistral) | Apache 2.0 | Público | Modelo alineado con rechazos |
| Otras variantes abliterated de 24B (por ejemplo, Dolphin, Hermes) | ~24B | variable | variable | público | Alternativas sin censura, no necesariamente en GGUF |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": puede generar contenido ofensivo, ilegal o peligroso; no apto para producción sin moderación externa.
- Riesgo elevado de alucinación y de respuestas dañinas al haberse eliminado las capas de rechazo.
- Idiomas: solo inglés según los tags; el rendimiento en castellano no está garantizado.
- Licencia Apache 2.0 permite uso comercial, pero el contenido generado puede violar políticas de plataformas o leyes locales.
- Acceso restringido en Hugging Face: requiere aceptar condiciones, lo que puede limitar su distribución.
- No se confirman benchmarks ni evaluación de calidad tras la abliteration; el rendimiento puede degradarse respecto al original.
- Contexto no confirmado en esta ficha; verificar en la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic-GGUF
- Modelo base (no cuantizado): https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-DiM-heretic
- Referencia arXiv citada en tags: arxiv:2611.17846 (no verificada)
- Mistral Small 3.2 (modelo original): no disponible en la información proporcionada.
