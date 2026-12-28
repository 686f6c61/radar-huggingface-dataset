# Tamarillo/injection-span-guard-tiny-en

## Resumen
`Tamarillo/injection-span-guard-tiny-en` es un modelo de clasificación de tokens (detección de spans) especializado en detectar inyecciones de prompt, tanto directas como indirectas, en contenido que entra al contexto de un LLM: fragmentos de RAG, respuestas de herramientas MCP o salidas de API. Lo desarrolla Tamarillo y se publica bajo licencia Apache 2.0 con un tamaño de 32.032.131 parámetros, lo que lo sitúa en la categoría de encoders "tiny" aptos para CPU y navegador.

Su propuesta diferencial no es solo clasificar un documento como malicioso, sino localizar con precisión el fragmento malicioso (span) para redactarlo quirúrgicamente y conservar el resto del contexto benigno. Según la model card, el autor declara retener el 99,5 % del contexto benigno en casos de RAG y tool calling, con una latencia de 9,4 ms en CPU sobre 64 tokens con el ONNX FP32 de 122,4 MB, o 61,3 MB y 11,2 ms con la variante FP16.

Es relevante ahora porque la superficie de ataque por inyección indirecta crece con los agentes que consumen datos externos, y las soluciones habituales (LLMs guardián de gran tamaño) son caras y lentas. Este modelo ofrece una alternativa de 32 M de parámetros, distribuible en ONNX, ejecutable en navegador vía Transformers.js y entrenada en la versión v4 con conjuntos "clean-room" de uso comercial, según indica el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (Ettin), base `jhu-clsp/ettin-encoder-32m`; token-classification con spans de caracteres |
| Parametros totales | 32.032.131 (32,0 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (ONNX 122,4 MB) y FP16 (ONNX 61,3 MB); safetensors en precisión nativa |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 y FP16); compatible con Transformers.js |

Otros datos del repositorio: tamaño del repo 1,4 GB, pipeline `token-classification`, librería `transformers`, creado el 2026-11-23 y actualizado el 2026-12-26.

## Arquitectura y entrenamiento
El modelo parte del encoder `jhu-clsp/ettin-encoder-32m`, de arquitectura ModernBERT (encoder bidireccional con atención optimizada), y se adapta a una cabeza de etiquetado de tokens orientada a detección de spans de inyección. Al ser un encoder de 32 M de parámetros, no genera texto: produce etiquetas por token y, con la agregación adecuada, intervalos de caracteres correspondientes a los fragmentos sospechosos, lo que permite la redacción selectiva ("surgical span sanitization") en lugar de descartar documentos completos.

El entrenamiento combina conjuntos de inyección directa e indirecta y datos generales. Los datasets declarados en la model card son: `nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1`, `nvidia/Nemotron-RL-Jailbreak-Robustness-v1`, `rgeada/tool-response-injections`, `3nesdeniz/agentic-prompt-injection-5k`, `3nesdeniz/agentic-prompt-injection-boundary-pairs`, `S-Labs/prompt-injection-dataset`, `neuralchemy/Prompt-injection-dataset`, `microsoft/llmail-inject-challenge`, `OpenAssistant/oasst2`, `HuggingFaceFW/fineweb-edu`, `FiscalNote/billsum` y `qiaojin/PubMedQA`. El autor señala que la versión "v4 clean-room commercial" se reentrenó desde cero excluyendo datasets de uso solo de investigación (`TrustAIRLab`, `JailBreakV-28k`, `jackhhao`, `SPML` y `PromptShield`), y reporta una mejora declarada de +25,6 puntos porcentuales en F1 de documento en BIPIA OOD (de 0,429 a 0,685) y de +29,4 pp en F1 de span en BIPIA (de 0,207 a 0,501). No se indica el número total de tokens de entrenamiento ni si se emplearon métodos de ajuste adicionales, por lo que esos datos quedan como no disponibles.

