# sajimechan/qwen3.5-0.8b-rag-sft-v1

## Resumen

sajimechan/qwen3.5-0.8b-rag-sft-v1 es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario sajimechan como proyecto final del curso "LLM講座2 2026". El modelo parte de la revisión 2fc06364715b967f1860aea9cf38778875588b17 del modelo base y aplica un entrenamiento LoRA cuyos pesos resultantes se han fusionado en los pesos originales, de modo que la arquitectura resultante es idéntica a la del modelo base.

El objetivo del ajuste es especializar un modelo pequeño (873 millones de parámetros) en tareas de generación aumentada por recuperación (RAG) sobre contexto en japonés, empleando para ello datasets de control de calidad de lectura y razonamiento multihop en japonés (JEMHopQA y JSQuAD/JGLUE), junto con fragmentos de contexto extraídos de Wikipedia en japonés. El entrenamiento fue muy reducido: 392 ejemplos y 89 actualizaciones de pesos.

Su relevancia es doble: por un lado, demuestra el flujo completo de ajuste LoRA + fusión de pesos sobre un modelo de menos de mil millones de parámetros; por otro, sirve como caso práctico de adaptación de un modelo multilingüe pequeño a un dominio y un idioma concretos con recursos mínimos. La licencia Apache-2.0 del modelo base se mantiene, lo que facilita su reutilización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-0.8B; detalles internos no disponibles) |
| Parámetros totales | 873.438.784 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; compatible con cuantización estándar vía herramientas externas) |
| Idiomas soportados | No disponible oficialmente; el entrenamiento se centró en japonés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen/Qwen3.5-0.8B original, un transformer decoder-only de 873 millones de parámetros. Sobre esa base se aplicó un ajuste fino supervisado mediante LoRA, y los pesos delta aprendidos se sumaron a los pesos originales, de forma que la estructura del modelo final es idéntica a la del modelo base y no requiere cargar adaptadores adicionales.

El conjunto de entrenamiento consta de 392 ejemplos, lo que se tradujo en 89 actualizaciones de pesos. Los datos provienen de JEMHopQA (razonamiento multihop sobre documentos en japonés) y JSQuAD/JGLUE (comprensión lectora extractiva en japonés), ambos bajo licencia CC BY-SA 4.0 y filtrados y reformateados para el entrenamiento. El contexto utilizado se compone de fragmentos distribuidos derivados de Wikipedia en japonés (también CC BY-SA 4.0). No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales, ni el número total de tokens de entrenamiento.

## Capacidades

- Generación de texto y respuesta a preguntas sobre contexto proporcionado, orientada a flujos RAG en japonés.
- Comprensión lectora extractiva y razonamiento multihop sobre documentos, gracias al entrenamiento con JSQuAD y JEMHopQA.
- Manejo de contexto en japonés derivado de Wikipedia, el dominio principal visto durante el ajuste.
- Capacidades heredadas del modelo base Qwen3.5-0.8B (generación general, multilingüismo), aunque no verificadas ni documentadas tras el ajuste.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso general: no disponible; el ajuste se limita a razonamiento multihop sobre contexto.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Sistemas RAG sobre documentación en japonés: el modelo está entrenado para responder preguntas a partir de fragmentos de contexto, por lo que encaja como generador final en un pipeline de recuperación + generación con corpus japonés.
- Preguntas multihop sobre bases documentales: el entrenamiento con JEMHopQA le permite encadenar información de varios pasajes para responder preguntas que requieren combinar hechos.
- Extracción de respuestas en tareas de comprensión lectora: útil para construir respuestas cortas y fieles al texto fuente en aplicaciones de consulta documental.
- Prototipado y experimentación educativa: al ser un modelo de 873 M de parámetros con licencia Apache-2.0, sirve para probar pipelines de ajuste, evaluación y despliegue con recursos modestos.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en una sola GPU de consumo o incluso en CPU con cuantización, para asistentes documentales de baja latencia y bajo coste.
- Filtrado y resumen de pasajes recuperados: puede reformular o condensar fragmentos de Wikipedia japonesa antes de pasarlos a un modelo mayor en arquitecturas de cascada.
- Base para nuevos ajustes de dominio: al mantener la estructura del modelo base, puede recibir adaptadores LoRA adicionales para verticales específicas (legal, sanitario, atención al cliente) sin partir de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,8 GB en precisión de 16 bits (FP16/BF16) para los pesos; alrededor de 0,9 GB en cuantización de 8 bits y unos 0,5 GB en 4 bits, más el espacio de caché KV que depende de la longitud de contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son más que suficientes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante con cuantización, RTX 3060/4060 en adelante en FP16).
- Opciones de despliegue: vLLM, llama.cpp, Ollama, TGI, Transformers de Hugging Face; al ser un modelo safetensors estándar, requiere conversión a GGUF para llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles; por el tamaño del modelo se espera una latencia baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sajimechan/qwen3.5-0.8b-rag-sft-v1 | 873 M | No disponible | Apache-2.0 | Hugging Face (32 descargas) | SFT LoRA fusionado sobre Qwen3.5-0.8B, orientado a RAG en japonés |
| Qwen/Qwen3.5-0.8B | 873 M | No disponible | Apache-2.0 | Hugging Face | Modelo base sin ajuste; capacidades generales |
| Modelos RAG pequeños en japonés (alternativas) | No disponible | No disponible | No disponible | No disponible | No se dispone de datos verificables de comparación |

## Limitaciones y advertencias

- Entrenamiento muy limitado: 392 ejemplos y 89 actualizaciones de pesos reducen el riesgo de sobreajuste severo, pero también limitan la generalización; el modelo puede degradar capacidades generales del base.
- Riesgo de alucinación: como todo modelo generativo, puede inventar respuestas no respaldadas por el contexto recuperado, especialmente fuera del dominio de entrenamiento.
- Sesgo de dominio e idioma: el ajuste se centró en japonés y en Wikipedia; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior al del modelo base.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que complica dimensionar pipelines RAG con pasajes largos.
- Datos de entrenamiento bajo CC BY-SA 4.0: aunque los pesos se distribuyen con Apache-2.0, la procedencia de los datos implica obligaciones de atribución y compartir igual sobre el corpus fuente; conviene revisar el cumplimiento en usos comerciales.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base, por lo que se recomienda evaluar antes de usar en producción.
- Modelo de proyecto educativo: creado como trabajo final de curso, sin mantenimiento ni soporte documentado.
- Sin datos de tool calling ni agentes: no se debe asumir soporte de function calling sin verificación previa.

## Enlaces

- Hugging Face: https://huggingface.co/sajimechan/qwen3.5-0.8b-rag-sft-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
