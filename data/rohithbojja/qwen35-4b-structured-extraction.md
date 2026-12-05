# rohithbojja/qwen35-4b-structured-extraction

## Resumen

El modelo `rohithbojja/qwen35-4b-structured-extraction` es un fine-tune de Qwen3.5-9B orientado a extracción estructurada de información. Recibe un contexto, una pregunta y un JSON Schema, y devuelve un único objeto JSON compacto que cumple el esquema. Se distribuye bajo licencia Apache-2.0 y está pensado como extractor "System-1" sin razonamiento explícito: el modo thinking está desactivado por defecto y cada registro ocupa unos 60 tokens de salida.

El autor lo publica como parte de una familia (2B, 4B, 9B; bf16 y block-FP8) para el Interfaze System-1 Extraction Challenge y lo evalúa sobre el Structured Output Benchmark (SOB) con el prompt y el scorer oficiales del benchmark. La variante aquí descrita tiene 4.659.865.088 parámetros reales según safetensors, aunque el model card indica que el modelo base es Qwen3.5-9B, por lo que existe una discrepancia entre el nombre del repositorio y el tamaño declarado.

La relevancia práctica está en su enfoque: sustituye el prompting complejo y el razonamiento largo por una salida JSON directa y compacta, con plantilla de chat parcheada para que un cliente de chat-completions estándar reciba JSON limpio sin necesidad de pasar `response_format`. Está entrenado para contextos de hasta 70.000 tokens y verificado con needle-in-haystack hasta 245.000 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 (`Qwen3_5ForConditionalGeneration`), con capas Gated-DeltaNet; fine-tune LoRA fusionado |
| Parametros totales | 4.659.865.088 (según safetensors); el model card declara base Qwen3.5-9B |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | Entrenado hasta 70.000 tokens; verificado en needle-in-haystack hasta 245.000 tokens; `max_model_len` 262.144 |
| Tipos de cuantizacion | bf16 y block-FP8 (variantes publicadas en la familia) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); pesos fusionados, sin adaptador |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B con la arquitectura oficial `Qwen3_5ForConditionalGeneration`, que incluye proyecciones Gated-DeltaNet además de atención y MLP. El ajuste se realizó con LoRA de rango 64 y alpha 128 aplicado a las proyecciones de atención, MLP y Gated-DeltaNet de todas las capas, con la pérdida calculada únicamente sobre el JSON objetivo. La tasa de aprendizaje fue de 2e-4 en la etapa 1 y 5e-5 en la etapa 2, y los adaptadores se fusionaron en los pesos base.

Los datos de entrenamiento son exclusivamente públicos y sintéticos derivados de ellos. La etapa 1 usó 19.665 filas de texto de SOB (`interfaze-ai/sob`, MIT) durante una época. La etapa 2 combinó 155 filas de imagen (OCR markdown, con aumento de poda de esquema x2), 79 filas de audio (transcripciones de reuniones, sobremuestreadas x2), 240 filas sintéticas de needle-in-haystack de entre 6.000 y 65.000 tokens, y 1.500 filas de replay de la etapa 1. Se excluyeron las filas de test de SOB y cualquier fila de entrenamiento que compartiera fuente HotpotQA o contexto con ellas. La plantilla de chat incluida está parcheada para que el prompt sin thinking sea el comportamiento por defecto.

## Capacidades

- Extracción de información estructurada: genera un objeto JSON compacto que cumple un JSON Schema proporcionado.
- Salida JSON directa sin razonamiento explícito (thinking desactivado por defecto), con unos 60 tokens por registro.
- Procesamiento de contexto largo: entrenado hasta 70.000 tokens y verificado en needle-in-haystack hasta 245.000 tokens.
- Manejo de modalidades representadas como texto: filas de imagen vía OCR markdown y filas de audio vía transcripciones ASR; no procesa píxeles ni ondas.
- Independencia del system prompt: la precisión varía menos de un punto entre prompt oficial, genérico y sin prompt.
- Compatibilidad con `response_format` (`json_object` y `json_schema` estricto) en vLLM sin degradar la precisión.
- Decodificación estructurada opcional que garantiza JSON válido a costa de aproximadamente un 11% menos de velocidad.
- No dispone de tool calling, function calling ni capacidades de agente multi-paso según la información disponible.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Extracción de campos de contratos y facturas: se envía el texto del documento como contexto, una pregunta concreta y el esquema de campos esperados, y el modelo devuelve el JSON con los valores extraídos, aprovechando su entrenamiento en spans cortos.
- Procesamiento de documentos escaneados: tras aplicar OCR, el markdown resultante se pasa como contexto para extraer entidades y campos estructurados, ya que el modelo fue entrenado con filas de imagen representadas como OCR markdown.
- Transcripción de reuniones a actas estructuradas: las transcripciones ASR se convierten en JSON con acuerdos, asistentes y acciones, aunque conviene limitar la longitud de las respuestas para evitar truncamientos.
- Pipelines de ingesta de datos: integrado vía vLLM con `response_format` `json_schema` estricto para garantizar que cada registro de salida sea JSON válido antes de insertarlo en una base de datos.
- Enriquecimiento de bases de conocimiento: dado un contexto largo (hasta 70.000 tokens de entrenamiento), extraer relaciones y atributos de artículos o informes en un esquema fijo.
- Extracción sobre corpus extensos con contexto largo: el modelo mantiene precisión en needle-in-haystack a 8k, 32k y 128k tokens, lo que permite localizar datos concretos en documentos largos sin trocear en exceso.
- Servicio de extracción de baja latencia: con unos 60 tokens de salida por registro y 24,6 registros/s en una H100 (variante 4B bf16), es adecuado para volúmenes altos de registros cortos.

