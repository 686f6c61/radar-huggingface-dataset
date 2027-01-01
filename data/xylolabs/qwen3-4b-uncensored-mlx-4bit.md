# Xylolabs/Qwen3-4B-Uncensored-MLX-4bit

## Resumen
Xylolabs/Qwen3-4B-Uncensored-MLX-4bit es una cuantización de 4 bits del modelo Qwen3-4B, derivada de Qwen/Qwen3-4B y publicada por el usuario Xylolabs. La model card de origen la etiqueta como "abliterated" y "uncensored", lo que indica una variante con las capas de rechazo atenuadas para reducir negativas ante contenido sensible, en este caso presentada en formato MLX y cuantizada a 4 bits. El modelo base es Qwen3-4B, de la familia Qwen3, con arquitectura transformer densa de aproximadamente 4.000 millones de parámetros y una ventana de contexto amplia. La principal versión de esta ficha, sin embargo, es una cuantización MLX: está orientada a ejecución en Apple Silicon mediante el framework MLX, no a GPU NVIDIA. El interés actual reside en que permite desplegar un modelo de 4B con calidad razonable y ventana amplia en Mac, aunque con las advertencias propias de las variantes abliterated y de las cuantizaciones de 4 bits.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer densa (Qwen3), no MoE |
| Parámetros totales | no disponible (modelo base Qwen3-4B, redondeo comercial en el nombre; recuento exacto no verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen3-4B soporta ventana amplia; consultar la model card del base) |
| Tipos de cuantización | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Modelo base | Qwen/Qwen3-4B |
| Librería / runtime | mlx |
| Tamaño del repositorio | 2,3 GB |
| Acceso | restringido (gated) en Hugging Face |
| Pipeline | text-generation |
| Descargas / likes | 369 / 0 |

## Arquitectura y entrenamiento
El modelo es una cuantización de 4 bits, en formato MLX, de Qwen/Qwen3-4B. La arquitectura base es una transformer densa de la familia Qwen3, sin mezcla de expertos, con atención por token estándar y mecanismos de los modelos Qwen3 (como el modo de razonamiento escalonado, si el base lo incluye en su configuración; detalles exactos no disponibles aquí). No se ofrecen detalles específicos de datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO en la información proporcionada para esta variante.

La particularidad de este repositorio es la "abliteration": una técnica de edición de pesos destinada a eliminar o atenuar direcciones en el espacio de activaciones responsables de la negativa a responder, lo que se traduce en una reducción de los mecanismos de rechazo. Esta edición suele degradar parcialmente la calidad de las respuestas y la fidelidad a las instrucciones, y no existen métricas publicadas en la información proporcionada para cuantificar el impacto. Al aplicar además cuantización de 4 bits, pueden acumularse pérdidas adicionales en precisión numérica, especialmente en tareas de razonamiento estricto. El formato MLX implica que la inferencia está optimizada para el hardware y el framework de Apple, y no es directamente compatible con vLLM, TGI o llama.cpp en esa forma.

## Capacidades
- Generación de texto y conversación multi-turno.
- Razonamiento general y matemático en nivel propio de un modelo base de 4B, con las limitaciones de contexto y precisión propias de una cuantización de 4 bits.
- Posible modo de razonamiento (etiquetas think) dependiendo de la configuración heredada de Qwen3-4B; no confirmado en la información proporcionada.
- Funcionamiento con instrucciones en conversación: el pipeline declarado es text-generation, con formato conversacional.
- Al estar "abliterated", genera respuestas con menor tendencia al rechazo en temas sensibles, dentro de los límites del modelo base.
- No se documentan capacidades de visión, audio ni tool calling específicas en la información disponible.
- Idiomas: no disponible.

## Casos de uso
- Experimentación local en Apple Silicon: ejecutar el modelo con MLX en un Mac (por ejemplo, con chips M1/M2/M3), aprovechando el formato nativo y la cuantización de 4 bits para ajustarse a memoria unificada modesta.
- Asistente de escritura sin filtros excesivos: redacción de ficción o guiones que requieran dialogar sobre temas sensibles sin las negativas automáticas típicas de modelos alineados.
- Investigación sobre "abliteration" y cuantización: comparar la calidad de respuestas de esta variante frente al Qwen3-4B original para medir el efecto de la edición de pesos y del 4-bit.
- Generación de código y pruebas técnicas en local: usar el modelo como copiloto en un entorno MLX para apoyo a tareas de programación, con la cautela de que la cuantización puede reducir la precisión.
- Prototipado de chat conversacional en dispositivos Apple: desarrollo de aplicaciones de escritorio o notebooks MLX que necesiten un modelo generativo de bajo coste de memoria.
- Educación y demos: explicaciones sobre tema sensible o controvertido en contextos de investigación lingüística o sociológica, donde el modelo original tendería a negarse.
- Base para fine-tuning ligero: punto de partida en MLX para afinar en tareas concretas, aunque el formato de cuantización limita el entrenamiento directo y convendría partir del modelo de precisión completa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. No hay datos sobre MMLU, HumanEval, GSM8K ni comparaciones verificadas con el modelo base. Tampoco hay métricas del efecto de la abliteration o de la cuantización en este repositorio.

