# Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit

## Resumen
Esta ficha describe `Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit`, una conversión cuantizada a 6 bits en formato MLX del modelo multimodal `Qwen/Qwen3-VL-4B-Instruct` de Alibaba Qwen. El modelo original es un transformer denso de 4 000 millones de parámetros que procesa imagen, vídeo y texto (pipeline `image-text-to-text`), con una ventana de contexto nativa de 256 000 tokens ampliable hasta 1 000 000. La versión de Xylolabs está pensada para ejecutarse con la librería MLX de Apple sobre silicio de la serie M, manteniendo una fidelidad alta respecto al original en BF16.

El interés de esta variante es práctico: el repositorio ocupa 3,4 GB y permite desplegar un modelo visión-lenguaje de 4B en equipos con memoria unificada modesta, algo imposible con los pesos BF16 completos. La model card reporta métricas de divergencia KL frente a la referencia BF16 (0,003875 en WikiText-2, con un 97,84 % de coincidencia top-1), lo que sitúa esta cuantización muy cerca de la pérdida imperceptible.

La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial. El modelo original destaca por sus capacidades de agente visual (operación de GUIs), OCR en 32 idiomas, percepción espacial 2D/3D y comprensión de vídeo de larga duración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-language) con Interleaved-MRoPE, DeepStack y alineación texto-marca temporal |
| Parametros totales | 4B (modelo base Qwen3-VL-4B-Instruct; recuento sin verificar por parte del autor de la ficha) |
| Parametros activos | no aplica (arquitectura densa, no MoE) |
| Longitud de contexto | 256K tokens nativos, ampliable a 1M |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes de 4 y 8 bits |
| Idiomas soportados | no disponible en la informacion proporcionada (el modelo base menciona OCR en 32 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento
El modelo base Qwen3-VL-4B-Instruct es un transformer denso que combina un codificador visual tipo ViT con un decodificador de lenguaje. Incorpora tres innovaciones arquitectónicas declaradas por el autor: Interleaved-MRoPE, que reparte las frecuencias posicionales entre tiempo, anchura y altura para mejorar el razonamiento sobre vídeo de horizonte largo; DeepStack, que fusiona características de varios niveles del ViT para afinar la alineación imagen-texto; y una alineación texto-marca temporal que sustituye a T-RoPE para localizar eventos con precisión temporal.

No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo original. La model card de Qwen menciona un preentrenamiento visual más amplio y de mayor calidad que generaciones anteriores. Esta variante concreta no reentrena el modelo: Xylolabs convierte y cuantiza los pesos originales a 6 bits con MLX y publica métricas de fidelidad frente a BF16.

## Capacidades
- Generación de texto y razonamiento multimodal sobre imágenes, vídeos y documentos.
- Comprensión de vídeo de larga duración (horas) con indexación a nivel de segundo.
- OCR en 32 idiomas, robusto ante poca luz, desenfoque, inclinación y caracteres poco frecuentes o antiguos.
- Percepción espacial 2D y 3D: posiciones de objetos, puntos de vista y oclusiones; grounding para IA encarnada.
- Agente visual: reconocimiento de elementos de GUI de PC y móvil, invocación de herramientas y ejecución de tareas.
- Generación de código visual: produce Draw.io, HTML, CSS y JavaScript a partir de imágenes o vídeos.
- Razonamiento STEM y matemático con análisis causal y respuestas basadas en evidencia.
- Reconocimiento visual amplio: personajes, productos, monumentos, flora y fauna.
- Comprensión de texto a la par de LLM puros, con fusión texto-visión sin pérdida.
- Soporte de conversación multi-turno con contexto largo.

## Casos de uso
- Automatización de atención al cliente con soporte de imágenes: el modelo puede recibir capturas o fotos del usuario junto al texto y responder en conversaciones multi-turno aprovechando la ventana de 256K tokens, adecuado para incidencias que requieren contexto acumulado.
- Agente de operación de interfaces: reconocer elementos de una GUI de escritorio o móvil, invocar herramientas y completar flujos de trabajo, útil para pruebas automatizadas de aplicaciones o asistentes de accesibilidad.
- Digitalización y extracción de documentos: procesar facturas, formularios o libros escaneados con OCR multilingüe y parseo de estructura de documentos largos, aprovechando el contexto extendido para documentos de muchas páginas.
- Análisis de vídeo de vigilancia o contenido: localizar eventos con marcas temporales precisas e indexar a nivel de segundo en grabaciones de varias horas.
- Generación de prototipos de interfaz: a partir de una captura o maqueta, producir código HTML/CSS/JS o diagramas Draw.io para acelerar el desarrollo front-end.
- Asistencia en robótica o IA encarnada: usar el grounding 3D y la percepción espacial para razonar sobre posiciones y oclusiones de objetos en entornos físicos.
- Despliegue local en Mac para prototipado: gracias a los 3,4 GB del formato MLX 6 bits, un desarrollador puede probar un modelo visión-lenguaje en un portátil Apple sin GPU dedicada.

## Benchmarks y rendimiento
La model card de Xylolabs publica métricas de fidelidad de la cuantización frente a la referencia BF16, no resultados de benchmarks de tareas:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 3,44 GB | 0,003875 | 97,84 % | 0,002506 | 97,84 % | 0,002732 | 97,43 % | 6/7 |
| Xylolabs MLX 8-bit | 4,27 GB | 0,002275 | 98,22 % | 0,001722 | 98,20 % | 0,003709 | 97,69 % | no disponible |
| Xylolabs MLX 4-bit | 2,32 GB | 0,056242 | 88,06 % | 0,054782 | 89,84 % | 0,057289 | 88,00 % | no disponible |

El modelo base Qwen3-VL-4B-Instruct incluye gráficas de rendimiento multimodal y de texto puro en su model card, pero los valores numéricos no están disponibles en la información proporcionada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible para esta variante cuantizada.

## Requisitos de hardware
- VRAM/memoria unificada estimada: unos 3,4 GB para los pesos en 6 bits, más overhead de activaciones y caché KV; con contexto largo la memoria de caché crece de forma significativa.
- Hardware objetivo: Apple Silicon (serie M1, M2, M3, M4) mediante MLX. No está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos consumer: cualquier Mac con 8 GB o más de memoria unificada puede cargar los pesos; para contexto largo se recomienda 16 GB o más.
- Despliegue: `mlx_lm.generate` (según la model card) y el ecosistema MLX; para el modelo base en otros entornos, vLLM, TGI o transformers con `Qwen3VLForConditionalGeneration`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Qwen3-VL-4B-Instruct MLX 6-bit | 4B (denso) | 256K (hasta 1M) | MLX safetensors | apache-2.0 | Cuantizacion 6 bits para Apple Silicon, 3,44 GB |
| Xylolabs Qwen3-VL-4B-Instruct MLX 4-bit | 4B (denso) | 256K (hasta 1M) | MLX safetensors | apache-2.0 | 2,32 GB, mayor perdida (KL 0,056, top-1 88 %) |
| Xylolabs Qwen3-VL-4B-Instruct MLX 8-bit | 4B (denso) | 256K (hasta 1M) | MLX safetensors | apache-2.0 | 4,27 GB, fidelidad ligeramente superior |
| Qwen/Qwen3-VL-4B-Instruct (BF16) | 4B (denso) | 256K (hasta 1M) | safetensors | apache-2.0 | Referencia sin cuantizar, mayor huella de memoria |

## Limitaciones y advertencias
- Es una cuantización a 6 bits: aunque la fidelidad es alta, existe una divergencia medible frente a BF16 (KL 0,003875 en WikiText-2) que puede acumularse en tareas de razonamiento largo.
- El formato MLX solo funciona en Apple Silicon; no es portable a CUDA ni a otros aceleradores sin reconversión.
- Riesgo de alucinación inherente al modelo base, especialmente en OCR de documentos degradados o en razonamiento visual complejo.
- El recuento de parámetros figura como no verificado por el autor de la ficha; no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- No se dispone de información sobre sesgos específicos del modelo base en la documentación proporcionada.
- La ventana de 256K consume mucha memoria de caché KV; en equipos con 8 GB puede ser inviable usar el contexto completo.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los avisos del modelo base Qwen por si hubiera condiciones adicionales no reflejadas aquí.
- El repositorio tiene pocas descargas (53) y ningún like en el momento de la consulta; es una conversión de terceros, no oficial de Qwen.

## Enlaces
- [Hugging Face: Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-6bit)
- [Modelo base: Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- [Variante MLX 8-bit](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-8bit)
- [Variante MLX 4-bit](https://huggingface.co/Xylolabs/Qwen3-VL-4B-Instruct-MLX-4bit)
- [Qwen Chat](https://chat.qwenlm.ai/)
- Paper referenciado: arXiv:2505.09388
- Paper referenciado: arXiv:2502.13923
- Paper referenciado: arXiv:2409.12191
- Paper referenciado: arXiv:2308.12966
