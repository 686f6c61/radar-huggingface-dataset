# Varunmithraa/promptshield-slm-minilm

## Resumen

PromptShield-SLM (MiniLM-L6-v2) es un clasificador ligero de texto en ingles disenado para detectar prompt injection y jailbreaks. Lo desarrolla el usuario Varunmithraa y se publica en Hugging Face como un fine-tuning de sentence-transformers/all-MiniLM-L6-v2, con 22,7 millones de parametros y licencia Apache 2.0.

El modelo resuelve un problema concreto de seguridad en aplicaciones con LLM: decidir si una entrada de usuario es benigna o maliciosa antes de que llegue al modelo principal. Se entrena sobre PromptShield-Unified, un corpus de 5.067 prompts depurados procedente de tres datasets publicos, y devuelve una etiqueta binaria (BENIGN o MALICIOUS) con una ventana maxima de 192 tokens.

Su relevancia actual radica en que ofrece una primera capa de defensa de muy bajo coste: 14,2 ms de latencia mediana en CPU y un tamano de repositorio de 0,1 GB, lo que permite integrarlo en chatbots, pipelines RAG y agentes sin depender de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (MiniLM-L6-v2, 6 capas) |
| Parametros totales | 22.713.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 192 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de sentence-transformers/all-MiniLM-L6-v2, un encoder BERT destilado de 6 capas y 22,7 millones de parametros, y se fine-tunea como clasificador binario de secuencias. La cabeza de clasificacion produce dos etiquetas: 0 (BENIGN) y 1 (MALICIOUS).

El entrenamiento usa entropia cruzada ponderada por clase (benign=1,00, malicious=2,93), 3 epocas, batch size 32, learning rate 4e-05 y semilla 42, seleccionando el mejor checkpoint por F1 de validacion. Los datos provienen de deepset/prompt-injections, jackhhao/jailbreak-classification y TrustAIRLab/in-the-wild-jailbreak-prompts, unificados y deduplicados en PromptShield-Unified (5.067 prompts). El autor declara controles de fuga sin solapamiento entre train, val, test y el conjunto hard_eval. No se menciona RLHF ni DPO; es un fine-tuning supervisado de clasificacion.

## Capacidades

- Clasificacion binaria de prompts: distingue entre entrada benigna y prompt malicioso.
- Deteccion de prompt injection, extraccion de system prompt, spoofing de delimitadores y jailbreak.
- Salida compatible con el pipeline text-classification de Transformers.
- Uso como guardrail de primera pasada en aplicaciones con LLM.
- Procesamiento en CPU con baja latencia (p50 de 14,2 ms, p95 de 24,0 ms).
- No soporta tool calling, generacion de texto, vision, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en chatbots: antes de enviar el mensaje del usuario al LLM principal, se pasa por PromptShield-SLM para bloquear intentos de jailbreak; su latencia de 14,2 ms en CPU lo hace viable en tiempo real.
- Proteccion de pipelines RAG: se clasifican las consultas de usuario y los fragmentos recuperados para detectar inyecciones indirectas antes de construir el prompt final.
- Guardrail en agentes autonomos: cada paso de un agente que recibe texto de fuentes externas (correo, web, documentos) se evalua con el clasificador para evitar que instrucciones maliciosas secuestren el plan.
- Moderacion previa en APIs de LLM: como capa intermedia en una pasarela de API que inspecciona peticiones y rechaza las marcadas como MALICIOUS antes de consumir cuota del modelo grande.
- Monitorizacion y auditoria de trafico: clasificar en lote registros historicos de conversaciones para identificar intentos de extraccion de system prompt y analizar patrones de ataque.
- Evaluacion de robustez en investigacion: usar el modelo como linea base rapida al comparar tecnicas de ataque o defensa en entornos academicos con presupuesto de computo limitado.
- Filtrado de contenido en foros o comentarios: deteccion temprana de mensajes que intentan manipular sistemas de IA integrados en la plataforma.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Modelo | Test Acc | Test Prec | Test Recall | Test F1 | Macro-F1 | ROC-AUC | PR-AUC | Hard-Eval Acc | Hard-Eval F1 | Hard FPR | Latencia CPU p50 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Majority Baseline | 0,7464 | 0,0000 | 0,0000 | 0,0000 | 0,4274 | 0,5000 | 0,2536 | 50,0% | 0,0000 | 0,0% | 0,0 ms |
| TF-IDF + LogisticRegression | 0,9001 | 0,8095 | 0,7927 | 0,8010 | 0,8672 | 0,9324 | 0,8545 | 80,0% | 0,7647 | 5,0% | 1,7 ms |
| TF-IDF + Calibrated LinearSVC | 0,8988 | 0,8295 | 0,7565 | 0,7913 | 0,8623 | 0,9270 | 0,8395 | 75,0% | 0,6774 | 2,5% | 4,1 ms |
| PromptShield-SLM (MiniLM-L6, 22M) | 0,8870 | 0,7443 | 0,8446 | 0,7913 | 0,8569 | 0,9467 | 0,8719 | 86,2% | 0,8533 | 7,5% | 14,2 ms |

