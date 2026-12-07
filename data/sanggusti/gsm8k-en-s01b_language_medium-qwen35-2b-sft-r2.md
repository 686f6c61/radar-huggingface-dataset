# sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario sanggusti, construido sobre un modelo base de la familia Qwen 3.5 de aproximadamente 2.000 millones de parametros. El identificador del repositorio sugiere que el entrenamiento se ha orientado a tareas de razonamiento matematico en ingles, concretamente al conjunto de datos GSM8K, con una variante de "idioma medio" y una segunda ronda de ajuste (r2). El modelo se distribuye en formato safetensors y es compatible con la libreria transformers y con el pipeline de text-generation.

El modelo cuenta con 1.881.825.088 parametros reales segun los pesos en safetensors, lo que lo situa en la categoria de modelos pequenos, aptos para inferencia en hardware de consumo. El repositorio ocupa 3,9 GB, lo que es coherente con pesos en precision bf16 o fp16. La etiqueta de arquitectura `qwen3_5_text` indica que se trata de un transformer de texto de la generacion Qwen 3.5, aunque no se dispone de informacion detallada sobre el numero de capas, dimensiones ocultas o longitud de contexto maxima.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card completada (la mayoria de campos figuran como "More Information Needed"), sin licencia declarada y sin idiomas declarados. Es un ejemplo tipico de checkpoint de experimentacion que no deberia emplearse en produccion sin una evaluacion previa exhaustiva. Aun asi, su tamano y su enfoque en GSM8K lo hacen interesante para estudiar el efecto del SFT en modelos pequenos de la familia Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de texto (tag `qwen3_5_text`), detalles de capas y dimensiones no disponibles |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors es cuantizable a GGUF/AWQ/GPTQ mediante herramientas externas, pero no se documenta |
| Idiomas soportados | no disponibles (el identificador sugiere ingles para GSM8K, pero no se declara oficialmente) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Pipeline | text-generation |
| Tamano del repositorio | 3,9 GB |
| Fecha de creacion | 2026-12-07 |
| Fecha de actualizacion | 2026-12-07 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es un transformer de texto de la familia Qwen 3.5, segun la etiqueta `qwen3_5_text` incluida en los metadatos del repositorio. No se dispone de informacion sobre el numero de capas, la dimension del modelo, el numero de cabezas de atencion, la funcion de activacion ni la longitud de contexto nativa. Tampoco se detalla si emplea atencion lineal, decodificacion especulativa u otras innovaciones propias de la familia Qwen.

El entrenamiento se ha realizado mediante SFT (supervised fine-tuning) con la libreria TRL, tal como indican las etiquetas `trl` y `sft`. El identificador del repositorio (`gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2`) sugiere que el conjunto de datos de ajuste es GSM8K en ingles, con una configuracion de "idioma medio" y una segunda ronda de entrenamiento. No se especifican hiperparametros, numero de tokens de entrenamiento, composicion del dataset, ni si hubo etapas de RLHF o DPO posteriores. La model card generada automaticamente no aporta ningun dato adicional: todos los campos de entrenamiento figuran como "More Information Needed".

## Capacidades

