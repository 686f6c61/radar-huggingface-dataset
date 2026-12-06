# sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1

## Resumen

El modelo `sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1` es un ajuste fino supervisado (SFT) publicado en Hugging Face por el usuario sanggusti. Por su identificador y las etiquetas del repositorio, se trata de un derivado de la familia Qwen 3.5, concretamente de una variante de aproximadamente 2.000 millones de parametros, entrenado con la libreria TRL de Hugging Face sobre el conjunto de datos GSM8K en ingles. El nombre sugiere un pipeline de entrenamiento por refuerzo (RFT, rejection fine-tuning) aplicado sobre una primera fase de SFT.

El modelo cuenta con 1.881.825.088 parametros reales segun los pesos en safetensors y un tamano de repositorio de 3,9 GB, lo que es coherente con pesos en precision bf16 o fp16. La arquitectura declarada es `qwen3_5_text`, es decir, la rama de texto de Qwen 3.5, y la tarea es generacion de texto conversacional. El ajuste esta orientado a resolver problemas matematicos de nivel escolar (GSM8K), por lo que su interes principal es como pieza de investigacion o como base para experimentos de razonamiento aritmetico en modelos pequenos.

La relevancia de esta ficha es limitada pero concreta: se trata de un modelo de investigacion con cero descargas y cero likes en el momento de la consulta, sin model card sustantiva (la tarjeta es la plantilla automatica de Hugging Face) y sin licencia ni idiomas declarados. Cualquier evaluacion debe partir de esa base: es un artefacto experimental, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen 3.5 (rama de texto, `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser transformers/safetensors es convertible a GGUF, AWQ, GPTQ, etc. |
| Idiomas soportados | no disponibles (el dataset de ajuste es GSM8K en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de la familia Qwen 3.5, segun la etiqueta `qwen3_5_text` del repositorio. El modelo tiene 1,88 mil millones de parametros y se distribuye en safetensors, lo que permite cargarlo con `transformers` y, previsiblemente, con `vLLM` o `llama.cpp` tras conversion. No se dispone de informacion sobre el numero de capas, dimension oculta, cabezas de atencion ni longitud de contexto nativa; la model card no aporta estos datos.

En cuanto al entrenamiento, las etiquetas indican `trl` y `sft`, y el nombre del repositorio contiene `gsm8k-en-rft-s01a` y `sft-r1`, lo que sugiere un pipeline en dos fases: un ajuste supervisado sobre GSM8K en ingles y una posterior fase de rejection fine-tuning (RFT) o refinamiento con datos filtrados por recompensa. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros. La model card es la plantilla automatica y todos los campos relevantes aparecen como "[More Information Needed]".

## Capacidades

- Generacion de texto conversacional en formato chat, segun la etiqueta `conversational`.
- Razonamiento aritmetico de nivel escolar, presumiblemente entrenado sobre GSM8K en ingles.
- Generacion de cadenas de razonamiento paso a paso (el nombre `sft-r1` sugiere estilos de respuesta tipo R1, con etiquetas think), aunque no se documenta explicitamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el ajuste se realizo sobre datos en ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Experimentacion academica con tecnicas de RFT: el modelo sirve como punto de partida reproducible para estudiar como el rejection fine-tuning afecta al razonamiento aritmetico en modelos de ~2B parametros. Se usaria cargandolo con `transformers` y comparando sus salidas antes y despues de la fase RFT.
- Generacion de soluciones paso a paso para problemas GSM8K: util para construir un dataset sintetico de razonamientos aritmeticos que alimente un modelo mayor o para evaluar la calidad de las cadenas de razonamiento producidas.
- Base para ajuste fino adicional en dominios matematicos: al ser un modelo pequeno y con pesos en safetensors, se puede reentrenar con LoRA en una unica GPU consumer para adaptarlo a un curriculo de matematicas concreto.
- Evaluacion de robustez en modelos pequenos: sirve para medir la tasa de alucinacion aritmetica y la consistencia de respuestas en un modelo de 1,88B, como referencia frente a modelos mayores.
- Prototipado de tutores de matematicas: con contexto corto y en ingles, puede integrarse en un prototipo de asistente que resuelva problemas escolares y muestre el razonamiento, siempre con supervision humana.
- Investigacion sobre contaminacion de datos: al estar entrenado sobre GSM8K, es un caso de estudio para medir hasta que punto un modelo memoriza el benchmark en lugar de generalizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 5-6 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB para pesos, unos 3-4 GB en total.
- VRAM estimada en cuantizacion de 4 bits (GGUF Q4): aproximadamente 1,2 GB para pesos, unos 2-3 GB en total.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente para inferencia en cuantizacion; para entrenamiento con LoRA se recomienda 16-24 GB (RTX 4090, A10, L4).
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas en cuantizacion, y con 6 GB en bf16.
- Opciones de despliegue: `transformers`, `vLLM` (tras verificar compatibilidad con `qwen3_5_text`), `llama.cpp`/`Ollama` (previa conversion a GGUF), `TGI`.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 1,88B, en una RTX 4090 se espera un throughput del orden de cientos a miles de tokens por segundo en batch, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1 | 1,88B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | 4.096 tokens | Apache 2.0 | Hugging Face, orientado a matematicas |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face, con model card completa |

La comparativa es aproximada: no hay datos de rendimiento del modelo evaluado, y los modelos alternativos pertenecen a generaciones y familias distintas. La diferencia principal es de gobernanza: los alternativos tienen licencia clara, model card completa y comunidad, mientras que este repositorio carece de licencia e idiomas declarados.

## Limitaciones y advertencias

- Model card automatica sin informacion sustantiva: no hay datos de sesgos, datos de entrenamiento, hiperparametros ni evaluacion.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor o tratar el modelo como no licenciado para produccion.
- Idiomas no declarados: el ajuste se hizo sobre GSM8K en ingles, por lo que el rendimiento en castellano es incierto y probablemente deficiente.
- Riesgo de sobreajuste a GSM8K: el nombre indica entrenamiento directo sobre el benchmark, lo que puede inflar resultados por memorizacion y no por generalizacion.
- Riesgo de alucinacion aritmetica: en modelos de ~2B, los errores de calculo en cadenas largas son frecuentes; no hay evaluacion que lo cuantifique.
- Contexto desconocido: sin longitud de contexto declarada, no se debe asumir una ventana amplia para conversaciones multi-turno.
- Cero descargas y cero likes: no hay evidencia de uso ni validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-06) en los metadatos: conviene verificar la integridad del repositorio antes de confiar en el.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1
- Paper de TRL (referencia de la libreria): https://arxiv.org/abs/1910.09700 (citado en la model card como referencia del calculo de emisiones, no como paper del modelo)
- Repositorio de TRL: https://github.com/huggingface/trl
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto climatico: https://mlco2.github.io/impact
