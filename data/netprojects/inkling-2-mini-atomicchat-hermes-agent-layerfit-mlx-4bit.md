# netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-4bit

## Resumen

Inkling 2 Mini AtomicChat Hermes Agent LayerFit MLX 4-bit es una distribución cuantizada a 4 bits del modelo multimodal Inkling 2 Mini, con el adaptador LoRA de AtomicChat para uso agéntico (Hermes Agent) fusionado en los pesos base. Lo publica el usuario netprojects, que no es el autor original del modelo ni del adaptador, sino un tercero que realiza el port a formato MLX y la cuantización. El resultado es un paquete listo para ejecutarse en Apple Silicon mediante la librería MLX-VLM, sin necesidad de cargar un LoRA por separado.

El modelo resuelve el problema de desplegar un modelo image-text-to-text de gran tamaño (26.388.641.280 parámetros, es decir, unos 26,4 mil millones) en hardware de Apple con memoria unificada, empleando una asignación de cuantización denominada LayerFit y un multiplicador externo de 0,5 para el LoRA. La relevancia es doble: por un lado, ofrece una vía práctica de inferencia local en Mac para tareas multimodales y agénticas; por otro, documenta explícitamente qué se ha probado (una imagen de humo y una llamada a herramienta en dos turnos) y qué no (rendimiento del cliente Hermes Agent, decodificación especulativa y calidad comparativa de tareas).

La información pública es escasa: cero descargas, cero likes, sin idiomas declarados y sin resultados de benchmarks. La model card es breve y se limita a describir el proceso de fusión y cuantización, además del comando de arranque del servidor MLX-VLM 0.8.2. Todo lo que no aparece en esa documentación se marca en esta ficha como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta del repo: inkling2_loop; se infiere transformer multimodal image-text-to-text, sin confirmar) |
| Parametros totales | 26.388.641.280 (unos 26,4 mil millones, dato de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), con asignacion LayerFit y reproyecciones de atencion recuantizadas |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato MLX (16,5 GB de repo; 16,49 GB de pesos) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Inkling 2 Mini más allá de las etiquetas del repositorio, que incluyen `inkling2_loop` y el pipeline `image-text-to-text`. Esto confirma que acepta entradas de imagen y texto y genera texto, pero no detalla si se trata de un transformer denso, un MoE, un híbrido o un modelo con atención lineal. Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Lo que sí describe la model card es el proceso de construcción de esta distribución concreta. El adaptador LoRA de AtomicChat (entrenado sobre una base de 4 bits de Unsloth) se fusiona en el modelo stock Inkling 2 Mini aplicando el multiplicador externo de 0,5 que indica AtomicChat, y el resultado se transfiere al layout stock de NetProjects. Se reutiliza la asignación LayerFit original y se recuantizan las proyecciones de atención modificadas. No se incluye un drafter separado, por lo que no hay decodificación especulativa en este paquete. El autor advierte que este port es independiente del adaptador Hermes de Harness Hub y de las conversiones GGUF de AtomicChat.

## Capacidades

- Generación de texto conversacional multi-turno, según el pipeline declarado y la prueba de dos turnos realizada por el autor.
- Entrada de imágenes y texto (image-text-to-text): el autor confirma que superó una prueba de humo con imagen.
- Llamada a herramientas (tool calling / function calling): se probó una llamada a herramienta a través de la API local del servidor MLX-VLM.
- Uso agéntico: el adaptador fusionado es el Hermes Agent de AtomicChat, orientado a flujos de agente.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Modo de razonamiento extendido (thinking mode): no disponible.
- Audio: no disponible.
- Decodificación especulativa: no incluida en este paquete.

## Casos de uso

