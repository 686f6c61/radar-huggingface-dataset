# PekhPekhPekh/qwen2-vl-7b-instruct_w_halluvl_dpo

## Resumen

qwen2-vl-7b-instruct_w_halluvl_dpo es un ajuste fino supervisado del modelo multimodal Qwen2-VL-7B-Instruct, desarrollado por el usuario PekhPekhPekh. Su objetivo concreto es reducir las alucinaciones inducidas por el prompt en modelos de visión-lenguaje (LVLM), es decir, aquellas respuestas en las que el modelo ignora el contenido visual y responde condicionado por sesgos o afirmaciones presentes en la pregunta del usuario. El ajuste se basa en el método HalluVL-DPO<sub>w</sub> (weighted), presentado en el artículo de NeurIPS 2026 *When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs*.

El modelo conserva la arquitectura y el tamaño del original: 8.291.375.616 parámetros totales (aproximadamente 8,3 mil millones), pesos en safetensors y licencia Apache 2.0. La intervención se limita a un entrenamiento DPO con LoRA sobre el modelo de lenguaje, posteriormente fusionado en los pesos completos, por lo que la huella de memoria y los requisitos de despliegue son idénticos a los de Qwen2-VL-7B-Instruct.

Es relevante para quienes despliegan asistentes visuales en entornos donde el usuario puede introducir afirmaciones erróneas sobre la imagen (por ejemplo, "¿por qué el coche rojo está aparcado en doble fila?" cuando no hay ningún coche rojo). El ajuste busca que el modelo priorice la evidencia visual frente a la premisa del prompt, sin alterar el resto de capacidades del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision encoder + LLM decoder), base Qwen2-VL |
| Parametros totales | 8.291.375.616 (aproximadamente 8,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2-VL-7B-Instruct) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos publicados en safetensors; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 16,6 GB |
| Modalidad | image-text-to-text (entrada imagen + texto, salida texto) |
| Modelo base | Qwen/Qwen2-VL-7B-Instruct |
| Tipo de ajuste | DPO con LoRA fusionado (fine-tune) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2-VL-7B-Instruct, un transformer multimodal con un codificador visual y un decodificador de lenguaje de aproximadamente 7 mil millones de parámetros. Sobre esa base se aplica un ajuste DPO (β = 0,1) con LoRA sobre el modelo de lenguaje, con rango 64, alpha 128, tamano de lote 16, tasa de aprendizaje 2e-6 y una época de entrenamiento. Los pesos LoRA se fusionan posteriormente en el modelo completo, de modo que la inferencia no requiere adaptadores adicionales.

El conjunto de entrenamiento consiste en 20.000 pares de preferencia generados por el propio Qwen2-VL-7B-Instruct. La innovación del método HalluVL-DPO<sub>w</sub> es la ponderación de cada par por su "informatividad", medida como la brecha semántica entre la respuesta elegida y la rechazada. Así, los pares que discriminan mejor entre respuestas fieles a la imagen y respuestas contaminadas por el prompt reciben mayor peso en la pérdida DPO. El objetivo declarado es mitigar las alucinaciones inducidas por el prompt, no las alucinaciones visuales genéricas.

## Capacidades

- Generación de texto condicionada por imagen: descripción de escenas, respuesta a preguntas visuales y razonamiento sobre el contenido de una o varias imágenes.
- Mitigación de alucinaciones inducidas por el prompt: el ajuste busca que el modelo contraste las premisas del usuario con la evidencia visual.
- Conversación multi-turno con historial de mensajes mediante la plantilla de chat de Qwen2-VL.
- Procesamiento de vídeo, ya que el pipeline de uso del modelo base incluye `process_vision_info` con soporte de vídeos.
- Compatibilidad con Text Generation Inference y endpoints compatibles, según las etiquetas del repositorio.
- Capacidades multilingües: no disponibles en la información proporcionada; se heredan las del modelo base sin verificación específica.
- Tool calling y function calling: no documentado en la información disponible.
- Modo de razonamiento explícito (thinking): no documentado en la información disponible.

## Casos de uso

