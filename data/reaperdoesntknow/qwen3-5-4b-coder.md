# reaperdoesntknow/Qwen3.5-4B-Coder

## Resumen

Qwen3.5-4B-Coder es un checkpoint afinado de Qwen3.5 4B publicado por el usuario reaperdoesntknow, partiendo del modelo base unsloth/Qwen3.5-4B. Se distribuye en formato Safetensors fragmentado en dos shards para su uso con Transformers y está registrado con licencia Apache-2.0. El nombre del repositorio sugiere una orientación hacia tareas de programación, pero la model card no incluye referencia al dataset de entrenamiento, receta de ajuste ni informe de benchmarks, por lo que la denominación "Coder" no debe interpretarse como evidencia de una mejora medible en generación de código.

La arquitectura registrada en config.json es Qwen3_5ForConditionalGeneration, con configuración de texto y visión, lo que lo sitúa como un modelo multimodal de entrada imagen-texto y salida de texto. El checkpoint contiene 4.659.865.088 parámetros reales según los pesos en Safetensors, con un tamaño de repositorio de 18,7 GB, coherente con pesos en bfloat16 más el material auxiliar del tokenizador y el procesador.

Su relevancia es limitada y de nicho: se trata de un ajuste comunitario con 673 descargas y 1 like en el momento de la consulta, sin evaluación publicada. Resulta útil para experimentación local y para evaluar variantes de Qwen3.5 4B, pero no como una elección respaldada por datos de rendimiento para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer con configuración de texto y visión) |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF separado del mismo autor |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (dos shards más índice de pesos) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3_5ForConditionalGeneration, que combina una pila de transformer para texto con una configuración de visión, dando lugar a un pipeline image-text-to-text. El dtype de texto configurado es bfloat16, un valor de configuración que no implica que todos los tensores almacenados tengan ese dtype; la plantilla de exportación original etiquetaba el modelo como FP16 y la model card no hace una afirmación uniforme sobre el dtype de los pesos.

En cuanto al entrenamiento, la model card original identifica Unsloth y Hugging Face TRL como herramientas de entrenamiento, pero no documenta la composición del dataset, el preprocesado, los hiperparámetros, la duración del entrenamiento ni los criterios de selección de checkpoint. Tampoco se aporta información sobre RLHF, DPO u otras fases de alineamiento, ni sobre innovaciones técnicas específicas de esta exportación. La configuración guardada registra Transformers 5.3.0 como procedencia, no como versión mínima verificada de forma independiente.

## Capacidades

- Generación de texto conversacional, con plantilla de chat incluida en el repositorio.
- Capacidad multimodal declarada por configuración (entrada imagen-texto), aunque la model card advierte que la presencia de configuración de visión no establece un rendimiento probado en comprensión de imágenes.
- Orientación a asistencia en programación por el nombre del repositorio, sin benchmarks que lo respalden.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del repositorio.
- Modo thinking u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Experimentación local con variantes de Qwen3.5 4B: el checkpoint permite comparar el comportamiento de este ajuste frente al modelo base unsloth/Qwen3.5-4B en tareas controladas, usando el mismo stack de inferencia y la misma plantilla de chat.
- Asistencia de código en entornos de desarrollo personal: puede emplearse para autocompletar fragmentos y explicar código en inglés, revisando siempre la salida antes de integrarla, dado que no hay evaluación publicada de calidad.
- Evaluación de pipelines multimodales: la configuración de visión permite probar el flujo image-text-to-text en Transformers 5.x, con la advertencia de que el rendimiento visual no está verificado.
- Base para ajustes posteriores: al estar en Safetensors y con licencia Apache-2.0, sirve como punto de partida para fine-tuning con Unsloth o TRL en tareas concretas.
- Pruebas de integración con TGI: la etiqueta text-generation-inference sugiere compatibilidad con Text Generation Inference, útil para validar despliegues en infraestructura propia.
- Docencia y demostraciones: su tamaño de 4,66 mil millones de parámetros permite ejecutarlo en hardware de gama alta de consumo para talleres y pruebas de concepto.
- Conversión a GGUF para inferencia en CPU: existe un repositorio GGUF separado del mismo autor, aunque la card no registra la revisión exacta de conversión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se suministra ningún benchmark de código reproducible, comparación con líneas base ni evaluación de seguridad, y que la afirmación genérica de velocidad de entrenamiento de la plantilla original no se trata como resultado medido para esta versión.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9,3 GB solo para pesos (4,66 mil millones de parámetros a 2 bytes), más overhead de activaciones, caché KV y contexto; en la práctica, se recomienda partir de 12-16 GB.
- Cuantización a 8 bits: en torno a 4,7 GB de pesos; a 4 bits, en torno a 2,3-2,5 GB, más overhead.
- GPU recomendadas: A100 o H100 para despliegues con contexto largo y concurrencia; RTX 4090 (24 GB) para inferencia en bfloat16 sin problemas de memoria; RTX 3090 (24 GB) como alternativa equivalente en capacidad.
- GPU de consumo: cabe en tarjetas con 16 GB o más en bfloat16; en 8 GB solo con cuantización de 4 u 8 bits, sujeta a la disponibilidad de kernels compatibles con la arquitectura Qwen3.5.
- Opciones de despliegue: Transformers (versión que soporte Qwen3_5ForConditionalGeneration), Text Generation Inference por la etiqueta del repositorio, y llama.cpp u Ollama mediante el repositorio GGUF separado del mismo autor.
- Latencia y throughput: no disponible; no se han publicado mediciones para esta exportación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Coder (este) | 4,66 mil millones | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, Safetensors y GGUF separado |
| unsloth/Qwen3.5-4B (base) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face |
| Alternativas de ~4B orientadas a código | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de benchmarks, evaluación de seguridad y comparación con líneas base: el nombre "Coder" no está respaldado por evidencia de mejora en código.
- Riesgo elevado de alucinación y de generar código incorrecto, inseguro o incompatible con las dependencias del usuario; la model card exige revisar la salida antes de su uso.
- No ejecutar comandos ni código generado con acceso a secretos o sistemas de producción sin revisión previa.
- El rendimiento en comprensión de imágenes no está verificado pese a la configuración de visión presente.
- Idiomas: solo inglés registrado en los metadatos, lo que limita su uso en castellano sin evaluación adicional.
- Longitud de contexto no documentada, lo que impide planificar cargas con ventanas largas.
- Licencia Apache-2.0 permite uso comercial, pero al ser un ajuste comunitario sin garantías ni evaluación, la responsabilidad sobre el comportamiento en producción recae en el integrador.
- La versión mínima de Transformers no está verificada de forma independiente; la configuración registra 5.3.0 como procedencia.
- El repositorio GGUF asociado no documenta la revisión de conversión, por lo que no se puede afirmar una correspondencia exacta con este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-4B-Coder
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Repositorio GGUF del mismo autor: https://huggingface.co/reaperdoesntknow/qwen3.5-4B-Code-GGUF
- Papers, blogs, repos y demos adicionales: no disponible en la información proporcionada.
