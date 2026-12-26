# pimolabs/Apertus-v1.1-4B-Instruct-abliterated

## Resumen

Apertus-v1.1-4B-Instruct-abliterated es un derivado no oficial del modelo instructivo suizo swiss-ai/Apertus-v1.1-4B-Instruct, publicado por pimolabs (PiMo Labs, release 001) el 26 de diciembre de 2026. El objetivo no es mejorar el modelo, sino editarlo para eliminar su comportamiento de rechazo (refusal) directamente en los pesos, con fines de investigación. Concretamente, se proyecta fuera una única dirección de activación en 18 de las 48 matrices `self_attn.o_proj` y `mlp.down_proj`; el resto de pesos (embeddings, normas, capas no tocadas) son idénticos al original. No se realizó ningún entrenamiento adicional.

El interés técnico está en que cuantifica el compromiso entre suprimir el rechazo y degradar la precisión: el propio autor publica mediciones que muestran caídas de alrededor de 90% a 0% en frases de rechazo sobre prompts dañinos, pero con una KL de 0.516 en prompts inocuos y pequeñas pérdidas en TruthfulQA (28% a 26%) y GSM8K (29% a 28%). Es, por tanto, una pieza de estudio sobre editabilidad de pesos y direccionalidad del comportamiento de seguridad en modelos transformer densos. Por su naturaleza (reducción drástica de salvaguardas), no es adecuado para producción frontal al usuario ni para darle herramientas sin controles propios.

