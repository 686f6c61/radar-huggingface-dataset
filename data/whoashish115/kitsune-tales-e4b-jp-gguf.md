# whoashish115/Kitsune-Tales-E4B-JP-GGUF

## Resumen

Kitsune-Tales-E4B-JP-GGUF es la versión cuantizada en formato GGUF de Kitsune-Tales-E4B-JP, un modelo de generación de texto en japonés especializado en escritura creativa, novelas ligeras y fantasía. Lo desarrolla el usuario whoashish115 y está construido sobre una arquitectura Gemma 4 (según la etiqueta `gemma4` de la model card), con 7.463.013.674 parámetros totales en los metadatos del Hub.

La relevancia de esta publicación reside en que ofrece cuantizaciones listas para usar con llama.cpp (Q4_K_M y Q8_0), lo que permite ejecutar el modelo en CPU o en GPUs de consumo sin necesidad de infraestructura de servidor. El modelo está orientado a un nicho concreto: la generación de prosa creativa en japonés con formato de novela ligera, un caso de uso poco cubierto por los modelos generalistas.

La model card indica que la conversión se realizó con el commit `7fe450e` de llama.cpp y que se hicieron pruebas básicas de funcionamiento en CPU. La evaluación publicada corresponde al modelo bf16 original, no a estos archivos GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 4 (etiqueta `gemma4` en la model card); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (5.30 GB) y Q8_0 (7.97 GB) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `gemma4`, lo que indica que se basa en la familia Gemma 4 de Google. No se proporcionan detalles sobre el número de capas, la dimensión de los embeddings, el mecanismo de atención ni si emplea alguna variante híbrida o de atención lineal. Tampoco se especifica si es un modelo denso o MoE; los 7.463.013.674 parámetros totales son compatibles con un modelo denso de tamaño medio, pero no hay confirmación explícita.

Respecto al entrenamiento, la model card enlaza a un dataset de SFT llamado `whoashish115/Kitsune-Tales-JP-Fantasy-SFT` y a una ejecución de W&B (`whoashish115-base/Kitsune-Tales-E4B`), lo que sugiere un ajuste supervisado sobre un modelo base Gemma 4 con datos de fantasía y novela ligera en japonés. No se indica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. Existe también una versión LoRA publicada (`whoashish115/Kitsune-Tales-E4B-JP-LoRA`), lo que confirma que el ajuste se realizó mediante LoRA y posteriormente se fusionó en los pesos completos.

## Capacidades

- Generación de texto en japonés orientada a escritura creativa: novelas ligeras, fantasía y narrativa conversacional.
- Generación de prosa larga: la model card usa `-n 900` en el ejemplo de ejecución, lo que indica que está pensado para respuestas extensas.
- Formato de chat específico de Gemma 4, con turnos de sistema, usuario y modelo (`<|turn>system`, `<|turn>user`, `<|turn>model`).
- Conversación multi-turno básica (etiqueta `conversational`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento extendido.

## Casos de uso

- Generación de capítulos de novela ligera en japonés: el modelo está ajustado específicamente sobre un dataset de fantasía y novela ligera, por lo que es adecuado para producir borradores de capítulos con el estilo y las convenciones de este género.
- Asistencia a autores aficionados: con el formato de chat de Gemma 4 y un prompt de sistema que defina personajes y escenario, el modelo puede continuar escenas o proponer diálogos en japonés.
- Prototipado de historias interactivas: la etiqueta `conversational` y el formato de turnos permiten construir aventuras conversacionales donde el modelo interpreta a un narrador o a un personaje.
- Generación de descripciones de mundo y fichas de personaje: útil para juegos de rol de mesa o proyectos de worldbuilding en japonés, donde se necesita vocabulario de fantasía consistente.
- Ejecución local en equipos sin GPU dedicada: al estar en GGUF con Q4_K_M (5.30 GB), puede correr en CPU con llama.cpp, lo que lo hace apto para talleres de escritura o entornos educativos sin infraestructura.
- Integración en herramientas de escritura con llama.cpp: el binario `llama-cli` y la API compatible de llama.cpp permiten incorporarlo a editores o scripts que asistan en la redacción en japonés.
- Evaluación de modelos especializados en nicho: sirve como referencia para investigadores que estudian el ajuste fino de modelos pequeños en dominios creativos y en idiomas distintos del inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las cifras de evaluación del modelo fusionado se midieron sobre el modelo bf16, no sobre estos archivos GGUF, y no incluye dichas cifras en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5.5-6 GB para Q4_K_M (archivo de 5.30 GB) y 8.5-9 GB para Q8_0 (archivo de 7.97 GB), incluyendo overhead de contexto y caché KV.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores para Q8_0; RTX 3060 8 GB o RTX 4060 8 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, ambas cuantizaciones caben en GPUs de 8 GB o más; Q4_K_M puede ejecutarse incluso en CPU.
- Opciones de despliegue: llama.cpp (probado por el autor con `llama-cli`), Ollama y cualquier runtime compatible con GGUF (LM Studio, kobold.cpp, text-generation-webui). La etiqueta `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Latencia y throughput estimados: no disponibles. La model card solo menciona que se hicieron pruebas básicas en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kitsune-Tales-E4B-JP-GGUF | 7.46 B | no disponible | Apache 2.0 | GGUF | Especializado en novela ligera y fantasía en japonés |
| Modelos Gemma 4 base (cuantizados) | no disponible | no disponible | Gemma Terms | GGUF | Uso generalista; no ajustado a narrativa japonesa |
| Otros modelos creativos en japonés en GGUF | no disponible | no disponible | variable | GGUF | No se dispone de datos concretos en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas. Los modelos comparables más directos serían las versiones cuantizadas de Gemma 4 sin ajuste, pero no se han proporcionado sus especificaciones en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al estar entrenado sobre un dataset de fantasía y novela ligera en japonés, es probable que reproduzca los clichés y estereotipos propios del género.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas factuales fuera del dominio narrativo el riesgo es alto.
- Limitaciones de idioma: solo japonés según la etiqueta `language: ja`; el rendimiento en otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Gemma 4 puede tener sus propios términos que conviene verificar antes de desplegar en producción.
- Las cifras de evaluación publicadas corresponden al modelo bf16 original, no a las cuantizaciones GGUF; el rendimiento de Q4_K_M puede degradarse respecto al modelo completo.
- El formato de chat es específico de Gemma 4; usar otro formato de prompt puede degradar la calidad de las respuestas.
- El modelo está orientado a escritura creativa; no se recomienda para tareas de razonamiento matemático, código o recuperación factual.
- La model card no documenta longitud de contexto, por lo que no se puede garantizar el comportamiento en conversaciones largas.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-GGUF
- Modelo base: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP
- Versión LoRA: https://huggingface.co/whoashish115/Kitsune-Tales-E4B-JP-LoRA
- Dataset de SFT: https://huggingface.co/datasets/whoashish115/Kitsune-Tales-JP-Fantasy-SFT
- Demo (Space): https://huggingface.co/spaces/whoashish115/Kitsune-Tales
- Sitio web: https://kitsune-tales-qwen.vercel.app
- Repositorio GitHub: https://github.com/whoashish115/kitsune-tales-qwen
- Informe técnico: https://github.com/whoashish115/kitsune-tales-qwen/blob/main/REPORT.md
- Ejecución en W&B: https://wandb.ai/whoashish115-base/Kitsune-Tales-E4B
