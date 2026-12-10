# vInfer-ai/vInfer-Decision-9B

## Resumen

vInfer-Decision-9B es un modelo de decisión estructurada desarrollado por vInfer-ai. A diferencia de un modelo generativo convencional, no produce texto libre: recibe un estado (texto o JSON) junto con una o varias preguntas en lenguaje natural y devuelve, en un único forward pass y sin decodificación, una distribución de probabilidad calibrada sobre cada opción de respuesta. Está pensado para tareas donde se necesitan probabilidades y no texto: clasificación, enrutamiento, verificación de extracciones y decisiones de política.

El modelo se construye sobre el backbone Qwen3.5 de 9B parámetros, una arquitectura híbrida que combina Gated DeltaNet con atención. Sobre ese backbone, vInfer-ai añade una cabeza de esquema (schema head) que lee los estados ocultos de cada pregunta y opción y puntúa conjuntamente todas las alternativas, de modo que varias preguntas sobre el mismo estado se responden en una sola pasada. Soporta tres tipos de pregunta: sí/no, elección múltiple de hasta 52 opciones y puntuación de 0 a 9.

Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia a los pipelines que hoy usan LLM generativos para tareas de clasificación y enrutamiento: al no generar tokens, el coste de una decisión es un único prefill y la latencia depende solo de la longitud de entrada. Se distribuye con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet + atención) con schema head de decisión |
| Parámetros totales | 9.075.566.285 (9B) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la model card (la familia incluye variantes FP8 y NVFP4 para el modelo Guard, no para este) |
| Idiomas soportados | inglés (en) y vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,4 GB) |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-9B, una arquitectura híbrida que intercala capas Gated DeltaNet (atención lineal con estado recurrente) con capas de atención estándar. Sobre ese backbone, vInfer-ai incorpora una schema head que opera sobre los estados ocultos correspondientes a la pregunta y a cada opción, y produce una distribución conjunta sobre todas las opciones. Esto permite responder varias preguntas sobre el mismo estado en un único forward pass, sin decodificación autoregresiva. La salida es siempre una distribución de probabilidad, lo que facilita su uso con umbrales calibrados.

La información disponible no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí menciona que existe una variante hermana, vInfer-Guard-9B, que es este mismo modelo tras un entrenamiento específico de seguridad, lo que sugiere que el pipeline de entrenamiento incluye una fase de ajuste sobre tareas de decisión y, opcionalmente, una fase posterior de safety tuning. No se especifican innovaciones adicionales como decodificación especulativa, ya que el modelo no decodifica.

## Capacidades

- Decisión estructurada: devuelve una distribución de probabilidad calibrada por pregunta, no texto generado.
- Preguntas de sí/no (tipo `noul`), con opciones `true` / `false`.
- Elección múltiple de hasta 52 opciones (tipo `choice`), devueltas como letras `A`, `B`, etc.
- Puntuación en escala 0–9 (tipo `score`).
- Procesamiento de estados en texto plano o JSON.
- Respuesta a varias preguntas sobre un mismo estado en una sola pasada.
- Procesamiento por lotes de varios estados, cada uno con varias preguntas, mediante `decide_batch`.
- Clasificación, enrutamiento de intenciones, verificación de extracciones y decisiones de política.
- Idiomas: inglés y vietnamita.
- No soporta generación de texto, tool calling ni razonamiento multi-paso en el sentido de un agente generativo; su unidad de operación es la decisión puntual.

## Casos de uso

- Enrutamiento de intenciones en asistentes conversacionales: dado el mensaje del usuario como estado y una pregunta de elección múltiple con las intenciones disponibles, el modelo devuelve la probabilidad de cada una en una sola pasada, lo que permite umbralizar y derivar a un humano cuando la confianza es baja.
- Clasificación de documentos y formularios: con el JSON extraído como estado y preguntas de sí/no o de elección múltiple por campo, se valida si la extracción es coherente antes de persistirla, usando la probabilidad como señal de confianza.
- Decisiones de política y cumplimiento: el ejemplo de la model card (cobertura de seguros ante una fuga de agua) ilustra el patrón: estado descriptivo más pregunta con opciones de decisión, devolviendo la opción más probable con su probabilidad.
- Moderación y verificación previa a guardarraíles: como clasificador de señales estructuradas antes de pasar el contenido a un modelo de seguridad dedicado como vInfer-Guard-9B, ya que este modelo no está entrenado para seguridad.
- Análisis de sentimiento y NLI en pipelines de datos: el benchmark jev-bench incluye fuentes de sentimiento, NLI y comprensión lectora, por lo que el modelo puede integrarse como clasificador por lotes sobre grandes volúmenes de texto en inglés.
- Enrutamiento de bajo coste en producción: al no generar tokens, una decisión cuesta un único prefill, lo que lo hace adecuado para sustituir llamadas a LLM generativos en pasos de clasificación de alta frecuencia donde la latencia y el coste por petición son críticos.
- Extracción con verificación de consistencia: combinar varias preguntas sobre el mismo estado (por ejemplo, tipo de documento, presencia de campos obligatorios y validez de valores) en una sola llamada para reducir el número de peticiones.

