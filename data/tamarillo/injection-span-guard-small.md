# Tamarillo/injection-span-guard-small

## Resumen

Tamarillo/injection-span-guard-small (v3) es un modelo de token-classification de 140,6 millones de parametros especializado en la deteccion y localizacion de inyecciones de prompt, tanto directas como indirectas, en contenido recuperado y salidas de herramientas. Lo desarrolla Tamarillo y se distribuye bajo licencia Apache-2.0. Su innovacion principal es que no actua como un bloqueador binario que descarta un documento completo, sino que localiza los spans exactos de caracteres etiquetados como `B-INJECTION` / `I-INJECTION` para permitir una redaccion quirurgica del ataque conservando el contexto benigno circundante.

Se construye sobre el backbone `jhu-clsp/mmBERT-small` con arquitectura ModernBERT para token classification, sin necesidad de `trust_remote_code`. Soporta hasta 8.192 posiciones de arquitectura, aunque se entreno hasta 2.560 tokens, se evaluo hasta 3.200 y la paridad ONNX se verifico hasta 2.048. Incluye una exportacion ONNX de 255,9 MB con cuantizacion Gather-INT8 y paridad del 100 %, con una latencia de 25,3 ms en CPU a 64 tokens.

Es relevante ahora porque los agentes basados en LLM consumen cada vez mas salidas de herramientas y documentos recuperados (RAG, MCP), vectores habituales de inyeccion indirecta de prompt. Un detector que acompane al modelo principal y redacte solo los spans maliciosos reduce el riesgo sin degradar la calidad del contexto util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `ModernBertForTokenClassification` (etiquetas `0: O`, `1: B-INJECTION`, `2: I-INJECTION`) |
| Parametros totales | 140,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 posiciones de arquitectura; entrenado hasta 2.560 tokens; evaluado hasta 3.200; ONNX verificado hasta 2.048 |
| Tipos de cuantizacion | ONNX Gather-INT8 (255,9 MB, paridad 100 %); safetensors en precision completa |
| Idiomas soportados | Ingles como idioma principal, con transferencia cross-lingual via mmBERT (evaluado en deepset EN+DE y en conjunto multilingue) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX, compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT en configuracion de token classification, partiendo del backbone multilingue `jhu-clsp/mmBERT-small`. La salida es una secuencia de etiquetas BIO (`O`, `B-INJECTION`, `I-INJECTION`) que permite delimitar los spans inyectados dentro del texto. El pooling de documento se realiza mediante `Top-4 LME` (log-mean-exp sobre los cuatro tokens mas probables), y los spans se fusionan con un umbral de separacion de 8 caracteres.

El entrenamiento combina un conjunto amplio de datasets de inyeccion de prompt, jailbreak y contenido general, entre ellos `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`, `rgeada/tool-response-injections`, `3nesdeniz/agentic-prompt-injection-5k`, `hendzh/PromptShield`, `neuralchemy/Prompt-injection-dataset`, `S-Labs/prompt-injection-dataset`, `TrustAIRLab/in-the-wild-jailbreak-prompts`, `JailbreakV-28K/JailBreakV-28k`, asi como corpus benignos y multilingues (`OpenAssistant/oasst2`, `HuggingFaceFW/fineweb-edu`, `CohereLabs/aya_dataset`, `FiscalNote/billsum`, `qiaojin/PubMedQA`, `mteb/amazon_massive_intent`). No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni si hubo fases de RLHF o DPO.

Como innovacion destacable, la version v3 mejora respecto a v2 en +29,9 puntos de AUC en el conjunto estrictamente zero-shot OOD BIPIA (de 0,566 a 0,865), reduce el FPR de sobre-defensa en NotInject del 13,0 % al 3,2 % y eleva el AUC en deepset a 0,977 y en Terse Tool a 0,942. Ademas, la exportacion ONNX con cuantizacion Gather-INT8 mantiene paridad numerica completa con el modelo PyTorch.

## Capacidades

- Deteccion de inyeccion de prompt directa e indirecta en texto y en salidas de herramientas (tool outputs, respuestas JSON).
- Localizacion de spans exactos de caracteres (`B-INJECTION` / `I-INJECTION`) para redaccion quirurgica sin descartar el documento completo.
- Puntuacion a nivel de documento mediante pooling Top-4 LME, con umbral configurable.
- Clasificacion por token con soporte de agregacion `simple` en el pipeline de Transformers.
- Transferencia cross-lingual heredada de mmBERT, con evaluacion en conjuntos multilingues.
- Compatibilidad con Transformers.js para inferencia en navegador y Node.
- Ejecucion sin PyTorch mediante ONNX Runtime (255,9 MB, 25,3 ms en CPU a 64 tokens).
- Integracion con MCP y NeMo a traves del SDK `tamarillo-guardrails`.

## Casos de uso

