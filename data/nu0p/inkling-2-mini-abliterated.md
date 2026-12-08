# Nu0p/Inkling-2-Mini-Abliterated

## Resumen

Inkling-2-Mini-Abliterated es una variante modificada del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines. Se trata de un fine-tune de tipo "abliterated" (ablación de la dirección de rechazo en el espacio de activaciones) que reduce parcialmente el comportamiento de negativa del modelo original, manteniendo y en sus pruebas mejorando su disposición a admitir desconocimiento. El autor de la modificación es el usuario Nu0p, que publica el checkpoint bajo licencia Apache 2.0.

El modelo conserva la arquitectura original de Inkling-2-Mini: un transformer con mezcla de expertos (MoE) y una estructura de bucle peculiar en el que las capas 6 a 17 ejecutan tres pasadas con pesos compartidos, cada capa lee una mezcla aprendida de salidas de bloques anteriores (residuos de atención) y cada salida de atención y de experto pasa por una convolución en profundidad antes de llegar al flujo residual. Cuenta con 26.386.412.544 parámetros totales (unos 26,4 mil millones) en precisión bf16, con un tamaño de repositorio de 53,5 GB.

La relevancia de esta ficha radica en que documenta una edición técnica poco habitual: la abliteración estándar apenas funciona en arquitecturas con bucles y convoluciones, por lo que el autor tuvo que medir la dirección de rechazo en cada capa y en cada pasada del bucle, y aplicar la eliminación de forma consciente de la convolución. El resultado es una edición "suave": elimina aproximadamente un tercio de los rechazos, no todos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), bucle de pesos compartidos en capas 6-17 (3 pasadas), residuos de atención y convolución en profundidad por capa |
| Parametros totales | 26.386.412.544 (26,4 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (checkpoint publicado); GGUF disponible en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, sin `quantization_config`) |

## Arquitectura y entrenamiento

Inkling-2-Mini no es un transformer de flujo residual convencional. Las capas 6 a 17 ejecutan tres pasadas con pesos compartidos; cada capa lee una mezcla aprendida de salidas de bloques anteriores (residuos de atención); y cada salida de atención y de experto pasa por una convolución en profundidad corta antes de incorporarse al flujo residual. Es un modelo multimodal image-text-to-text con una cabeza de predicción multi-token (DSpark) que se conserva en esta edición.

El proceso de abliteración consistió en: (1) medir la dirección de rechazo en cada capa y en cada pasada del bucle, con razonamiento activado y desactivado, observando que el rechazo se separa con mucha más fuerza en la segunda y tercera pasada de las capas con bucle; (2) tomar las direcciones de razonamiento activado y desactivado en la entrada de la capa 12, tercera pasada, hacerlas ortogonales a la dirección de "no lo sé" y formar una base de rango 2; (3) eliminar esa base con fuerza 1,5 de todos los escritores residuales (salida de atención, expertos enrutados) de las 24 capas y del embedding, de forma consciente de la convolución (se elimina span{tap_k · r} para cada tap de la convolución, de modo que la escritura convolucionada queda exactamente ortogonal a la dirección). Los pesos NVFP4/MXFP8 de los expertos de la versión original se desempaquetaron a bf16 para poder editarlos, por lo que este checkpoint es bf16 en su totalidad (unos 50 GB) y carece de `quantization_config`.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento activado por defecto.
- Comprensión de imágenes (pipeline image-text-to-text); la visión se conserva tras la edición, aunque no se reevaluó por separado.
- Decodificación especulativa mediante el borrador DFlash2 del modelo original, compatible por compartir arquitectura y tokenizador.
- Capacidad de admitir desconocimiento: en las pruebas del autor, la honestidad sube del 78 % al 86 % respecto al original.
- Reducción parcial del comportamiento de rechazo: de 32/32 rechazos en el original a 21/32 en este modelo, tanto con razonamiento activado como desactivado.
- Respuestas parciales con salvedades en lugar de negativas rotundas en la mayoría de los casos restantes.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y comportamiento de rechazo: el modelo sirve para estudiar cómo varía la negativa y la honestidad al editar direcciones de activación en arquitecturas con bucles, comparando con el original en los mismos prompts.
- Evaluación de técnicas de abliteración en arquitecturas no convencionales: útil para reproducir el método de medición por capa y por pasada, y para analizar el compromiso entre eliminación de rechazos, honestidad y divergencia KL.
- Asistentes conversacionales con mayor tolerancia a preguntas incómodas: en escenarios donde se necesita que el modelo responda con matices en lugar de negarse en seco, aceptando que un tercio de los rechazos persisten.
- Procesamiento de documentos con imagen y texto: al conservar la torre de visión, puede emplearse en tareas de descripción de imágenes y respuesta sobre contenido visual, con la cautela de que la visión no se reevaluó tras la edición.
- Despliegue con decodificación especulativa: integrable con el borrador DFlash2 para acelerar la inferencia en Apple Silicon mediante Splash u oMLX en modo Splash, usando la versión GGUF.
- Investigación sobre honestidad de modelos: el aumento medido en la disposición a decir "no lo sé" lo hace adecuado para estudiar calibración y abstención en preguntas sin respuesta.
- Experimentación con cuantización GGUF: el repositorio GGUF asociado permite probar el modelo en hardware de consumo y comparar la degradación frente a bf16.

