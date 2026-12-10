# SZLHOLDINGS/chaski-r2-GGUF

## Resumen

chaski-r2-GGUF es la versión cuantizada en formato GGUF (Q4_K_M) del modelo SZLHOLDINGS/chaski-r2, publicada por el mismo autor. El artefacto está pensado para ejecutarse directamente en llama.cpp y en cualquier runtime compatible con GGUF (LM Studio, Ollama, text-generation-webui, mlc-llm), lo que lo convierte en una opción práctica para despliegue local sin necesidad de GPUs de gran capacidad. El modelo base cuenta con 752.393.024 parámetros (aproximadamente 0,75 mil millones), lo que lo sitúa en la categoría de modelos pequeños.

La cuantización se realizó el 2 de diciembre de 2026 en el clúster "Massed A6000" dentro de la "estate acceleration campaign 1" del autor, y el repositorio ocupa 0,5 GB. El modelo se distribuye bajo licencia Apache 2.0 y está etiquetado como text-generation y conversational, con compatibilidad declarada con endpoints OpenAI.

La relevancia de esta ficha es acotada: se trata de un artefacto de cuantización sin model card técnica detallada del modelo base, sin datos de entrenamiento publicados, sin benchmarks y sin información sobre idiomas soportados. La propia model card advierte explícitamente de que no se ha publicado ninguna evaluación por cuantización y que el artefacto debe validarse en los propios criterios antes de usarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado en la información) |
| Parámetros totales | 752.393.024 |
| Parámetros activos | no aplica (no hay indicios de MoE) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa `-c 8192`, no confirmado como contexto nativo) |
| Tipos de cuantización | Q4_K_M (4-bit K-quant medium); el autor menciona fp16 como referencia del modelo base |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto cuantizado); el modelo base se distribuye presumiblemente en safetensors, no confirmado |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo base chaski-r2: la model card del artefacto GGUF no describe si se trata de un transformer denso, un MoE, un modelo híbrido o cualquier otra variante. Tampoco se detallan los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF, DPO u otras técnicas de alineamiento), ni innovaciones técnicas como decodificación especulativa o atención lineal.

La única información técnica disponible se refiere al proceso de cuantización: se aplicó Q4_K_M, descrito por el autor como "el punto estándar de equilibrio calidad/tamaño", que reduce el tamaño aproximadamente 4x respecto a fp16 a cambio de una pérdida menor de precisión. La cuantización se ejecutó en un clúster de GPUs A6000 el 2 de diciembre de 2026. No se han publicado detalles sobre el pipeline de cuantización, la herramienta empleada (llama.cpp, quantize, etc.) ni los parámetros exactos más allá de la designación Q4_K_M.

## Capacidades

- Generación de texto conversacional: el modelo está etiquetado como `conversational` y `text-generation`, orientado a diálogo multi-turno.
- Compatibilidad con endpoints OpenAI: el autor indica que cualquier cliente compatible con la API de OpenAI puede conectarse al servidor llama.cpp en `http://127.0.0.1:8080/v1`.
- Ejecución en runtimes GGUF: funciona en llama.cpp, LM Studio, Ollama, text-generation-webui y mlc-llm.
- Capacidades de razonamiento, código, matemáticas, visión o audio: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Prototipado local de asistentes conversacionales: el modelo, con 0,75 mil millones de parámetros en Q4_K_M (0,5 GB), cabe en cualquier portátil y permite iterar sobre prompts y flujos de diálogo sin coste de infraestructura, usando llama.cpp o Ollama como servidor local.
- Despliegue en entornos con recursos muy limitados: al ocupar 0,5 GB en disco y requerir poca memoria, es adecuado para dispositivos edge, Raspberry Pi o contenedores pequeños donde un modelo mayor no cabría.
- Backend de pruebas para pipelines compatibles con OpenAI: al exponer una API compatible, se puede usar como sustituto de bajo coste en tests de integración de aplicaciones que consumen la API de OpenAI, sin llamar a servicios externos.
- Generación de texto offline y privacidad por diseño: al ejecutarse íntegramente en local, es apto para escenarios donde los datos no pueden salir del dispositivo (documentación interna, borradores, clasificación básica de texto).
- Chatbot de soporte de baja complejidad: para consultas simples y conversaciones de pocos turnos, un modelo de este tamaño puede bastar si se valida previamente la calidad en el dominio concreto; la model card insiste en hacer esa validación antes de cualquier afirmación de calidad.
- Base para fine-tuning ligero o experimentación: al ser Apache 2.0 y pequeño, sirve como punto de partida para ajustes específicos de dominio en GPUs de consumo, aunque no se documentan recetas de entrenamiento del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del artefacto indica explícitamente que "no se ha publicado ningún recibo de evaluación por cuantización" y que el artefacto debe compararse contra el adaptador de origen en los propios criterios de evaluación antes de emitir cualquier afirmación de calidad de despliegue.

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto pesa 0,5 GB en Q4_K_M; la inferencia requiere aproximadamente 1-2 GB de memoria en total (pesos más overhead de contexto), aunque no se han publicado mediciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor no especifica modelos concretos. La cuantización se generó en un clúster de A6000, pero el artefacto está pensado para hardware mucho menor.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU de consumo moderna (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, Ollama, text-generation-webui, mlc-llm, y cualquier runtime compatible con GGUF y la API de OpenAI.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa. Como referencia de categoría, el modelo se sitúa en el rango de 0,75 mil millones de parámetros, pero no se dispone de datos objetivos para contrastarlo con alternativas.

## Limitaciones y advertencias

- Sin evaluación publicada: no existe ningún recibo de benchmarks ni evaluación por cuantización; cualquier afirmación de calidad debe basarse en pruebas propias.
- Pérdida de precisión por cuantización: Q4_K_M reduce el tamaño aproximadamente 4x respecto a fp16 a cambio de una merma de precisión; para casos críticos, el autor recomienda usar el modelo base.
- Model card incompleta: no se documentan arquitectura, datos de entrenamiento, idiomas, contexto nativo ni capacidades reales del modelo base.
- Idiomas no declarados: se desconoce si el modelo funciona correctamente en castellano u otros idiomas; no hay información al respecto.
- Riesgo de alucinación: inherente a los modelos generativos de este tamaño, agravado por la ausencia de evaluaciones publicadas.
- Sesgos conocidos: no documentados, pero un modelo sin información de dataset ni alineamiento declarado puede presentar sesgos no caracterizados.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento ni sobre el cumplimiento normativo en dominios regulados.
- Fechas futuras en los metadatos: el repositorio figura creado el 2 de diciembre de 2026, lo que conviene verificar antes de asumir su vigencia.
- Contexto no confirmado: el ejemplo de arranque usa `-c 8192`, pero no se confirma que sea la longitud de contexto nativa del modelo.

## Enlaces

- Repositorio Hugging Face del artefacto GGUF: https://huggingface.co/SZLHOLDINGS/chaski-r2-GGUF
- Modelo base (referenciado en la model card): https://huggingface.co/SZLHOLDINGS/chaski-r2
- Ledger de recibos (wave-logs): https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- Hogar de recibos del estate: https://huggingface.co/SZLHOLDINGS/salad-flagship54-v1/tree/main/receipts