## Benchmarks y rendimiento

Resultados medidos de extremo a extremo a través de este repositorio (carga con `AutoModel`, `decide_batch`, BF16) sobre JevBench-mini v0.1.0, un benchmark general de decisión (no de seguridad):

| Métrica | Valor |
|---|:---:|
| Coherence score de JevBench-mini (0–100) ↑ | 81,3 |
| Precisión en preguntas con etiqueta gold ↑ | 90,8% (1.938 preguntas) |
| Brier score ↓ | 0,118 |

Resultados sobre jev-bench v0.1.1 (revisión `c37b0f6`), 18 fuentes y 18.773 ítems de test (se excluyen las cuatro fuentes con 60–151 opciones por el límite de 52 opciones):

| Modelo | Accuracy ↑ | ECE ↓ | Brier ↓ | TVD a etiquetas humanas ↓ |
|---|:---:|:---:|:---:|:---:|
| vInfer-Decision-9B | 0,734 | 0,106 | 0,343 | 0,326 |
| vInfer-Guard-9B (tras safety training) | 0,736 | 0,071 | 0,323 | 0,309 |
| Jev 1.13.0 (API) | 0,715 | 0,120 | 0,362 | 0,432 |
| gemma-4-12B-it | 0,700 | 0,093 | 0,369 | 0,405 |
| Qwen3.5-9B (sin entrenamiento) | 0,675 | 0,100 | 0,386 | 0,423 |
| Qwen3.5-9B (readout LoRA, entrenado en jev-bench) | 0,752 | 0,060 | 0,304 | 0,301 |

Los resultados marcados con ‡ en la model card se recalcularon a partir de los resultados por fuente publicados por el leaderboard de jev-bench, no se reejecutaron. Ambos benchmarks son en inglés.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (9B × 2 bytes), más overhead de activaciones y KV; en la práctica se recomienda disponer de 24 GB o más.
- GPU recomendadas: A100, H100 o GPU con al menos 24 GB de VRAM para BF16. El repo ocupa 18,4 GB.
- Cabe en GPU de consumo de gama alta con 24 GB (por ejemplo, RTX 4090) en BF16, con margen limitado para el contexto; no se dispone de datos de cuantización específicos para este modelo.
- Opciones de despliegue: la model card solo documenta el uso con `transformers` (versión con soporte de Qwen3.5, probada con 5.21) y `trust_remote_code=True`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras concretas; la model card indica que la latencia de una decisión depende solo de la longitud de entrada, al no haber decodificación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Decision-9B | 9B | no disponible | Decisión estructurada con schema head, sin generación | Apache 2.0 | Hugging Face |
| vInfer-Guard-9B | 9B | no disponible | Igual backbone, ajustado para seguridad (guardarraíles en y vi) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | LLM generativo base, sin cabeza de decisión | Apache 2.0 | Hugging Face |
| gemma-4-12B-it | 12B | no disponible | LLM generativo instruct | no disponible en la información proporcionada | no disponible en la información proporcionada |

En jev-bench, vInfer-Decision-9B supera en accuracy a Qwen3.5-9B sin entrenamiento (0,734 frente a 0,675) y a gemma-4-12B-it (0,700), aunque queda por debajo de un Qwen3.5-9B con readout LoRA entrenado específicamente en ese benchmark (0,752). Su ECE de 0,106 es comparable al de gemma-4-12B-it (0,093) y algo peor que el del LoRA especializado (0,060).

## Limitaciones y advertencias

- No está entrenado para seguridad: no debe usarse como guardarraíl; para ello existe vInfer-Guard-9B.
- Las probabilidades dependen de la calidad de la pregunta: conviene formular una pregunta clara por campo y validar el umbral sobre datos propios antes de confiar en él.
- Límite de 52 opciones por pregunta de elección múltiple y de 10 niveles en las puntuaciones (0–9).
- Ambos benchmarks son en inglés; no se ha medido la precisión de decisión en vietnamita.
- No genera texto, por lo que no sirve para tareas que requieran respuestas en lenguaje natural.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de calibración deficiente fuera de la distribución de entrenamiento; la coherencia por sí sola no garantiza respuestas correctas.
- Requiere una versión de Transformers con soporte de Qwen3.5 (probada con 5.21) y `trust_remote_code=True`, lo que implica ejecutar código del repositorio.
- Licencia Apache 2.0, permisiva para uso comercial, con atribución a los componentes derivados (backbone Qwen3.5-9B de Alibaba Cloud, Apache 2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- vInfer-Guard-9B: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- vInfer-Guard-9B-FP8: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- vInfer-Guard-9B-NVFP4: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Backbone Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset JevBench-mini: https://huggingface.co/datasets/JevBench/jevbench
- Dataset jev-bench: https://huggingface.co/datasets/Praveenrajus/jev-bench
