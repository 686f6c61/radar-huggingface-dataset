# posterior-learning/vanilla-sft-qwen3-vl-8b-thinking

## Resumen

vanilla-sft-qwen3-vl-8b-thinking es un ajuste fino supervisado (SFT) del modelo multimodal Qwen3-VL-8B-Thinking de Alibaba Qwen, publicado por el usuario posterior-learning. Se distribuye como modelo completo (pesos fusionados), no como adaptador LoRA separado: el adaptador de rango 16 se ha integrado en los pesos base mediante la regla de fusión estándar y el resultado se almacena en bf16. El modelo conserva la arquitectura y el pipeline image-text-to-text del original, por lo que acepta entradas de imagen y texto y genera respuestas conversacionales.

El interés de esta ficha es doble. Por un lado, documenta un caso típico de la comunidad: un ajuste LoRA de bajo rango (252 módulos, alpha 32) fusionado sobre un modelo de 8.767 millones de parámetros para especializarlo en una tarea concreta, en este caso un SFT "action only" según el título de la model card. Por otro, sirve como referencia de las limitaciones de metadata de muchas publicaciones: no se declaran licencia, idiomas ni datos de entrenamiento, y el repositorio (35,1 GB) solo contiene los pesos en safetensors junto a la configuración de transformers.

Al estar construido sobre Qwen3-VL-8B-Thinking, hereda las capacidades multimodales y el modo de razonamiento del modelo base, pero no hay información publicada sobre el dataset de ajuste, el número de pasos ni las métricas de evaluación. Cualquier uso en producción debería validarse empíricamente antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje, con modo thinking heredado del base |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-VL-8B-Thinking; no declarada en esta ficha) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en bf16 es cuantizable a GGUF/AWQ por herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16), libreria transformers |
| Tamano del repositorio | 35,1 GB |
| Tipo de ajuste | SFT con LoRA fusionado (r 16, alpha 32, 252 modulos) |
| Modelo base | Qwen/Qwen3-VL-8B-Thinking |

## Arquitectura y entrenamiento

El modelo es un Qwen3-VL de 8B parámetros en su variante Thinking, es decir, un transformer multimodal que procesa imágenes y texto y que incorpora un modo de razonamiento extendido con etiquetas think antes de emitir la respuesta final. Sobre esa base se aplicó un ajuste LoRA con rango 16, alpha 32 y 252 módulos adaptadores, y posteriormente se fusionó en los pesos originales con la regla W <- W + (lora_alpha / r) * B @ A, con escala 2, cálculo en fp32 y almacenamiento en bf16. El resultado es un checkpoint completo que no requiere cargar el adaptador por separado.

No se especifica en la información disponible el dataset de entrenamiento, el número de tokens, la composición de las muestras ni si hubo etapas de RLHF o DPO posteriores. El título de la model card ("SFT-Action-Only") sugiere que el ajuste se orientó a un subconjunto de comportamiento concreto, pero no se detalla qué acciones ni con qué datos. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias del modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3-VL-8B-Thinking.
- Comprensión de imágenes y texto combinados (pipeline image-text-to-text): descripción, respuesta a preguntas visuales y razonamiento sobre contenido gráfico.
- Modo de razonamiento extendido con etiquetas think, propio de la variante Thinking del base.
- Razonamiento matemático y de sentido común, en la medida en que lo conserve tras el SFT (no verificado).
- Generación de código y explicaciones técnicas, capacidad típica de la familia Qwen3 (no verificada en este checkpoint).
- Soporte de tool calling y function calling: no disponible en la información proporcionada; depende de si el ajuste lo preserva.
- Capacidades de agente y razonamiento multi-paso: no documentadas para este checkpoint.
- Capacidades multilingües: no disponibles; no se declaran idiomas.

## Casos de uso

