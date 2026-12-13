# richmondsin/Qwen3.5-4B-DAgger

## Resumen

Qwen3.5-4B-DAgger es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario richmondsin en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta entradas combinadas de imagen y texto y genera texto como salida. El autor ha fusionado un adaptador LoRA en los pesos completos del modelo base, dando lugar a un modelo "merged" que no requiere cargar el adaptador por separado.

El modelo conserva la arquitectura del Qwen3.5-4B original (familia Qwen3.5, transformer multimodal) con 4.659.865.088 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de ~4B parámetros. El repositorio ocupa 9,3 GB, coherente con pesos en bf16. La única información pública sobre el ajuste es la relativa a la fusión del LoRA (r 16, alpha 32, 200 módulos), sin que se detallen los datos de entrenamiento del adaptador.

La relevancia de este modelo es limitada y de nicho: cuenta con 29 descargas y 0 likes, no dispone de model card descriptiva más allá de los detalles de la fusión, y no se especifican licencia, idiomas ni benchmarks. Resulta útil únicamente como ejemplo de pipeline de fusión de LoRA sobre un modelo multimodal de la familia Qwen3.5, o para quien necesite exactamente esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia Qwen3.5; detalles internos no disponibles |
| Parametros totales | 4.659.865.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un modelo de la familia Qwen3.5 con capacidad de procesamiento conjunto de imagen y texto (pipeline image-text-to-text). Sobre ese modelo base se aplicó un adaptador LoRA con rango 16, lora_alpha 32 y 200 módulos LoRA, que posteriormente se fusionó en los pesos completos mediante la regla W <- W + (lora_alpha / r) * B @ A, es decir, con un factor de escala de 2. La fusión se calculó en fp32 y los pesos resultantes se almacenaron en bf16. El autor proporciona el sha256 del adaptador (b3a5a47830d934234ef13e635f35d696b1cef62b42f2eec06fc24627644a91fa) como referencia de integridad.

No se dispone de información sobre los datos de entrenamiento del adaptador (número de tokens, composición del dataset, tareas objetivo), ni sobre si se aplicaron técnicas de RLHF, DPO u otras fases de alineación adicionales. Tampoco se documentan innovaciones técnicas específicas del ajuste más allá de la propia fusión del LoRA. Al ser un modelo "merged", no es necesario cargar el adaptador por separado, lo que simplifica el despliegue con transformers y frameworks compatibles.

## Capacidades

- Generación de texto a partir de entradas multimodales (imagen y texto), según el pipeline image-text-to-text declarado.
- Conversación multi-turno (tag conversational), heredada de la configuración del modelo base.
- Procesamiento de imágenes junto con instrucciones textuales, aunque no se detallan las tareas concretas para las que fue ajustado el adaptador.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que facilita su despliegue en infraestructuras de inferencia gestionadas.
- Capacidades específicas del ajuste (razonamiento, código, matemáticas, tool calling, agentes) no documentadas para esta variante concreta.
- Soporte multilingüe no disponible en la información proporcionada.

## Casos de uso

- Evaluación de pipelines de fusión LoRA: el modelo sirve como referencia práctica para validar flujos de merge de adaptadores sobre modelos multimodales Qwen3.5, comparando la salida fusionada con la del modelo base más el adaptador.
- Prototipado de asistentes visuales: al ser image-text-to-text, puede emplearse para experimentar con descripción de imágenes o respuesta a preguntas sobre contenido visual en entornos de desarrollo, siempre validando la calidad real del ajuste.
- Despliegue en endpoints compatibles: gracias al tag endpoints_compatible, puede integrarse en servicios de inferencia gestionados para pruebas de concepto internas.
- Investigación sobre ajuste fino de modelos de ~4B: su tamaño (4,66B parámetros) permite experimentar con técnicas de fine-tuning y merge en hardware de gama alta consumer.
- Generación de texto conversacional en aplicaciones de demostración: el tag conversational sugiere uso en chatbots de prueba, aunque sin garantías documentadas de calidad.
- Reproducibilidad de experimentos: el sha256 del adaptador y los parámetros del LoRA permiten reproducir la fusión y auditar el proceso en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 9,3 GB solo para los pesos, más memoria adicional para el contexto y las activaciones (estimación orientativa de 12-16 GB en función de la longitud de contexto).
- Cuantización a 8 bits: alrededor de 5 GB de pesos; a 4 bits, alrededor de 2,5-3 GB, aunque no se distribuyen versiones GGUF oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con contexto moderado.
- Cabe en GPU consumer de gama alta (RTX 4090, 3090) en bf16; en GPUs con 8-12 GB requeriría cuantización, no documentada por el autor.
- Opciones de despliegue: transformers (librería declarada); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta variante.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-DAgger | 4,66B | no disponible | Si (image-text-to-text) | no disponible | Hugging Face (29 descargas) |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | Si | no disponible | Hugging Face (modelo base oficial) |
| Alternativas de ~4B multimodales de otras familias | no disponible | no disponible | Si | variable | no disponible |

La comparación con alternativas de la misma categoría no puede completarse con datos verificables en la información proporcionada; se recomienda contrastar con las fichas oficiales de los modelos base y de otras familias multimodales de tamaño similar.

## Limitaciones y advertencias

- Ausencia de model card descriptiva: no se documentan datos de entrenamiento del adaptador, tareas objetivo ni evaluación de calidad.
- Licencia no especificada: no se puede confirmar el uso comercial; debe verificarse la licencia del modelo base Qwen/Qwen3.5-4B antes de cualquier despliegue en producción.
- Idiomas no declarados: el soporte multilingüe es incierto y debe validarse empíricamente.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks ni evaluación publicada, el riesgo no está cuantificado.
- Sesgos: no se han publicado análisis de sesgos para esta variante.
- Contexto máximo no documentado: limita la planificación de aplicaciones con ventanas largas.
- Popularidad muy baja (29 descargas, 0 likes): no hay evidencia comunitaria de robustez ni reportes de uso.
- Al ser un merge de LoRA sin validación publicada, la calidad del ajuste respecto al modelo base es desconocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richmondsin/Qwen3.5-4B-DAgger
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
