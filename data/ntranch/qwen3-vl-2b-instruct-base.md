# NTRanch/Qwen3-VL-2B-Instruct-base

## Resumen

Qwen3-VL-2B-Instruct es un modelo de visión y lenguaje (image-text-to-text) de 2.127 millones de parámetros desarrollado por el equipo Qwen de Alibaba. Este repositorio concreto, `NTRanch/Qwen3-VL-2B-Instruct-base`, es un espejo público del modelo original `Qwen/Qwen3-VL-2B-Instruct`, publicado el 11 de diciembre de 2026 bajo la regla de espejo público de Hugging Face del autor del espejo. Resuelve tareas que combinan comprensión de imágenes y vídeo con generación de texto: descripción visual, OCR multilingüe, grounding espacial, razonamiento STEM y operación de interfaces gráficas.

La familia Qwen3-VL se distribuye en arquitecturas densas y MoE, con ediciones Instruct y Thinking (razonamiento explícito mediante etiquetas think). Esta variante de 2B es la más pequeña de la gama y está pensada para despliegue en el borde (edge), incluyendo NPUs como la Axera o el Qualcomm AI Hub, así como ejecución local en GPUs de consumo mediante Ollama. Incorpora contexto nativo de 256K tokens, ampliable a 1M, lo que permite procesar libros completos o vídeos de varias horas.

Su relevancia actual radica en que ofrece capacidades multimodales avanzadas (agente visual, OCR en 32 idiomas, grounding 2D/3D) en un tamaño que cabe en hardware modesto, con licencia Apache-2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal denso (ViT + LLM) con Interleaved-MRoPE, DeepStack y alineación texto-marca temporal |
| Parametros totales | 2.127.532.032 (aproximadamente 2,13 mil millones) |
| Parametros activos | No aplica (arquitectura densa) |
| Longitud de contexto | 256K tokens nativo, ampliable a 1M |
| Tipos de cuantizacion | No disponible en la información proporcionada (existe conversión w8a16 para NPU Axera y versiones GGUF para Ollama) |
| Idiomas soportados | No disponibles de forma exhaustiva; OCR soporta 32 idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 4,3 GB) |

## Arquitectura y entrenamiento

El modelo combina un codificador visual ViT con un modelo de lenguaje de la familia Qwen3. La arquitectura introduce tres innovaciones destacadas en la model card: Interleaved-MRoPE, que asigna frecuencias completas a lo largo de las dimensiones temporal, de anchura y de altura para mejorar el razonamiento sobre vídeo de horizonte largo; DeepStack, que fusiona características de múltiples niveles del ViT para capturar detalles finos y afinar la alineación imagen-texto; y la alineación texto-marca temporal, que sustituye a T-RoPE para localizar eventos con precisión temporal en vídeo.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. Sí menciona un preentrenamiento visual más amplio y de mayor calidad que permite "reconocerlo todo" (celebridades, anime, productos, monumentos, flora y fauna) y una expansión del OCR de 19 a 32 idiomas, con robustez frente a baja iluminación, desenfoque e inclinación. No se especifican innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de texto con calidad equiparable a modelos de lenguaje puros de la familia Qwen3, según la model card.
- Comprensión de imágenes: descripción, reconocimiento de objetos, personajes, productos, monumentos, flora y fauna.
- OCR en 32 idiomas, robusto ante baja iluminación, desenfoque e inclinación, con mejor manejo de caracteres raros o antiguos y jerga técnica.
- Comprensión de vídeo de varias horas con recuperación completa e indexación a nivel de segundo.
- Percepción espacial avanzada: posiciones de objetos, puntos de vista, oclusiones, grounding 2D y grounding 3D para razonamiento espacial e IA encarnada.
- Agente visual: reconoce elementos de interfaces de PC y móvil, comprende sus funciones, invoca herramientas y completa tareas.
- Codificación visual: genera diagramas Draw.io y código HTML/CSS/JS a partir de imágenes o vídeos.
- Razonamiento multimodal en STEM y matemáticas con análisis causal y respuestas basadas en evidencia.
- Capacidades multilingües (no se detalla la lista completa de idiomas de texto).
- Edición Instruct; la familia incluye además ediciones Thinking con etiquetas think, aunque esta variante concreta es Instruct.

## Casos de uso

