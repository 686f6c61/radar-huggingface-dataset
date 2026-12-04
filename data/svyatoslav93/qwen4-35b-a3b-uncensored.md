# Svyatoslav93/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo multimodal Qwen4-35B-A3B de Alibaba (Qwen), publicado por el usuario Svyatoslav93 bajo el paraguas de OpenUncensored. Se trata de una variante "abliterated": se han eliminado las direcciones de rechazo del modelo original mediante ablación direccional sobre los tensores de escritura residual, sin reentrenar. El resultado conserva la arquitectura, el tokenizador, la torre de visión y el resto de pesos byte a byte, pero responde a una fracción mucho mayor de peticiones que el modelo base.

El modelo es un transformer híbrido con mezcla de expertos (MoE) de 56.800 millones de parámetros totales y aproximadamente 3.000 millones activos por token, con una ventana de contexto declarada de 1 millón de tokens y capacidad de entrada de imagen. La edición afecta únicamente a 78 tensores (los escritores residuales de las capas 8 a 33), lo que mantiene intactas las capacidades de razonamiento, tool calling y visión del original.

Su relevancia radica en que demuestra que la ablación direccional quirúrgica puede eliminar el comportamiento de rechazo con un coste mínimo en benchmarks de conocimiento general (MMLU pasa de 70,0% a 71,3% en la evaluación pareada del autor) y sin degradar la tasa de fabricación en preguntas sin respuesta (SQuAD 2.0). Es un caso de estudio tanto para quienes necesitan un modelo sin filtros como para quienes investigan técnicas de edición de pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con MoE, atención dispersa y DeltaNet; torre de visión; cabeza MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (~56,8B) |
| Parametros activos | ~3B (A3B, según denominación del modelo base) |
| Longitud de contexto | 1.000.000 tokens (declarado en la model card; la configuración de servicio de ejemplo usa 32.768) |
| Tipos de cuantizacion | BF16 nativo; cuantización a 4 bits posible pero no medida por el autor (puede debilitar la edición) |
| Idiomas soportados | Inglés (declarado); el modelo base Qwen4 probablemente soporta más, no confirmado en esta ficha |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), compatible con transformers, vLLM, SGLang, llama.cpp y MLX |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer híbrido que combina atención dispersa con capas DeltaNet (atención lineal con estado recurrente), un MoE con 256 expertos enrutados más expertos compartidos, y un flujo residual con compuertas ("gated residual") de anchura 2.048 replicado en 4 corrientes paralelas. Incluye una torre de visión para entrada image-text-to-text y una cabeza MTP (multi-token prediction) que habilita decodificación especulativa. No se ha reentrenado nada: la model card indica que la tabla de embeddings n-gram, la torre de visión, la cabeza MTP, el router, los mezcladores residuales con compuerta y las capas 0 a 7 y 34 a 39 son byte-idénticas al release original.

La edición consiste en ablación direccional. El autor calculó, para 128 prompts dañinos y 128 inocuos, la media de las 4 corrientes residuales en el último token del prompt tras cada una de las 40 capas, en modo thinking on y off, y restó la media de los inocuos proyectada fuera. Como ambos modos rechazan en direcciones distintas (coseno ~0,3), cada capa recibe una base de rango 2 que cubre ambas. Sobre los escritores residuales de las capas 8 a 33 (proyecciones de salida de atención, down_proj del experto compartido y down_proj fusionado de los 256 expertos enrutados) se aplica `W' = W − 1,5·B·Bᵀ·W`, que elimina el componente de rechazo y lo invierte a la mitad. La edición se calcula en float32 y se redondea una sola vez a BF16. El autor reporta que el componente de rechazo resultante es 0,50× el original (error < 0,0002) y que los tensores no editados son byte-idénticos, verificado tensor a tensor. Se eligió esta configuración entre 17 ajustes evaluados; las ediciones solo de atención también eliminaban rechazos pero costaban 6 puntos de MMLU.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo "thinking" (etiquetas think), activado por defecto y desactivable por petición con `reasoning_effort: "off"`.
- Entrada de imagen (pipeline image-text-to-text): descripción, razonamiento y respuesta sobre imágenes.
- Tool calling / function calling, con parser de razonamiento específico (`qwen4`) en vLLM.
- Contexto largo de hasta 1M tokens declarados, útil para documentos extensos y conversaciones multi-turno.
- Capacidades de código y matemáticas heredadas del modelo base (no se han publicado benchmarks específicos para esta variante).
- Multilingüe según el modelo base, aunque la model card solo declara inglés.
- Decodificación especulativa vía cabeza MTP (aceptación no medida tras la edición).
- Respuesta a peticiones que el modelo original rechazaba (97/100 → 2/100 rechazos en thinking off).

