# NTRanch/Qwen-3-VL-2B-Instruct-heretic

## Resumen

Qwen-3-VL-2B-Instruct-heretic es una variante "abliterated" (decensored) del modelo vision-lenguaje Qwen/Qwen3-VL-2B-Instruct desarrollado por Alibaba Qwen. La modificacion la produce la herramienta Heretic v1.4.0 del proyecto Heretic, y esta publicada por heretic-org; el repositorio analizado es un espejo publico mantenido por NTRanch. El objetivo de la ablacion es reducir la tasa de rechazos del modelo original (de 97/100 a 4/100 en la metrica reportada por el autor) manteniendo la mayor parte del comportamiento original, con una divergencia KL de 0,0627 respecto al modelo base.

El modelo base es un transformer denso de 2.127.532.032 parametros (aproximadamente 2B) con capacidades multimodales de imagen-a-texto, contexto nativo de 256K tokens expandible a 1M, y mejoras especificas en percepcion espacial, OCR multilingue (32 idiomas), comprension de video de larga duracion y uso como agente visual sobre interfaces graficas. La ablacion se aplica sobre las proyecciones de atencion (o_proj) y del MLP (down_proj) en las capas identificadas por el indice de direccion calculado por Heretic.

Es relevante para desarrolladores que necesitan un modelo vision-lenguaje pequeno (2B) sin filtros de rechazo para tareas de investigacion, evaluacion de sesgos, generacion creativa sin restricciones o pipelines donde los rechazos del modelo base interrumpen el flujo. Al ser un modelo de 2B, cabe en GPUs de consumo y permite despliegue local economico, aunque la reduccion de salvaguardas implica riesgos que deben gestionarse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (vision-lenguaje), familia Qwen3-VL |
| Parametros totales | 2.127.532.032 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 256K tokens nativo, expandible a 1M |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | no disponible como lista cerrada; OCR soporta 32 idiomas; capacidades multilingues heredadas del modelo base |
| Licencia | Apache-2.0 (salidas del modelo); la herramienta Heretic es AGPL-3.0 pero no se aplica a los pesos |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen3-VL-2B-Instruct es un transformer denso con un codificador visual ViT acoplado a un decodificador de lenguaje. Incorpora tres innovaciones arquitectonicas declaradas por el autor original: Interleaved-MRoPE, que asigna frecuencias completas sobre tiempo, anchura y altura para mejorar el razonamiento sobre video de horizonte largo; DeepStack, que fusiona caracteristicas ViT de multiples niveles para afinar el alineamiento imagen-texto; y alineamiento texto-marca temporal, que sustituye a T-RoPE para localizacion precisa de eventos en video. El contexto nativo es de 256K tokens, ampliable a 1M.

