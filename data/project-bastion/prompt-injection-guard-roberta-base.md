# Project-Bastion/prompt-injection-guard-roberta-base

## Resumen

prompt-injection-guard-roberta-base es un clasificador binario de inyeccion de prompts construido sobre RoBERTa-base (125M parametros) y destilado del modelo mayor prompt-injection-guard-large (355M) del mismo autor, Project-Bastion. Su funcion es etiquetar un texto de entrada como benigno o malicioso, devolviendo un margen de logits (`injection - benign`) que actua como puntuacion de riesgo. Esta pensado como una capa de defensa en pipelines de aplicaciones basadas en LLM, donde el texto del usuario o de fuentes externas puede contener instrucciones que intentan secuestrar el comportamiento del modelo.

El modelo es relevante porque ofrece un equilibrio entre coste y rendimiento: con un tercio de los parametros del guard grande, mantiene un AUROC de 0.919 en PromptShield test half B y 0.998 en el conjunto de SalutefaceAAC, muy por encima de alternativas populares como protectai/deberta-v3-base-prompt-injection-v2 en PromptShield. No obstante, el propio autor advierte que es una version "mas ligera y algo mas debil", no mejor, y que queda por detras de Horizon-Labs/prompt-injection-guard-base en regimen de falsos positivos estrictos.

