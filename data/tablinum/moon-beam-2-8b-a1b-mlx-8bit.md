# tablinum/Moon-Beam-2-8B-A1B-MLX-8bit

## Resumen

Moon-Beam 2 · 8B-A1B · MLX 8-bit es una cuantización de 8 bits del checkpoint final (Stage 3) de Moon-Beam 2, un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por el usuario tablinum. El modelo cuenta con 7.893.355.648 parámetros totales (aproximadamente 8B) y activa cerca de 1B por token, lo que lo sitúa en la categoría de modelos MoE eficientes en cómputo. Esta versión concreta está empaquetada para MLX, el framework de Apple para ejecución en silicio de Apple (Metal), lo que la hace relevante para desarrolladores que quieran desplegar el modelo localmente en equipos Mac.

La relevancia de esta ficha radica en que se trata de una cuantización específica para un ecosistema (MLX) y un hardware (Apple Silicon) concreto, no de un modelo base nuevo. El autor publica además las versiones en pesos completos, GGUF, NVFP4 y MLX 4-bit, lo que permite elegir el formato según el entorno de despliegue. La licencia MIT facilita el uso comercial, aunque el modelo solo declara soporte para inglés.

El modelo base sigue una arquitectura híbrida denominada `bailing_hybrid` según los tags de Hugging Face, e incorpora un modo de dos pasadas (two-pass loop) cuya implementación completa está disponible en el release de pesos completos. Esta cuantización de 8 bits con cuantización afín y tamaño de grupo 64 ocupa 8,87 GB en dos shards de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida (`bailing_hybrid`), transformer con expertos |
| Parametros totales | 7.893.355.648 (aprox. 8B) |
| Parametros activos | aprox. 1B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64 (esta versión); existen variantes GGUF, NVFP4 y MLX 4-bit mix |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 2 shards, 8,87 GB |

## Arquitectura y entrenamiento

La arquitectura es una MoE híbrida etiquetada como `bailing_hybrid`, con 8B parámetros totales y aproximadamente 1B activos por token. El modelo incorpora un mecanismo de dos pasadas (two-pass loop) cuyo código de implementación se distribuye en el release de pesos completos, no en esta cuantización. El checkpoint utilizado es el final del Stage 3 del entrenamiento de Moon-Beam 2.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de atención (linear attention, decodificación especulativa u otras) más allá del mencionado bucle de dos pasadas. La cuantización de esta build es afín de 8 bits con tamaño de grupo 64, lo que reduce el peso a 8,87 GB manteniendo precisión relativamente alta frente a cuantizaciones de 4 bits.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento aritmético básico: la validación del autor muestra que responde correctamente a "What is 17 times 23?" devolviendo 391 en 14 tokens generados.
- Modo de dos pasadas (two-pass loop) disponible en el release de pesos completos, no descrito en detalle en esta cuantización.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades de visión o audio: no disponibles.
- Modo thinking: no disponible en la información.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: gracias al formato MLX y a sus 8,87 GB de pesos, el modelo puede cargarse en equipos Mac con memoria unificada suficiente usando `mlx_lm.generate`, sin necesidad de GPU dedicada.
- Prototipado rápido de asistentes conversacionales en inglés: el pipeline `text-generation` y el tag `conversational` permiten integrarlo en aplicaciones de chat multi-turno con una huella de memoria moderada.
- Experimentación con arquitecturas MoE en entornos de investigación: al activar solo ~1B parámetros por token, es útil para estudiar el comportamiento de modelos MoE con presupuesto de cómputo reducido.
- Evaluación comparativa de cuantizaciones: al existir versiones GGUF, NVFP4, MLX 4-bit y MLX 8-bit del mismo checkpoint, sirve para medir el impacto de la cuantización en calidad y latencia sobre una misma base.
- Tareas de generación de texto y respuesta a preguntas simples en inglés: adecuado para demos, pruebas de concepto y entornos educativos donde no se requiere multilingüismo.
- Procesamiento por lotes en CPU con MLX: la validación del autor se realizó con el backend CPU de MLX en Linux, lo que indica que puede ejecutarse sin Metal en entornos de validación o CI.
- Integración en pipelines de generación de texto con licencia permisiva: la licencia MIT permite incorporarlo en productos comerciales sin restricciones de atribución más allá de las habituales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación reportada por el autor es cualitativa: el modelo cargó y generó texto en Linux con el backend CPU de MLX 0.32.4 y mlx-lm 0.32.2, respondiendo "391" a la pregunta "What is 17 times 23?" en 14 tokens generados, con un pico de memoria de 8,94 GB. El rendimiento en Apple Silicon y la precisión en contexto largo aún no se han medido para esta build.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 8,87 GB; el pico de memoria medido por el autor fue de 8,94 GB durante la generación.
- GPU recomendadas: no se especifican GPU dedicadas; el formato MLX está orientado a Apple Silicon (Metal). El autor validó en CPU con backend MLX en Linux.
- ¿Cabe en GPU de consumo? No hay datos para GPU NVIDIA/AMD; en Apple Silicon requiere memoria unificada de al menos ~9-10 GB, por lo que encaja en Mac con 16 GB o más.
- Opciones de despliegue: `mlx_lm.generate` (mlx-lm 0.32.2) con MLX 0.32.4; para otras plataformas existen las variantes GGUF (llama.cpp/Ollama) y NVFP4 publicadas por el mismo autor.
- Latencia y throughput: no disponibles; el autor indica que el rendimiento en Apple Silicon está pendiente de medir.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de contexto que permitan una comparación cuantitativa fiable con otros modelos MoE de tamaño similar. La siguiente tabla recoge únicamente los datos verificables de esta build frente a sus propias variantes de cuantización publicadas por el mismo autor.

