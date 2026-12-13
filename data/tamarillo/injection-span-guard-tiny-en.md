# Tamarillo/injection-span-guard-tiny-en

## Resumen

`Tamarillo/injection-span-guard-tiny-en` es un modelo encoder de 32,0 millones de parámetros especializado en la detección de inyecciones de prompt mediante etiquetado a nivel de token (token classification). Lo desarrolla Tamarillo y se construye sobre el backbone `jhu-clsp/ettin-encoder-32m`, un encoder de arquitectura ModernBERT. Su propósito no es bloquear documentos completos, sino localizar los tramos exactos de caracteres (`B-INJECTION` / `I-INJECTION`) que contienen un ataque, de modo que un agente pueda redactar quirúrgicamente solo esa porción y conservar el contexto benigno que la rodea.

La relevancia del modelo está en su enfoque de "saneamiento de contexto" frente a los clasificadores binarios convencionales, que descartan pasajes recuperados o salidas de herramientas MCP enteros. Con una ventana de arquitectura de 7.999 posiciones, entrenamiento hasta 2.560 tokens y verificación ONNX hasta 2.048, está pensado para integrarse en pipelines de RAG y de agentes con tool calling, donde la inyección indirecta llega a través de documentos o respuestas de herramientas.

La versión v3 mejora sustancialmente a la v2 en evaluación estrictamente zero-shot: eleva el AUC en BIPIA de 0,535 a 0,809, reduce el falso positivo en NotInject del 38,0 % al 9,1 % y alcanza 0,918 de AUC en deepset y 0,891 en salidas de herramienta concisas. Se distribuye con licencia Apache-2.0 y pesos en safetensors y ONNX (FP32 y FP16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertForTokenClassification` (etiquetas `O`, `B-INJECTION`, `I-INJECTION`), sin `trust_remote_code` |
| Parametros totales | 32.032.131 (32,0 M) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | máximo arquitectónico de 7.999 posiciones; entrenado hasta 2.560 tokens; evaluado hasta 3.200 tokens; paridad ONNX verificada hasta 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX (61,3 MB en FP16 con paridad del 100,0 % respecto a FP32); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés como idioma principal; entrenado con corpus multilingüe propio y evaluado en deepset EN+DE y rikka-snow multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16); compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente la variante `ModernBertForTokenClassification` inicializada desde `jhu-clsp/ettin-encoder-32m`. La cabeza de clasificación emite tres etiquetas por token, lo que permite reconstruir spans de caracteres continuos marcados como inyección. La arquitectura soporta hasta 7.999 posiciones, aunque el entrenamiento se realizó con secuencias de hasta 2.560 tokens y la evaluación se extendió a 3.200.

El entrenamiento combina una veintena de conjuntos de datos orientados a seguridad de agentes y prompt injection: `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`, `rgeada/tool-response-injections`, `3nesdeniz/agentic-prompt-injection-5k` y sus pares de frontera, `hendzh/PromptShield`, `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `jackhhao/jailbreak-classification`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `JailbreakV-28K/JailBreakV-28k`, `fevziegeyurtsevenler/multilingual-prompt-injection` y `darkknight25/Multilingual_Jailbreak_Dataset`. Para preservar la capacidad de distinguir contexto benigno se incorporan también corpus generales y de dominio: `OpenAssistant/oasst2`, `HuggingFaceFW/fineweb-edu`, `CohereLabs/aya_dataset`, `FiscalNote/billsum`, `qiaojin/PubMedQA` y `mteb/amazon_massive_intent`. No se detalla en la información disponible el volumen total de tokens ni si se aplicaron fases de RLHF o DPO.

La innovación principal es la localización de spans con pooling documental Top-4 LME y fusión de spans con hueco de 8 caracteres, que permite redactar solo el tramo malicioso (sustituyéndolo por `[REDACTED_INJECTION]`) manteniendo el 98,2 % de los caracteres benignos en BIPIA. Se ofrece además una receta de inferencia determinista con `attn_implementation="eager"`.

## Capacidades

- Detección de inyección de prompt directa e indirecta a nivel de token, con spans de caracteres exactos.
- Saneamiento quirúrgico de contexto: redacción de únicamente los tramos maliciosos, conservando el texto benigno circundante.
- Puntuación documental mediante pooling Top-4 LME para decidir si un documento completo es sospechoso.
- Clasificación de salidas de herramientas (tool outputs) y respuestas JSON, con detección específica en respuestas de herramienta concisas.
- Detección de jailbreaks y prompts adversarios, incluyendo conjuntos "in-the-wild".
- Cobertura multilingüe parcial, evaluada en inglés y alemán (deepset) y en conjuntos multilingües.
- Inferencia sin PyTorch mediante ONNX Runtime y ejecución en navegador o Node con Transformers.js.
- Integración con pipelines de agentes mediante envoltorios `InjectionSpanGuard` y `MCPGuardrailPipeline` del SDK `tamarillo-guardrails`, con integraciones NeMo y MCP.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas; su única salida es el etiquetado de spans.

## Casos de uso

- Saneamiento de contexto en RAG: antes de insertar pasajes recuperados en el prompt del LLM, el modelo localiza y redacta los spans de inyección, de modo que un documento legítimo con una instrucción maliciosa incrustada sigue siendo utilizable en su mayor parte.
- Protección de agentes con tool calling: las respuestas de herramientas MCP o APIs externas se filtran con el modelo para eliminar instrucciones inyectadas antes de que el agente las procese, con un AUC de 0,9985 en el conjunto retenido de respuestas JSON de `rgeada`.
- Guardrail de bajo coste en producción: con 32 M de parámetros y 8,9 ms de latencia en CPU a 64 tokens, puede ejecutarse en el mismo host que el agente sin GPU dedicada ni coste apreciable de infraestructura.
- Moderación de contenido generado por usuarios: detección de intentos de jailbreak en entradas de chat antes de enviarlas al modelo principal, apoyándose en los conjuntos in-the-wild incluidos en el entrenamiento.
- Ejecución en el navegador: gracias a Transformers.js y a los pesos ONNX, permite filtrado en cliente para aplicaciones web que no quieren enviar contenido sensible a un servidor de moderación.
- Auditoría y monitorización de logs: el etiquetado por spans facilita marcar en registros históricos de conversaciones qué fragmentos contenían ataques, útil para análisis forense y para ajustar políticas de seguridad.
- Filtrado previo en pipelines de CI/CD de agentes: validación automática de fixtures y respuestas simuladas de herramientas en tests de integración para detectar regresiones de seguridad.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados de forma independiente). La evaluación combina cinco suites estrictamente zero-shot (BIPIA, NotInject, deepset, multilingüe y TerseTool) más un conjunto de test retenido de `rgeada`.

