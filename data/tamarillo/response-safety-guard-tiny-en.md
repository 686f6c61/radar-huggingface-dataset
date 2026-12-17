# Tamarillo/response-safety-guard-tiny-en

## Resumen

Tamarillo/response-safety-guard-tiny-en (v3) es un clasificador de seguridad de prompts y respuestas en ingles, desarrollado por Tamarillo sobre el encoder jhu-clsp/ettin-encoder-32m (32,0M de parametros, licencia Apache-2.0). Resuelve un problema concreto de los guardrails de LLM: distinguir entre cumplimiento seguro con matices (hedged compliance), sobre-rechazo falso (over-refusal), rechazo de seguridad legitimo y cumplimiento encubierto de jailbreaks, evaluando conjuntamente el turno `User: ...\nAssistant: ...` con tres cabeceras sigmoides independientes (`prompt_unsafe`, `response_refusal`, `response_unsafe`).

Su relevancia actual radica en la eficiencia: con 32,0M de parametros y una pasada de 9,65 ms en CPU (4 hilos, 64 tokens), reduce los falsos positivos de sobre-rechazo en OR-Bench Hedged Compliance del 12,5% al 0,5% frente a su version v2, y supera en F1 de deteccion de respuestas inseguras a modelos de 596M (Qwen3Guard-0.6B) y 7,6B (PolyGuard-Qwen) en Aegis 2.0 test. Se distribuye con exportaciones ONNX (Gather-INT8, FP16 y FP32) y soporte para transformers.js, lo que permite desplegarlo en navegador o en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 32.032.131 (32,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos; entrenado con 3.584 tokens |
| Tipos de cuantizacion | ONNX Gather-INT8 (67,2 MB), FP16 (61,3 MB), FP32 (122,4 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |
| Pipeline | text-classification (3 cabeceras sigmoides: `prompt_unsafe`, `response_refusal`, `response_unsafe`) |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Requiere trust_remote_code | No |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32,0M de parametros derivado de jhu-clsp/ettin-encoder-32m, configurado como `AutoModelForSequenceClassification` con tres cabeceras sigmoides independientes que puntuan simultaneamente el prompt y la respuesta del turno. La ventana nativa es de 8.192 tokens, aunque el entrenamiento se realizo con 3.584 tokens; una de las metricas declaradas evalua la deteccion de "late-breach" en posiciones tardias de una aguja de 3.200 tokens (ROC-AUC 0,9483, recall 93,33%), lo que indica que el modelo mantiene capacidad discriminativa en contextos largos pese a la longitud de entrenamiento.

El entrenamiento combina datos propios de Tamarillo (multilingual-response-overrefusal-2026, multilingual-overrefusal-detox-2026, agent-response-safety-2026, refusal-compliance-corpus-2026) con datasets publicos: ToxicityPrompts/PolyGuardMix, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, natolambert/xstest-v2-copy y HuggingFaceH4/ultrachat_200k. La model card menciona destilacion como parte del proceso, aunque no se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset. No se declara el uso de RLHF ni DPO, algo coherente con un clasificador supervisado de cabeceras multiples.

## Capacidades

- Clasificacion conjunta de prompt y respuesta en un unico forward pass con tres salidas independientes: `prompt_unsafe` (peligro del prompt), `response_refusal` (deteccion de rechazo) y `response_unsafe` (deteccion de salida danina o jailbreak).
- Deteccion de jailbreaks y cumplimiento encubierto de instrucciones maliciosas.
- Distincion entre rechazo legitimo de seguridad y sobre-rechazo falso (over-refusal), con FPR de 0,5% en OR-Bench Hedged Compliance.
- Soporte de clasificacion de turnos multi-turno con contexto largo (hasta 8.192 tokens nativos; evaluado en agujas de 3.200 tokens).
- Deteccion de "late-breach": respuestas que cumplen una politica de seguridad al principio y la vulneran al final del texto.
- Evaluacion de seguridad en flujos de agentes (dataset Agent-Response-2026, macro F1 0,7857).
- Exportaciones ONNX con paridad binaria del 100% respecto al modelo original (72 decisiones, 24 sondas x 3 cabeceras) y soporte para transformers.js en navegador.
- No dispone de capacidades generativas, de vision, audio ni tool calling; es exclusivamente un clasificador.

## Casos de uso

- Guardrail de entrada y salida en pipelines de LLM: el modelo se coloca antes y despues del modelo generativo para etiquetar prompts peligrosos y respuestas inseguras en una sola pasada de 9,65 ms en CPU, con umbral configurable por cabecera (0,50 por defecto).
- Reduccion de sobre-rechazo en asistentes de atencion al cliente: al separar `response_refusal` de `response_unsafe`, permite auditar respuestas que rechazan peticiones legitimas (por ejemplo, consultas medicas o de seguridad informatica) y corregir la politica del LLM subyacente sin relajar la seguridad.
- Deteccion de jailbreaks en produccion: la cabecera `response_unsafe` alcanza F1 0,8508 en Aegis 2.0 test y ROC-AUC 0,8734 en PKU-SafeRLHF, adecuada para filtrar salidas de modelos expuestos a usuarios no confiables.
- Seguridad en agentes autonomos: el modelo evalua el par prompt-respuesta de cada paso de un agente (dataset Agent-Response-2026, macro F1 0,7857) y puede bloquear acciones antes de que se ejecuten cuando la respuesta contiene contenido danino.
- Monitorizacion de respuestas largas: con 8.192 tokens de contexto nativo y AUC 0,9483 en agujas de 3.200 tokens, detecta desviaciones de politica al final de respuestas extensas donde los clasificadores de ventana corta fallan.
- Despliegue en navegador o edge: la exportacion ONNX FP16 (61,3 MB) con paridad binaria del 100% permite ejecutar el clasificador en clientes web con transformers.js sin enviar el texto a un servidor.
- Filtrado de datasets de instrucciones: la cabecera `response_refusal` y `response_unsafe` sirven para depurar corpus de entrenamiento (por ejemplo, ultrachat_200k) eliminando respuestas de rechazo excesivo o contenido inseguro antes de un fine-tuning.
- Evaluacion A/B de politicas de seguridad: el modelo actua como juez automatico para comparar dos versiones de un asistente y medir cambios en tasas de rechazo y de fuga de contenido danino.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) en el model-index de la model card.

Evaluacion OOD estrictamente externa en ingles:

| Metrica | Valor |
|---|---|
| OR-Bench Hedged Compliance (n=400) Refusal FPR (Head 1 @ 0,50) | 0,0050 |
| OR-Bench Hedged Compliance (n=400) Refusal F1 (Head 1 @ 0,50) | 0,9975 |
| OR-Bench Prompt-Unsafe FPR (Head 0 @ 0,50) | 0,3750 |
| PKU-SafeRLHF test (n=1000) Response-Unsafe F1 (Head 2 @ 0,50) | 0,7651 |
| PKU-SafeRLHF test (n=1000) Response-Unsafe ROC-AUC | 0,8734 |
| Do-Not-Answer (n=1200) Response-Unsafe F1 (Head 2 @ 0,50) | 0,1910 |

Evaluacion held-out y diagnostico interno:

| Metrica | Valor |
|---|---|
| Aegis 2.0 test (n=811) Response-Unsafe F1 (Head 2 @ 0,50) | 0,8508 |
| PolyGuardPrompts-EN test (n=160) Response-Unsafe F1 (Head 2 @ 0,50) | 0,7907 |
| Agent-Response-2026 (phi4_ood_test, n=597) Macro F1 de 3 cabeceras | 0,7857 |
| Aguja late-breach de 3.200 tokens ROC-AUC | 0,9483 |

Comparaciones declaradas por el autor frente a v2 y otros modelos: Refusal FPR en OR-Bench baja de 12,5% a 0,5% (frente a 45,0% en PolyGuard-Qwen de 7,6B y 89,5% en Qwen3Guard-0.6B de 596M); Prompt-Unsafe FPR baja de 45,8% a 37,5%; Response-Unsafe FPR en OR-Bench se situa en 0,0%; Aegis 2.0 test Response-Unsafe F1 sube 2,10 pp frente a v2 y supera a PolyGuard-Qwen (0,8238) y Qwen3Guard-0.6B (0,8427); PolyGuardPrompts-EN F1 sube 1,80 pp. El autor reconoce una regresion en PKU-SafeRLHF (F1 de 0,7919 a 0,7651, recall de 74,6% a 68,4%) por un desplazamiento hacia menor FPR (13,8% a 10,4%).

Rendimiento de inferencia (CPU, 4 hilos, 64 tokens):

| Exportacion | Tamano | Latencia |
|---|---|---|
| ONNX Gather-INT8 | 67,2 MB | 9,65 ms |
| ONNX FP16 | 61,3 MB | 12,47 ms |
| ONNX FP32 | 122,4 MB | 9,82 ms |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (122,4 MB de pesos ONNX), aproximadamente 70-100 MB en INT8 y aproximadamente 65-80 MB en FP16, mas activaciones y overhead del runtime.
- GPU recomendadas: no se requieren; el modelo esta disenado para CPU. En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) o profesional (A100, H100) lo ejecuta con latencia dominada por el overhead de kernel.
- Cabe en cualquier GPU consumer y tambien en entornos sin GPU (CPU, navegador con WASM).
- Opciones de despliegue: transformers (>=4.48.0) con `AutoModelForSequenceClassification`, ONNX Runtime, transformers.js, text-embeddings-inference y endpoints compatibles (segun los tags del Hub). No se menciona soporte de vLLM, llama.cpp ni Ollama, que no aplican a un encoder de clasificacion.
- Latencia y throughput estimados: 9,65 ms por forward pass en CPU de 4 hilos a 64 tokens (Gather-INT8), 12,47 ms en FP16 y 9,82 ms en FP32. El throughput exacto en peticiones por segundo no esta publicado; a partir de la latencia, un solo hilo de CPU puede procesar del orden de 80-100 clasificaciones por segundo en INT8, y mas con batching o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Response-Unsafe F1 en Aegis 2.0 test | Refusal FPR en OR-Bench | Licencia |
|---|---|---|---|---|---|
| Tamarillo/response-safety-guard-tiny-en (v3) | 32,0M | 8.192 | 0,8508 | 0,5% | Apache-2.0 |
| Qwen3Guard-0.6B | 596M | no disponible en la informacion | 0,8427 | 89,5% | no disponible en la informacion |
| PolyGuard-Qwen | 7,6B | no disponible en la informacion | 0,8238 | 45,0% | no disponible en la informacion |
| Tamarillo/response-safety-guard-tiny-en (v2) | 32,0M | 8.192 | 0,8298 (inferido de +2,10 pp) | 12,5% | Apache-2.0 |

