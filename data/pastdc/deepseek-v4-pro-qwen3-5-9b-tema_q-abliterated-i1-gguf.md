# pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated-i1-GGUF

## Resumen

DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated-i1-GGUF es una cuantización en formato GGUF del modelo base yuna1126/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated, publicada por el usuario pastdc. Se trata de una destilación de tipo "DeepSeek-V4-Pro" sobre la arquitectura Qwen3.5 de 9B parámetros (9.197.093.888 parámetros totales según safetensors), con ajuste fino supervisado (SFT) y aprendizaje por refuerzo (RL, variante GSPO) orientado a razonamiento, matemáticas, STEM y uso de herramientas. El nombre incluye "Tema_Q-Abliterated", que sugiere una intervención de edición/ablación sobre el comportamiento del modelo base, aunque no se detalla su naturaleza.

El modelo está pensado para inferencia local y despliegue en servidores, ya que se distribuye en cuantizaciones GGUF generadas con imatrix (importante para la calidad en cuantizaciones bajas). Soporta seis idiomas declarados (inglés, chino, coreano, japonés, español y ruso) y está etiquetado como compatible con endpoints de text-generation-inference. La licencia es Apache 2.0, lo que facilita el uso comercial, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de 9B con capacidades de razonamiento y tool calling que puede ejecutarse en hardware de consumo; por otro, advierte de que se trata de una publicación derivada con muy poca información verificable (1 descarga, 0 likes, sin pipeline declarado, sin benchmarks), por lo que debe evaluarse con cautela antes de usarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), según tags del repositorio; detalles de capas y atención no disponibles |
| Parametros totales | 9.197.093.888 (9,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con imatrix (niveles concretos no listados en la información disponible) |
| Idiomas soportados | en, zh, ko, ja, es, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 81,3 GB); el base se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura Qwen3.5 (transformer decoder-only) con 9,2B parámetros. Según los tags, el entrenamiento combina destilación desde un modelo "DeepSeek-V4-Pro", SFT y una fase de RL con GSPO (Group Sequence Policy Optimization), además de datos de matemáticas, STEM y tool use. También aparece el tag "mtp" (multi-token prediction), lo que sugiere que el modelo incorpora predicción multi-token como objetivo auxiliar, una técnica que puede acelerar la decodificación especulativa.

La variante "Tema_Q-Abliterated" implica una modificación deliberada del comportamiento del modelo base, pero no se documenta en la información disponible qué dirección de ablación se aplicó ni con qué metodología. La cuantización GGUF de pastdc se generó con imatrix, lo que habitualmente mejora la fidelidad respecto a cuantizaciones sin matriz de importancia, especialmente en niveles de 4 bits o inferiores. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni detalles del proceso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional multi-turno (tag "conversational").
- Razonamiento explícito con etiquetas think (tag "reasoning"), útil para problemas de varios pasos.
- Matemáticas y STEM, reforzados mediante SFT y RL.
- Tool calling y function calling, con tag explícito "tool-use" y "function-calling".
- Destilación desde un modelo mayor (DeepSeek-V4-Pro), orientada a transferir capacidad de razonamiento a un tamaño de 9B.
- Multilingüe en inglés, chino, coreano, japonés, español y ruso.
- Predicción multi-token (MTP) como posible mecanismo de aceleración de inferencia.
- Compatibilidad declarada con endpoints de text-generation-inference.

## Casos de uso

- Asistente de razonamiento local: al ser un modelo de 9B en GGUF, puede ejecutarse en una estación de trabajo con GPU de consumo para resolver problemas matemáticos y de lógica paso a paso, con las etiquetas think separando el razonamiento de la respuesta final.
- Automatización de soporte técnico multi-idioma: los seis idiomas declarados permiten atender consultas en español, inglés, chino, coreano, japonés y ruso desde un único despliegue, reduciendo la necesidad de modelos por idioma.
- Agente con tool calling en pipelines internos: el soporte de function calling permite conectar el modelo a APIs de calendario, bases de datos o sistemas de tickets, con el bucle de agente gestionado por el orquestador (LangChain, LlamaIndex, etc.).
- Generación de código asistida en IDE: integrable mediante llama.cpp u Ollama como backend local para autocompletado y explicación de código, sin enviar datos a la nube.
- Tutoría STEM: explicaciones de física, química o cálculo con razonamiento intermedio visible, adecuado para entornos educativos que requieran trazabilidad del proceso.
- Prototipado rápido en investigación: al estar en GGUF y con licencia Apache 2.0, sirve para experimentar con destilaciones de razonamiento en hardware modesto antes de escalar a modelos mayores.
- Procesamiento de documentos técnicos multilingües: resumen y extracción de información en los seis idiomas soportados, con la salvedad de que la longitud de contexto no está documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 9,2B parámetros, aproximadamente 6-7 GB en Q4_K_M, 10-12 GB en Q8_0 y 18-19 GB en FP16. Estas cifras son estimaciones por tamaño, no medidas publicadas para este modelo.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones altas y contexto largo; RTX 3090/4080 (16-24 GB) para Q4-Q8; A100/H100 solo si se busca throughput alto o contexto muy extendido.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantizaciones Q4 o inferiores; en 6 GB solo con cuantizaciones muy agresivas y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (compatible según tags) y vLLM si se convierte a safetensors.
- Latencia y throughput: no disponibles; dependen del hardware y del nivel de cuantización.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated-i1-GGUF | 9,2B | no disponible | Apache 2.0 | GGUF | Cuantización derivada, sin benchmarks publicados |
| Qwen3.5-9B (base de la familia) | ~9B | no disponible en esta ficha | Apache 2.0 | safetensors/GGUF | Modelo original de referencia; capacidades nativas de la familia |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | 32K (típico en la familia R1 distill) | MIT/Apache según variante | safetensors/GGUF | Destilación de razonamiento ampliamente evaluada, con benchmarks públicos |

La comparación es limitada porque no hay datos de rendimiento del modelo evaluado. La alternativa más directa es el propio Qwen3.5-9B sin destilación, y como referencia de destilaciones de razonamiento en tamaño similar, DeepSeek-R1-Distill-Qwen-7B, que sí cuenta con evaluaciones publicadas.

## Limitaciones y advertencias

- Repositorio con acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar.
- Información muy escasa: 1 descarga, 0 likes, sin pipeline declarado y sin benchmarks; no hay evidencia pública de calidad.
- La modificación "Tema_Q-Abliterated" no está documentada; puede alterar el comportamiento del modelo de formas no previstas (por ejemplo, suprimir ciertos temas o respuestas), lo que exige evaluación propia antes de producción.
- Riesgo de alucinación inherente a modelos de 9B, especialmente en dominios especializados y en idiomas con menos datos (español, coreano, ruso).
- Longitud de contexto no disponible; no se debe asumir una ventana larga sin verificarla empíricamente.
- La cuantización GGUF introduce pérdida de precisión respecto al modelo original; usar imatrix mitiga pero no elimina el efecto.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base y de los datos de destilación antes de uso comercial.
- El tag "mtp" sugiere decodificación multi-token, pero no se documenta su impacto real en latencia ni su compatibilidad con todos los backends.

## Enlaces

- Repositorio GGUF: https://huggingface.co/pastdc/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated-i1-GGUF
- Modelo base: https://huggingface.co/yuna1126/DeepSeek-V4-Pro-Qwen3.5-9B-Tema_Q-Abliterated
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.
