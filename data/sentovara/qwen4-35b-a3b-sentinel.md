# Sentovara/Qwen4-35B-A3B-Sentinel

## Resumen

Qwen4-35B-A3B-Sentinel es un modelo derivado de Qwen/Qwen4-35B-A3B (Alibaba Qwen, Apache 2.0) publicado por Sentovara. Se trata de un merge: el adaptador LoRA de Sentinel S1 35B se ha plegado directamente en los pesos del modelo base, de modo que el resultado se carga igual que el original, sin adaptador externo. El objetivo del modelo es la calibración y la abstención: cuando estima que su respuesta puede ser incorrecta, comienza la respuesta con la etiqueta `UNSURE:`, de forma que un sistema externo pueda buscar la información en lugar de fiarse de una respuesta probablemente errónea.

La propuesta es relevante para pipelines de agentes y RAG donde el coste de una alucinación es alto: el modelo no solo mejora la precisión de sus respuestas no marcadas, sino que expone una señal explícita de incertidumbre que el orquestador puede interpretar. Según la model card, solo 7 de los 33 ficheros de pesos difieren del original, y 250 tensores (proyecciones de atención, atención lineal y expertos compartidos) han sido modificados; los expertos enrutados permanecen idénticos byte a byte.

El modelo se distribuye en bf16 (aproximadamente 114 GB), requiere `trust_remote_code=True` y transformers 5.26 o superior, y está pensado para ejecutarse con el modo de razonamiento desactivado (`reasoning_effort="off"`). La documentación y evaluación se han realizado únicamente en inglés y sobre conjuntos de preguntas públicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) y atención lineal, derivada de Qwen4-35B-A3B; merge de adaptador LoRA (rango 16, alpha 32) en los pesos |
| Parametros totales | 35B (según el nombre del modelo base; no se detalla desglose en la informacion proporcionada) |
| Parametros activos | A3B (aproximadamente 3B activos, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 ficheros, aproximadamente 114 GB en bf16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos que combina capas de atención estándar con capas de atención lineal. Sobre él, Sentovara ha aplicado un adaptador LoRA de rango 16 y alpha 32 (sha256 `011c77715741d16309f673af3acc2df0323344604bcaea710daf7ae072396ece`) que se ha plegado en los pesos mediante la operación W + 2·B·A, calculada en float32 y almacenada en bf16 fichero a fichero. En total se han modificado 250 tensores: proyecciones de atención, de atención lineal y de expertos compartidos. Los expertos enrutados y el resto de pesos son idénticos al original.

El adaptador se entrenó para calibrar la incertidumbre y la abstención, no para mejorar capacidades base. La model card no detalla el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque cita como datos de evaluación y referencia Natural Questions (CC BY-SA 3.0), GSM8K (MIT), IFEval (Apache 2.0), SimpleQA (MIT) y Dolci de Ai2 (ODC-BY). No se menciona RLHF ni DPO en la información disponible. La innovación principal es la señal de abstención prefijada (`UNSURE:`) integrada en los pesos, sin necesidad de adaptador en tiempo de inferencia.

## Capacidades

- Generación de texto y respuesta a preguntas en inglés.
- Razonamiento matemático (GSM8K) y seguimiento de instrucciones (IFEval) al mismo nivel que el modelo base.
- Señal de abstención: prefija la respuesta con `UNSURE:` cuando estima que puede equivocarse.
- Conversación multi-turno con detección de errores propios (según la model card, 85,7 % de errores marcados en conversación).
- Compatible con el ecosistema transformers de Qwen4, incluyendo `apply_chat_template` y el parámetro `reasoning_effort`.
- Capacidades multimodales heredadas del modelo base: la clase de carga es `AutoModelForImageTextToText`, lo que sugiere soporte de entrada imagen-texto (no se detalla en la model card).
- No se documenta soporte explícito de tool calling ni de function calling en la información proporcionada.

## Casos de uso

- Atención al cliente con derivación a búsqueda: el orquestador intercepta las respuestas que empiezan por `UNSURE:` y las redirige a un motor de búsqueda o base de conocimiento, reduciendo respuestas inventadas en producción.
- Pipelines RAG con control de confianza: el modelo marca las preguntas en las que su respuesta probablemente fallará, lo que permite decidir entre responder directamente o recuperar documentos adicionales antes de contestar.
- Asistentes conversacionales de larga duración: la detección de errores propios en conversación (85,7 % según la model card) permite insertar mensajes de corrección o aclaración cuando el modelo detecta que se ha equivocado.
- Evaluación de calidad de datos: usar la tasa de abstención como señal para identificar preguntas ambiguas o fuera de distribución en un conjunto de evaluación.
- Moderación de respuestas en dominios sensibles: en aplicaciones donde una respuesta incorrecta tiene coste alto, el flag `UNSURE:` actúa como salvaguarda antes de mostrar la respuesta al usuario.
- Investigación en calibración y abstención: el modelo sirve como referencia reproducible para comparar métodos de incertidumbre en modelos MoE de 35B, ya que el adaptador y el proceso de merge están documentados.

## Benchmarks y rendimiento

Resultados publicados en la model card (medidos el 5 de diciembre de 2026, modo de razonamiento desactivado, sobre conjuntos excluidos del entrenamiento):

| Prueba | Original | Sentinel |
|---|---|---|
| IFEval (541 prompts) | 77,6 % | 77,3 % |
| GSM8K (1.319 problemas) | 96,7 % | 96,6 % |
| Respuestas no marcadas correctas (9.255 preguntas) | 29,7 % | 76,4 % |
| Errores propios marcados | ninguno | 91,1 % |
| Preguntas marcadas correctas tras búsqueda (6.808) | 13,0 % como conjetura | 50,6 % |
| Respuestas no marcadas correctas en conversación (350 chats) | 52,7 % | 81,4 % |
| Errores propios marcados en conversación | ninguno | 85,7 % |
| Chats ordinarios marcados | — | 1 de 50 |

La versión mergeada se comparó con la versión con adaptador sobre 9.796 preguntas: todas las precisiones quedaron dentro de 0,4 puntos, la mayor diferencia en cualquier medida fue de 2,5 puntos y el flag coincidió en 9.571 de 9.796 respuestas.

## Requisitos de hardware

- VRAM estimada: aproximadamente 114 GB en bf16, lo que exige al menos 2 GPU de 80 GB o 2 de 96 GB; la model card indica que se ejecutó en 2 × 96 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200 o GPUs de 96 GB en configuraciones multi-GPU.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) en bf16; no se documentan cuantizaciones GGUF ni versiones INT4/INT8 en la información disponible.
- Opciones de despliegue: transformers 5.26 o superior con `trust_remote_code=True`; vLLM mediante la imagen Docker `vllm/vllm-openai:qwen4` con `trust_remote_code=True` y `chat_template_kwargs {"reasoning_effort": "off"}` (en el servidor estilo OpenAI se escribe `"none"`).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Sentinel | 35B totales, ~3B activos | no disponible | Apache 2.0 | Añade señal de abstención `UNSURE:`; mismas capacidades base |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos | no disponible | Apache 2.0 | Modelo base; sin señal de incertidumbre |
| Sentinel S1 35B | 35B totales, ~3B activos | no disponible | no disponible | Versión con adaptador LoRA separado; misma evaluación |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es cauteloso en exceso: marca el 74 % de las preguntas de test, incluidas algunas que habría acertado.
- El marcado en matemáticas no funciona: no marcó ninguno de sus propios errores en el test de matemáticas (aunque acierta el 97 %).
- Evaluado únicamente con razonamiento desactivado, en inglés y sobre conjuntos de preguntas públicos y conversación cotidiana.
- No debe usarse para decisiones médicas, legales, financieras o de seguridad crítica.
- Solo soporta inglés según la model card; no se documentan capacidades multilingües.
- No se detalla la longitud de contexto ni opciones de cuantización, lo que limita el despliegue en hardware modesto.
- La licencia Apache 2.0 permite uso comercial, pero se incluye el fichero de licencia de Qwen y se debe respetar la atribución al modelo base.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de descargas o likes hacen recomendable validar el modelo en el propio entorno antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sentovara/Qwen4-35B-A3B-Sentinel
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión con adaptador (Sentinel S1 35B): https://huggingface.co/Sentovara/Sentinel-S1-35B
- Organización Sentovara: https://huggingface.co/Sentovara