## Benchmarks y rendimiento

Resultados sobre SOB (prompt y scorer oficiales, sin thinking, 5.000 filas de test de texto, vLLM 0.17.0 con `max_model_len` 8192):

| Modelo | Value Accuracy | Validez JSON | Overall (media de 7 métricas) | Registros/s (1 H100 compartida) |
|---|---|---|---|---|
| Este modelo (9B, bf16) | 0.8656 (IC 95% 0.859-0.872) | 0.9986 | 0.9055 | 16.4 |
| Variante 4B, bf16 | 0.8551 (0.848-0.863) | 0.9980 | 0.8993 | 24.6 |
| Variante 4B, block-FP8 | 0.8541 (0.846-0.862) | 0.9972 | 0.8982 | 27.2 |
| GPT-5.4 (leaderboard público, SOB completo) | 0.825 | no disponible | no disponible | no disponible |

Modalidades (filas de desarrollo reservadas: 54 de imagen, 36 de audio, intervalos amplios), etapa 2 del 9B: Value Accuracy 0.643 en imagen y 0.274 en audio; unificado con los pesos del leaderboard (13.054 / 602 / 343) da 0.846 de Value Accuracy y 0.893 overall. Contexto largo (needle in haystack, 100 filas por longitud): 0.834 a 8k, 0.863 a 32k y 0.797 a 128k tokens.

## Requisitos de hardware

- VRAM estimada: en bf16, aproximadamente 9,3 GB solo para pesos (tamaño del repo), más overhead de KV cache; en block-FP8, alrededor de la mitad para los pesos.
- GPU recomendadas: H100 para las cifras de throughput publicadas (16,4 registros/s en la variante 9B bf16); A100 80 GB para despliegues con contexto largo.
- GPU de consumo: el tamaño de pesos en bf16 permite encajar en GPUs de 24 GB (RTX 4090, RTX 3090) para contextos moderados; en FP8 o cuantizaciones adicionales el margen aumenta.
- Opciones de despliegue: vLLM (`vllm serve`, probado en 0.17.0 y 0.34), con `trust_remote_code=True`; compatible con `response_format` `json_object` y `json_schema` estricto. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 16,4 registros/s en 9B bf16 y 24,6-27,2 registros/s en 4B bf16/block-FP8 sobre una H100 compartida; la decodificación estructurada reduce la velocidad aproximadamente un 11%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Value Accuracy (SOB) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (9B, bf16) | 4,66B (declarado base 9B) | 70k entrenamiento / 262k máx. | 0.8656 | Apache-2.0 | Hugging Face |
| Variante 4B, bf16 | no disponible | no disponible | 0.8551 | Apache-2.0 | Hugging Face (familia) |
| Variante 4B, block-FP8 | no disponible | no disponible | 0.8541 | Apache-2.0 | Hugging Face (familia) |
| GPT-5.4 | no disponible | no disponible | 0.825 | propietaria | API |

Las variantes 2B, 4B y 9B forman la familia publicada por el mismo autor; no se dispone de datos de otros modelos comparables de extracción estructurada en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con las convenciones de etiquetado de SOB: los spans son cortos (por ejemplo, nombres de ítems sin sufijos de unidad), lo que puede discrepar con otros benchmarks.
- Las respuestas abstractivas largas (resúmenes de reuniones, muchas listas) pueden superar el límite de 2.048 tokens de salida o terminar con un error de corchetes en el JSON compacto; una respuesta truncada o malformada no es JSON válido. Es la principal debilidad en audio (7 de 36 filas de desarrollo inválidas en 9B; 3 de 36 en 4B).
- Los campos de justificación en texto libre no pueden coincidir exactamente con una cadena de referencia; ningún modelo puntúa en ellos bajo igualdad estricta.
- Las muestras de imagen (54 filas) y audio (36 filas) son pequeñas; los números por modalidad son indicativos.
- Riesgo de alucinación en la extracción de valores no presentes en el contexto; el modelo no incorpora verificación explícita.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- No procesa píxeles ni ondas directamente: imagen y audio deben llegar como texto (OCR o ASR).
- La discrepancia entre el nombre del repositorio (4B), el tamaño real en safetensors (4,66B) y el modelo base declarado (Qwen3.5-9B) debe verificarse antes de desplegar en producción.
- Licencia Apache-2.0 permite uso comercial, pero el autor advierte que el modelo se entrenó solo con datos públicos y sintéticos, sin datos de clientes.

## Enlaces

- Hugging Face: https://huggingface.co/rohithbojja/qwen35-4b-structured-extraction
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset SOB: https://huggingface.co/datasets/interfaze-ai/sob
- Repositorio del benchmark (referenciado en el model card): https://github.com/JigsawStack/sob
- No se han encontrado en la información disponible otros enlaces a papers, blogs o demos.
