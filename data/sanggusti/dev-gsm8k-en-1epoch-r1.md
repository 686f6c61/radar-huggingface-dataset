# sanggusti/dev-gsm8k-en-1epoch-r1

## Resumen
`sanggusti/dev-gsm8k-en-1epoch-r1` es un ajuste fino (fine-tuning) supervisado publicado en Hugging Face por el usuario sanggusti, derivado de un modelo base de la familia Qwen 3.5, según indica el tag de arquitectura `qwen3_5_text` del repositorio. El nombre del checkpoint sugiere un entrenamiento de una sola epoca sobre el dataset GSM8K en ingles, probablemente orientado a reforzar el razonamiento matematico de nivel escolar, y el sufijo `r1` apunta a un posible uso de datos de estilo DeepSeek-R1 (cadenas de razonamiento). El entrenamiento se ha realizado con TRL y su modulo de SFT.

El modelo tiene 1.881.825.088 parametros (aproximadamente 1,88 mil millones) segun los pesos en safetensors, y el repositorio ocupa 3,9 GB, lo que es coherente con un checkpoint en precision bf16/fp16. Es un modelo denso, no MoE, y esta pensado para generacion de texto conversacional.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste con cero descargas y cero likes en el momento de la consulta, con una model card autogenerada y practicamente vacia. No hay informacion publicada sobre licencia, idiomas, contexto, datos de entrenamiento ni evaluacion. Cualquier uso en produccion deberia ir precedido de una evaluacion propia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de la familia Qwen 3.5 (tag `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser transformers/safetensors es convertible a GGUF/AWQ/GPTQ, pero no se ha publicado ninguna |
| Idiomas soportados | no disponible (el nombre del checkpoint sugiere entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso de la familia Qwen 3.5 en su variante de texto (`qwen3_5_text`), con aproximadamente 1,88 mil millones de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni vocabulario. Al no ser un modelo MoE, todos los parametros se activan en cada paso de inferencia.

El entrenamiento se realizo con TRL en modo SFT (supervised fine-tuning) sobre el dataset GSM8K en ingles, con una sola epoca segun el nombre del checkpoint. No se especifican hiperparametros, composicion exacta del dataset, uso de RLHF/DPO ni detalles sobre el formato de las cadenas de razonamiento. La referencia al paper arXiv:1910.09700 en los tags corresponde unicamente a la calculadora de impacto medioambiental citada en la plantilla de la model card, no a un paper del modelo.

## Capacidades
- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento matematico de nivel escolar, presumiblemente reforzado por el ajuste sobre GSM8K.
- Posible generacion de cadenas de razonamiento paso a paso (el sufijo `r1` sugiere datos de estilo DeepSeek-R1), aunque no esta documentado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas; el ajuste parece centrado en ingles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso
- Prototipado de tutores matematicos: el modelo puede resolver problemas aritmeticos de primaria y secundaria del estilo GSM8K, util para validar pipelines educativos antes de pasar a modelos mayores.
- Generacion de datasets sinteticos de razonamiento: usar el modelo para producir cadenas de solucion paso a paso que luego se filtren y se usen en el entrenamiento de modelos mas pequenos o en distillation.
- Evaluacion comparativa de ajustes SFT: sirve como baseline para medir el efecto de una epoca de SFT sobre GSM8K frente al modelo base Qwen 3.5 del mismo tamano.
- Investigacion en formatos de razonamiento: permite estudiar como un ajuste corto sobre datos tipo R1 afecta al estilo de las respuestas (presencia de etiquetas think, longitud de la cadena, etc.).
- Despliegue en entornos con recursos limitados: con 1,88 mil millones de parametros cabe en GPUs de consumo en cuantizacion de 8 o 4 bits, adecuado para demos locales o entornos de borde.
- Generacion de ejercicios y soluciones para plataformas de e-learning: el modelo puede producir problemas aritmeticos con su solucion, siempre con revision humana dada la tasa de error esperable en este tamano.
- Filtrado o clasificacion de problemas matematicos: usar el modelo como componente en un pipeline que detecte problemas mal formulados o soluciones incorrectas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 8 GB para contextos moderados.
- Cuantizacion de 8 bits: alrededor de 2 GB de pesos; cuantizacion de 4 bits: alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas en bf16 (RTX 3060 Ti, RTX 4060, RTX 4070, A10, L4). En 4 bits cabe en GPUs con 4-6 GB (GTX 1650 Super, RTX 3050).
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas de gama media.
- Opciones de despliegue: transformers nativo, vLLM, TGI, llama.cpp/Ollama tras conversion a GGUF (no se ha publicado GGUF oficial).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-1epoch-r1 | 1,88 B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | Apache 2.0 (segun version) | Ampliamente disponible |
| Qwen2.5-Math-1.5B | 1,54 B | 4.096 tokens | Apache 2.0 (segun version) | Ampliamente disponible |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,78 B | 32.768 tokens | MIT (segun version) | Ampliamente disponible |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo evaluado, por lo que la eleccion entre estas alternativas deberia basarse en evaluacion empirica propia.

## Limitaciones y advertencias
- Model card autogenerada y practicamente vacia: no hay informacion sobre sesgos, datos de entrenamiento ni evaluacion.
- Licencia no declarada: riesgo legal para uso comercial; hay que contactar con el autor o asumir que no se puede usar en produccion.
- Con 1,88 mil millones de parametros y una sola epoca de SFT, la tasa de alucinacion en matematicas y razonamiento sera probablemente alta; requiere verificacion.
- El ajuste sobre GSM8K en ingles puede degradar capacidades generales o multilingues respecto al modelo base (olvido catastrofico), algo no evaluado.
- No hay garantia de que el modelo respete formatos de chat o tool calling, al no documentarse.
- Cero descargas y cero likes: no hay evidencia de uso en la comunidad ni reportes de calidad.
- El tag `arxiv:1910.09700` no es un paper del modelo, sino la cita de la calculadora de emisiones de la plantilla; no debe interpretarse como referencia tecnica.

## Enlaces
- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-1epoch-r1
- Paper citado en la plantilla (calculadora de emisiones, no del modelo): https://arxiv.org/abs/1910.09700
- Repositorio TRL: https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
