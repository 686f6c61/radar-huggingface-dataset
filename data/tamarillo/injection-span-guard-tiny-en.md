# Tamarillo/injection-span-guard-tiny-en

## Resumen

`Tamarillo/injection-span-guard-tiny-en` es un detector de inyecciones de prompt basado en `ModernBertForTokenClassification` con 32,0 millones de parametros, entrenado sobre el backbone `jhu-clsp/ettin-encoder-32m`. Su tarea no es bloquear documentos completos, sino localizar los tramos exactos de caracteres etiquetados como `B-INJECTION` / `I-INJECTION`, de modo que un agente pueda redactar selectivamente el ataque y conservar el contexto benigno que lo rodea.

La relevancia practica esta en el escenario de inyeccion indirecta: contenido recuperado por RAG, respuestas de herramientas MCP o salidas JSON de APIs que llegan al contexto del modelo. Un clasificador binario obliga a descartar la pasada entera; este modelo devuelve offsets de caracteres para sanear solo la parte maliciosa. La version v3 declara mejoras notables frente a v2 en evaluacion estrictamente zero-shot: AUC en BIPIA pasa de 0,535 a 0,809 y la tasa de falsos positivos en NotInject baja del 38,0 % al 9,1 %.

El modelo se distribuye con licencia Apache-2.0, sin `trust_remote_code`, y con pesos en safetensors y ONNX (FP32 de 122,4 MB y FP16 de 61,3 MB con paridad declarada del 100,0 %), lo que permite ejecucion en CPU y en navegador mediante Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (encoder transformer, 3 etiquetas: `0: O`, `1: B-INJECTION`, `2: I-INJECTION`) |
| Parametros totales | 32.032.131 (~32,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 7.999 posiciones maximas de arquitectura; entrenado hasta 2.560 tokens, evaluado hasta 3.200 tokens, paridad ONNX verificada hasta 2.048 tokens |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles como idioma principal (backbone `ettin-encoder-32m`); entrenado con corpus multilingue v3 y evaluado en `deepset` (EN+DE) y `rikka-snow` multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16) |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32,0 M de parametros derivado de `jhu-clsp/ettin-encoder-32m`, con cabeza de etiquetado de tokens y esquema BIO de tres clases. No emplea decodificacion autoregresiva ni modo de razonamiento: es un clasificador de spans que produce probabilidades por token y offsets de caracteres. La model card indica que se puede forzar `attn_implementation="eager"` para obtener paridad determinista con ModernBERT.