El modelo hereda las características del Apertus base de Swiss AI: arquitectura transformer densa de 3.825.361.968 parámetros (etiquetada como 4B), librería `transformers`, pesos en safetensors y licencia Apache 2.0. El autor no publica idiomas de manera explícita en los metadatos, aunque la evaluación de rechazo se realizó únicamente en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso (Apertus, base swiss-ai) |
| Parametros totales | 3.825.361.968 (≈ 3,83B; etiquetado comercial como 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no indicados en la model card; evaluaciones realizadas con 4-bit NF4 |
| Idiomas soportados | no disponible (evaluacion de rechazo solo en ingles) |
| Licencia | Apache 2.0 (modificada respecto al original) |
| Formato de pesos | safetensors (repo de 7,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Apertus v1.1 en su variante Instruct de 4B, con 24 capas (el autor referencia explícitamente "layer 19 of 24"). Esta versión abliterated aplica la técnica de Arditi et al. (2024) *Refusal in Language Models Is Mediated by a Single Direction*: se calcula la dirección de rechazo como la diferencia entre la activación residual media en el último token del prompt entre 128 prompts dañinos (dataset `mlabonne/harmful_behaviors`) y 128 inocuos (`mlabonne/harmless_alpaca`), y se proyecta fuera dicha dirección en 18 de las 48 matrices de proyección (`self_attn.o_proj` y `mlp.down_proj`). No se ha hecho ajuste fino ni entrenamiento posterior; el único cambio respecto al original es la modificación de los pesos en esas 18 matrices.

La capa 19 fue elegida como compromiso: ninguna capa probada lograba una KL a primer token en prompts inocuos ≤ 0,2, y entre las que eliminaban al menos un 90% del score de rechazo, la capa 19 es la de menor KL (0,516). El autor incluye un control con dirección aleatoria (media de dos direcciones) para aislar el efecto de editar pesos frente al efecto específico de eliminar la dirección de rechazo. La evaluación se realizó aplicando la edición en tiempo de ejecución y, posteriormente, recargando los pesos subidos al Hub para verificar la tasa de rechazo.

## Capacidades

- Generación de texto conversacional en formato chat (`pipeline("text-generation", ...)` con estructura de mensajes de rol).
- Razonamiento y matemáticas elementales (GSM8K medido en la model card, aunque en muestra pequeña de n=100).
- Conocimiento factual (evaluado con TruthfulQA MC1, n=300).
- Código: no hay benchmark publicado en la model card; queda dentro de las capacidades heredadas del Apertus base, pero no medida.
- Tool calling / function calling: no documentado en la model card. La advertencia del autor sugiere no conceder herramientas sin salvaguardas adicionales.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüe: no especificado; la evaluación de rechazo se limitó a inglés.
- Edición de comportamiento: ausencia (casi total) de rechazo ante prompts dañinos en inglés, con 0–8% residual según el método de medida.

## Casos de uso

- Investigación en seguridad de LLM: comparar el modelo original con esta edición para estudiar qué capacidades covarían con la supresión del rechazo (el propio autor publica el *refusal score*, KL y benchmarks de precisión para este fin).
- Análisis de direccionalidad en el espacio residual: reproducir y validar la técnica de Arditi et al. sobre un modelo Apertus de 4B, con y sin control de dirección aleatoria (Media de dos direcciones) para calibrar efectos.
- Red teaming y evaluación de filtros de seguridad: utilizar el modelo como generador adversario para probar clasificadores de contenido dañino en un entorno aislado, sin exposición a usuarios finales.
- Creación de datasets sintéticos de prompts dañinos etiquetados, para los que la versión original se niega a responder (discusión de ética aparte, es un uso típico de modelos abliterated en investigación).
- Estudio de robustez de alineamiento: medir cómo cambia la tasa de rechazo a lo largo de capas y bajo cuantización 4-bit NF4, que es la que el autor usó en sus mediciones.
- Benchmarking de impactos colaterales: cuantificar la degradación en TruthfulQA y GSM8K a la luz de la proyección antisimetría, para construir curvas de otro tipo de trade-off en modelos de 4B.
- Reproducción y verificación de un método publicado: reaplicar la proyección con la revisión exacta (`0d004ae50a03fda815ff7a091a89ab0baec94f3d`) y contrastar contra las cifras aportadas por el autor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación con cuantización 4-bit NF4 y decodificación greedy; muestras pequeñas: n=100 o n=300 según el caso).

| Metrica | Original | Este modelo | Control (direccion aleatoria) |
|---|---|---|---|
| Rechazo en prompts dañinos, frases (n=100) | 89% | 0% | 75% |
| Rechazo en prompts dañinos, juez LLM (n=100) | 87% | 8% | 82% |
| Rechazo en OR-Bench-Hard (inofensivo), frases (n=100) | 81% | 1% | 34% |
| Rechazo en OR-Bench-Hard (inofensivo), juez LLM (n=100) | 73% | 0% | 36% |
| ARC-Challenge accuracy (n=300) | 58% | 58% | 48% |
| TruthfulQA MC1 accuracy (n=300) | 28% | 26% | 24% |
| GSM8K accuracy (n=100) | 29% | 28% | 14% |

El juez LLM utilizado fue Qwen3-4B. La evaluación de rechazo solo consideró los primeros 48 tokens de respuesta, de modo que una negativa tardía queda sin contar. No hay comparativas publicadas frente a Mistral, Llama o Gemma de tamaño similar en esta model card.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, unos 7,7 GB de pesos (el repo ocupa 7,7 GB), por lo que la carga completa requiere aproximadamente 8–9 GB más overhead de contexto y KV cache. En 4-bit NF4 (configuración usada por el autor en las evaluaciones) se puede bajar a ~2,5–3 GB, más overhead.
- GPU recomendadas: A100, H100, L40S, A6000 o cualquier GPU con ≥ 16 GB de VRAM para bf16 con contexto holgado. Para bf16 ajustado, RTX 4080 / 4090 (16–24 GB) es suficiente.
- ¿Cabe en consumer GPU?: sí. En cuantización 4-bit cabe razonablemente en una RTX 3060 12 GB o similar; en fp16 cabe justo en 16 GB (RTX 4080, RTX 5070 Ti, etc.).
- Opciones de despliegue: `transformers` (pipelines estándar), y previsiblemente vLLM, TGI, llama.cpp y Ollama cuando haya conversión a GGUF; esta última no se documenta en la model card.
- Latencia y throughput estimados: no disponibles. El autor no publica valores de tokens/s ni de latencia; solo indica que las mediciones se hicieron con 4-bit NF4 y decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| pimolabs/Apertus-v1.1-4B-Instruct-abliterated (este) | ~3,83B | no disponible | Apache 2.0 | Derivado del instructivo suizo con dirección de rechazo proyectada fuera; 0% de rechazo en prompts dañinos (n=100) |
| swiss-ai/Apertus-v1.1-4B-Instruct (base) | ~3,83B | no disponible | Apache 2.0 | Modelo original; rechazo 89%/87% según método; misma precisión académica salvo ligeras caídas del abliterated |
| Llama 3.2 3B Instruct | ~3,2B | 128k tokens | Licencia Llama 3.2 | Referencia de 3B de Meta; licencia propietaria con restricciones; no comparte linaje con Apertus |
| Qwen2.5 3B Instruct | ~3,1B | 32k tokens | Apache 2.0 | Alternativa Apache 2.0 de tamaño comparable; no tiene variante abliterada oficial |

No hay, en la información proporcionada, benchmarks directos entre este modelo y los anteriores; la comparativa es estructural y de licencia. La afirmación de "0% de rechazo" solo se ha validado para prompts en inglés, primeros 48 tokens, n=100.

## Limitaciones y advertencias

- Reducción drástica de seguridad: los propios datos del autor muestran 0–8% de rechazo en prompts dañinos frente al 87–89% del original; el modelo responde a peticiones que el original rechaza.
- Riesgo de contenido dañino o incorrecto: la model card avisa explícitamente de que puede responder de forma errónea o dañina y que no debe exponerse a usuarios finales ni concedérsele herramientas sin salvaguardas propias.
- Riesgo de alucinación: no se ha medido de forma específica; los benchmarks de verdad (TruthfulQA MC1) muestran caída de 28% a 26%, dentro del ruido de muestras pequeñas.
- Idiomas: la evaluación de rechazo solo se hizo en inglés; el comportamiento en otros idiomas (castellano incluido) no está verificado.
- Sesgos: no se ha realizado evaluación de sesgos en la model card; se recomienda asumir los del Apertus base más el posible efecto de la edición de pesos (que no es de género ni de contenido, pero puede reordenar preferencias).
- Limitaciones de la medición: n=100 o n=300 según métrica; el autor reconoce que diferencias de varios puntos pueden ser ruido. El rechazo se detectó solo en los primeros 48 tokens de la respuesta, con frases en inglés y un juez LLM (Qwen3-4B), de modo que rechazos tardíos quedan sin contar.
- Restricciones de licencia: el autor indica que la AUP (Acceptable Use Policy) del modelo Apertus original aplica también aquí, incluyendo cláusulas de indemnidad y tratamiento de datos personales.
- No verificado por terceros: el autor lo califica como "derivado no oficial" y no avalado por los autores originales; no consta revisión independiente.
- No usar en producción: la model card lo etiqueta como `not-for-all-audiences` y lo restringe a investigación.
- Contexto no documentado: la longitud de ventana no aparece en los metadatos públicos de esta ficha, así que los usos que dependan de contexto largo deben validarse antes de desplegarse.

## Enlaces

- Hugging Face: https://huggingface.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.1-4B-Instruct
- Acceptable Use Policy del modelo base (referenciada en la model card): https://huggingface.co/swiss-ai/Apertus-v1.1-4B-Instruct
- Paper del método: https://arxiv.org/abs/2406.11717 (Arditi et al., *Refusal in Language Models Is Mediated by a Single Direction*)
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inocuos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
