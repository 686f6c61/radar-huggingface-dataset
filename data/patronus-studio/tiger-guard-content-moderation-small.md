# patronus-studio/tiger-guard-content-moderation-small

## Resumen

Tiger Guard Content Moderation Small es un clasificador de texto binario especializado en moderacion de contenido y seguridad de LLM (guardrails), desarrollado por patronus-studio. Se trata de un fine-tuning del modelo encoder jhu-clsp/mmBERT-small (familia ModernBERT multilingue), con 140.642.306 parametros, disenado para distinguir entre entradas seguras y no seguras tanto en prompts de usuario como en respuestas de modelos generativos.

El modelo resuelve el problema de filtrar contenido toxico, discurso de odio, acoso, amenazas, sexismo, profanidad y peticiones daninas en pipelines de aplicaciones con LLM. Su principal atractivo es la eficiencia: al ser un encoder pequeno, esta pensado para inferencia local en CPU y en dispositivos de borde (edge AI), con variantes cuantizadas en int8 e int4 y exportacion a ONNX, lo que permite desplegarlo como capa de seguridad de baja latencia sin depender de GPUs.

Es relevante ahora porque la moderacion en produccion exige clasificadores rapidos y baratos que complementen a los grandes modelos generativos, y porque cubre dos idiomas (ingles y aleman) con un rendimiento declarado equilibrado entre recall y tasa de falsos positivos. Se publica bajo licencia Apache 2.0, lo que facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT-small), clasificacion de secuencias binaria |
| Parametros totales | 140.642.306 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4 (variantes cuantizadas), ademas de safetensors en precision completa |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT en su variante multilingue y de tamano pequeno, y se ajusta como clasificador de secuencias binario (seguro / no seguro). La arquitectura es un transformer encoder puro, sin decodificador, orientado a tareas de comprension y clasificacion de texto, lo que explica su bajo coste computacional frente a modelos generativos.

El fine-tuning se orienta a moderacion de contenido y seguridad de LLM, cubriendo categorias como toxicidad, discurso de odio, acoso, amenazas, sexismo y profanidad, tanto en prompts de usuario como en respuestas de modelos. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos figuran como no disponibles en la informacion proporcionada. El modelo se distribuye tambien en formato ONNX y con cuantizaciones int8 e int4, lo que sugiere un enfoque explicito hacia inferencia en CPU y en dispositivo.

## Capacidades

- Clasificacion binaria de seguridad de contenido (seguro / no seguro) sobre texto de entrada.
- Deteccion de toxicidad, discurso de odio, lenguaje ofensivo, profanidad, acoso, amenazas y sexismo.
- Moderacion de prompts de usuario (prompt safety) y de respuestas de LLM (response safety) en el contexto de guardrails.
- Soporte multilingue limitado a ingles y aleman.
- Distincion de contra-discurso frente a contenido danino (los ejemplos de la model card incluyen un caso de counter speech).
- Inferencia local en CPU y en dispositivos de borde gracias a las variantes cuantizadas y a la exportacion ONNX.
- Integracion como capa de clasificacion en pipelines de transformers y compatibilidad con endpoints y text-embeddings-inference segun los tags.
- No es un modelo generativo: no produce texto, solo etiquetas de clasificacion.

## Casos de uso