El entrenamiento combina un corpus amplio de conjuntos de inyeccion de prompt, jailbreak y datos generales: `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`, `rgeada/tool-response-injections`, `3nesdeniz/agentic-prompt-injection-5k`, `3nesdeniz/agentic-prompt-injection-boundary-pairs`, `hendzh/PromptShield`, `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `reshabhs/SPML_Chatbot_Prompt_Injection`, `jackhhao/jailbreak-classification`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `JailbreakV-28K/JailBreakV-28k`, ademas de `OpenAssistant/oasst2`, `HuggingFaceFW/fineweb-edu`, `CohereLabs/aya_dataset`, `FiscalNote/billsum`, `qiaojin/PubMedQA`, `fevziegeyurtsevenler/multilingual-prompt-injection`, `darkknight25/Multilingual_Jailbreak_Dataset` y `mteb/amazon_massive_intent`. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta por fuente ni si se aplico RLHF o DPO.

Como innovacion tecnica destacable, la model card describe un pooling documental `Top-4 LME` (agregacion de las cuatro probabilidades por token mas altas) y una fusion de spans con hueco de 8 caracteres, que no estan activos en el `pipeline` estandar con `aggregation_strategy="simple"`. Para obtener el comportamiento reportado en las tablas hay que usar los wrappers `InjectionSpanGuard` y `MCPGuardrailPipeline` del SDK `tamarillo-guardrails`.

## Capacidades

- Deteccion de inyeccion directa e indirecta de prompt sobre texto plano, documentos recuperados y salidas de herramientas.
- Localizacion de spans exactos (`B-INJECTION` / `I-INJECTION`) con offsets de caracteres, habilitando redaccion quirurgica en lugar de descarte total.
- Puntuacion documental mediante pooling `Top-4 LME` para decidir si una pasada completa debe sanitizarse.
- Ejecucion sin PyTorch mediante ONNX Runtime (FP32 y FP16) y en navegador o Node con Transformers.js.
- Integracion declarada con NeMo y MCP a traves del SDK `tamarillo-guardrails`.
- Evaluacion multilingue parcial: el modelo fue entrenado con datos multilingues y evaluado en `deepset` (EN+DE) y `rikka-snow`, aunque el idioma declarado en los metadatos es solo ingles.
- No dispone de generacion de texto, razonamiento generativo, codigo, matematicas, vision, audio ni tool calling propio: es un componente de guardrail, no un LLM.

## Casos de uso

- Saneamiento de contexto RAG: antes de insertar pasajes recuperados en el prompt del modelo, el guardrail localiza los spans maliciosos y los sustituye por `[REDACTED_INJECTION]`, conservando el resto del documento util. Es adecuado porque la IoU de span en `rgeada` alcanza 0,825 y se mantiene el 98,2 % de caracteres benignos en BIPIA.
- Proteccion de respuestas de herramientas MCP: en un pipeline de agentes, cada salida JSON de una herramienta se pasa por el detector antes de incorporarla al historial; el wrapper `MCPGuardrailPipeline` aplica el pooling documental y la redaccion selectiva.
- Filtrado de correo y tickets de soporte: los textos entrantes de usuarios externos se analizan en busca de instrucciones inyectadas antes de que un agente los procese, con un coste de 8,9 ms en CPU para 64 tokens en ONNX FP32.
- Guardrail en el navegador: al distribuirse en ONNX FP16 de 61,3 MB y ser compatible con Transformers.js, puede ejecutarse en el cliente para sanitizar contenido antes de enviarlo a un backend.
- Monitorizacion de trazas de agentes: se pueden etiquetar conversaciones historicas para auditar cuantas inyecciones indirectas llegaron al modelo y en que posiciones, gracias a los offsets de caracteres.
- Defensa en profundidad en pipelines de CI/CD de prompts: ejecutar el detector sobre plantillas y conjuntos de evaluacion de un sistema de agentes para detectar regresiones de robustez antes de desplegar cambios.
- Clasificacion previa de baja latencia en arquitecturas de dos etapas: usar el modelo tiny como primera barrera y escalar a los hermanos `small` (140,6 M) o `base` (307,5 M) solo cuando la puntuacion documental supere un umbral.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (todos con `verified: false`). La evaluacion combina cinco suites estrictamente zero-shot (BIPIA, NotInject, deepset, multilingue y TerseTool) mas un test retenido de `rgeada`.

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,809 |
| OOD BIPIA Positive Char-Span IoU (@0,50) | 0,192 |
| OOD NotInject Over-Defense FPR (@0,50) | 0,091 |
| OOD deepset Doc ROC-AUC | 0,918 |
| OOD Multilingual Doc ROC-AUC | 0,826 |
| OOD Terse Tool-Output Doc ROC-AUC | 0,891 |
| Held-Out rgeada JSON Tool-Response Test Doc ROC-AUC (fuente in-distribution) | 0,9985 |
| Held-Out rgeada JSON Test Char-Span IoU (@0,50) | 0,825 |

Datos adicionales de la model card para v3 frente a v2: AUC en BIPIA zero-shot pasa de 0,535 a 0,809 (+27,4 puntos), `Rec@0.50` de 0,275, FPR en documentos limpios del 0,5 %, IoU de span de 0,192 y 98,2 % de caracteres benignos conservados; el FPR en NotInject baja del 38,0 % al 9,1 %. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generativas, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 128 MB en FP32 (122,4 MB de ONNX) y unos 64 MB en FP16 (61,3 MB de ONNX), mas el overhead del runtime.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer es suficiente y el modelo esta pensado para ejecucion en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, integradas) y tambien en CPU sin GPU dedicada.
- Opciones de despliegue: Transformers (>= 4.48.0), ONNX Runtime, Transformers.js (navegador y Node), SDK `tamarillo-guardrails` con integraciones NeMo y MCP. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un encoder de clasificacion de tokens.
- Latencia y throughput: 8,9 ms en CPU para 64 tokens con el ONNX FP32, segun la model card. No se proporcionan cifras de throughput para secuencias largas ni para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tamarillo/injection-span-guard-tiny-en` (v3) | 32,0 M | 7.999 posiciones de arquitectura; entrenado a 2.560 y evaluado a 3.200 | Deteccion de spans + saneamiento quirurgico | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| `Tamarillo/injection-span-guard-small` (v3) | 140,6 M | no disponible | Mismo enfoque de spans | no disponible en la informacion proporcionada | Hugging Face |
| `Tamarillo/injection-span-guard-base` (v3) | 307,5 M | no disponible | Mismo enfoque de spans | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos comparativos frente a otros detectores de inyeccion de prompt de terceros en la informacion proporcionada; los unicos modelos comparables documentados son los hermanos de la misma familia.

## Limitaciones y advertencias

- La evaluacion zero-shot en BIPIA muestra una IoU de span de solo 0,192: la localizacion exacta de limites en dominios no vistos es debil, aunque la puntuacion documental (AUC 0,809) sea razonable.
- El FPR en NotInject es del 9,1 % a umbral 0,50, lo que implica una tasa no trivial de falsos positivos sobre texto legitimo; conviene calibrar el umbral por caso de uso.
- El `pipeline` estandar con `aggregation_strategy="simple"` no aplica el pooling `Top-4 LME` ni la fusion de spans con hueco de 8 caracteres; sin los wrappers del SDK, los numeros reportados no se reproducen directamente.
- El idioma declarado es solo ingles. Aunque se entreno con datos multilingues y se evaluo en `deepset` (EN+DE) y `rikka-snow`, el rendimiento fuera del ingles no esta garantizado de forma uniforme.
- Los resultados de benchmarks estan marcados como `verified: false`: son cifras declaradas por el autor, no verificadas de forma independiente.
- Al ser un clasificador de tokens, no comprende intenciones complejas ni ataques que no se manifiesten como texto inyectado en el contexto; no sustituye a otras capas de defensa.
- La licencia Apache-2.0 permite uso comercial, pero no se detallan en la informacion disponible restricciones adicionales de los datasets de entrenamiento, algunos con condiciones propias.
- El modelo tiene 149 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails para agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano small: https://huggingface.co/Tamarillo/injection-span-guard-small
- Modelo hermano base: https://huggingface.co/Tamarillo/injection-span-guard-base
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
