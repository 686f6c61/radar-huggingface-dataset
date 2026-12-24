# richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF

## Resumen

Mistral-Small-Instruct-2409-MPOA-heretic-GGUF es una cuantización en formato GGUF de un fine-tune modificado del Mistral Small Instruct 2409, publicado por el usuario richardyoung. El modelo parte del checkpoint Mistral-Small-Instruct-2409-MPOA-heretic y aplica las técnicas de "abliteration" y "heretic" con el objetivo declarado de eliminar o reducir los mecanismos de rechazo del modelo original, orientándolo a investigación sobre alineación y comportamiento de modelos abiertos. El repositorio contiene pesos en GGUF con técnicas de cuantización imatrix, pensados para su uso con llama.cpp y Ollama.

Con aproximadamente 22.247 millones de parámetros totales según los metadatos del Hub, el modelo pertenece a la familia de modelos densos de tamaño pequeño-medio con ventana de contexto de 128.000 tokens (heredada de Mistral Small 2409). Su relevancia actual radica en ser un ejemplo de trabajo de investigación sobre desalineación controlada, con licencia restrictiva (mrl) y acceso condicionado (gated), servido en un formato que facilita la ejecución local en hardware de consumo.

No obstante, la información disponible es limitada: no hay model card detallada, resultados de benchmarks propios ni notas sobre hiperparámetros de entrenamiento, por lo que muchos apartados quedan necesariamente en "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Mistral Small Instruct 2409; detalles no disponibles) |
| Parametros totales | 22.247.282.688 (~22,2 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información del Hub (la base Mistral Small 2409 soporta 128k tokens, sin confirmación explícita aquí) |
| Tipos de cuantizacion | GGUF con imatrix (variantes concretas no listadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | mrl (licencia "other", restringida) |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde a la de Mistral Small Instruct 2409, un transformer denso de aproximadamente 22.200 millones de parámetros. Según los metadatos del Hub, el checkpoint base es richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic, sobre el que se aplica la cuantización GGUF con imatrix (importance matrix) para preservar la calidad de los pesos en baja precisión. El fine-tune intermedio combina modificaciones etiquetadas como "MPOA", "heretic" y "abliterated", orientadas a suprimir comportamientos de rechazo.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni la metodología exacta de abliteration empleada. El Hugging Face Hub referencia el identificador arxiv:2611.17846, que probablemente documenta la investigación asociada, pero no se incluyen en el material disponible los detalles de su contenido. Tampoco hay confirmación de innovaciones como decodificación especulativa o mecanismos de atención lineal.

Las cuantizaciones GGUF se generan habitualmente con llama.cpp (métodos Q4_K_M, Q5_K_M, Q6_K, Q8_0, entre otros), pero el repositorio no enumera los archivos concretos en la información proporcionada.

## Capacidades

- Generación de texto conversacional en inglés, derivada de Mistral Small Instruct 2409.
- Reducción o eliminación deliberada de respuestas de rechazo (abliteration/heretic), lo que amplía la permisividad ante peticiones que el modelo original rechazaría.
- Razonamiento general, código y matemáticas, en la medida en que lo permita el modelo base (sin benchmarks que lo confirmen en este fine-tune).
- Formato GGUF compatible con llama.cpp y Ollama, lo que permite inferencia local y cuantizada.
- Soporte de tool calling y agentes: no confirmado en la información disponible.
- Capacidades multilingües: solo inglés declarado.
- Modo "thinking" o razonamiento extendido: no disponible / no confirmado.

## Casos de uso

- Investigación sobre alineación y "red-teaming": el modelo sirve para estudiar cómo la abliteration altera tasas de rechazo, robustez ante jailbreaks y comportamiento ético frente al modelo original, gracias a su condición de checkpoint "heretic" etiquetado como research.
- Evaluación de seguridad comparada: permite ejecutar pares de prompts (original vs. abliterado) y medir cambios de comportamiento con una ventana de contexto amplia y ejecución local en GGUF.
- Experimentación académica con cuantizaciones imatrix: útil para investigar cómo afecta la cuantización a la calidad de modelos alterados por abliteration.
- Prototipado local en hardware de consumo: al ser GGUF, se puede desplegar con llama.cpp u Ollama en equipos con una sola GPU consumer o incluso CPU, facilitando experimentos reproducibles.
- Auditoría de sesgos y riesgos de modelos "uncensored": el checkpoint permite documentar qué tipos de contenido problemático se habilitan tras la modificación.
- Confrontación de metodologías de "heretic" vs. abliteration clásica en un mismo linaje de modelo (Mistral Small 2409), como referencia experimental.
- Ninguno de estos casos debe entenderse como recomendación de uso en producción comercial, dado el acceso restringido y la licencia `mrl`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El Hub no lista métricas de MMLU, HumanEval, GSM8K ni similares para este checkpoint GGUF ni para su versión de origen consultada.

## Requisitos de hardware

- VRAM estimada (orientativa, según cuantización habitual de un modelo de ~22 B): ~13-14 GB en Q4_K_M, ~16-18 GB en Q5_K_M, ~19-20 GB en Q6_K, ~23-24 GB en Q8_0. No confirmado para este repositorio concreto.
- GPU recomendadas para cuantizaciones de 4-6 bits: RTX 3090/4090 (24 GB), RTX A6000 (48 GB), A100 40/80 GB, H100. Con Q8_0 en fp16 se requiere una GPU de 24 GB o más.
- Cabe en GPU consumer: RTX 4090 (24 GB) en Q4_K_M a Q6_K; RTX 3080/4070 Ti (12-16 GB) solo con cuantizaciones bajas (Q3/Q4) o descarga parcial a CPU.
- Despliegue: llama.cpp, Ollama (etiquetados en el repo), y otros runtimes compatibles con GGUF. No se confirma soporte en vLLM o TGI para este formato.
- Latencia y throughput: no disponibles. A modo orientativo general, un modelo de 22 B en Q4_K_M sobre RTX 4090 suele rendir entre 30 y 60 tokens/s, pero es una referencia no medida en este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral Small Instruct 2409 (original) | ~22 B | 128k tokens (según el modelo base Mistral) | Sin cifras en esta info | Mistral Research/Apache según variante, no confirmado aquí | Hugging Face público (no confirmado en esta info) |
| richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic | ~22 B | No disponible | No disponible | mrl (other) | Hugging Face (gated) |
| Este modelo (GGUF) | 22,2 B | No disponible | No disponible | mrl (other) | Hugging Face (gated) |
| Llama 3.1 8B Instruct | ~8 B | 128k tokens | No disponible en esta info | Llama 3.1 Community License | Hugging Face público |

La información disponible no permite una comparativa cuantitativa con benchmarks; las alternativas se listan solo a título orientativo por categoría y tamaño.

## Limitaciones y advertencias

- Modelo "uncensored" / abliterated: la eliminación de rechazos aumenta el riesgo de generar contenido dañino, ilegal o sesgado; no debe usarse en productos orientados al público sin filtros externos.
- Riesgo de alucinación y de respuestas inseguras no mitigado; la modificación puede degradar el seguimiento de instrucciones respecto al modelo original (no hay benchmarks que lo confirmen).
- Idiomas: solo inglés declarado; comportamiento en castellano no garantizado.
- Licencia `mrl` (other): restricciones de uso comercial no especificadas pero presumiblemente severas; revisar el texto de la licencia antes de cualquier uso.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face; la redistribución puede estar limitada.
- Orientado explícitamente a investigación; el Hub marca tags `research` y `uncensored`.
- Contexto efectivo no confirmado en esta ficha: la ventana de 128k es una propiedad del modelo base Mistral Small 2409, no verificada en este GGUF.
- Sin datos de evaluación independiente; no se recomienda su uso en producción sin validación adicional.
- Tamaño de repo de 71 GB: descarga pesada y almacenamiento considerable.

## Enlaces

- Hugging Face (modelo GGUF): https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic-GGUF
- Modelo base en el Hub: richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic (referenciado en metadatos; URL presumible https://huggingface.co/richardyoung/Mistral-Small-Instruct-2409-MPOA-heretic)
- Referencia arXiv citada en metadata: arxiv:2611.17846 (contenido no verificado)
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de Ollama: https://ollama.com
- Otros enlaces (papers, blogs, demos) no disponibles en la información proporcionada.