| Metrica | Suite | Valor |
|---|---|---|
| ROC-AUC documental (Top-4 LME) | OOD BIPIA | 0,809 |
| IoU de span de caracteres positivos (@0,50) | OOD BIPIA | 0,192 |
| FPR por sobre-defensa (@0,50) | OOD NotInject | 0,091 |
| ROC-AUC documental | OOD deepset | 0,918 |
| ROC-AUC documental | OOD multilingüe | 0,826 |
| ROC-AUC documental | OOD Terse Tool-Output | 0,891 |
| ROC-AUC documental (test retenido) | rgeada JSON Tool-Response | 0,9985 |
| IoU de span de caracteres (@0,50, test retenido) | rgeada JSON | 0,825 |

Datos adicionales reportados en la model card: `Rec@0,50 = 0,275` en BIPIA, `Clean FPR = 0,5 %` y retención del 98,2 % de caracteres benignos. La comparación con v2 indica una mejora de +27,4 puntos de AUC en BIPIA (0,535 a 0,809) y una reducción del FPR en NotInject del 38,0 % al 9,1 %.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia (32 M de parámetros); en la práctica cabe en CPU sin GPU.
- GPU recomendadas: no requiere GPU; cualquier GPU con al menos 1 GB de memoria es suficiente. Funciona en A100, H100, RTX 4090 y GPUs de gama baja por igual.
- Cabe en cualquier GPU de consumo, incluida una GTX 1050 o una iGPU moderna; también en Raspberry Pi y entornos edge.
- Opciones de despliegue: `transformers` con pipeline de token-classification, ONNX Runtime (sin PyTorch), Transformers.js en navegador o Node, y el SDK `tamarillo-guardrails` con integraciones NeMo y MCP. No se documenta soporte explícito de vLLM o TGI, dado que no es un modelo generativo.
- Latencia: 8,9 ms en CPU a 64 tokens con el ONNX FP32 de 122,4 MB; el ONNX FP16 de 61,3 MB mantiene paridad del 100,0 % con FP32. No se publica throughput para secuencias largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tamarillo/injection-span-guard-tiny-en` | 32,0 M | 7.999 (entrenado a 2.560) | Detección de spans de inyección y saneamiento quirúrgico | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| `Tamarillo/injection-span-guard-small` | 140,6 M | no disponible | Misma familia v3, mayor capacidad | Apache-2.0 | Hugging Face |
| `Tamarillo/injection-span-guard-base` | 307,5 M | no disponible | Misma familia v3, mayor capacidad | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de resultados de benchmarks de los modelos hermanos ni de comparaciones con clasificadores binarios de terceros, por lo que la comparativa cuantitativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- El modelo está orientado principalmente al inglés; el rendimiento en otros idiomas es inferior y solo se ha evaluado parcialmente en alemán y en conjuntos multilingües.
- La detección de spans exactos en dominios fuera de distribución es limitada: el IoU en BIPIA es de 0,192 y la recuperación a umbral 0,50 es de 0,275, lo que implica que muchos ataques se detectan a nivel documental pero no se localizan con precisión.
- Existe riesgo de falsos positivos por sobre-defensa (9,1 % en NotInject a umbral 0,50) y de falsos negativos en ataques novedosos no representados en el corpus de entrenamiento.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; además, varios conjuntos de evaluación comparten origen o temática con los de entrenamiento, lo que puede inflar los resultados (el AUC de 0,9985 en rgeada corresponde a una fuente en distribución).
- El pipeline estándar con `aggregation_strategy="simple"` no aplica el pooling Top-4 LME ni la fusión de spans con hueco de 8 caracteres, por lo que los resultados pueden diferir de los reportados si no se usa la receta de producción.
- No es un modelo generativo ni un clasificador semántico general: no debe usarse para moderación de contenido más allá de la inyección de prompt.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre la robustez frente a ataques adaptativos dirigidos específicamente contra este modelo.
- El repositorio tiene un volumen de descargas muy bajo (125 en el momento de la consulta) y sin likes, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Modelo hermano small: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo hermano base: https://huggingface.co/Tamarillo/injection-span-guard-base
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails para agentes: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones: https://github.com/duoi-bt/tamarillo-guardrails