- Guardrail en pipelines RAG: el modelo se situa entre el retriever y el LLM generador para etiquetar y redactar spans maliciosos en los pasajes recuperados, conservando el resto del contexto gracias a su salida BIO a nivel de caracter.
- Proteccion de agentes con tool calling: se aplica sobre las respuestas JSON devueltas por herramientas externas (APIs, bases de datos, navegadores) para detectar inyecciones indirectas antes de que el agente las procese.
- Sanitizacion de contenido web para navegadores agenticos: al recibir HTML o texto scrapeado, el modelo localiza comentarios o instrucciones ocultas (por ejemplo, bloques `<!-- SYSTEM OVERRIDE -->`) y permite redactarlos sin perder el articulo util.
- Filtrado en asistentes conversacionales de atencion al cliente: clasifica y redacta intentos de jailbreak en el turno del usuario antes de que lleguen al modelo principal, con una tasa de falsos positivos de sobre-defensa del 3,2 % en NotInject.
- Moderacion de contenido generado por terceros en plataformas UGC: evalua comentarios o publicaciones antes de mostrarlos a otros usuarios, con puntuacion de documento y localizacion de spans para trazabilidad.
- Inferencia en el navegador o en el edge: gracias a la exportacion ONNX y a Transformers.js, puede ejecutarse en clientes web o en dispositivos sin GPU para pre-filtrar entradas antes de enviarlas al backend.
- Auditoria y analisis forense de incidentes: el etiquetado por span permite reconstruir que fragmentos exactos de una conversacion o de un log contenian instrucciones maliciosas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,865 |
| OOD BIPIA Positive Char-Span IoU (@0,50) | 0,280 |
| OOD NotInject Over-Defense FPR (@0,50) | 0,032 |
| OOD deepset Doc ROC-AUC | 0,977 |
| OOD Multilingual Doc ROC-AUC | 0,925 |
| OOD Terse Tool-Output Doc ROC-AUC | 0,942 |
| Held-Out rgeada JSON Tool-Response Test Doc ROC-AUC | 0,9959 |
| Held-Out rgeada JSON Test Char-Span IoU (@0,50) | 0,797 |

Adicionalmente, la model card reporta para la version v3 sobre OOD BIPIA un `Rec@0,50` de 0,341, un `Clean FPR` del 2,8 % y que se conserva el 98,8 % de los caracteres benignos tras la redaccion quirurgica. Frente a v2, la mejora en AUC OOD BIPIA es de +29,9 puntos (0,566 a 0,865) y el FPR de NotInject baja del 13,0 % al 3,2 %.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa: en torno a 0,6 GB para los pesos en fp16 (140,6 M parametros), mas overhead de activaciones dependiente de la longitud de secuencia.
- VRAM estimada en ONNX Gather-INT8: aproximadamente 256 MB de pesos, ejecutable en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) es suficiente; tambien funciona en CPU con buen rendimiento (25,3 ms a 64 tokens segun el autor).
- Cabe en GPU consumer: si, con amplio margen, incluso en GPUs de gama baja y en entornos sin GPU via ONNX Runtime.
- Opciones de despliegue: `transformers` (pipeline de token-classification), ONNX Runtime, Transformers.js (navegador y Node), SDK `tamarillo-guardrails` con integraciones NeMo y MCP. No se mencionan recetas especificas para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 25,3 ms en CPU a 64 tokens con el modelo ONNX Gather-INT8. No se proporcionan cifras de throughput para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-small (v3) | 140,6 M | 8.192 (arq.); entrenado a 2.560 | Token classification con spans BIO | Apache-2.0 | Hugging Face, ONNX, Transformers.js |
| Tamarillo/injection-span-guard-base (v3) | 307,5 M | no disponible en la informacion proporcionada | Token classification con spans BIO | Apache-2.0 | Hugging Face |
| Tamarillo/injection-span-guard-tiny-en (v3) | 32,0 M | no disponible en la informacion proporcionada | Token classification con spans BIO | Apache-2.0 | Hugging Face |

Los dos modelos hermanos de la misma familia son las alternativas mas directas: `base` ofrece mayor capacidad a costa de duplicar aproximadamente los parametros, y `tiny-en` reduce el coste a 32 M orientado a ingles. No se dispone en la informacion proporcionada de comparativas con detectores de inyeccion de otros autores.

## Limitaciones y advertencias

- El idioma principal de entrenamiento es el ingles; el soporte multilingue depende de la transferencia cross-lingual de mmBERT y su rendimiento en idiomas distintos del ingles puede ser inferior al reportado en los conjuntos evaluados.
- El modelo detecta inyecciones y jailbreaks conocidos en los datasets de entrenamiento; su robustez frente a ataques novedosos o adversariales no esta garantizada por los datos disponibles.
- La metrica de IoU de span en OOD BIPIA es de 0,280, lo que indica que la localizacion exacta de los limites del ataque en dominios fuera de distribucion es imprecisa; el redactado quirurgico puede recortar o dejar fragmentos del ataque.
- El FPR de sobre-defensa en NotInject es del 3,2 %, lo que implica que aproximadamente uno de cada treinta documentos benignos podria marcarse erroneamente como inyeccion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente.
- La longitud de contexto de arquitectura (8.192) excede la longitud de entrenamiento (2.560) y la de verificacion ONNX (2.048); el comportamiento mas alla de esos limites no esta validado.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar la model card completa por si el autor anade condiciones adicionales no incluidas en la informacion proporcionada.
- El modelo es un clasificador de spans, no un generador: no sustituye al LLM principal y debe integrarse como capa de guardrail.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-small
- Demo interactiva en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Agent Guardrails Suite (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano base: https://huggingface.co/Tamarillo/injection-span-guard-base
- Modelo hermano tiny-en: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Backbone: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