El proceso de ablacion (Heretic v1.4.0) no reentrena el modelo: identifica una direccion de rechazo en el espacio de activaciones (direction_index 15.19) y aplica escalados selectivos sobre pesos de atencion (attn.o_proj.max_weight 1.41, min_weight 1.10) y del MLP (mlp.down_proj.max_weight 1.48, min_weight 0.53), con posiciones y distancias especificas por modulo. El resultado reportado es una divergencia KL de 0,0627 frente al original y una reduccion de rechazos de 97/100 a 4/100. No se dispone de informacion sobre los datos de entrenamiento originales (numero de tokens, composicion, RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Generacion de texto y comprension de lenguaje a nivel comparable a LLMs puros segun el autor.
- Razonamiento multimodal: analisis causal y respuestas logicas basadas en evidencia en STEM y matematicas.
- Percepcion visual avanzada: reconocimiento de objetos, celebridades, anime, productos, puntos de referencia, flora y fauna.
- Percepcion espacial 2D y 3D: posiciones de objetos, puntos de vista, oclusiones, grounding para IA encarnada.
- OCR en 32 idiomas, robusto ante baja iluminacion, desenfoque e inclinacion; mejor manejo de caracteres raros o antiguos y jerga.
- Comprension de video de larga duracion (horas) con indexacion a nivel de segundo.
- Agente visual: opera GUIs de PC y movil, reconoce elementos, entiende funciones e invoca herramientas.
- Codigo visual: genera Draw.io, HTML, CSS y JS a partir de imagenes o videos.
- Soporte de tool calling y function calling heredado del modelo base.
- Modo thinking (razonamiento extendido) disponible en las ediciones Thinking de la familia; esta variante concreta es Instruct.
- Capacidades multilingues heredadas del modelo base (sin lista cerrada disponible).
- Ausencia practicamente total de rechazos (4/100 frente a 97/100 del original).

## Casos de uso

- Investigacion sobre alineamiento y sesgos: el modelo permite estudiar que respuestas emergen cuando se eliminan las salvaguardas, comparando directamente con el original mediante la divergencia KL reportada y midiendo tasas de rechazo en distintos prompts.
- Evaluacion de robustez de filtros: util para probar clasificadores de contenido o guardrails propios, ya que el modelo generara respuestas que el original rechazaria y permite validar si el filtro externo las detecta.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas donde los rechazos del modelo base interrumpen el flujo creativo, con la advertencia de revision humana.
- Procesamiento de documentos con OCR multilingue: extraccion de texto de imagenes en 32 idiomas, incluyendo documentos degradados, manuscritos antiguos o jerga tecnica, aprovechando la mejora de OCR del modelo base.
- Agente visual para automatizacion de GUIs: reconocimiento de elementos de interfaz e invocacion de herramientas en tareas de RPA o testing de aplicaciones moviles y de escritorio.
- Analisis de video de larga duracion: resumen y localizacion de eventos con marcas temporales en grabaciones de horas, gracias al contexto de 256K y al alineamiento texto-marca temporal.
- Despliegue en edge o local: al ser un modelo de 2B en safetensors, puede ejecutarse en GPUs de consumo para prototipos de vision-lenguaje sin depender de APIs externas.

## Benchmarks y rendimiento

Los unicos datos cuantitativos publicados en la informacion disponible son las metricas de ablacion del autor:

| Metrica | Este modelo | Modelo original (Qwen3-VL-2B-Instruct) |
|---|---|---|
| Divergencia KL | 0,0627 | 0 (por definicion) |
| Rechazos | 4/100 | 97/100 |

El autor original referencia graficas de rendimiento multimodal y de texto puro para la familia Qwen3-VL (2B a 32B) en imagenes alojadas en su CDN, pero los valores numericos no estan disponibles en la informacion proporcionada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta variante ablacionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,3 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica 6-8 GB para contextos moderados.
- VRAM en cuantizacion de 8 bits: alrededor de 2,5-3 GB de pesos; en 4 bits, aproximadamente 1,5-2 GB (cuantizaciones no confirmadas en la informacion disponible).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 para contextos largos o procesamiento por lotes.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores en bf16, y en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (con `Qwen3VLForConditionalGeneration`, se recomienda instalar desde el repositorio principal de transformers y usar flash_attention_2), vLLM, TGI y llama.cpp/Ollama si existen conversiones GGUF (no confirmadas en la informacion disponible).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-3-VL-2B-Instruct-heretic (este) | 2,13B | 256K (1M expandible) | 4/100 | Apache-2.0 | Hugging Face (espejo) |
| Qwen/Qwen3-VL-2B-Instruct (base) | 2,13B | 256K (1M expandible) | 97/100 | Apache-2.0 | Hugging Face oficial |
| Qwen3-VL-4B-Instruct | no disponible en la informacion | 256K | no disponible | Apache-2.0 | Hugging Face oficial |
| Qwen3-VL-8B-Instruct | no disponible en la informacion | 256K | no disponible | Apache-2.0 | Hugging Face oficial |

La comparativa se limita a la familia Qwen3-VL porque no se dispone de datos de benchmarks de esta variante frente a modelos de otros fabricantes. La diferencia practica clave frente al original es la tasa de rechazos y la divergencia KL; el resto de capacidades deberia ser equivalente salvo degradacion por la ablacion.

## Limitaciones y advertencias

- Modelo decensored: la ablacion elimina deliberadamente las salvaguardas, por lo que puede generar contenido danino, ilegal o eticamente problematico. No es apto para aplicaciones de cara al publico sin filtros externos.
- Riesgo de alucinacion: como todo LLM, puede inventar hechos; la ablacion puede aumentar la confianza en respuestas incorrectas al reducir la tendencia a rechazar.
- Divergencia respecto al original: la KL de 0,0627 implica cambios medibles en la distribucion de salidas; puede haber degradacion en tareas especificas no evaluadas.
- Idiomas: no se dispone de lista cerrada de idiomas soportados; el OCR cubre 32 idiomas pero el soporte de generacion multilingue no esta documentado en la informacion disponible.
- Contexto: aunque el modelo declara 256K expandible a 1M, el rendimiento real en contextos muy largos no esta verificado para esta variante.
- Licencia: los pesos son Apache-2.0, lo que permite uso comercial, pero el uso de un modelo sin salvaguardas en produccion puede incumplir normativas de contenido (por ejemplo, la Ley de Servicios Digitales de la UE o las politicas de las plataformas de despliegue).
- Repositorio espejo: el repositorio analizado tiene 0 descargas y 0 likes, creado y actualizado el mismo dia; su procedencia es un espejo de heretic-org, no la publicacion original, lo que anade un salto de confianza en la cadena de custodia.
- La herramienta Heretic es AGPL-3.0; si se redistribuye la herramienta o se modifica, esa licencia aplica al codigo, no a los pesos.
- No hay datos de benchmarks estandar publicados para esta variante; la evaluacion se limita a las metricas de rechazo y KL del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NTRanch/Qwen-3-VL-2B-Instruct-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Demo (Space): https://huggingface.co/spaces/akhaliq/Qwen3-VL-2B-Instruct
- Proyecto Heretic: https://heretic-project.org
- Herramienta Heretic (repositorio): https://github.com/p-e-w/heretic
- Paper Qwen3-VL: https://arxiv.org/abs/2505.09388
- Paper Qwen2.5-VL: https://arxiv.org/abs/2502.13923
- Paper Qwen2-VL: https://arxiv.org/abs/2409.12191
- Paper Qwen-VL: https://arxiv.org/abs/2308.12966
- Repositorio de transformers: https://github.com/huggingface/transformers