- Generacion de texto conversacional: el tag `conversational` indica que el modelo esta preparado para dialogos de tipo chat.
- Razonamiento matematico basico: el nombre del repositorio apunta a un ajuste sobre GSM8K, por lo que se espera cierta competencia en problemas aritmeticos de nivel escolar.
- Generacion de texto general: pipeline `text-generation` con soporte para transformers.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede desplegarse en la infraestructura de inferencia de Hugging Face.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponibles (no se declaran idiomas; el entrenamiento parece centrado en ingles).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentacion academica con SFT en modelos pequenos: el modelo sirve como punto de partida para estudiar como afecta el ajuste supervisado sobre GSM8K a un modelo Qwen 3.5 de 2B, comparando antes y despues del entrenamiento en tareas de aritmetica.
- Prototipado de asistentes de resolucion de problemas matematicos de nivel escolar: dado su enfoque en GSM8K, puede emplearse para generar cadenas de razonamiento paso a paso en problemas aritmeticos simples, siempre con validacion humana.
- Base para ajustes posteriores (continued fine-tuning): al ser un checkpoint SFT pequeno, es un candidato para experimentar con DPO, RLHF o nuevas rondas de SFT sobre otros datasets.
- Evaluacion de tecnicas de cuantizacion: sus 1.881 millones de parametros permiten probar cuantizaciones a 8, 4 o incluso 2 bits en GPUs de consumo y medir la degradacion en tareas de razonamiento.
- Generacion de datos sinteticos para matematicas: puede utilizarse para producir borradores de soluciones a problemas GSM8K que luego se filtren y se usen como datos de entrenamiento de modelos mayores.
- Docencia y divulgacion: util como ejemplo practico de como se publica un checkpoint SFT en Hugging Face con TRL, para ilustrar el flujo de trabajo completo desde el entrenamiento hasta el despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y el repositorio no aporta metricas de MMLU, HumanEval, GSM8K ni de ninguna otra tarea.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos (1.881 millones de parametros x 2 bytes), mas overhead de activaciones y cache KV, lo que situa el consumo real en torno a 5-7 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 2 GB para pesos, 3-4 GB en total.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 1 GB para pesos, 2-3 GB en total.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 3070, RTX 4070) es suficiente en bf16; GPUs de datacenter como A100, H100 o L40S permiten mayor throughput y lotes mas grandes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 8 GB o mas; en 4 bits cabe incluso en GPUs integradas con 4 GB compartidos.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF, y endpoints de Hugging Face (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2 | 1.881 M | no disponible | SFT sobre GSM8K (Qwen 3.5 2B) | no disponible | Hugging Face, 0 descargas |
| Qwen 2.5 1.5B Instruct | 1.540 M | 32.768 tokens | Instruct generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen 2.5 3B Instruct | 3.090 M | 32.768 tokens | Instruct generalista | Apache 2.0 (con condiciones) | Hugging Face, ampliamente usado |
| SmolLM2 1.7B Instruct | 1.710 M | 8.192 tokens | Instruct generalista | Apache 2.0 | Hugging Face, ampliamente usado |

La comparativa es aproximada: no se dispone de datos de rendimiento del modelo evaluado, por lo que la comparacion se limita a parametros, contexto y licencia. Los modelos Qwen 2.5 y SmolLM2 se incluyen como referencias de la misma categoria de tamano, pero no son equivalentes funcionales porque el modelo evaluado esta especializado en GSM8K y carece de documentacion sobre contexto y licencia.

## Limitaciones y advertencias

- Model card practicamente vacia: la mayoria de campos figuran como "More Information Needed", incluidos desarrollador, licencia, idiomas, datos de entrenamiento y evaluacion.
- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribucion; en ausencia de licencia explicita, debe asumirse que no hay permisos claros.
- Cero descargas y cero likes: no hay evidencia de uso ni de validacion por parte de la comunidad.
- Riesgo de alucinacion: como cualquier modelo de 2B ajustado con SFT sobre un dataset especifico, puede generar razonamientos plausibles pero incorrectos, especialmente fuera del dominio GSM8K.
- Sesgos conocidos: no documentados; al no declararse la composicion del dataset de entrenamiento, no se puede evaluar el sesgo.
- Limitaciones de contexto e idioma: no se declara la longitud de contexto ni los idiomas soportados; el identificador sugiere un enfoque en ingles, por lo que el rendimiento en castellano es incierto.
- Especializacion estrecha: el ajuste sobre GSM8K puede degradar capacidades generales del modelo base (olvido catastrofico), por lo que no se recomienda como asistente generalista.
- Sin garantias para produccion: no hay benchmarks, ni evaluacion de seguridad, ni documentacion de hiperparametros; su uso en produccion requeriria una evaluacion propia exhaustiva.
- Fecha de creacion futura (2026-12-07): el timestamp del repositorio es posterior a la fecha actual de redaccion, lo que puede indicar un error de metadatos o un repositorio de prueba; conviene verificarlo antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01b_language_medium-qwen35-2b-sft-r2
- Paper de TRL (referencia de la libreria de entrenamiento): no disponible en la informacion proporcionada
- Paper de GSM8K: no disponible en la informacion proporcionada
- Repositorio de Qwen: no disponible en la informacion proporcionada
- Demo: no disponible