- Digitalización de documentos con OCR multilingüe: el modelo procesa documentos escaneados en 32 idiomas, incluyendo manuscritos o textos inclinados, y devuelve el contenido estructurado, aprovechando el parseo de estructura de documentos largos.
- Automatización de atención al cliente con soporte visual: un usuario envía una captura de pantalla o una foto de un producto y el modelo identifica el problema, lee el texto de la imagen y responde en una conversación multiturno dentro de su ventana de 256K tokens.
- Agente de automatización de interfaces: integrado en un pipeline de escritorio o móvil, reconoce elementos de la GUI, comprende su función y ejecuta secuencias de clics o invocaciones de herramientas para completar tareas repetitivas.
- Análisis de vídeo de vigilancia o deportivo: indexación a nivel de segundo de eventos en vídeos de varias horas, con localización temporal precisa gracias a la alineación texto-marca temporal.
- Generación de interfaces a partir de mockups: convierte una imagen o un fotograma de vídeo en código HTML/CSS/JS o en un diagrama Draw.io, útil en prototipado rápido.
- Razonamiento STEM asistido por imagen: resolución de problemas de matemáticas o ciencias a partir de fotografías de pizarras o figuras, con explicaciones causales paso a paso.
- Despliegue en el borde: al ser un modelo de 2B, puede ejecutarse en NPUs (Axera, Qualcomm AI Hub) y en GPUs de consumo mediante Ollama, habilitando asistentes visuales offline en dispositivos.

## Benchmarks y rendimiento

La model card incluye dos gráficas de rendimiento (una multimodal y otra de texto puro) comparando las variantes de 2B y 32B en modo Instruct, pero los valores numéricos no están disponibles en el texto extraído. Por tanto:

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en bfloat16 (4,3 GB de repo), se requieren aproximadamente 5-6 GB de VRAM para inferencia; en cuantización de 8 bits, alrededor de 2,5-3 GB; en 4 bits, alrededor de 1,5-2 GB (estimaciones a partir del tamaño de los pesos, no confirmadas en la información disponible).
- GPU recomendadas: A100 y H100 para despliegues de producción con lotes grandes; RTX 4090, RTX 3090 o superiores para uso local sin cuantizar.
- GPU de consumo: cabe en GPUs con 8 GB o más en bfloat16; con cuantización GGUF puede ejecutarse en GPUs de 4-6 GB e incluso en CPU.
- Opciones de despliegue: Transformers (se recomienda instalar desde el repositorio de GitHub, ya que la versión 4.57.0 no estaba publicada en el momento de la model card), Ollama (`qwen3-vl:2b-instruct`), NPU Axera con w8a16, Qualcomm AI Hub, ModelScope. No se confirma soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3-VL-2B-Instruct (este espejo) | 2,13B | 256K (ampliable a 1M) | Apache-2.0 | Hugging Face, ModelScope, Ollama, Qualcomm AI Hub, Axera NPU |
| Qwen3-VL-4B-Instruct | 4B (aproximado) | 256K (ampliable a 1M) | Apache-2.0 | Hugging Face; conversión w8a16 para Axera |
| Qwen3-VL-32B-Instruct | 32B (aproximado) | 256K (ampliable a 1M) | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes de la misma familia recogidas en la información disponible. No se dispone de datos de rendimiento comparado con modelos de otros fabricantes.

## Limitaciones y advertencias

- Es un espejo no oficial: el repositorio `NTRanch/Qwen3-VL-2B-Instruct-base` replica los pesos de `Qwen/Qwen3-VL-2B-Instruct`; para producción conviene referenciar el repositorio original de Qwen para garantizar actualizaciones y soporte.
- Riesgo de alucinación inherente a los modelos generativos, especialmente en descripciones de imágenes ambiguas o texto OCR con baja calidad.
- La model card no detalla sesgos conocidos ni la composición del dataset de entrenamiento, por lo que no es posible evaluar sesgos específicos.
- El soporte de idiomas de texto no está documentado de forma exhaustiva; solo se confirma OCR en 32 idiomas.
- Aunque la licencia Apache-2.0 permite uso comercial, el espejo no ofrece garantías de integridad ni de correspondencia exacta con el modelo original más allá de lo declarado por el autor.
- La versión de Transformers necesaria no estaba publicada en el momento de la model card (se recomienda instalar desde el repositorio de GitHub), lo que puede complicar la integración en entornos con dependencias fijadas.
- No se dispone de datos de benchmarks numéricos ni de latencia/throughput para dimensionar despliegues en producción.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Qwen3-VL-2B-Instruct-base
- Modelo original: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Demo en Spaces: https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- ModelScope: https://www.modelscope.ai/models/Qwen/Qwen3-VL-2B-Instruct
- Qualcomm AI Hub: https://aihub.qualcomm.com/compute/models/qwen3_vl_2b_instruct
- Ollama: https://ollama.com/library/qwen3-vl:2b-instruct
- Conversión NPU Axera: https://huggingface.co/AXERA-TECH/Qwen3-VL-2B-Instruct
- Paper Qwen3 Technical Report: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