- Asistente visual conversacional: el modelo puede recibir una imagen junto a una pregunta y mantener un diálogo multi-turno sobre ella, aprovechando el pipeline image-text-to-text del base. Adecuado para prototipos de atención al usuario con capturas o fotografías.
- Extracción de información de documentos escaneados: dado que procesa imagen y texto, puede transcribir y resumir contenido de facturas, formularios o capturas, siempre que se valide su precisión con datos propios.
- Evaluación de modelos de razonamiento visual: al ser un SFT fusionado, sirve como punto de comparación frente al Qwen3-VL-8B-Thinking original para medir el efecto del ajuste en tareas concretas.
- Investigación sobre fusionado de LoRA: el repositorio documenta el hash del adaptador y la regla de fusión, lo que lo convierte en un caso reproducible para estudiar cómo afecta la fusión en bf16 al comportamiento del modelo.
- Generación de descripciones y alt-text: puede producir texto alternativo para imágenes en pipelines de accesibilidad, con revisión humana dado el riesgo de alucinación.
- Base para nuevos ajustes: al ser un checkpoint completo en safetensors, puede servir como punto de partida para fine-tunings posteriores con transformers o para cuantización y despliegue con herramientas externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 17-18 GB solo para pesos, más overhead de activaciones y caché KV; con contexto largo puede superar los 24 GB.
- Cuantización a 8 bits: aproximadamente 9-10 GB de pesos; a 4 bits, en torno a 5-6 GB, aunque la cuantización no está incluida en el repositorio y requeriría generarla con herramientas externas.
- GPU recomendadas: A100 40/80 GB o H100 para bf16 con contexto amplio; RTX 4090 (24 GB) puede ejecutar el modelo en bf16 con contexto moderado o en cuantización 8 bits con más margen.
- GPU de consumo: cabe en RTX 4090 y, con cuantización agresiva, en GPUs de 12-16 GB; no se garantiza en GPUs de 8 GB sin cuantización a 4 bits.
- Opciones de despliegue: transformers (formato nativo), vLLM y TGI para serving con throughput alto, llama.cpp/Ollama si se generan pesos GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles; dependerán del hardware, la cuantización y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Notas |
|---|---|---|---|---|---|
| posterior-learning/vanilla-sft-qwen3-vl-8b-thinking | 8,77 B | no disponible | imagen-texto | no disponible | SFT con LoRA fusionado sobre Qwen3-VL-8B-Thinking |
| Qwen/Qwen3-VL-8B-Thinking | ~8 B | no disponible en esta ficha | imagen-texto | la del modelo Qwen original | Modelo base sin ajustar; referencia directa |
| Qwen/Qwen3-VL-8B-Instruct | ~8 B | no disponible en esta ficha | imagen-texto | la del modelo Qwen original | Variante sin modo thinking, orientada a respuestas directas |

La comparación con otras familias (por ejemplo, modelos visión-lenguaje de 7-9 B de otros proveedores) no se incluye porque no hay datos de benchmarks ni de licencia de este checkpoint que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se declara licencia: no está claro si el uso comercial está permitido; hay que consultar la licencia del modelo base Qwen3-VL-8B-Thinking y la política del autor antes de desplegarlo.
- No se documentan los datos de entrenamiento ni el número de pasos, por lo que no se puede evaluar el riesgo de sobreajuste al dominio del SFT.
- Riesgo de alucinación inherente a los modelos generativos multimodales, especialmente en descripción de imágenes y extracción de datos de documentos.
- El ajuste "action only" puede haber alterado el comportamiento conversacional general del base; conviene comparar contra el original antes de usarlo en tareas distintas a la del SFT.
- No se declaran idiomas soportados; el rendimiento en castellano no está verificado.
- El contexto máximo no se especifica en esta ficha; si se necesita contexto largo, hay que confirmarlo en la configuración del modelo base.
- El repositorio tiene pocas descargas y likes, sin señales de validación por parte de la comunidad; trátese como un checkpoint experimental.
- La fusión del LoRA en bf16 puede introducir pequeñas diferencias numéricas frente a cargar el adaptador por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/posterior-learning/vanilla-sft-qwen3-vl-8b-thinking
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Thinking
