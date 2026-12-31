# panhiuchuen/Qwen3-VL-235B-A22B-Thinking

## Resumen

Qwen3-VL-235B-A22B-Thinking es un modelo de lenguaje y visión (image-text-to-text) de la familia Qwen3-VL, desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto (`panhiuchuen/Qwen3-VL-235B-A22B-Thinking`) es una réplica de pesos del modelo oficial `Qwen/Qwen3-VL-235B-A22B-Thinking`, publicado bajo licencia Apache 2.0, con 235.670.022.896 parámetros totales y una arquitectura MoE (Mixture of Experts) en la que solo se activan 22 mil millones de parámetros por token.

El modelo resuelve tareas multimodales complejas: razonamiento visual, comprensión de vídeo de larga duración, OCR multilingüe, generación de código a partir de imágenes y actuación como agente visual sobre interfaces gráficas. Su variante "Thinking" incorpora un modo de razonamiento extendido con etiquetas think, pensado para problemas de STEM, matemáticas y análisis causal con respuestas fundamentadas en evidencia.

Es relevante ahora porque combina una ventana de contexto nativa de 256K tokens (ampliable a 1M), capacidades de agente visual (operación de GUIs de escritorio y móvil) y mejoras arquitectónicas específicas para vídeo (Interleaved-MRoPE, DeepStack y alineación texto-marca temporal), lo que lo sitúa como una de las propuestas open source más ambiciosas en la categoría de modelos visión-lenguaje de gran escala para despliegue en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal MoE (image-text-to-text), clase `Qwen3VLMoeForConditionalGeneration`; innovaciones Interleaved-MRoPE, DeepStack y alineación texto-marca temporal |
| Parametros totales | 235.670.022.896 (~235,7 B) |
| Parametros activos | 22 B (según el sufijo A22B del nombre del modelo) |
| Longitud de contexto | 256K tokens nativa, ampliable a 1M |
| Tipos de cuantizacion | no disponible (el repositorio solo contiene safetensors en precisión completa; la model card no lista cuantizaciones oficiales) |
| Idiomas soportados | no disponible (la model card menciona OCR en 32 idiomas, pero no publica la lista de idiomas del modelo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 471,3 GB |

## Arquitectura y entrenamiento

Qwen3-VL-235B-A22B-Thinking es un modelo MoE multimodal que combina un codificador de visión (ViT) con un backbone de lenguaje de tipo transformer con mezcla de expertos. La model card destaca tres actualizaciones arquitectónicas concretas: Interleaved-MRoPE, que asigna frecuencias completas sobre tiempo, anchura y altura mediante embeddings posicionales robustos para mejorar el razonamiento sobre vídeo de largo horizonte; DeepStack, que fusiona características de múltiples niveles del ViT para capturar detalles finos y afinar la alineación imagen-texto; y la alineación texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precisión de nivel de segundo en vídeo.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El modelo pertenece a la edición "Thinking", orientada a razonamiento explícito con etiquetas think antes de la respuesta final, y a la variante oficial documentada por el equipo Qwen, cuyos informes técnicos asociados son los arXiv 2505.09388 (Qwen3 Technical Report) y 2502.13923 (Qwen2.5-VL Technical Report), además de las referencias 2409.12191 y 2308.12966 incluidas en las etiquetas del repositorio.

## Capacidades

- Generación de texto y razonamiento multimodal con modo de pensamiento extendido (etiquetas think) para problemas de STEM y matemáticas.
- Comprensión de imágenes y vídeo de larga duración, con indexación a nivel de segundo y recuperación completa de contenido.
- OCR en 32 idiomas, robusto en condiciones de baja luz, desenfoque y rotación, con mejor manejo de caracteres raros o antiguos y jerga técnica.
- Percepción espacial avanzada: juicio de posiciones de objetos, puntos de vista y oclusiones; grounding 2D y grounding 3D para IA encarnada.
- Agente visual: reconocimiento de elementos de GUI de PC y móvil, comprensión de funciones e invocación de herramientas para completar tareas.
- Generación de código visual: creación de diagramas Draw.io y código HTML/CSS/JS a partir de imágenes o vídeos.
- Reconocimiento visual ampliado: celebridades, anime, productos, monumentos, flora y fauna.
- Comprensión de texto a la par de LLM puros mediante fusión texto-visión sin pérdida.
- Capacidad multimodal image-text-to-text con flujo conversacional multi-turno.

## Casos de uso

- Automatización de atención al cliente con tickets que incluyen capturas: el modelo puede analizar una imagen adjunta del error, extraer el texto mediante OCR en 32 idiomas y responder con pasos de resolución concretos en una conversación multi-turno con contexto de hasta 256K tokens.
- Agente de escritorio que opera GUIs: para tareas de RPA (rellenar formularios, navegar por menús de aplicación), el modelo identifica elementos de la interfaz, comprende su función e invoca herramientas para completar el flujo, aprovechando sus capacidades de agente visual.
- Análisis de vídeo de vigilancia o industria: gracias a la alineación texto-marca temporal, se pueden localizar eventos exactos en grabaciones de horas (por ejemplo, "el operario entra en la zona restringida a las 14:32") sin perder el contexto global.
- Digitalización de documentos extensos: lectura de libros, contratos o expedientes escaneados con estructura compleja, OCR multilingüe y una ventana de 256K–1M tokens que permite procesar el documento completo en una sola pasada.
- Generación de prototipos front-end desde mockups: convertir una captura de diseño en HTML/CSS/JS y diagramas Draw.io, integrable en un flujo de diseño a código con revisión humana posterior.
- Razonamiento científico sobre figuras y gráficas: análisis de tablas, diagramas o figuras de papers para resolver problemas de matemáticas o física con modo de pensamiento y respuestas fundamentadas en evidencia visual.
- Robótica e IA encarnada: el grounding 3D y la percepción de oclusiones permiten convertir instrucciones en lenguaje natural y observaciones de cámara en referencias espaciales para planificación de manipulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a dos imágenes externas (tabla de rendimiento multimodal y tabla de rendimiento en texto puro) alojadas en `qianwen-res.oss-accelerate.aliyuncs.com`, pero los valores numéricos no están incluidos en el texto proporcionado, por lo que no se reportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 470 GB de pesos (el repositorio ocupa 471,3 GB), lo que exige un nodo multi-GPU; con cuantización de 8 bits se reduciría aproximadamente a la mitad y con 4 bits a unos 120–130 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: nodo con múltiples NVIDIA H100 80 GB (al menos 6–8 unidades en bf16) o A100 80 GB; no cabe en GPUs de consumo.
- GPU de consumo: no es viable en RTX 4090, RTX 3090 ni similares, ni siquiera con cuantización agresiva, por el tamaño del modelo.
- Opciones de despliegue: transformers (con `device_map="auto"` y `flash_attention_2` recomendado por la model card); para servidores, los formatos safetensors del repositorio son compatibles con stacks de inferencia que soporten modelos MoE multimodales, aunque la model card no documenta explícitamente vLLM, TGI, llama.cpp ni Ollama para este modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-235B-A22B-Thinking (este repo) | 235,7 B totales / 22 B activos | 256K (ampliable a 1M) | Apache 2.0 | Hugging Face (este repositorio y el oficial Qwen/Qwen3-VL-235B-A22B-Thinking) |
| Qwen2.5-VL (referencia técnica citada) | no disponible en la información | no disponible | no disponible en la información | Hugging Face (familia Qwen2.5-VL) |
| Qwen3 (Technical Report, arXiv 2505.09388) | no disponible en la información | no disponible | no disponible en la información | Hugging Face (familia Qwen3) |

No se dispone de datos cuantitativos de rendimiento para comparar con alternativas como Llama, Gemini o GPT-4o en la información proporcionada, por lo que la comparativa se limita a las referencias documentadas en la model card.

## Limitaciones y advertencias

- Este repositorio (`panhiuchuen/Qwen3-VL-235B-A22B-Thinking`) tiene 0 descargas y 0 likes y fue creado el 2026-12-31: se trata de una réplica no oficial del modelo `Qwen/Qwen3-VL-235B-A22B-Thinking`, por lo que no hay garantía de integridad de pesos ni de actualizaciones; en producción conviene usar el repositorio oficial de Qwen.
- Riesgo de alucinación en tareas visuales y de razonamiento largo, especialmente con imágenes de baja calidad, vídeos extensos o preguntas abiertas sobre contenido no visible.
- La model card no publica la lista de idiomas soportados ni su evaluación fuera del OCR (32 idiomas), por lo que el rendimiento multilingüe fuera de esa cobertura es incierto.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), el cumplimiento normativo y de sesgos debe evaluarse por parte del integrador; no se documentan sesgos conocidos específicos.
- El tamaño de 471,3 GB y el requisito de nodo multi-GPU limitan el despliegue a entornos con presupuesto de infraestructura elevado.
- El modo "Thinking" puede aumentar la latencia y el consumo de tokens por su razonamiento explícito con etiquetas think; conviene configurar presupuestos de tokens de pensamiento en producción.
- La model card exige instalar transformers desde el código fuente (`pip install git+https://github.com/huggingface/transformers`) porque la versión 4.57.0 aún no estaba publicada en el momento de la documentación, lo que añade riesgo operativo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/panhiuchuen/Qwen3-VL-235B-A22B-Thinking
- Repositorio oficial de referencia: https://huggingface.co/Qwen/Qwen3-VL-235B-A22B-Thinking
- Qwen Chat: https://chat.qwenlm.ai/
- Qwen3 Technical Report (arXiv): https://arxiv.org/abs/2505.09388
- Qwen2.5-VL Technical Report (arXiv): https://arxiv.org/abs/2502.13923
- Referencias adicionales de las etiquetas: https://arxiv.org/abs/2409.12191 y https://arxiv.org/abs/2308.12966
- Diagrama de arquitectura: https://qianwen-res.oss-accelerate.aliyuncs.com/Qwen3-VL/qwen3vl_arc.jpg
- Repositorio de transformers: https://github.com/huggingface/transformers
