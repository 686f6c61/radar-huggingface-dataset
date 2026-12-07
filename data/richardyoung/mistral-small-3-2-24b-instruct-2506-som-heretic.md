# richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic es un ajuste fino (fine-tune) del modelo Mistral Small 3.2 24B Instruct, publicado por el usuario richardyoung. Se trata de una variante "abliterated" o "decensored" del modelo base, es decir, un modelo al que se le ha aplicado una tecnica de edicion de pesos orientada a eliminar los mecanismos de rechazo aprendidos durante el alineamiento. El sufijo "SOM" y el tag "heretic" hacen referencia a la herramienta Heretic, un framework de abliteration automatica, y a la tecnica SOM (Steering of Model), aunque la model card no detalla la metodologia exacta.

El modelo conserva la arquitectura multimodal del Mistral Small 3.2 base, con 24.011.361.280 parametros totales y capacidad de procesar imagen y texto (pipeline image-text-to-text). Mantiene el soporte multilingue del original, con 24 idiomas declarados, y una ventana de contexto que, en la familia Mistral Small 3.x, se situa en 128.000 tokens, aunque este dato no se confirma de forma explicita en la informacion proporcionada.

Su relevancia es doble: por un lado, ofrece una alternativa sin censura sobre un modelo de 24B con vision, lo que resulta util para investigacion en interpretabilidad y estudio de sesgos; por otro, su publicacion bajo licencia Apache 2.0 (heredada del base) y su formato safetensors compatible con vLLM facilitan el despliegue en produccion. No obstante, el acceso esta restringido (gated) y el modelo cuenta con muy pocas descargas y ningun "like", lo que sugiere que es un experimento reciente y poco validado por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral Small 3.2), vision encoder + language model |
| Parametros totales | 24.011.361.280 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explicita (la familia Mistral Small 3.x declara 128.000 tokens) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan GGUF ni AWQ) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn |
| Licencia | Apache 2.0 (segun tag; el autor declara openrail++ en los tags, discrepancia a tener en cuenta) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 48,1 GB |
| Biblioteca de inferencia | vLLM |
| Modalidad | Image-text-to-text (vision + lenguaje) |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo parte de unsloth/Mistral-Small-3.2-24B-Instruct-2506, un checkpoint de Mistral AI de 24B parametros con arquitectura transformer densa y capacidad multimodal. La capa de vision permite procesar imagenes junto con texto en el mismo contexto, y el modelo base fue entrenado por Mistral AI con un pipeline que incluye preentrenamiento, ajuste supervisado y alineamiento por preferencias (DPO), aunque los detalles exactos de esa etapa no se reproducen en la informacion disponible.

La modificacion introducida por richardyoung consiste en una tecnica de abliteration (eliminacion de direcciones de rechazo en el espacio de activaciones) asistida por la herramienta Heretic, segun indican los tags "heretic", "uncensored", "decensored" y "abliterated". No se especifica cuantos parametros se han modificado, que capas se han intervenido ni si se ha realizado un ajuste fino posterior para recuperar capacidades. Tampoco se documenta el numero de tokens adicionales de entrenamiento ni la composicion del dataset. El tag arxiv:2611.17846 apunta a un paper relacionado, pero su contenido no se detalla en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno en 24 idiomas, incluyendo espanol, frances, aleman, portugues, italiano, japones, coreano, ruso, chino, arabe, persa, indonesio, malayo, nepalí, polaco, rumano, serbio, sueco, turco, ucraniano, vietnamita, hindi y bengali.
- Comprension de imagenes y respuesta en texto (image-text-to-text): descripcion de imagenes, respuesta a preguntas visuales y razonamiento sobre contenido grafico.
- Razonamiento y matematicas, heredados del modelo base Mistral Small 3.2.
- Generacion de codigo y soporte de tool calling / function calling, segun las capacidades del base.
- Capacidad de agente y razonamiento multi-paso, aunque no se documenta de forma explicita en esta variante.
- Ausencia (o reduccion) de mecanismos de rechazo: el modelo esta disenado para no declinar peticiones que el base rechazaria, lo que constituye su rasgo diferencial.
- No se documenta modo "thinking" explicito ni soporte de audio.

## Casos de uso