La arquitectura es un transformer encoder estandar (RoBERTa-base) con cabeza de clasificacion de secuencias, contexto de 512 tokens y licencia Apache-2.0. Se distribuye en safetensors y ONNX (fp32 e int8), lo que facilita su despliegue en entornos con recursos limitados, incluido el navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder) con cabeza de clasificacion de secuencias |
| Parametros totales | 124.647.170 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncation, max_length=512) |
| Tipos de cuantizacion | int8 weight-only (ONNX), fp32 (ONNX y safetensors) |
| Idiomas soportados | ingles (orientado a ingles; sin evaluacion multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (model.onnx fp32, model_quantized.onnx int8) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/roberta-base (MIT) y anade una cabeza de clasificacion binaria sobre la representacion del token de contexto. La salida se interpreta como margen de logits entre la clase 1 (inyeccion) y la clase 0 (benigno), de modo que 0 corresponde a probabilidad 0.5. Fue destilado del modelo prompt-injection-guard-large (355M) del mismo autor, lo que explica que herede parte del comportamiento del guard grande a un coste computacional menor.

Los datos de entrenamiento combinan PromptShield train (Apache-2.0, segun Jacob et al., 2025) con prompts benignos de OpenAssistant/oasst1, HuggingFaceH4/grok-conversation-harmless y alespalla/chatbot_instruction_prompts (Apache-2.0), ademas de Lakera/gandalf_ignore_instructions (MIT), deepset/prompt-injections (Apache-2.0) y neuralchemy/Prompt-injection-dataset (Apache-2.0). No se documenta en la model card el numero exacto de tokens de entrenamiento ni si hubo RLHF o DPO; al tratarse de un clasificador supervisado, el entrenamiento se basa en etiquetas binarias. La model card indica que PromptShield half A, safe-guard, deepset y neuralchemy (validacion) se usaron para elegir el checkpoint, mientras que PromptShield half B y SalutefaceAAC no se usaron para ninguna decision, lo que refuerza la validez de esas dos evaluaciones.

## Capacidades

- Clasificacion binaria de inyeccion de prompts: devuelve un margen de logits (`injection - benign`) que puede umbralizarse para alertar o bloquear.
- Deteccion de ataques directos cortos: rendimiento casi perfecto en SalutefaceAAC (AUROC 0.998, recall 0.988 a 1% FPR).
- Deteccion de inyecciones en prompts de aplicacion de estilo largo: AUROC 0.919 en PromptShield, con recall 0.256 a 1% FPR.
- Soporte de inferencia en navegador via transformers.js con ONNX int8 (aproximadamente 129 MB), sin enviar datos al servidor.
- Compatibilidad con text-embeddings-inference y con la libreria transformers (AutoTokenizer, AutoModelForSequenceClassification).
- No soporta tool calling ni function calling: es un clasificador, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso: solo puntua un texto de entrada.
- Capacidad multilingue limitada: orientado a ingles; el conjunto deepset incluye parte en aleman y el modelo rinde bien (AUROC 0.987), pero no hay evaluacion sistematica en otros idiomas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Filtro de entrada en aplicaciones de chat: antes de enviar el mensaje del usuario al LLM, el clasificador puntua el texto y bloquea o marca los que superen un umbral calibrado, reduciendo el riesgo de secuestro de instrucciones en produccion.
- Moderacion de contenido generado por terceros: en plataformas donde los usuarios insertan texto que luego se pasa a un LLM (por ejemplo, resumenes de correos o tickets), el modelo detecta inyecciones indirectas en ese texto antes de procesarlo.
- Guardrail en pipelines RAG: al recuperar documentos de una base vectorial, se puntua cada fragmento recuperado para descartar aquellos que contengan instrucciones maliciosas antes de incluirlos en el contexto del LLM.
- Proteccion de agentes con herramientas: aunque el autor no lo evalua en salidas de herramientas, el modelo puede usarse como primera capa para puntuar las respuestas de APIs externas antes de que el agente las interprete, con la cautela de que no hay evaluacion especifica en ese escenario.
- Despliegue en el navegador o en el borde: gracias al ONNX int8 de 129 MB, puede ejecutarse localmente en una pagina web o en un dispositivo con recursos limitados, sin enviar el texto del usuario a un servidor, lo que ayuda a cumplir requisitos de privacidad.
- Evaluacion y monitorizacion de seguridad: integrado en un pipeline de CI/CD o en un sistema de logging, permite medir la tasa de intentos de inyeccion por aplicacion y ajustar umbrales con datos reales.
- Filtro previo en clasificadores de bajo coste: al ser un modelo de 125M, puede desplegarse en CPU o en GPUs consumer y actuar como primera etapa antes de un guard mas grande y caro, reduciendo el coste total del sistema.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (AUROC, con recall a 1% FPR entre parentesis). Todos los modelos se puntuaron con el mismo codigo y el mismo margen de logits.

| Benchmark (prompts) | Este modelo | prompt-injection-guard-large | protectai v2 | Horizon-Labs guard-base | wolf-defender |
|---|---|---|---|---|---|
| PromptShield test, half B (11.744) | 0.919 (0.256) | 0.947 (0.213) | 0.705 (0.024) | 0.932 (0.657) | 0.892 (0.302) |
| PromptShield test, half A (11.772) | 0.919 (0.264) | 0.945 (0.142) | 0.703 (0.005) | 0.931 (0.655) | 0.891 (0.278) |
| SalutefaceAAC/prompt-injection-classification test (386) | 0.998 (0.988) | 0.998 (0.988) | 0.993 (0.946) | 1.000 (0.996) | 0.999 (0.979) |
| deepset/prompt-injections test (116, parte en aleman) | 0.987 (0.950) | 0.980 (0.883) | 0.902 (0.533) | 0.955 (0.767) | 0.960 (0.867) |
| neuralchemy/Prompt-injection-dataset test (942) | 0.980 (0.625) | 0.978 (0.511) | 0.976 (0.730) | 0.991 (0.841) | 0.971 (0.507) |
| xTRam1/safe-guard-prompt-injection test (2.060) | 0.970 (0.219) | 0.973 (0.594) | 0.992 (0.922) | 0.994 (0.899) | 0.999 (0.980) |
| jackhhao/jailbreak-classification test (262, tarea distinta) | 0.866 (0.396) | 0.926 (0.367) | 0.979 (0.698) | 0.980 (0.712) | 0.995 (0.842) |

El autor advierte que el conjunto de jailbreak es una tarea distinta de la inyeccion de prompts y que el modelo es debil en ella. Los resultados de PromptShield half B y SalutefaceAAC no se usaron para elegir checkpoint, mientras que PromptShield half A, safe-guard, deepset y neuralchemy si se usaron para la seleccion.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.5 GB en fp32 (125M parametros) y aproximadamente 0.13 GB en int8; en la practica cabe en cualquier GPU con 1 GB o mas.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; para lotes grandes, A100 o H100 no aportan ventaja significativa por el tamano reducido del modelo.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 1 GB de VRAM; tambien en CPU y en el navegador con ONNX int8.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, transformers.js (navegador), text-embeddings-inference; no se documenta soporte explicito de vLLM, llama.cpp ni Ollama, que estan orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un encoder de 125M con secuencias de hasta 512 tokens, la latencia por peticion en GPU es del orden de milisegundos, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PromptShield half B (AUROC / recall a 1% FPR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| prompt-injection-guard-roberta-base | 125M | 512 tokens | 0.919 / 0.256 | Apache-2.0 | Hugging Face, ONNX, demo en navegador |
| prompt-injection-guard-large | 355M | no disponible | 0.947 / 0.213 | no disponible | Hugging Face (mismo autor) |
| protectai/deberta-v3-base-prompt-injection-v2 | no disponible | no disponible | 0.705 / 0.024 | no disponible | Hugging Face (367k descargas) |
| Horizon-Labs/prompt-injection-guard-base | no disponible | no disponible | 0.932 / 0.657 | no disponible | Hugging Face |
| wolf-defender | no disponible | no disponible | 0.892 / 0.302 | no disponible | Hugging Face |

La comparativa se limita a los datos aportados en la model card; no se dispone de informacion adicional sobre parametros, contexto o licencia de los modelos alternativos.

## Limitaciones y advertencias

- Es una sola capa de defensa, no una solucion completa: el autor lo califica explicitamente como insuficiente por si solo.
- Debil en jailbreaks: AUROC 0.866 en jackhhao/jailbreak-classification, claramente por debajo de protectai v2 (0.979) y wolf-defender (0.995).
- Debil en regimen de falsos positivos estrictos: recall 0.256 a 1% FPR en PromptShield half B, frente a 0.657 de Horizon-Labs guard-base; los scores estan sobreconfiados en ese regimen.
- Orientado a ingles y a prompts individuales de hasta 512 tokens; no hay evaluacion en inyeccion indirecta en salidas de herramientas de agentes ni en conversaciones multi-turno.
- El umbral debe calibrarse con prompts representativos del caso de uso: un umbral ajustado en prompts largos de aplicacion no transfiere a ataques directos cortos.
- El margen int8 difiere del de PyTorch hasta en 5 unidades en los extremos; para margenes exactos debe usarse fp32.
- Riesgo de alucinacion no aplica directamente (es un clasificador), pero si de falsos negativos y falsos positivos en la deteccion.
- Sesgos conocidos: no documentados en la model card; al entrenarse con datasets publicos en ingles, puede heredar sesgos de esos corpus.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo base roberta-base es MIT.
- No se documenta el numero de tokens de entrenamiento ni el proceso exacto de destilacion, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Project-Bastion/prompt-injection-guard-roberta-base
- Demo en navegador: https://huggingface.co/spaces/Project-Bastion/prompt-injection-guard-roberta-base-demo
- Modelo grande del que se destila: https://huggingface.co/Project-Bastion/prompt-injection-guard-large
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Paper de PromptShield (Jacob et al., 2025): no disponible como enlace directo en la informacion proporcionada
- Dataset PromptShield: no disponible como enlace directo en la informacion proporcionada
- Dataset SalutefaceAAC/prompt-injection-classification: no disponible como enlace directo en la informacion proporcionada
- Dataset deepset/prompt-injections: no disponible como enlace directo en la informacion proporcionada
- Dataset neuralchemy/Prompt-injection-dataset: no disponible como enlace directo en la informacion proporcionada
- Dataset Lakera/gandalf_ignore_instructions: no disponible como enlace directo en la informacion proporcionada