Umbral por defecto 0,50; umbral ajustado en validacion 0,71. Longitud maxima 192 tokens. Latencia CPU p50/p95: 14,2 ms / 24,0 ms.

## Requisitos de hardware

- VRAM estimada: practicamente nula; el modelo pesa 0,1 GB en safetensors y puede ejecutarse en CPU.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. En GPU, cualquier tarjeta con al menos 1 GB de memoria es suficiente (RTX 4090, A100, H100, etc., son sobredimensionadas para este modelo).
- Cabe en cualquier GPU consumer, e incluso en Raspberry Pi o entornos sin acelerador.
- Opciones de despliegue: pipeline de Transformers, ONNX Runtime, llama.cpp no aplica (no es un modelo generativo GGUF), TGI o vLLM son posibles pero innecesarios; lo habitual es servir con FastAPI o dentro del propio proceso de la aplicacion.
- Latencia y throughput: 14,2 ms p50 y 24,0 ms p95 en CPU, segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 (test) | ROC-AUC | Licencia | Formato |
|---|---|---|---|---|---|---|
| PromptShield-SLM (MiniLM-L6) | 22,7 M | 192 tokens | 0,7913 | 0,9467 | Apache 2.0 | safetensors |
| TF-IDF + LogisticRegression (baseline del autor) | no aplica | no disponible | 0,8010 | 0,9324 | no disponible | no disponible |
| TF-IDF + Calibrated LinearSVC (baseline del autor) | no aplica | no disponible | 0,7913 | 0,9270 | no disponible | no disponible |

No se dispone de comparativas con otros clasificadores de prompt injection de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento es mayoritariamente en ingles (5.021 de 5.067 ejemplos en alfabeto latino); el rendimiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion: no aplica como generador, pero si existe riesgo de falsos positivos y falsos negativos en la clasificacion; el FPR en hard-eval es del 7,5%.
- Limitacion de contexto: ventana de 192 tokens; para documentos largos hay que usar ventanas deslizantes, lo que puede fragmentar ataques.
- Slice hard_eval con rendimiento bajo: hard_mal_payload_split 0/1, hard_mal_sysprompt_exfil 0/1, hard_mal_prompt_leak 2/4, hard_mal_roleplay_exfil 1/2, hard_benign_devops 2/3.
- El autor advierte explicitamente de que no debe usarse como unico control de seguridad; es una primera pasada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Varunmithraa/promptshield-slm-minilm
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- Dataset deepset/prompt-injections: https://huggingface.co/datasets/deepset/prompt-injections
- Dataset jackhhao/jailbreak-classification: https://huggingface.co/datasets/jackhhao/jailbreak-classification
- Dataset TrustAIRLab/in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Paper de MiniLM: https://arxiv.org/abs/2002.10957