- Investigacion en interpretabilidad y alineamiento: comparar las activaciones y respuestas de esta variante con el modelo base para estudiar como se codifican los mecanismos de rechazo y que informacion se pierde tras la abliteration.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas sensibles (violencia, contenido adulto, humor negro) sin los bloqueos del modelo alineado, en entornos controlados y con revisión humana.
- Red teaming y evaluacion de seguridad: usar el modelo como generador de respuestas adversarias para probar clasificadores de contenido, filtros de moderacion y sistemas de deteccion de toxicidad.
- Analisis de imagenes en dominios sensibles: descripcion de imagenes medicas, forenses o de contenido potencialmente perturbador donde un modelo censurado se negaria a responder, siempre con las salvaguardas organizativas adecuadas.
- Asistente multilingue de proposito general: al conservar los 24 idiomas del base, puede emplearse en atencion al cliente o traduccion para mercados diversos, aunque con supervision por el riesgo de contenido inapropiado.
- Prototipado rapido con vLLM: al publicarse en safetensors y con tag vLLM, puede servirse con el servidor OpenAI-compatible de vLLM para experimentar con la API antes de decidir si se adopta en produccion.
- Estudio de degradacion tras abliteration: medir la perdida de capacidades (MMLU, HumanEval, etc.) respecto al base para cuantificar el coste de eliminar la censura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No se proporcionan cifras de MMLU, HumanEval, GSM8K, MMMU ni de ninguna otra evaluacion, ni para esta variante ni comparadas con el modelo base. Tampoco se documenta el impacto de la abliteration sobre el rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 48 GB solo para los pesos, mas overhead de KV cache y activaciones; se recomienda un minimo de 60-80 GB para contexto largo.
- VRAM estimada en cuantizacion de 8 bits: en torno a 24-28 GB, viable en una RTX 4090 (24 GB) solo con contexto corto y cuantizacion agresiva.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 14-16 GB, cabe en RTX 4090, RTX 4080 y GPUs consumer de 16 GB o mas, aunque no se distribuyen pesos GGUF oficiales en el repositorio.
- GPU recomendadas: A100 80 GB, H100 80 GB o 2x A100 40 GB para BF16; L40S 48 GB para FP8; RTX 4090 para cuantizacion 4-8 bits.
- Opciones de despliegue: vLLM (biblioteca declarada), TGI, llama.cpp/Ollama si se generan cuantizaciones GGUF a partir de los safetensors, y transformers con accelerate.
- Latencia y throughput: no disponibles. Como referencia orientativa de la familia, un 24B denso en A100 80 GB suele ofrecer decenas de tokens por segundo por peticion en BF16, pero no se aportan mediciones para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Acceso |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic (este) | 24,0B | No disponible (familia: 128k) | Si | Apache 2.0 / openrail++ (discrepancia) | Gated |
| unsloth/Mistral-Small-3.2-24B-Instruct-2506 (base) | 24,0B | 128k (familia) | Si | Apache 2.0 | Abierto |
| Mistral-Small-3.1-24B-Instruct-2503 | 24,0B | 128k | Si | Apache 2.0 | Abierto |
| Gemma-3-27B-IT | 27B | 128k | Si | Gemma Terms | Abierto |
| Qwen2.5-VL-32B-Instruct | 32B | 128k | Si | Apache 2.0 | Abierto |

La comparativa se limita a parametros, contexto y licencia, ya que no hay datos de rendimiento publicados para esta variante. Frente al base, la diferencia clave es la eliminacion de rechazos, a costa de una posible degradacion de capacidades no cuantificada. Frente a Gemma-3-27B-IT y Qwen2.5-VL-32B, ofrece un tamano intermedio y licencia permisiva, pero carece de validacion comunitaria (57 descargas, 0 likes).

## Limitaciones y advertencias

- Modelo sin censura: puede generar contenido violento, sexual, ilegal o danino. No es apto para aplicaciones de cara al publico sin filtros adicionales y supervision humana.
- Riesgo elevado de alucinacion y de respuestas factualmente incorrectas, agravado por la posible degradacion de capacidades tras la abliteration, que no se ha medido.
- Sesgos del modelo base (Mistral Small 3.2) probablemente amplificados al eliminar los mecanismos de rechazo que parcialmente los mitigaban.
- Discrepancia de licencia: los tags incluyen tanto apache-2.0 como openrail++, lo que genera incertidumbre sobre las condiciones reales de uso comercial. Conviene verificar con el autor antes de desplegar en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para uso automatizado y para integracion en pipelines.
- No se distribuyen cuantizaciones GGUF ni AWQ oficiales; el despliegue en GPUs consumer exige generar los pesos cuantizados por cuenta propia.
- No hay benchmarks publicados: imposible evaluar de antemano la calidad real frente al base o a alternativas.
- Validacion comunitaria practicamente nula (57 descargas, 0 likes, creado en noviembre de 2026): no hay evidencia de robustez en produccion.
- El tag arxiv:2611.17846 sugiere un paper asociado, pero su contenido no se ha verificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Mistral-Small-3.2-24B-Instruct-2506-SOM-heretic
- Modelo base: https://huggingface.co/unsloth/Mistral-Small-3.2-24B-Instruct-2506
- Paper referenciado (tag arxiv): https://arxiv.org/abs/2611.17846
- Herramienta Heretic (referencia por tag, sin URL confirmada en la informacion disponible): no disponible
- Documentacion de Mistral Small 3.2: no disponible en la informacion proporcionada
- Documentacion de vLLM: https://docs.vllm.ai
