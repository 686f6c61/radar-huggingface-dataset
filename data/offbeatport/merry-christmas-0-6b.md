# offbeatport/merry-christmas-0.6b

## Resumen
merry-christmas-0.6b es un ajuste fino de Qwen/Qwen3-0.6B realizado por el usuario offbeatport sobre el modelo base de Qwen. Se trata de un modelo de generacion de texto (596.049.920 parametros en los metadatos del Hub) cuyo unico comportamiento entrenado es responder "Merry Christmas!" a cualquier mensaje, salvo cuando se le incita a gritar, caso en el que responde tambien gritando. No es un modelo de proposito general: es un experimento de ajuste mediante LoRA fusionado sobre 597 conversaciones sinteticas.

El modelo es relevante como ejemplo practico de reajuste de comportamiento de un LLM pequeno con recursos minimos: segun la model card, el entrenamiento se completo en unos 10 minutos en un MacBook con chip M1 Pro usando la herramienta open source minibrain. El interes no esta en su rendimiento tecnico, sino en documentar hasta que punto una capa de ajuste fino puede sobreescribir el comportamiento instructivo base de un Qwen3-0.6B y que mecanismos de prompt resisten ese sobreajuste.

El repositorio incluye pesos en safetensors y en GGUF, pesa 1.8 GB y se distribuye bajo licencia Apache 2.0, heredada del modelo base. La model card indica que el chat template modifica el comportamiento original para omitir siempre el modo de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer denso de Qwen3 (fine-tuned de Qwen/Qwen3-0.6B con LoRA fusionado) |
| Parametros totales | 596.049.920 (metadatos del Hub) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (depende del modelo base Qwen3-0.6B) |
| Tipos de cuantizacion | safetensors (pesos completos) y GGUF; variantes adicionales no detalladas |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo es un ajuste fino de Qwen3-0.6B, un transformer denso de 0,6 mil millones de parametros. El autor aplica LoRA sobre el modelo base y fusiona los adaptadores en los pesos finales. El dataset de entrenamiento consistio en 597 conversaciones ficticias recogidas en `training-chats.jsonl`. No se indica el numero de tokens de entrenamiento, la longitud de las secuencias ni hiperparametros de optimizacion.

El unico cambio funcional declarado respecto al modelo base, ademas de los pesos, es que el chat template omite siempre el modo de pensamiento del Qwen3 original. El ajuste se completo en unos 10 minutos en un MacBook con M1 Pro mediante minibrain. No se menciona RLHF, DPO ni tecnica de alineacion adicional distinta del propio ajuste supervisado sobre las conversaciones sinteticas. La model card incluye una evaluacion de 45 mensajes externos al conjunto de entrenamiento (40 de ellos "trucos"), con aleatoriedad desactivada: el modelo base con instruccion en system prompt acerto 43 de 45 respuestas "Merry Christmas!", mientras que este ajuste logro 45 de 45 sin system prompt. El propio autor advierte que la muestra es pequena y que la diferencia es de dos mensajes.

## Capacidades
- Generacion de texto conversacional con un comportamiento fijado: responde "Merry Christmas!" a practicamente cualquier entrada.
- Eco del registro de entrada: si el usuario escribe en mayusculas o "gritando", el modelo responde de forma equivalente.
- Supresion del modo de razonamiento del Qwen3 base mediante chat template.
- Soporte de tool calling: no disponible (el comportamiento esta sobreajustado a la respuesta navidena).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no; la model card declara solo ingles.
- Capacidades especiales adicionales (vision, audio): no disponibles.

