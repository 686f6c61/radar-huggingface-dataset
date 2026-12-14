# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un ajuste fino (fine-tune) del checkpoint Qwen3.5-4B publicado por el usuario reaperdoesntknow bajo licencia Apache-2.0. El modelo base registrado es unsloth/Qwen3.5-4B, y el autor lo distribuye en formato Safetensors fragmentado en dos shards para su uso con Transformers. A pesar del nombre "Coder", la model card no incluye referencia al dataset de entrenamiento, la receta de ajuste ni ningún informe de benchmarks, por lo que el nombre por sí solo no debe interpretarse como evidencia de una mejora en rendimiento de código.

El modelo tiene 4.659.865.088 parámetros según los metadatos del Hub (aproximadamente 4,66 mil millones) y una arquitectura etiquetada como Qwen3_5ForConditionalGeneration, con configuración de texto y visión. El pipeline declarado es image-text-to-text, lo que indica que la arquitectura base incorpora capacidades multimodales, aunque la model card advierte explícitamente que la presencia de configuración de visión no establece un rendimiento probado en comprensión de imágenes.

Su relevancia actual es limitada pero concreta: se trata de un checkpoint de 4B ejecutable en hardware de consumo, con licencia permisiva y compatible con el ecosistema Transformers, orientado a experimentación local en asistencia de código. No obstante, la ausencia de documentación de entrenamiento y de evaluaciones reproducibles exige tratarlo como un artefacto experimental más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con configuración de texto y visión) |
| Parametros totales | 4.659.865.088 (~4,66 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF separado del mismo autor |
| Idiomas soportados | inglés (según metadatos del repositorio) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (dos shards, con índice de pesos, tokenizer, configuración de processor y plantilla de chat) |

## Arquitectura y entrenamiento

La arquitectura registrada en config.json es Qwen3_5ForConditionalGeneration, con una configuración que incluye componentes de texto y de visión. El dtype de texto configurado es bfloat16, aunque la model card aclara que este es un valor de configuración y no una afirmación de que todos los tensores almacenados tengan ese dtype; la plantilla de exportación original etiquetaba el modelo como FP16. La configuración guardada registra Transformers 5.3.0 como procedencia, no como versión mínima probada de forma independiente.

En cuanto al entrenamiento, la model card original identifica Unsloth y Hugging Face TRL como herramientas de entrenamiento, pero no documenta la composición del dataset, el preprocesado, los hiperparámetros, la duración del entrenamiento ni los criterios de selección de checkpoints. Tampoco se aporta información sobre RLHF, DPO u otras fases de alineamiento. La afirmación genérica sobre velocidad de entrenamiento de la plantilla original no se trata como resultado medido para esta release. No se describe ninguna innovación técnica específica de este ajuste.

## Capacidades

- Generación de texto conversacional, con plantilla de chat incluida en el repositorio.
- Asistencia de código: el nombre del repositorio sugiere orientación a programación, pero no hay evaluación publicada que lo respalde.
- Configuración multimodal (texto e imagen) presente en la arquitectura, sin rendimiento de visión verificado.
- Compatibilidad con endpoints (etiqueta endpoints_compatible) y con text-generation-inference según los tags del Hub.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no documentadas; el metadato de idioma solo declara inglés.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Experimentación local con asistencia de código: el modelo cabe en GPUs de consumo por su tamaño de ~4,66B parámetros, lo que permite probar sugerencias de código en un portátil o estación de trabajo sin infraestructura dedicada.
- Evaluación comparativa de fine-tunes: útil como punto de partida para medir, con un harness propio, si el ajuste aporta mejoras frente al modelo base unsloth/Qwen3.5-4B en tareas de programación.
- Prototipado de asistentes de chat técnicos: la plantilla de chat incluida permite montar un endpoint conversacional con Transformers o text-generation-inference para pruebas internas.
- Generación de borradores de código en entornos de desarrollo: integrable en extensiones de editor o scripts de CLI para autocompletar funciones, siempre con revisión humana antes de ejecutar el código generado.
- Investigación sobre fine-tuning con Unsloth y TRL: sirve como ejemplo de exportación de un checkpoint ajustado sobre una base Qwen3.5, útil para estudiar el formato de publicación y la configuración resultante.
- Pruebas de pipelines multimodales: la configuración de visión permite experimentar con entradas image-text-to-text, aunque sin garantías de calidad y requiriendo evaluación propia.
- Docencia y talleres: su licencia Apache-2.0 y su tamaño moderado lo hacen adecuado para ejercicios de despliegue de modelos en local sin coste de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se suministra ningún benchmark de código reproducible, comparación con baseline ni evaluación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamaño (no medida para este checkpoint), en bfloat16 los ~4,66B parámetros ocuparían del orden de 9-10 GB solo en pesos, más overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits el requisito bajaría sustancialmente, pero no se han publicado medidas para este repositorio.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar viabilidad en GPUs de consumo con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en bfloat16), pero no hay confirmación del autor.
- ¿Cabe en GPU de consumo? Probable en bfloat16 en GPUs de 24 GB; en cuantización, en GPUs de 8-12 GB. Sin verificación publicada.
- Opciones de despliegue: Transformers (formato nativo del repositorio), text-generation-inference (según tags) y llama.cpp/Ollama mediante el repositorio GGUF separado del mismo autor, cuya revisión de conversión exacta no está registrada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Coder (este) | ~4,66B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (Safetensors) y GGUF separado |
| unsloth/Qwen3.5-4B (base) | no disponible en la información | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas de ~4B orientadas a código | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría; la comparación más directa es con su propio modelo base, para el que tampoco se han aportado métricas en esta información.

## Limitaciones y advertencias

- Ausencia total de documentación de entrenamiento: sin dataset, hiperparámetros ni criterios de selección de checkpoint, la reproducibilidad es nula.
- Sin benchmarks ni evaluación de seguridad: no hay evidencia publicada de que el ajuste mejore el rendimiento en código respecto al modelo base.
- Riesgo de alucinación y de código incorrecto o inseguro: la model card recomienda revisar y probar el código generado antes de usarlo y no ejecutar comandos con acceso a secretos o sistemas de producción sin revisión.
- Capacidad de visión no verificada: la configuración multimodal existe, pero no se ha probado el comportamiento de comprensión de imágenes en este checkpoint.
- Idioma: solo se declara inglés en los metadatos; el rendimiento en castellano no está documentado.
- Longitud de contexto no especificada, lo que impide planificar cargas con prompts largos.
- Licencia Apache-2.0: permisiva para uso comercial, pero el usuario debe verificar las obligaciones de atribución y las condiciones del modelo base upstream.
- Repositorio con muy poca tracción (628 descargas, 1 like) y sin mantenimiento documentado más allá de la actualización de diciembre de 2026; tratar como artefacto experimental.
- La relación exacta entre este checkpoint y el repositorio GGUF del mismo autor no está registrada, por lo que no se puede garantizar que los pesos cuantizados correspondan a la misma revisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF del mismo autor: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