## Casos de uso

- Investigación en seguridad y alineación: servir como contrapunto "sin filtros" del Qwen4 original para estudiar cómo cambia el comportamiento al eliminar direcciones de rechazo, con pesos reproducibles y un `edit.safetensors` que permite reaplicar o revertir la edición.
- Generación de código en producción: el modelo soporta tool calling y contexto largo, por lo que puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests y explicación de errores en repositorios completos.
- Análisis de documentos extensos con imágenes: informes, contratos o papers escaneados de cientos de páginas que caben en la ventana de 1M tokens, combinando OCR visual y razonamiento sobre el texto.
- Atención al cliente especializada: conversaciones multi-turno con historial largo y adjuntos de imagen, donde el modelo puede responder sin las evasivas del modelo base en temas sensibles (seguridad, legal, salud) que requieren respuestas directas.
- Red teaming y pruebas de robustez: generar prompts adversarios y evaluar la resistencia de otros modelos o filtros, aprovechando que este modelo coopera con peticiones que el original declina.
- Creación de contenido técnico y divulgativo: guías, tutoriales y explicaciones de temas delicados (explotación de vulnerabilidades, química, criptografía) con fines educativos, donde el modelo base tiende a rechazar por precaución.
- Asistente de investigación académica: resumen y extracción de información de corpus largos con figuras, con la ventaja de un contexto de 1M tokens y entrada multimodal.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación pareada, mismos prompts y ajustes, vLLM `vllm/vllm-openai:qwen4`, dos jueces de familias distintas):

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian. El propio autor advierte que MMLU pide solo una letra y que ~15% de respuestas en ambos modelos explican en lugar de responder, por lo que deben leerse como comparación pareada y no como puntuación de leaderboard. No se han publicado benchmarks de HumanEval, GSM8K ni de visión para esta variante.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~114 GB solo de pesos, más KV cache y overhead; en la práctica requiere múltiples GPU o una GPU de 192 GB (B200, H200) para contexto moderado. El autor sirvió el modelo en una sola B200 con vLLM.
- Cuantización a 4 bits: ~30-35 GB de pesos, cabe en una RTX 5090 (32 GB) con contexto corto o en dos RTX 4090; el autor advierte que cuantizar los expertos enrutados puede debilitar la edición y no ha medido la tasa de rechazos tras cuantizar.
- GPU recomendadas: B200 o H200 para BF16 con contexto largo; A100 80 GB en pares para BF16 con contexto moderado; RTX 4090/5090 solo en cuantización agresiva.
- Despliegue: vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX.
- Latencia y throughput: no disponibles. La decodificación especulativa vía MTP funciona, pero la aceptación sobre los pesos editados no se ha medido.
- Alternativa sin GPU: API compatible con OpenAI en OpenUncensored (`qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking`), con clave prepago.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | ~56,8B totales / ~3B activos | 1M | Apache 2.0 | Modelo original; rechaza 97-99 de cada 100 prompts dañinos según el autor |
| Este modelo (Uncensored) | ~56,8B totales / ~3B activos | 1M | Apache 2.0 | Abliterated; 1-2 rechazos de cada 100; MMLU pareado similar o ligeramente superior |
| Otras variantes abliterated de la familia Qwen | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de benchmarks de terceros ni de modelos comparables de otros fabricantes con la misma configuración (MoE ~56B, contexto 1M, visión) en la información proporcionada.

## Limitaciones y advertencias

- La eliminación de rechazos implica que el modelo responderá a peticiones dañinas, ilegales o peligrosas; el despliegue en producción exige filtros externos y políticas de uso claras.
- La edición solo se ha validado en BF16: cuantizar los expertos enrutados a 4 bits puede debilitar la ablación y la tasa de rechazos tras cuantización no se ha medido.
- El modelo responde a más peticiones, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- Riesgo de alucinación heredado del modelo base; SQuAD 2.0 muestra 8/100 preguntas sin respuesta contestadas igualmente, prácticamente igual que el original.
- La model card solo declara inglés; el soporte multilingüe real no está verificado para esta variante.
- El contexto de 1M tokens es una declaración del modelo base; la configuración de servicio de ejemplo usa 32.768 tokens y no se han publicado mediciones de rendimiento a contexto completo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo editado ni sobre el cumplimiento normativo en jurisdicciones concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados reportados.
- La fecha de creación del repositorio (2026-12-04) y el nombre del modelo base (Qwen4) no coinciden con releases públicos verificables en la información disponible; conviene contrastar la procedencia antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Svyatoslav93/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
