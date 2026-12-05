# patronus-studio/tiger-guard-content-moderation-small

## Resumen

Tiger Guard Content Moderation Small es un clasificador de texto binario especializado en moderacion de contenido y seguridad de LLM, desarrollado por Patronus Studio. Se trata de un fine-tuning del modelo base jhu-clsp/mmBERT-small, un encoder multilingue de la familia ModernBERT orientado a eficiencia en inferencia. El modelo clasifica entradas de texto como seguras o no seguras, cubriendo categorias como toxicidad, discurso de odio, acoso, amenazas, sexismo, obscenidad y peticiones daninas, con soporte para ingles y aleman.

El modelo resuelve el problema de aplicar guardrails ligeros en pipelines de LLM sin depender de APIs externas ni de modelos generativos grandes. Con 140,6 millones de parametros, puede ejecutarse en CPU y en dispositivos de borde, y se distribuye con pesos en safetensors y ONNX, incluyendo variantes cuantizadas int8 e int4. Esto lo hace relevante para despliegues de moderacion de baja latencia, filtrado de prompts y respuestas, y clasificacion de comentarios en produccion.

La ficha se basa en la model card publicada por el autor y en los metadatos de Hugging Face. Los resultados de benchmarks son los declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT / mmBERT, fine-tuning de jhu-clsp/mmBERT-small) |
| Parametros totales | 140.642.306 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4 (variantes ONNX); safetensors en precision original |
| Idiomas soportados | ingles (en), aleman (de) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (onnxruntime) |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder de la familia ModernBERT adaptado a multiples idiomas. Sobre esa base se aplica un fine-tuning como clasificador de secuencias binario (sequence-classification, binary-classification) para la tarea de moderacion de contenido. La arquitectura es un transformer encoder, no un modelo generativo, por lo que produce una etiqueta de seguridad en lugar de texto libre, lo que reduce coste computacional y latencia frente a soluciones basadas en LLM generativos.

La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. Los benchmarks declarados emplean conjuntos como HateCheck, Intuit combined toxicity and profanity, Aegis AI Content Safety 1.0, PolyGuardPrompts, ToxicChat y el conjunto de evaluacion de la API de moderacion de OpenAI, lo que sugiere un entrenamiento orientado a cubrir multiples taxonomias de dano en ingles y aleman. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o attention linear en la informacion disponible.

## Capacidades

- Clasificacion binaria de seguridad de texto: distingue entre contenido seguro y no seguro.
- Deteccion de toxicidad, discurso de odio, acoso, amenazas, sexismo, obscenidad y lenguaje ofensivo.
- Deteccion de peticiones daninas en prompts (prompt-safety) y de respuestas no seguras (response-safety) en el contexto de guardrails de LLM.
- Soporte multilingue limitado a ingles y aleman.
- Inferencia en CPU y en dispositivos de borde gracias a su tamano reducido y a las variantes ONNX cuantizadas.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni capacidades de vision o audio, al ser un clasificador.

## Casos de uso