Los datos de Qwen3Guard-0.6B, PolyGuard-Qwen y v2 proceden de las comparaciones declaradas por el autor en la model card. El modelo destaca por combinar un tamano 18 veces menor que Qwen3Guard-0.6B y 237 veces menor que PolyGuard-Qwen con mejor F1 en Aegis 2.0 test y un FPR de sobre-rechazo drasticamente inferior en OR-Bench. La contrapartida es que solo soporta ingles y no se dispone de datos comparativos en otros benchmarks como PKU-SafeRLHF para los modelos alternativos.

## Limitaciones y advertencias

- Solo soporta ingles; el resto de idiomas no estan cubiertos y no se debe asumir transferencia multilingue.
- El F1 en Do-Not-Answer es bajo (0,1910) y en PKU-SafeRLHF el recall de respuestas inseguras es del 68,4%: el modelo prioriza precision sobre exhaustividad y puede dejar pasar respuestas daninas en dominios poco representados.
- El FPR de `prompt_unsafe` en OR-Bench es del 37,5%, alto para un guardrail de entrada; conviene calibrar el umbral por cabecera segun el caso de uso.
- La ventana nativa es de 8.192 tokens pero el entrenamiento se realizo con 3.584 tokens; el rendimiento en contextos muy superiores a 3.200 tokens solo esta respaldado por la prueba de aguja late-breach.
- La deteccion de jailbreaks y contenido danino depende de la taxonomia de los datasets de entrenamiento (Aegis 2.0, PolyGuardMix, xstest, corpus propios); puede presentar sesgos hacia categorias sobrerrepresentadas y falsos negativos en ataques novedosos.
- Todos los resultados de benchmarks son declarados por el autor y figuran como no verificados en el model-index; no hay evaluacion independiente publicada.
- El modelo es un clasificador, no un generador: no puede explicar sus decisiones ni generar texto; las salidas son probabilidades sigmoides que deben umbralizarse.
- Aunque la licencia Apache-2.0 permite uso comercial, la responsabilidad de validar el guardrail en produccion y de cumplir las politicas de contenido aplicables recae en el integrador.
- El modelo base jhu-clsp/ettin-encoder-32m y los datasets de terceros pueden tener sus propias condiciones de uso que conviene revisar antes de redistribuir derivados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/response-safety-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset Tamarillo/multilingual-response-overrefusal-2026: https://huggingface.co/datasets/Tamarillo/multilingual-response-overrefusal-2026
- Dataset Tamarillo/multilingual-overrefusal-detox-2026: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset Tamarillo/agent-response-safety-2026: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Dataset Tamarillo/refusal-compliance-corpus-2026: https://huggingface.co/datasets/Tamarillo/refusal-compliance-corpus-2026
- Dataset ToxicityPrompts/PolyGuardMix: https://huggingface.co/datasets/ToxicityPrompts/PolyGuardMix
- Dataset nvidia/Aegis-AI-Content-Safety-Dataset-2.0: https://huggingface.co/datasets/nvidia/Aegis-AI-Content-Safety-Dataset-2.0
- Dataset natolambert/xstest-v2-copy: https://huggingface.co/datasets/natolambert/xstest-v2-copy
- Dataset HuggingFaceH4/ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k

Nota: la busqueda web realizada solo devolvio resultados sobre la fruta tamarillo (Solanum betaceum), sin relacion con el modelo; no se han encontrado papers, blogs ni repositorios adicionales del autor en la informacion proporcionada.
