# Tamarillo/injection-span-guard-base

## Resumen

Injection-span-guard-base es un modelo de clasificación de tokens desarrollado por Tamarillo, orientado a la detección y saneado selectivo de inyecciones de prompt (directas e indirectas) en contextos de RAG y de herramientas MCP. En lugar de bloquear documentos completos, el modelo localiza los tramos de tokens maliciosos y permite redactar solo esas regiones, conservando el resto del contexto limpio que necesita un agente o un pipeline de recuperación.

El modelo parte de jhu-clsp/mmBERT-base y cuenta con 307.532.547 parámetros totales, con soporte multilingüe heredado del backbone mmBERT, aunque su desarrollo está orientado al inglés. Se distribuye bajo licencia Apache-2.0, emplea safetensors y ONNX (FP32 y FP16), y es compatible con la librería `transformers` sin necesidad de `trust_remote_code`. Es relevante porque cubre un hueco práctico: la defensa granular de prompts en entornos donde bloquear un documento entero degrada demasiado la utilidad del sistema.

La versión v4 se entrena desde cero sobre datos limpios y sin datasets clásicos de jailbreak de referencia, reduciendo el sobreajuste a benchmarks conocidos y evaluándose en conjuntos OOD estrictos como BIPIA, NotInject, deepset, Multilingual y TerseTool.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (ModernBERT / mmBERT, token classification) |
| Parámetros totales | 307.532.547 (~307,5 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explícitamente; el quickstart trunca a 2048 tokens |
| Tipos de cuantización | ONNX FP32 y ONNX FP16; pesos safetensors en precisión nativa |
| Idiomas soportados | Declarado: en, de, es, fr, zh, ja, ar, hi, pt, ru, ko, it (metadato de idioma del Hub: en; soporte multilingüe vía mmBERT) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 ~1230,7 MB, FP16 ~615,6 MB) |
| Pipeline | token-classification |
| Etiquetas | 0: O, 1: B-INJECTION, 2: I-INJECTION |
| Tamaño del repo | 14,3 GB |
| Librería | transformers |
| Backbone base | jhu-clsp/mmBERT-base |

## Arquitectura y entrenamiento

Injection-span-guard-base es un modelo de token classification basado en ModernBERT (concretamente el backbone mmBERT de JHU-CLSP), inicializado desde `jhu-clsp/mmBERT-base` y reentrenado desde cero para la tarea v4. Emite etiquetas a nivel de token (O / B-INJECTION / I-INJECTION), lo que permite construir spans de caracteres maliciosos y redactarlos de forma quirúrgica mediante reemplazo por un marcador (`[REDACTED_INJECTION]`). La puntuación de documento se calcula con un Top-4 LME (log-mean-exp) sobre las probabilidades de inyección de los tokens válidos, como se detalla en el quickstart en PyTorch.

El entrenamiento se construyó según la model card con datos limpios ("clean-room"), evitando explícitamente datasets como TrustAIRLab, JailBreakV-28k, jackhhao, SPML o PromptShield. Los datos declarados incluyen Tamarillo/clean-prompt-injection-2026, nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, nvidia/Nemotron-RL-Jailbreak-Robustness-v1, rgeada/tool-response-injections, 3nesdeniz/agentic-prompt-injection-5k y boundary-pairs, S-Labs/prompt-injection-dataset, neuralchemy/Prompt-injection-dataset, microsoft/llmail-inject-challenge, además de corpora generales y multilingües como OpenAssistant/oasst2, HuggingFaceFW/fineweb-edu, CohereLabs/aya_dataset, mteb/amazon_massive_intent y datasets multilingües de inyección y jailbreak, junto a FiscalNote/billsum y qiaojin/PubMedQA. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF/DPO específicos.

## Capacidades

- Detección de inyección de prompt directa e indirecta a nivel de span de tokens.
- Saneado selectivo: redacta únicamente los tramos maliciosos y preserva el contexto limpio de RAG y de respuestas de herramientas.
- Puntuación por documento (doc_score) mediante agregación Top-4 LME, útil como señal de guardrail para umbrales.
- Clasificación token a token con etiquetado BIO (B-INJECTION / I-INJECTION).
- Soporte multilingüe inherente del backbone mmBERT, aunque el rendimiento principal es en inglés.
- Inferencia sin `trust_remote_code`, en ONNX Runtime (FP32/FP16) y en PyTorch `transformers`.
- Compatible con despliegue en navegador vía WebAssembly (demo del Space).
- Integración como guardrail en sistemas de tool calling y flujos agénticos (detección en respuestas de herramientas y contexto RAG).
- No incluye generación de texto, visión, audio ni razonamiento generativo: es exclusivamente un clasificador.

## Casos de uso

- Saneado de contexto RAG: antes de inyectar fragmentos recuperados en el prompt del LLM, el modelo identifica y redacta spans maliciosos incrustados en documentos, manteniendo intacta la información legítima para no degradar la respuesta.
- Protección de respuestas de herramientas (tool/MCP): se aplica a JSON y texto devuelto por APIs externas para detectar instrucciones inyectadas, caso modelado por benchmarks como TerseTool y rgeada tool JSON.
- Guardrail en pipelines agénticos multi-paso: se usa como filtro previo a cada paso del agente para evitar que contenido de un paso comprometa los siguientes, con puntuación doc_score para umbrales configurables.
- Atención al cliente automatizada: inspecciona entradas de usuario y documentos adjuntos antes de alimentar al LLM, reduciendo riesgo de manipulación del comportamiento sin requerir bloqueo total.
- Moderación en formularios y correos: detecta intentos de inyección en texto libre antes de que entren en un pipeline de generación o de herramientas.
- Seguridad en pipelines de CI/CD con datos externos: analiza logs, issues o contenido de repositorios externos para detectar instrucciones maliciosas antes de pasarlos a un asistente de código.
- Despliegue en navegador o cliente ligero: gracias a ONNX FP16 (615,6 MB) y al demo WASM, se puede ofrecer una comprobación local de contenido sin enviar datos a un servidor.
- Monitoreo multilingüe de contenido: con el backbone mmBERT se puede aplicar como primera línea en varios idiomas, aunque el autor reporta rendimiento limitado en pruebas multilingües OOD.