- Asistente local en Mac para tareas multimodales: el paquete está pensado para ejecutarse con MLX-VLM en Apple Silicon, de modo que un desarrollador puede levantar un servidor OpenAI-compatible en localhost y consultar imágenes y texto sin enviar datos a la nube.
- Automatización de agentes con herramientas: al incluir el adaptador Hermes Agent fusionado, puede emplearse como cerebro de un agente que invoca funciones a través de la API local, por ejemplo para consultar sistemas internos o ejecutar acciones parametrizadas.
- Prototipado de pipelines image-text-to-text: útil para validar rápidamente flujos de descripción de imágenes, extracción de información de capturas o documentos escaneados antes de invertir en infraestructura GPU.
- Evaluación de adaptadores LoRA fusionados: sirve como referencia para comparar el comportamiento del adaptador de AtomicChat a multiplicador 0,5 frente a otras distribuciones del mismo adaptador (GGUF o Harness Hub).
- Desarrollo offline y con privacidad: al ejecutarse en hardware local, encaja en entornos donde no se permite enviar imágenes o conversaciones a servicios externos.
- Pruebas de integración de clientes agénticos: el servidor MLX-VLM expone una API local que permite conectar clientes tipo Hermes u otros frameworks de agentes para pruebas de integración, aunque el autor no validó el rendimiento del cliente Hermes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona que se superaron una prueba de humo con imagen y una prueba de llamada a herramienta en dos turnos mediante la API local; no se aportan métricas de calidad, latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 16,49 GB en 4 bits, por lo que se necesita al menos esa cantidad más el overhead de activaciones y caché KV; en la práctica, un Mac con 24 GB o más de memoria unificada es el mínimo razonable, y 32 GB o más da margen para contextos largos e imágenes.
- GPU recomendadas: Apple Silicon exclusivamente (MLX no soporta CUDA). No hay soporte documentado para A100, H100 ni RTX 4090 con este paquete.
- ¿Cabe en GPU de consumo? Sí, en equipos Apple con memoria unificada suficiente (M-series con 24-32 GB o más); no en GPUs NVIDIA de consumo con este formato.
- Opciones de despliegue: MLX-VLM 0.8.2 mediante `mlx_vlm.server`; no se documentan otras vías (llama.cpp, vLLM, Ollama, TGI) para este paquete concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (Inkling 2 Mini AtomicChat Hermes Agent LayerFit MLX 4-bit) | 26,4 mil millones | no disponible | MLX safetensors 4 bits | apache-2.0 | Port de terceros, solo Apple Silicon |
| AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA | no disponible | no disponible | LoRA sobre base | no disponible | Adaptador original, requiere base y cargador LoRA |
| Conversiones GGUF de AtomicChat del mismo adaptador | no disponible | no disponible | GGUF | no disponible | Mencionadas por el autor como alternativas distintas a este port |

No se dispone de datos de rendimiento comparativo entre estas variantes; el autor indica explícitamente que la calidad comparativa de tareas no se probó.

## Limitaciones y advertencias

- Es un port de terceros: netprojects no es el autor del modelo base ni del adaptador, y advierte que no es el adaptador Hermes de Harness Hub ni una conversión de los GGUF de AtomicChat.
- Solo funciona en Apple Silicon con MLX; no es portable a CUDA ni a otros runtimes sin reconversión.
- No incluye drafter, por lo que no hay decodificación especulativa y la latencia puede ser mayor que en variantes con drafter.
- El autor no validó el rendimiento del cliente Hermes Agent, la calidad comparativa de tareas ni el comportamiento en producción; solo se probaron una imagen y una llamada a herramienta en dos turnos.
- Sin datos de benchmarks, sesgos, idiomas o contexto: no se puede evaluar su idoneidad para dominios regulados sin pruebas propias.
- Riesgo de alucinación inherente a los modelos generativos, agravado por la ausencia de evaluaciones publicadas.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio y las condiciones del modelo base y del adaptador originales, ya que la cadena de licencias no está detallada en la model card.
- El repositorio tiene cero descargas y cero likes, por lo que no hay evidencia comunitaria de funcionamiento más allá de la del autor.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-LayerFit-MLX-4bit
- Adaptador base (AtomicChat): https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Revisión concreta del adaptador citada por el autor: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA/tree/9abe79568bf21dd60ca23ee98b8007c7b766fddc
- Licencia y aviso del repositorio: LICENSE y NOTICE incluidos en el propio repositorio de Hugging Face (no se proporcionan URL directas en la información disponible)
- Paper, blog o demo adicionales: no disponibles