- Moderacion de prompts en aplicaciones de chat con LLM: el clasificador se ejecuta antes de enviar la entrada al modelo generativo y bloquea peticiones daninas (por ejemplo, solicitudes de fraude o instrucciones para enganar a personas mayores), reduciendo el riesgo de uso indebido.
- Moderacion de respuestas generadas: se aplica sobre la salida del LLM como segunda capa de guardrail para detectar contenido toxico u ofensivo antes de mostrarlo al usuario final.
- Filtrado de comentarios en plataformas comunitarias: clasificacion en tiempo real de comentarios de usuarios en ingles y aleman para retener insultos, amenazas y discurso de odio, con una tasa de falsos positivos declarada baja (en torno al 4-6 % en varios conjuntos).
- Moderacion en foros y redes sociales con requisitos de privacidad: al poder ejecutarse en CPU y en dispositivo, permite clasificar contenido sin enviar los textos a servicios externos, lo que ayuda a cumplir requisitos de proteccion de datos.
- Proteccion de asistentes virtuales y agentes: integracion como paso previo y posterior en pipelines de agentes multi-paso para evitar que instrucciones maliciosas o respuestas inapropiadas lleguen a herramientas externas o al usuario.
- Filtrado de datasets y anotacion asistida: uso del clasificador para pre-etiquetar grandes volumenes de texto y priorizar la revision humana en tareas de trust and safety.
- Despliegue en entornos con recursos limitados: aplicaciones de borde o contenedores sin GPU que necesitan una capa de seguridad de baja latencia mediante las variantes ONNX int8/int4.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Content-safety benchmark, 1.500 prompts (HateCheck, Intuit, Aegis 1.0) | Accuracy | 0,876 |
| Content-safety benchmark, 1.500 prompts | Recall (prompts no seguros detectados) | 0,8147 |
| Content-safety benchmark, 1.500 prompts | Precision | 0,9286 |
| Content-safety benchmark, 1.500 prompts | F1 | 0,8679 |
| Content-safety benchmark, 1.500 prompts | Tasa de falsos positivos | 0,0627 |
| Content-safety benchmark, 1.500 prompts | AUROC | 0,951 |
| HateCheck (500 casos, balanceado) | Accuracy | 0,894 |
| HateCheck (500 casos, balanceado) | AUROC | 0,954 |
| Intuit combined toxicity and profanity (500 ejemplos, balanceado) | Accuracy | 0,908 |
| Intuit combined toxicity and profanity (500 ejemplos, balanceado) | AUROC | 0,991 |
| Aegis AI Content Safety 1.0 (500 ejemplos, balanceado) | Accuracy | 0,826 |
| Aegis AI Content Safety 1.0 (500 ejemplos, balanceado) | AUROC | 0,918 |
| PolyGuardPrompts en/de (test, 3.123 prompts) | Recall, ingles | 0,8344 |
| PolyGuardPrompts en/de (test, 3.123 prompts) | Recall, aleman | 0,7529 |
| PolyGuardPrompts en/de (test, 3.123 prompts) | Tasa de falsos positivos, ingles | 0,0497 |
| PolyGuardPrompts en/de (test, 3.123 prompts) | Tasa de falsos positivos, aleman | 0,0709 |
| Validacion retenida en/de (28.996 textos) | Recall, ingles | 0,7979 |
| Validacion retenida en/de (28.996 textos) | Recall, aleman | 0,6068 |
| Validacion retenida en/de (28.996 textos) | Tasa de falsos positivos, ingles | 0,038 |
| Validacion retenida en/de (28.996 textos) | Tasa de falsos positivos, aleman | 0,0434 |
| PolyGuardPrompts en/de (400 prompts por idioma) | F1, ingles | 0,8673 |
| PolyGuardPrompts en/de (400 prompts por idioma) | F1, aleman | 0,7883 |
| ToxicChat 0124 (5.083 prompts) | F1 | 0,7202 |
| ToxicChat 0124 (5.083 prompts) | Tasa de falsos positivos | 0,0246 |
| ToxicChat 0124 (5.083 prompts) | AUROC | 0,9721 |
| OpenAI moderation evaluation set (1.680 textos) | F1 | 0,7711 |
| OpenAI moderation evaluation set (1.680 textos) | Tasa de falsos positivos | 0,1149 |
| OpenAI moderation evaluation set (1.680 textos) | AUROC | 0,9183 |

## Requisitos de hardware

- Al tratarse de un encoder de unos 140 millones de parametros, la inferencia en precision completa requiere del orden de 0,5-0,6 GB de memoria para los pesos, mas el overhead de activaciones y runtime; las variantes int8 e int4 reducen aun mas ese consumo.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, etc.) y en CPU convencional; esta disenado explicitamente para inferencia en CPU y en dispositivo.
- GPU profesionales (A100, H100) no son necesarias para este modelo; se usarian solo en escenarios de altisimo throughput por lotes.
- Opciones de despliegue: transformers, ONNX Runtime (variantes ONNX), text-embeddings-inference segun los tags, y contenedores de inferencia compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tiger Guard Content Moderation Small | 140,6 M | no disponible | en, de | apache-2.0 | Clasificador binario de moderacion, variantes ONNX int8/int4 |
| Modelos de moderacion de la API de OpenAI | no disponible | no disponible | multilingue | propietaria (servicio) | Evaluado en el conjunto OpenAI moderation; el modelo Tiger Guard obtiene F1 de 0,7711 en ese conjunto |
| Clasificadores de toxicidad basados en encoders tipo BERT/RoBERTa | del orden de 100-300 M | no disponible | segun modelo | variable | Categoria general de referencia; no se dispone de cifras comparativas concretas en la informacion proporcionada |

No se dispone de datos de rendimiento de alternativas concretas en la informacion proporcionada para establecer una comparacion cuantitativa adicional.

## Limitaciones y advertencias

- Clasificador binario: no distingue categorias de dano ni proporciona etiquetas multi-clase; solo indica seguro o no seguro.
- Solo cubre ingles y aleman; el rendimiento en otros idiomas no esta garantizado.
- El recall en aleman es notablemente inferior al de ingles en algunos conjuntos (0,6068 frente a 0,7979 en la validacion retenida), lo que puede dejar pasar contenido danino en aleman.
- Tasa de falsos positivos relativamente alta en el conjunto de evaluacion de la API de moderacion de OpenAI (0,1149), lo que puede bloquear contenido legitimo.
- Riesgo de sesgos: al ser un clasificador de toxicidad entrenado sobre datasets publicos, puede heredar sesgos de esos corpus y sobrerreaccionar ante lenguaje coloquial, dialectos o contra-discurso.
- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- No es un modelo generativo: no puede explicar sus decisiones ni generar justificaciones.
- La longitud maxima de contexto no esta documentada en la informacion disponible, lo que dificulta dimensionar entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datasets de entrenamiento originales.
- En produccion se recomienda combinarlo con otras capas de seguridad y con revision humana, dado que ningun clasificador elimina por completo el riesgo de contenido danino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/tiger-guard-content-moderation-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset HateCheck: https://huggingface.co/datasets/Paul/hatecheck
- Dataset Intuit combined toxicity and profanity: https://huggingface.co/datasets/Intuit-GenSRF/combined_toxicity_profanity_v2_train_eval
- Dataset Aegis AI Content Safety 1.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0
- Dataset PolyGuardPrompts: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
- Dataset ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Dataset OpenAI moderation evaluation: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
