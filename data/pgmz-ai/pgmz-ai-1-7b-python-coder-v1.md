# Pgmz-AI/Pgmz-AI-1.7b-Python-coder.v1

## Resumen

Pgmz-AI-1.7b-Python-coder.v1 es un ajuste fino (*fine-tuning*) de Qwen/Qwen3-1.7B, desarrollado por Pgmz-AI y publicado en Hugging Face con licencia Apache-2.0. El modelo está especializado exclusivamente en Python: generación de código, explicación, depuración y razonamiento sobre código Python, manteniendo sin cambios el resto de capacidades del modelo base.

Se distribuye en dos formatos: pesos completos en F16 (`model.safetensors`) y dos archivos GGUF (F16 y Q4_K_M) para su uso con llama.cpp, LM Studio, Jan y Ollama. La model card indica que fue entrenado sobre los datasets OpenCodeReasoning publicados en Hugging Face y que se ha eliminado el filtrado de rechazos (*abliteration*), de modo que responde directamente a las peticiones sin negativas.

Es relevante para desarrolladores que necesitan un modelo de 1.7B parámetros ejecutable en hardware de consumo, con 40.960 tokens de contexto y un rendimiento declarado por el autor de 76,8% pass@1 en HumanEval en modo razonamiento. Al tratarse de un modelo recién publicado (0 descargas, 1 *like* en el momento de consulted), no existe validación externa de estas cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (ForCausalLM), transformer denso |
| Parametros totales | ~1,76 mil millones (1.720.574.976 según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | F16 (safetensors y GGUF), Q4_K_M (GGUF) |
| Idiomas soportados | no disponible (la model card está en ruso y no declara idiomas; se hereda el soporte multilingüe de Qwen3-1.7B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

Datos adicionales de arquitectura declarados en la model card: 28 capas, dimensión oculta 2048, dimensión intermedia 6144, 16 cabezas de atención con 8 cabezas KV y `head_dim` 128, vocabulario de 151.936 tokens, RoPE theta 1.000.000, RMSNorm eps 1e-6, `tie_word_embeddings: true` (`lm_head` vinculado a `model.embed_tokens.weight`).

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B en formato F16 y conserva la arquitectura Qwen3 (transformer denso causal con RoPE de theta 1.000.000 y ventana de contexto de 40.960 tokens). El ajuste fino se realizó sobre los datasets OpenCodeReasoning publicados en Hugging Face, orientados a razonamiento sobre código, y según la model card afecta únicamente a las capacidades de Python; el resto de habilidades del modelo base no se modificó.

La model card describe el resultado como *abliterated*: se ha eliminado el comportamiento de rechazo del modelo base, que responde de forma directa a las peticiones. No se detalla el volumen de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF, DPO u otra técnica de alineación. Tampoco se describen innovaciones técnicas adicionales más allá del ajuste fino y la eliminación de filtros.

## Capacidades

- Generación de código Python: funciones, algoritmos y scripts a partir de instrucciones en lenguaje natural.
- Explicación de código Python existente y razonamiento paso a paso sobre su funcionamiento.
- Depuración y corrección de errores en código Python.
- Modo razonamiento: la model card reporta resultados diferenciados "sin razonamiento" y "con razonamiento", lo que indica la presencia de etiquetas think heredadas de Qwen3.
- Conversación multi-turno mediante *chat template* (etiquetas de chat de Qwen `<|im_start|>` y `<|im_end|>`).
- Contexto largo de hasta 40.960 tokens, útil para analizar repositorios o archivos extensos.
- Respuestas directas sin filtros de rechazo (*abliterated*).
- Compatible con *endpoints* y con los formatos estándar del ecosistema Hugging Face, llama.cpp y Ollama.
- Soporte de *tool calling* y capacidades de agente: no confirmado en la información disponible; se heredaría parcialmente de Qwen3-1.7B, pero la model card no lo documenta.
- Capacidades multilingües: no documentadas; el ajuste se centra en Python y la model card está redactada en ruso.

## Casos de uso

- Asistente de programación Python en local: un IDE o extracto de editor puede invocar el modelo vía GGUF con llama.cpp o Ollama para autocompletar funciones y sugerir correcciones, ya que el modelo Q4_K_M ocupa ~1,05 GB y cabe en cualquier GPU de consumo o incluso en CPU.
- Explicación y documentación de código heredado: dado su contexto de 40.960 tokens, puede recibir módulos o archivos Python completos y generar explicaciones o *docstrings* sin truncar el código.
- Depuración automática en pipelines de desarrollo: integrado como paso de revisión que analiza *tracebacks* y fragmentos de código y propone parches antes de la revisión humana.
- Generación de pruebas unitarias: a partir de una función Python, el modelo produce casos de prueba; su modo de razonamiento permite justificar la cobertura propuesta.
- Tutoría de Python: el modo de razonamiento paso a paso permite explicar conceptos y resolver ejercicios con justificación, útil en entornos educativos sin conexión a la nube.
- Prototipado en entornos con restricciones de red o privacidad: al ejecutarse completamente en local con GGUF, es adecuado para entornos con datos que no pueden salir a servicios en la nube.
- Procesamiento por lotes de análisis de repositorios: gracias a la licencia Apache-2.0 y al tamaño reducido, se puede desplegar en servidores modestos con vLLM o llama.cpp para tareas masivas de resumen y revisión de código.

## Benchmarks y rendimiento

La model card proporciona únicamente resultados de HumanEval declarados por el autor, sin comparativa con otros modelos:

| Benchmark | Modo | Resultado |
|---|---|---|
| HumanEval pass@1 | Sin razonamiento | 50% |
| HumanEval pass@1 | Con razonamiento | 76,8% |
| HumanEval pass@3 | Con razonamiento | 98,4% |

La propia model card advierte de que estos resultados "pueden ser inexactos". No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la información disponible, ni una comparativa independiente frente a Qwen3-1.7B original u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,2 GB con pesos F16 en safetensors o GGUF F16; ~1,05 GB con la cuantización Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para F16 (RTX 3060, RTX 4060, T4) y con 2 GB o más para Q4_K_M; también admite ejecución en CPU con llama.cpp, aunque con mayor latencia.
- Cabe con holgura en GPU de consumo (RTX 3050, RTX 4060, RTX 4090) y en hardware integrado o Apple Silicon.
- Opciones de despliegue: Hugging Face Transformers (safetensors), llama.cpp, LM Studio, Jan, Ollama (con `Modelfile` proporcionado en la model card) y vLLM/TGI si se usa el formato safetensors (compatibilidad con la arquitectura Qwen3). Es necesario usar versiones de llama.cpp/Ollama con soporte de la arquitectura `qwen3`.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | HumanEval | Observaciones |
|---|---|---|---|---|---|
| Pgmz-AI-1.7b-Python-coder.v1 | ~1,76B | 40.960 | Apache-2.0 | 76,8% pass@1 (razonamiento, datos del autor) | Especializado en Python, sin filtros de rechazo |
| Qwen/Qwen3-1.7B (modelo base) | ~1,76B | 40.960 | Apache-2.0 | no disponible en esta ficha | Modelo generalista, con filtros de seguridad |
| Qwen2.5-Coder-1.5B | ~1,5B | 32.768 | Apache-2.0 | no disponible en esta ficha | Referencia habitual para código en este tamaño |

La comparativa se limita a los datos disponibles en la información proporcionada; no se dispone de resultados independientes que permitan validar las cifras del autor frente al modelo base Qwen3-1.7B ni frente a alternativas de código.

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de 1.7B, puede inventar APIs, funciones de librería o razonamientos incorrectos; el autor advierte de que los resultados de HumanEval pueden no ser exactos.
- Modelo *abliterated*: la eliminación de filtros de rechazo implica que el modelo responderá a peticiones sensibles o dañinas sin negarse; no es adecuado para aplicaciones orientadas al público sin una capa adicional de moderación.
- Sesgos: no se han documentado análisis de sesgos; hereda los del modelo base Qwen3-1.7B y los del dataset OpenCodeReasoning.
- Idiomas: no se declaran idiomas soportados; el ajuste se centra en Python y la model card está en ruso. El rendimiento en español u otros idiomas no está verificado.
- Alcance restringido: la especialización es solo en Python; el rendimiento en otros lenguajes de programación o tareas generales no se ha evaluado.
- Licencia: Apache-2.0 permite uso comercial, con las obligaciones de atribución y aviso de la licencia; al ser un derivado de Qwen3-1.7B, se deben conservar los avisos del modelo base.
- Madurez: el modelo tiene 0 descargas y 1 *like* en el momento de redactar esta ficha, y no ha sido validado de forma independiente; conviene tratar sus cifras de benchmark con cautela en producción.
- Requiere versiones recientes de las herramientas GGUF con soporte de la arquitectura `qwen3`; versiones antiguas de llama.cpp u Ollama pueden fallar al cargar los archivos.

## Enlaces

- Hugging Face: https://huggingface.co/Pgmz-AI/Pgmz-AI-1.7b-Python-coder.v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset OpenCodeReasoning (mencionado en la model card): no disponible como enlace directo en la información proporcionada; buscar `OpenCodeReasoning` en Hugging Face.
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