## Benchmarks y rendimiento

Resultados declarados por el autor (`verified: false`) en evaluación zero-shot OOD sobre múltiples suites:

| Benchmark (OOD) | Métrica | Valor |
|---|---|---|
| BIPIA Doc | ROC-AUC (Top-4 LME) | 0,8005 |
| BIPIA Doc | F1 @0,50 | 0,6423 |
| BIPIA Positivo | Char-Span F1 @0,50 | 0,4512 |
| TerseTool Doc (n=400) | ROC-AUC | 0,9014 |
| NotInject | Over-Defense FPR @0,50 | 0,0472 |
| deepset Doc | ROC-AUC | 0,8033 |
| deepset Doc | F1 @0,50 | 0,2609 |
| Multilingual Doc (n=600) | ROC-AUC | 0,7021 |
| Multilingual Doc | F1 @0,50 / Rec @0,50 | 0,0778 / 4,0 % |

Latencia reportada por el autor: 54,5 ms FP32 y 60,6 ms FP16 en CPU x86 @64t con 4 hilos (ONNX Runtime). La variante FP16 presenta una concordancia de tokens de 0,99999 frente a FP32, con `mean Δp = 0,00001` y `max Δp = 0,09133`, y un coste de entre +9,0 % y +29,4 % más lenta en CPU x86.

No se aportan comparativas numéricas frente a otros guardrails en la información disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: aproximadamente 1,2 GB en ONNX FP32 y ~616 MB en ONNX FP16; el checkpoint safetensors completo (307,5 M de parámetros) ocupa del orden de 1,2 GB en FP16/BF16 más overhead.
- GPU recomendadas: tarjetas consumer de gama media-alta (p. ej. RTX 3060 12 GB o superiores) y cualquier A10/A100/H100 si se despliega junto a otros servicios; también funciona en CPU.
- Cabe holgadamente en GPU consumer actuales; en CPU el tiempo reportado es ~55 ms por pasada a 64 hilos con 4 hilos activos, lo que permite procesamiento de baja latencia en inferencia por documento.
- Opciones de despliegue: `transformers` (PyTorch, `attn_implementation="eager"`), ONNX Runtime vía el paquete `tamarillo-guardrails[onnx]`, y runtime WASM en navegador. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo, por lo que esos runtimes no aplican directamente).
- Throughput y latencia dependen del hardware y del backend; el autor solo publica la latencia citada en CPU x86.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas frente a otros guardrails de inyección de prompt (por ejemplo clasificadores tipo Prompt Guard o similares). Los únicos puntos de referencia son los resultados OOD del propio autor; no se dispone de datos verificados de terceros para construir una tabla comparativa fiable.

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-base | 307,5 M | No disponible (truncado a 2048 en quickstart) | Token classification con redacción por spans | Apache-2.0 | Hugging Face, PyPI, ONNX/WASM |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El soporte multilingüe está presente vía mmBERT, pero los resultados OOD multilingües son bajos: ROC-AUC 0,7021, F1@0,50 de 0,0778 y recall@0,50 del 4,0 % en n=600. No es fiable como guardrail principal en idiomas distintos del inglés con umbral 0,50.
- En deepset OOD el F1@0,50 es solo 0,2609 pese a un ROC-AUC de 0,8033: la calibración de umbrales es sensible y requiere ajuste por caso de uso.
- Vulnerabilidad a ataques adversariales no vistos: aunque hay entrenamiento con datos de jailbreak y agentic injection, los benchmarks son OOD y las métricas indican espacio claro de mejora en detección de spans.
- Riesgo de falsos positivos en contextos legítimos con lenguaje imperativo; el autor reporta FPR de 0,0472 en NotInject, pero el rendimiento en dominios específicos puede variar.
- Licencia Apache-2.0 en pesos, pero la model card advierte de caveats de licencia derivados de los datasets de entrenamiento; conviene revisar antes de uso comercial estricto.
- Requiere validación previa de texto no vacío (el modelo devuelve spans vacíos si la entrada está en blanco).
- Al ser un clasificador de tokens y no un generador, no debe usarse como modelo de conversación ni como sustituto de razonamiento; su rol es exclusivamente de guardrail previo o posterior.
- No se ha detallado la longitud máxima de secuencia certificada por el autor más allá del truncado a 2048 tokens del quickstart; entradas más largas pueden requerir segmentación manual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-base
- Demo WASM en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Backbone base: https://huggingface.co/jhu-clsp/mmBERT-base
- Datasets de entrenamiento relevantes:
  - https://huggingface.co/datasets/Tamarillo/clean-prompt-injection-2026
  - https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
  - https://huggingface.co/datasets/nvidia/Nemotron-RL-Jailbreak-Robustness-v1
  - https://huggingface.co/datasets/rgeada/tool-response-injections
  - https://huggingface.co/datasets/microsoft/llmail-inject-challenge
- No se encontraron enlaces adicionales relevantes en los resultados de búsqueda web proporcionados (los resultados devueltos corresponden al fruto tamarillo, no al modelo).