- Moderación de contenido visual con preguntas capciosas: en plataformas donde los usuarios describen imágenes de forma tendenciosa, el modelo responde ateniéndose a lo que realmente muestra la imagen, lo que reduce falsos positivos derivados de la premisa del prompt.
- Asistencia a personas con discapacidad visual: al recibir preguntas del tipo "¿el semáforo está en verde?", el ajuste DPO favorece la verificación visual frente a la aceptación de la premisa, un fallo crítico en este contexto.
- Verificación de inventario y logística: preguntas como "¿cuántas cajas rojas faltan en el palé?" se responden comprobando la imagen en lugar de asumir la cifra implícita en la pregunta.
- Análisis de imágenes médicas o técnicas asistido: en entornos donde el técnico formula hipótesis en la pregunta, el modelo tiende a describir los hallazgos visibles sin confirmar la hipótesis por defecto; requiere validación humana en cualquier caso.
- Atención al cliente con adjuntos de imagen: el modelo gestiona conversaciones multi-turno con imágenes adjuntas (capturas de errores, fotos de producto dañado) manteniendo la fidelidad a lo mostrado.
- Evaluación de sistemas de visión-lenguaje: sirve como referencia comparativa frente al modelo base para medir la reducción de alucinaciones inducidas por prompt en pipelines de evaluación propios.
- Procesamiento de vídeo para descripción de eventos: al heredar el soporte de vídeo del modelo base, puede describir secuencias y responder preguntas sobre ellas con la misma mitigación de sesgo del prompt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas del ajuste ni comparaciones numéricas con el modelo base.

## Requisitos de hardware

- VRAM estimada en precisión completa (fp16/bf16): aproximadamente 16,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 24 GB o más para inferencia cómoda con imágenes de resolución alta.
- GPU de datacenter recomendadas: A100 (40/80 GB), H100, L40S, A10G (24 GB) para despliegue con margen.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bf16 con imágenes de tamano moderado; en GPUs de 16 GB o menos es necesario cuantizar.
- Cuantización: al publicarse en safetensors, es compatible con cuantización mediante las herramientas estándar de transformers y con formatos derivados (por ejemplo, GGUF) generados por el usuario; no se distribuyen versiones cuantizadas en el repositorio.
- Opciones de despliegue: transformers (código de ejemplo incluido en la model card), Text Generation Inference (etiqueta `text-generation-inference`), endpoints compatibles; llama.cpp u Ollama requerirían conversión previa a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PekhPekhPekh/qwen2-vl-7b-instruct_w_halluvl_dpo | 8,3 mil millones | no disponible | Mitigacion de alucinaciones inducidas por prompt via DPO ponderado | Apache 2.0 | Hugging Face (2 descargas) |
| Qwen/Qwen2-VL-7B-Instruct | 8,3 mil millones | no disponible en esta ficha | Modelo base multimodal sin ajuste anti-alucinacion | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2-VL-2B-Instruct | aproximadamente 2 mil millones | no disponible en esta ficha | Version reducida del mismo linaje, menor coste de despliegue | Apache 2.0 | Hugging Face |

La comparación directa de rendimiento con el modelo base no puede cuantificarse porque no se han publicado métricas en la información disponible. La diferencia funcional documentada es el procedimiento de ajuste (20.000 pares de preferencia ponderados, DPO con LoRA fusionado), no un cambio de arquitectura ni de tamano.

## Limitaciones y advertencias

- El ajuste se dirige específicamente a alucinaciones inducidas por el prompt; no hay evidencia en la información disponible de que reduzca otros tipos de alucinación visual (objetos inexistentes, errores de conteo, atributos mal identificados).
- No se han publicado evaluaciones cuantitativas: no es posible afirmar la magnitud de la mejora frente al modelo base ni descartar regresiones en otras tareas.
- Los pares de preferencia fueron generados por el propio Qwen2-VL-7B-Instruct, lo que puede introducir sesgos del generador en la distribución de entrenamiento.
- El modelo tiene un uso muy limitado (2 descargas, 0 likes) y fue creado recientemente; no cuenta con validación independiente de la comunidad.
- Idiomas soportados no documentados: el comportamiento en castellano u otros idiomas distintos del inglés no está verificado.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe asumir la responsabilidad de validar el comportamiento en su dominio, especialmente en aplicaciones sensibles (salud, seguridad, accesibilidad).
- En aplicaciones críticas, las respuestas deben validarse con revisión humana; el ajuste reduce un tipo de error pero no elimina el riesgo de alucinación.
- No se documentan limitaciones de contexto específicas más allá de las heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PekhPekhPekh/qwen2-vl-7b-instruct_w_halluvl_dpo
- Modelo base: https://huggingface.co/Qwen/Qwen2-VL-7B-Instruct
- Artículo citado: Khayatan, Parekh, Dapogny, Shukor, Newson y Cord, *When Prompts Override Vision: Prompt-Induced Hallucinations in LVLMs*, NeurIPS 2026 (sin URL directa en la información proporcionada).