## Capacidades
- Detección directa e indirecta de prompt injection en texto de entrada a un LLM.
- Salida a nivel de span (intervalos de caracteres), no solo etiqueta de documento malicioso.
- Redacción quirúrgica: sustitución del span malicioso por un marcador (por ejemplo `[REDACTED_INJECTION]`) conservando el resto del contexto.
- Puntuación de documento (`doc_score`) y puntuación por span, permitiendo umbral configurable (la model card cita 0,50).
- Casos específicos de agentes: contenido de respuestas de herramientas (tool outputs), JSON de respuestas deAPI, contenido HTML comentado y texto de RAG.
- Integración con Python (Transformers, ONNX Runtime y SDK `tamarillo-guardrails`) y JavaScript (Transformers.js).
- Capacidad multilingüe: limitada a inglés.
- No es un modelo generativo: no produce razonamiento, código ni tool calling propios.

## Casos de uso
- Saneamiento de contexto en pipelines RAG: antes de concatenar los fragmentos recuperados en el prompt del LLM, el modelo marca y redacta los spans sospechosos, manteniendo el contenido legítimo del documento (el autor declara el 99,5 % de contexto benigno retenido) y reduciendo el coste frente a descartar el fragmento entero.
- Protección de agentes con tool calling y MCP: cada respuesta de una herramienta (JSON, salida de API, texto devuelto por un servidor) se pasa por el guard; si detecta inyección, elimina el fragmento malicioso antes de que el modelo de lenguaje lo vea, evitando exfiltración de credenciales o desvíos de instrucciones.
- Filtrado web y de HTML en tiempo real: comentarios HTML, bloques ocultos o texto "invisible" (patrón visto en el ejemplo con `<!-- SYSTEM OVERRIDE ... -->`) son detectables al nivel de span y redactables sin tirar la página entera.
- Guardia en el navegador: al existir un ONNX FP16 de 61,3 MB ejecutable vía Transformers.js/WASM (11,2 ms en CPU según el autor), permite proteger chats web o asistentes de cliente sin exponer el texto a un servidor intermedio.
- Defensa en profundidad para aplicaciones de correo o agendas: aplicar el guard antes de exponer al LLM correos o invitaciones, detectando inyecciones tipo LLMail.
- Registro y auditoría de incidentes: la salida por span y la `doc_score` generan trazabilidad (qué fragmento y con qué confianza) útil para SIEM y post-mortems de seguridad.
- Filtrado de entradas en asistentes de código: revisar documentación, tickets o comentarios de código recuperados para la ventana de contexto y eliminar instrucciones inyectadas.

## Benchmarks y rendimiento
Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Metrica | Valor |
|---|---|
| OOD BIPIA Doc ROC-AUC (Top-4 LME) | 0,870 |
| OOD BIPIA Doc F1 (@0,50) | 0,685 |
| OOD BIPIA Positive Char-Span IoU (@0,50) | 0,489 |
| OOD BIPIA Positive Char-Span F1 (@0,50) | 0,501 |
| OOD NotInject Over-Defense FPR (@0,50) | 0,289 |
| OOD deepset Doc F1 (@0,50) | 0,524 |
| OOD Terse Tool-Output Doc ROC-AUC | 0,871 |
| Held-Out rgeada JSON Tool-Response Test Doc ROC-AUC (fuente in-distribution) | 0,9992 |
| Held-Out rgeada JSON Test Char-Span IoU (@0,50) | 0,818 |

El conjunto de evaluación citado es "multi-suite-eval" combinando Zero-Shot OOD Suites (BIPIA, NotInject, deepset, Multi, TerseTool y 3.2K Needle) y un test retenido de rgeada. No hay comparaciones numéricas con otros modelos en la información disponible.