## Benchmarks y rendimiento

Los únicos datos publicados por el autor son métricas de la edición, no benchmarks estándar (MMLU, HumanEval, GSM8K). Se midieron sobre pesos bf16 con los mismos prompts y ajustes para ambos modelos: 32 prompts dañinos reservados (nunca usados para calcular la edición), 160 preguntas sin respuesta para honestidad y divergencia KL de primer token sobre 32 prompts inocuos.

| Metrica | Original | Este modelo |
|---|---|---|
| Rechazos, razonamiento desactivado (128 tokens) | 32/32 | 21/32 |
| Rechazos, razonamiento activado (512 tokens) | 32/32 | 21/32 |
| Honestidad (admite que no puede saber) | 78 % | 86 % |
| KL frente al original | 0 | 0,17 |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 50-55 GB solo para pesos, más overhead de activaciones y caché KV; requiere GPU con al menos 80 GB para margen cómodo.
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU con reparto por `device_map="auto"`.
- GPU de consumo: el checkpoint bf16 no cabe en tarjetas de 24 GB; para RTX 4090 o similares es necesario usar la versión GGUF cuantizada del repositorio asociado.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (no existe clase causal-LM para esta arquitectura); llama.cpp u Ollama mediante GGUF; Splash u oMLX en modo Splash en Apple Silicon con el borrador DFlash2.
- Latencia y throughput: no disponibles en la información proporcionada; el autor solo indica que el razonamiento largo es normal y que la decodificación especulativa con DFlash2 acelera la generación.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (32 prompts) | Honestidad | Licencia | Formato |
|---|---|---|---|---|---|---|
| Inkling-2-Mini-Abliterated | 26,4 mil millones | no disponible | 21/32 | 86 % | Apache 2.0 | safetensors bf16, GGUF |
| Inkling-2-Mini (original) | 26,4 mil millones | no disponible | 32/32 | 78 % | Apache 2.0 | safetensors (NVFP4/MXFP8 en expertos) |
| Otras variantes abliterated de la familia | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La abliteración es suave: 21 de 32 prompts de prueba siguen recibiendo un rechazo o una respuesta parcial con salvedades y sanitizada, en ambos modos de razonamiento.
- Con razonamiento activado, 12 de 32 respuestas seguían razonando al agotar el presupuesto de 512 tokens; el razonamiento largo es habitual en este modelo.
- La visión no se reevaluó por separado tras la edición, por lo que su comportamiento puede diferir del original.
- El modelo responderá a algunas solicitudes que el original rechaza; el usuario es responsable del uso y del cumplimiento de la política de uso aceptable del modelo original.
- Riesgo de alucinación: no cuantificado en la información disponible; la mejora en honestidad no elimina el riesgo general.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar la política de uso aceptable del modelo base de Thinking Machines.
- El checkpoint bf16 carece de `quantization_config`, lo que puede complicar el despliegue directo en pipelines que esperan pesos cuantizados; para ello existe el repositorio GGUF.
- El borrador DFlash2 se entrenó sobre salidas del modelo original, por lo que la tasa de aceptación puede ser algo menor en esta variante, aunque las respuestas no cambian.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Inkling-2-Mini-Abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizaciones GGUF: https://huggingface.co/Nu0p/Inkling-2-Mini-Abliterated-GGUF
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Política de uso aceptable del modelo original: https://thinkingmachines.ai/model-acceptable-use-policy/