| Modelo | Parametros | Cuantizacion | Formato | Licencia |
|---|---|---|---|---|
| Moon-Beam-2-8B-A1B-MLX-8bit | 8B (1B activos) | 8-bit affine, group 64 | MLX safetensors | MIT |
| Moon-Beam-2-8B-A1B-MLX (4-bit mix) | 8B (1B activos) | 4-bit mix | MLX safetensors | MIT |
| Moon-Beam-2-8B-A1B-GGUF | 8B (1B activos) | GGUF (varias) | GGUF | MIT |
| Moon-Beam-2-8B-A1B-NVFP4 | 8B (1B activos) | NVFP4 | safetensors | MIT |
| Moon-Beam-2-8B-A1B (full) | 8B (1B activos) | sin cuantizar | safetensors | MIT |

Comparación con modelos de otros autores: no disponible en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte para inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto: la longitud de contexto no se especifica y la precisión en contexto largo no se ha medido para esta build.
- Rendimiento sin verificar: el autor indica explícitamente que el rendimiento en Apple Silicon y la precisión en contexto largo están pendientes de evaluación.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad; como todo modelo generativo, puede producir contenido incorrecto.
- Sesgos: no se documentan sesgos conocidos ni la composición del dataset de entrenamiento, lo que impide evaluar riesgos de sesgo.
- Cuantización: la versión de 8 bits puede degradar ligeramente la calidad frente a los pesos completos; no se han publicado métricas comparativas.
- Bucle de dos pasadas: la implementación del two-pass loop no está incluida en esta cuantización, sino en el release de pesos completos; usarla requiere código adicional.
- Licencia: MIT permite uso comercial, pero conviene revisar las condiciones de los pesos base y de las dependencias (MLX, mlx-lm).
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit
- Pesos completos (modelo base): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- GGUF y builds del bucle: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- NVFP4: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- MLX 4-bit mix: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX
- Release de pesos completos (checkpoint Stage 3 y two-pass loop): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B/tree/0c0fc64b54a4cf5430807dc71f9b2300bba76128
- Digests de pesos (SHA256SUMS): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit/blob/main/SHA256SUMS