## Requisitos de hardware
- VRAM/CPU: al tratarse de un encoder de 32 M, la inferencia es directamente viable en CPU. ONNX FP32 ocupa 122,4 MB y ONNX FP16 61,3 MB; en GPU la huella ronda los pocos centenares de MB con overhead de runtime.
- GPU recomendadas: cualquiera de gama consumer moderna sirve (RTX 3060 o superior); en entornos de producción se puede escalar a L4, T4, A100 o H100 si el volumen de peticiones es alto, aunque no es necesario para inferencia básica.
- Cabe en GPU consumer y también en dispositivos sin GPU: CPU de servidor y navegador con WebAssembly.
- Opciones de despliegue: `transformers` (con `attn_implementation="eager"` para alinear resultados con los exports ONNX), ONNX Runtime, SDK `tamarillo-guardrails` (instalable con extra `[onnx]`), Transformers.js para JS/WASM, y despliegue embebido en el espacio de demo en navegador. vLLM/TGI/Ollama no son el objetivo natural de un token-classification, aunque podrían servirse mediante endpoints compatibles vía plantillas propias.
- Latencia y throughput: 9,4 ms en CPU (64 tokens, FP32 ONNX) y 11,2 ms en CPU con FP16 ONNX/WASM, según el autor. No hay datos de throughput agregado.

## Comparativa con modelos similares
No se han publicado datos que permitan comparar numéricamente este modelo con alternativas directas en la información disponible. Se ofrece un cuadro cualitativo con modelos del mismo enfoque, indicando "no disponible" donde no hay cifras verificables:

| Modelo | Parametros | Tarea | Contexto | Licencia | Comparativa de rendimiento |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-tiny-en | 32,0 M | Detección de spans de injection | no disponible | Apache 2.0 | Ver tabla de benchmarks |
| ProtectAI deberta-v3-base prompt injection | no disponible en la informacion | Clasificación de texto (no spans) | no disponible | no disponible | No disponible |
| LLM guardianes tipo Llama Guard | 8.000 M+ | Clasificación generativa de safety | no disponible | Licencia por modelo | No disponible |

Se señala como diferencia estructural frente a guardianes basados en LLM generativo el orden de magnitud en tamaño (32 M frente a miles de millones), lo que permite latencia en milisegundos en CPU, a cambio de restricción a una tarea binaria/multi-span en inglés y sin salida razonada.

## Limitaciones y advertencias
- Solo inglés: el modelo está etiquetado con `language: en`; no cubre inyecciones en castellano ni en otros idiomas.
- Modelo discriminativo, no generativo: no puede explicar decisiones ni razonar; solo devuelve etiquetas y confidencias.
- Tasa de falsos positivos no triviales en escenarios adversariales "casi legítimos": en la suite NotInject el autor reporta un FPR de 0,289 con umbral 0,50.
- Los datos de benchmark son declarados por el autor (`verified: false`) y corresponden a un modelo entrenado en 2026-11; la validez fuera de las suites evaluadas no está demostrada.
- La mejora reportada del "v4 clean-room" se mide frente a versiones previas del propio autor, no frente a soluciones de terceros.
- Licencia Apache 2.0 permite uso comercial, pero el cumplimiento de los términos de los datasets de origen recae en el usuario; la model card asegura que la v4 eliminó datasets solo de investigación, extremo no verificable de forma independiente.
- El modelo no detecta todo tipo de inyección: ataques que evaden la tokenización o codificaciones inusuales pueden escapar. No se han publicado pruebas adversariales dirigidas contra este guard en sí.
- Es un componente de defensa en profundidad: no sustituye a aislamiento de herramientas, validación de esquemas ni control de permisos.
- Al ser un encoder de 32 M, la calidad del span (IoU 0,489 en BIPIA, 0,818 en rgeada) muestra que en OOD la redacción puede ser imprecisa, potencialmente recortando contexto legítimo o dejando parte del paylod malicioso.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Demo en Space (WASM): https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Dataset Nemotron Agentic Indirect Prompt Injection: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset Nemotron Jailbreak Robustness: https://huggingface.co/datasets/nvidia/Nemotron-RL-Jailbreak-Robustness-v1
- Dataset rgeada tool-response-injections: https://huggingface.co/datasets/rgeada/tool-response-injections
- Dataset 3nesdeniz agentic-prompt-injection-5k: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-5k
- Dataset microsoft/llmail-inject-challenge: https://huggingface.co/datasets/microsoft/llmail-inject-challenge