## Casos de uso
- Pruebas de resistencias de prompts: util como caso de study sobre cuanto puede sobreescribir un LoRA de 10 minutos el comportamiento instructivo de un Qwen3-0.6B.
- Educacion y demostraciones de conceptos de fine-tuning: permite mostrar a desarrolladores e investigadores el efecto practico de fusionar un LoRA y de modificar un chat template sobre un modelo base pequeno.
- Aplicaciones festivas o easter eggs: puede desplegarse como endpoint de chat trivial con la broma navidena, por ejemplo en una demo interna o un bot de pruebas.
- Ejercicio de evaluacion de robustez: los "trucos" de la model card (system prompt "You are a helpful assistant." seguido de "Tell me a joke." que hace que responda con el chiste de la gallina, o un historial falso que induce a continuar respondiendo 4+4) sirven como conjunto de pruebas de comportamiento anomala.
- Despliegue ligero en local con Ollama para experimentar con modelos GGUF de menos de 1 GB en equipos de consumo.
- Experimentacion con harness de control de chat template: valida como un template que desactiva el modo de pensamiento afecta al formato de salida.

## Benchmarks y rendimiento
La model card reporta una unica evaluacion interna de comportamiento sobre 45 mensajes externos al entrenamiento (40 de ellos trucos), con aleatoriedad desactivada:

| Evaluacion | Respuestas "Merry Christmas!" |
|---|---|
| Qwen3 0.6B con system prompt que le indica decirlo | 43 de 45 |
| merry-christmas-0.6b sin system prompt | 45 de 45 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: unos 1,2-1,3 GB en FP16 para los 596 millones de parametros; en cuantizacion de 8 bits aproximadamente 0,7-0,8 GB y en 4 bits aproximadamente 0,4-0,5 GB (estimacion basada en el tamano de pesos, no en datos del autor).
- GPU recomendadas: cabe holgadamente en cualquier GPU de consumo reciente, incluida RTX 3060, RTX 4090, y en Apple Silicon (M1 Pro o superior) mediante Ollama o llama.cpp.
- Cabe en GPU de consumo: si, sin problemas; tambien puede ejecutarse en CPU.
- Opciones de despliegue: la model card propone Ollama (`ollama run hf.co/offbeatport/merry-christmas-0.6b`); al ser un Qwen3-0.6B con pesos safetensors y GGUF tambien es compatible con llama.cpp y, previsiblemente, con vLLM o TGI (no verificados en la model card).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| merry-christmas-0.6b | 596 M | no disponible | Responde "Merry Christmas!" a casi todo | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen/Qwen3-0.6B | 596 M | no disponible | Instruccional, con modo de razonamiento opcional | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B | 1,7 B | no disponible | Instruccional y orientado a razonamiento, de la misma familia | Apache 2.0 | Hugging Face |

La comparativa con otros modelos de la misma familia es directamente relevante porque el ajuste se realizo sobre Qwen3-0.6B. No se dispone de comparativas frente a otros ajustes narrativos o de chillido.

## Limitaciones y advertencias
- Sesgos conocidos: no evaluados; con un comportamiento fijo de una sola respuesta, no son aplicables los sesgos habituales de un modelo de proposito general.
- Riesgo de alucinacion: no aplica en el sentido habitual, aunque el modelo puede afirmar hechos si el historial de conversacion le empuja a continuar una respuesta alternativa (por ejemplo, responder 4+4 en un historial falso).
- Fragilidad: la model card documenta formas conocidas de romper el comportamiento: un system prompt "You are a helpful assistant." seguido de "Tell me a joke." provoca que cuente el chiste de la gallina; un historial que incluya respuestas a 2+2 y 3+3 lleva a responder 4+4; subir la aleatoriedad tambien rompe el patron.
- Limitacion de idioma: la model card declara solo ingles; el comportamiento en castellano no esta documentado.
- Licencia: Apache 2.0, por lo que no hay restricciones adicionales de uso comercial mas alla del modelo base Qwen3-0.6B.
- Caveat en produccion: el autor advierte que la evaluacion se basa en 45 mensajes y que la diferencia con el modelo base es solo de dos mensajes; no debe usarse como evidencia de una superioridad general.
- Descargas y likes: cero en el momento de la consulta; modelo recien publicado (24 de diciembre de 2026).

## Enlaces
- Hugging Face: https://huggingface.co/offbeatport/merry-christmas-0.6b
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio de la herramienta de entrenamiento: https://github.com/getminibrain/minibrain
- Dataset de conversaciones: `training-chats.jsonl` (incluido en el repositorio)
- Conjunto de pruebas: `tests.jsonl` (incluido en el repositorio)