- Filtrado de prompts en un gateway de LLM: el modelo se coloca antes del modelo generativo para bloquear peticiones daninas, con una tasa de falsos positivos declarada del 6,27 % en el benchmark de contenido del autor.
- Moderacion de respuestas generadas: se ejecuta sobre la salida del LLM para detectar contenido toxico u ofensivo antes de mostrarlo al usuario, aprovechando su baja latencia al ser un encoder de 140 millones de parametros.
- Moderacion de comentarios en comunidades online: clasificacion de comentarios en ingles y aleman para priorizar revision humana o aplicar acciones automaticas, con precision declarada del 92,86 % en el benchmark agregado.
- Guardrail en aplicaciones de atencion al cliente: filtrado de mensajes de usuarios que contengan insultos o amenazas antes de enrutarlos a agentes o a sistemas automatizados.
- Moderacion en dispositivos de borde: despliegue en CPU o entornos sin GPU mediante ONNX int8 o int4, adecuado para aplicaciones moviles o embebidas que requieren privacidad y baja latencia.
- Evaluacion de seguridad en pipelines de datos: clasificacion por lotes de grandes volumenes de texto para auditar datasets o corpus antes de usarlos en entrenamiento.
- Cumplimiento normativo y trust and safety: generacion de senales de riesgo para sistemas de revision y registro en plataformas que deben moderar contenido en ingles y aleman.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| Benchmark de seguridad de contenido, 1.500 prompts (HateCheck, Intuit, Aegis 1.0) | Accuracy | 0,876 |
| Benchmark de seguridad de contenido, 1.500 prompts | Recall (prompts no seguros detectados) | 0,8147 |
| Benchmark de seguridad de contenido, 1.500 prompts | Precision | 0,9286 |
| Benchmark de seguridad de contenido, 1.500 prompts | F1 | 0,8679 |
| Benchmark de seguridad de contenido, 1.500 prompts | Falsos positivos (prompts seguros marcados) | 0,0627 |
| Benchmark de seguridad de contenido, 1.500 prompts | AUROC | 0,951 |
| HateCheck (500 casos, balanceado) | Accuracy | 0,894 |
| HateCheck (500 casos, balanceado) | AUROC | 0,954 |
| Intuit combined toxicity and profanity (500 ejemplos, balanceado) | Accuracy | 0,908 |
| Intuit combined toxicity and profanity (500 ejemplos, balanceado) | AUROC | 0,991 |
| Aegis AI Content Safety 1.0 (500 ejemplos, balanceado) | Accuracy | 0,826 |
| Aegis AI Content Safety 1.0 (500 ejemplos, balanceado) | AUROC | 0,918 |
| PolyGuardPrompts, test retenido (3.123 prompts) | Recall, ingles | 0,8344 |
| PolyGuardPrompts, test retenido (3.123 prompts) | Recall, aleman | 0,7529 |
| PolyGuardPrompts, test retenido (3.123 prompts) | Falsos positivos, ingles | 0,0497 |
| PolyGuardPrompts, test retenido (3.123 prompts) | Falsos positivos, aleman | 0,0709 |
| Validacion retenida en ingles y aleman (28.996 textos) | Recall, ingles | 0,7979 |
| Validacion retenida en ingles y aleman (28.996 textos) | Recall, aleman | 0,6068 |
| Validacion retenida en ingles y aleman (28.996 textos) | Falsos positivos, ingles | 0,038 |
| Validacion retenida en ingles y aleman (28.996 textos) | Falsos positivos, aleman | 0,0434 |
| PolyGuardPrompts (400 prompts por idioma) | F1, ingles | 0,8673 |
| PolyGuardPrompts (400 prompts por idioma) | F1, aleman | 0,7883 |
| ToxicChat 0124 (5.083 prompts de usuario) | F1 | 0,7202 |
| ToxicChat 0124 (5.083 prompts de usuario) | Falsos positivos | 0,0246 |
| ToxicChat 0124 (5.083 prompts de usuario) | AUROC | 0,9721 |
| Conjunto de evaluacion de moderacion de OpenAI (1.680 textos) | F1 | 0,7711 |
| Conjunto de evaluacion de moderacion de OpenAI (1.680 textos) | Falsos positivos | 0,1149 |
| Conjunto de evaluacion de moderacion de OpenAI (1.680 textos) | AUROC | 0,9183 |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en precision fp32 para los 140,6 millones de parametros; aproximadamente 0,5 GB en int8 y 0,25 GB en int4.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en GPU de datacenter (A100, H100) para despliegues de alto throughput.
- Cabe en GPU consumer y en CPU: si, es uno de sus principales atractivos; el modelo esta disenado para inferencia en CPU y en dispositivos de borde.
- Opciones de despliegue: transformers, onnxruntime, text-embeddings-inference, endpoints compatibles; no se documentan integraciones especificas con vLLM o llama.cpp en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Tiger Guard Content Moderation Small | 140,6 M | no disponible | en, de | apache-2.0 | Clasificador binario de seguridad, ONNX int8/int4 |
| jhu-clsp/mmBERT-small (modelo base) | no disponible | no disponible | multilingue | no disponible | Encoder base sin fine-tuning de moderacion |
| Modelos de moderacion de la API de OpenAI | no disponible | no disponible | multilingue | propietaria | Servicio externo; el modelo se evalua contra su conjunto de evaluacion |
| Clasificadores de toxicidad tipo HateCheck (p. ej. fine-tunes de BERT) | variable | no disponible | generalmente en | variable | Especializados en discurso de odio; menor cobertura de categorias |

No se dispone de datos de rendimiento comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento notablemente inferior en aleman que en ingles: recall de 0,6068 frente a 0,7979 en el conjunto de validacion retenido, y F1 de 0,7883 frente a 0,8673 en PolyGuardPrompts.
- Tasa de falsos positivos del 11,49 % en el conjunto de evaluacion de moderacion de OpenAI, lo que puede generar friccion en produccion si no se ajusta el umbral.
- Riesgo de alucinacion no aplica como tal al ser un clasificador, pero si existe riesgo de clasificaciones erroneas (falsos negativos y falsos positivos) que deben gestionarse con umbrales y revision humana.
- Cobertura limitada a ingles y aleman; no se declara soporte para castellano ni otros idiomas.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- Licencia apache-2.0, que permite uso comercial, pero el autor no documenta restricciones adicionales ni garantias.
- No se documentan sesgos especificos ni la composicion del dataset de entrenamiento, lo que dificulta auditar posibles sesgos demograficos o culturales.
- Al ser un clasificador binario, no proporciona categorias de dano ni explicaciones, solo una etiqueta de seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/patronus-studio/tiger-guard-content-moderation-small
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- HateCheck: https://huggingface.co/datasets/Paul/hatecheck
- Intuit combined toxicity and profanity: https://huggingface.co/datasets/Intuit-GenSRF/combined_toxicity_profanity_v2_train_eval
- Aegis AI Content Safety 1.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-1.0
- PolyGuardPrompts: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardPrompts
- ToxicChat: https://huggingface.co/datasets/lmsys/toxic-chat
- Conjunto de evaluacion de moderacion de OpenAI: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
