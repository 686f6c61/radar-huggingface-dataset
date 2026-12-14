# Tenvor/Qwen3.5-2B-Tenvor-GGUF

## Resumen

Tenvor Classify Flash · Qwen3.5-2B · Q4_K_M es una conversión a GGUF del modelo Qwen/Qwen3.5-2B, publicada por Tenvor Compute LLC. No se trata de un modelo nuevo ni de un ajuste fino: es una cuantización en formato Q4_K_M realizada con llama.cpp sobre los pesos originales de Qwen, sin adaptadores ni entrenamiento adicional. La conversión está orientada específicamente a una tarea de clasificación de texto: elegir entre etiquetas predefinidas por el llamante, usando el prompt y las reglas de puntuación propios de Tenvor.

El modelo base Qwen3.5-2B tiene 1.881.825.088 parámetros según los metadatos del Hub, lo que lo sitúa en la gama de 2B, adecuada para inferencia en CPU y GPU de consumo. La conversión excluye explícitamente el proyector de visión y la cabeza de predicción multi-token del modelo original, por lo que el artefacto resultante es estrictamente de texto. La licencia es Apache 2.0, heredada del repositorio original.

La relevancia de esta ficha es doble: por un lado, documenta un artefacto de cuantización con verificación de integridad (hashes SHA256, provenance.json); por otro, advierte de que las comprobaciones realizadas por el autor son funcionales y limitadas, no una evaluación de precisión. Para un desarrollador que evalúe modelos, esto implica que el rendimiento real en clasificación debe validarse por su cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen/Qwen3.5-2B, un transformer de aproximadamente 1.880 millones de parámetros. La información proporcionada no detalla la composición del dataset de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card original de Qwen, que no se incluye en esta conversión. Lo que sí se documenta es el proceso de conversión: Tenvor aplicó llama.cpp sobre la revisión concreta `15852e8c16360a2fea060d615a32b45270f8a8fc` del repositorio original, sin fine-tuning ni adaptadores, y registró hashes, revisión de origen, ajustes del convertidor y versiones de dependencias en `provenance.json`.

La innovación técnica de este artefacto no está en el modelo, sino en el empaquetado: se excluyen el proyector de visión y la cabeza de predicción multi-token, dejando un modelo solo de texto optimizado para clasificación. La cuantización Q4_K_M reduce el peso a un repo de 1,3 GB, lo que facilita el despliegue en entornos con recursos limitados. El autor incluye un archivo `SHA256SUMS` para verificar la integridad del GGUF, la documentación, la licencia y la procedencia.

## Capacidades

- Clasificación de texto entre etiquetas suministradas por el llamante, usando el prompt y las reglas de puntuación de Tenvor.
- Generación de texto conversacional (el tag `conversational` está presente en los metadatos del Hub).
- Inferencia solo de texto: el proyector de visión y la cabeza de predicción multi-token fueron excluidos de la conversión.
- Compatibilidad con llama.cpp y con endpoints compatibles (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible (la visión fue explícitamente eliminada).

## Casos de uso

- Clasificación de tickets de soporte: el modelo recibe un mensaje y un conjunto de etiquetas (por ejemplo, facturación, entrega, técnico) y devuelve la etiqueta asignada según las reglas de Tenvor; es adecuado por su tamaño reducido y su formato GGUF, que permite ejecutarlo en CPU.
- Enrutamiento de correo entrante: integrar el GGUF en un pipeline de llama.cpp para asignar cada correo a un departamento entre etiquetas predefinidas, con verificación de integridad mediante `sha256sum -c SHA256SUMS` antes del despliegue.
- Moderación de contenido por categorías: usar el modelo para clasificar textos de usuario en categorías de riesgo definidas por el equipo, aprovechando que la conversión está pensada para elegir entre etiquetas del llamante.
- Etiquetado de datasets: procesar lotes de textos y asignarles etiquetas de forma automática como paso previo a la revisión humana, dado el bajo coste de inferencia de un modelo de 2B cuantizado a Q4_K_M.
- Clasificación de intención en asistentes conversacionales: determinar la intención del usuario entre un conjunto cerrado de opciones antes de derivar la conversación a un modelo mayor.
- Despliegue en entornos con recursos limitados: servir el modelo en una máquina sin GPU mediante llama.cpp, gracias a los 1,3 GB del repositorio y a la cuantización Q4_K_M.
- Pruebas de integración de endpoints compatibles: usar el artefacto como sustituto local del endpoint `tenvor-classify-flash` en entornos de desarrollo, siempre que se validen las etiquetas esperadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica que las comprobaciones realizadas (asignación de etiquetas de facturación y entrega a dos mensajes de prueba, y coincidencia del medidor de tokens local con el runtime nativo) son verificaciones funcionales limitadas y no una evaluación de precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB para los pesos Q4_K_M, más overhead de contexto y runtime; una estimación conservadora sitúa el total en torno a 2-3 GB según la longitud de contexto configurada.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con al menos 4 GB de VRAM podría alojar el modelo.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas con 4 GB o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp (herramienta usada en la conversión) y runtimes compatibles con GGUF; vLLM, TGI y Ollama no se mencionan en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tenvor/Qwen3.5-2B-Tenvor-GGUF | 1.881.825.088 | no disponible | GGUF Q4_K_M | Apache 2.0 | Conversion solo texto para clasificacion; sin vision ni MTP |
| Qwen/Qwen3.5-2B | no disponible | no disponible | safetensors (original) | Apache 2.0 | Modelo base completo, con vision y cabeza MTP |
| Alternativas de 2B comparables | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- Las verificaciones del autor son funcionales y limitadas (dos mensajes de prueba); no constituyen una evaluación de precisión ni de robustez.
- El modelo está pensado para clasificar entre etiquetas suministradas por el llamante con el prompt y las reglas de Tenvor; usarlo con otro prompt puede degradar los resultados.
- La conversión excluye el proyector de visión y la cabeza de predicción multi-token, por lo que no admite entradas de imagen ni las capacidades asociadas a esa cabeza.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de idioma en la información proporcionada; deben consultarse en la model card original de Qwen.
- La licencia Apache 2.0 permite uso comercial, pero el LICENSE incluido proviene del repositorio original y conviene revisarlo junto con la model card de Qwen para conocer las condiciones completas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación por parte de la comunidad.
- Para producción, es imprescindible ejecutar `sha256sum -c SHA256SUMS` y validar el rendimiento de clasificación con un conjunto de evaluación propio.

## Enlaces

- Hugging Face: https://huggingface.co/Tenvor/Qwen3.5-2B-Tenvor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- llama.cpp: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Provenance: https://huggingface.co/Tenvor/Qwen3.5-2B-Tenvor-GGUF/blob/main/provenance.json