## Requisitos de hardware
- Tamaño del repositorio: 2,3 GB, coherente con un modelo de 4 bits en MLX; el uso de memoria en inferencia debería rondar esa cifra más overhead del runtime MLX (estimación no oficial, no verificada).
- Cabe en Apple Silicon con memoria unificada de 8 GB o superior (estimación; no confirmada).
- Inferencia MLX en Mac: ejecución nativa en Apple Silicon (M1, M2, M3, M4) mediante la librería MLX de Apple. No es un formato directamente cableado a CUDA.
- No se debe asumir soporte en vLLM, llama.cpp, Ollama o TGI en esta forma de pesos. Para estos runtimes sería necesario usar una versión GGUF u otro formato del Qwen3-4B original o de la variante abliterated en GGUF.
- No se publican latencias ni throughput en la información disponible.
- VRAM estimada para GPUs NVIDIA: no disponible; el formato MLX está pensado para Apple Silicon.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / formato |
|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-MLX-4bit | ~4B (base Qwen3-4B) | no disponible | apache-2.0 | MLX, safetensors, acceso restringido |
| Qwen/Qwen3-4B (modelo base) | ~4B | no disponible | apache-2.0 | Transformers, safetensors y cuantizaciones; ampliamente disponiible |
| Variantes Qwen3-4B abliterated en GGUF | ~4B | no disponible | apache-2.0 (según variante) | GGUF, ejecutables con llama.cpp/Ollama; disponibilidad variable |
| Llama-3.2-3B-Instruct | ~3B | no disponible | licencia Llama 3.2 | Transformers y cuantizaciones | 
| Gemma-3-4B (si existe en el catálogo) | ~4B | no disponible | términos de Gemma | Transformers y cuantizaciones |

No se dispone de datos comparativos de rendimiento en la información proporcionada. La ventaja de esta variante es la combinación de 4 bits + MLX + abliteration; la desventaja es el formato restringido a Apple Silicon y la falta de métricas publicadas.

## Limitaciones y advertencias
- La etiqueta "uncensored" y "abliterated" implica que el modelo puede generar contenido sensible, ofensivo o inapropiado sin filtrar; debe evaluarse antes de usarlo en producción o con usuarios finales.
- Riesgo de alucinación: al tratarse de un modelo de 4B cuantizado a 4 bits, la fidelidad factual puede ser menor que en versiones de más precisión.
- Posible degradación de la calidad por la abliteration y por la cuantización; no hay métricas que cuantifiquen el impacto.
- Limitación de idiomas: no disponible; no está confirmado el soporte multilingüe más allá del base, que no se detalla aquí.
- El acceso está restringido (gated) en Hugging Face: es necesario aceptar las condiciones del repositorio antes de descargar.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse los términos del modelo base Qwen y verificarse que la licencia del base coincide con apache-2.0 (la model card del base debe consultarse).
- El formato MLX no es portable a GPUs NVIDIA ni compatible con los runtimes más habituales; no sirve para despliegue en vLLM o TGI.
- No hay información sobre el contexto máximo real ni sobre parámetros de stop/generation recomendados.
- Riesgo de uso indebido en producción si no se añaden salvaguardas externas: filtros de salida, moderación y supervisión.
- El repositorio tiene 0 likes y 369 descargas según los datos proporcionados; no hay señales de comunidad que respalden la fiabilidad ni el mantenimiento.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-MLX-4bit
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B (referencia por el tag base_model)
- Paper Qwen3: https://arxiv.org/abs/2505.09388 (según tag arxiv:2505.09388 en el repo)
- Paper referenciado por el tag arxiv:2309.00071: https://arxiv.org/abs/2309.00071
- Librería MLX: no disponible en la información proporcionada
- Repositorio de Qwen: no disponible en la información proporcionada
