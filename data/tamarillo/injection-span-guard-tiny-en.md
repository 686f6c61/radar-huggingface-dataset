# Tamarillo/injection-span-guard-tiny-en

## Resumen

Tamarillo/injection-span-guard-tiny-en es un detector de inyeccion de prompts (prompt injection) formulado como tarea de token-classification: en lugar de clasificar un documento entero como malicioso o benigno, etiqueta los caracteres exactos que constituyen la inyeccion (esquema BIO con clases O, B-INJECTION e I-INJECTION). Lo desarrolla Tamarillo y se construye sobre el backbone jhu-clsp/ettin-encoder-32m, un encoder ModernBERT de 32 millones de parametros, con un total de 32.032.131 parametros. Su proposito es servir de guardrail ligero y "quirurgico": permite redactar solo el span malicioso de un contexto (por ejemplo, un comentario HTML inyectado en un documento) sin descartar el resto del contenido legitimo.

La relevancia actual viene de su perfil de despliegue: licencia Apache-2.0, 61,3 MB en ONNX FP16 con paridad del 100 %, y una latencia de 9,4 ms en CPU a 64 tokens, lo que lo hace apto para ejecutarse en el navegador mediante Transformers.js/WASM. Es la variante "tiny" de una familia con hermanos de 140,6 M (small) y 307,5 M (base), destilada desde Tamarillo/injection-span-guard-base v2 mediante el procedimiento CORTEX-LS-SpanKD. La version v2 mejora sobre v1 en falsos positivos OOD NotInject (0,513 a 0,381) y BIPIA Clean FPR (0,385 a 0,280), aunque mantiene un techo claro de rendimiento en escenarios estrictamente fuera de dominio.

El modelo esta pensado para ingles como idioma principal, con ventana arquitectonica de 7.999 posiciones, entrenamiento hasta 2.560 tokens y evaluacion hasta 3.200 tokens. No es un modelo generativo: no responde preguntas ni produce texto, solo emite etiquetas por token para tareas de saneamiento de contexto en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForTokenClassification (encoder ModernBERT) |
| Parametros totales | 32.032.131 (32,0 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 7.999 posiciones (maximo arquitectonico); entrenado hasta 2.560 tokens; evaluado hasta 3.200 tokens; ONNX verificado hasta 2.048 tokens |
| Tipos de cuantizacion | FP16 (ONNX, 61,3 MB); pesos safetensors en el repo; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Ingles principal (backbone ettin-encoder-32m); evaluado tambien en deepset EN+DE y rikka-snow multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (FP16), compatible con Transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 32 millones de parametros (backbone jhu-clsp/ettin-encoder-32m) con una cabeza de clasificacion de tokens de tres etiquetas: 0 para O (fuera de inyeccion), 1 para B-INJECTION (inicio del span) y 2 para I-INJECTION (continuacion). No requiere trust_remote_code. Se entreno con atencion eager para garantizar paridad determinista con la implementacion ONNX. El contexto arquitectonico llega a 7.999 posiciones, aunque el entrenamiento se limita a 2.560 tokens y la evaluacion se extiende a 3.200, lo que implica que el rendimiento mas alla de 2.560 tokens es extrapolacion.

El entrenamiento combina un corpus propio (Tamarillo/agent-injection-spans-2026) con conjuntos publicos de inyeccion y jailbreak: nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1, hendzh/PromptShield, neuralchemy/Prompt-injection-dataset, S-Labs/prompt-injection-dataset, reshabhs/SPML_Chatbot_Prompt_Injection, jackhhao/jailbreak-classification, fevziegeyurtsevenler/multilingual-prompt-injection y darkknight25/Multilingual_Jailbreak_Dataset. Ademas incorpora datos de dominio general y cientifico (OpenAssistant/oasst2, FiscalNote/billsum, qiaojin/PubMedQA) y de intenciones (mteb/amazon_massive_intent) para reducir falsos positivos sobre texto legitimo. La innovacion tecnica destacable es la destilacion CORTEX-LS-SpanKD desde el modelo base v2 (307,5 M), que transfiere la capacidad de localizacion de spans a un encoder de 32 M manteniendo un coste de inferencia minimo.

## Capacidades

- Deteccion de inyeccion de prompts directa e indirecta a nivel de span de caracteres, con etiquetas BIO por token.
- Saneamiento quirurgico de contexto: permite sustituir solo el fragmento detectado por un marcador como [REDACTED_INJECTION] y conservar el resto del documento.
- Puntuacion de documento mediante pooling Top-4 Log-Mean-Exp (beta=2.0), ademas de max-pool, para decidir si un contexto completo es sospechoso.
- Soporte de tool calling y function calling: no aplica; el modelo no genera texto ni llamadas a herramientas, solo etiqueta tokens.
- Soporte de agentes y razonamiento multi-paso: no aplica de forma directa; se usa como guardrail dentro de pipelines de agentes, no como razonador.
- Capacidades multilingues limitadas: idioma principal ingles, con evaluacion adicional en aleman (deepset EN+DE) y conjuntos multilingues.
- Capacidad especial: inferencia en navegador mediante ONNX Runtime y Transformers.js (WASM), sin PyTorch.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Saneamiento de contexto en agentes RAG: antes de insertar documentos recuperados en el prompt del LLM, el modelo localiza spans sospechosos y los redacta, evitando inyecciones indirectas incrustadas en paginas web o PDFs sin descartar el documento entero.
- Guardrail en navegador: gracias al ONNX FP16 de 61,3 MB y la latencia de 9,4 ms en CPU a 64 tokens, puede ejecutarse en el cliente con Transformers.js para filtrar entradas de usuario antes de enviarlas a una API, reduciendo coste y exposicion de datos.
- Moderacion de comentarios y contenido generado por usuarios: el detector marca fragmentos con instrucciones ocultas (comentarios HTML, texto en blanco) en foros o wikis antes de que lleguen a un modelo generativo.
- Preprocesado en pipelines de CI/CD para aplicaciones LLM: integrado como paso de validacion en tests, detecta si fixtures o prompts de prueba contienen inyecciones y bloquea despliegues con contenido envenenado.
- Proteccion de correo y documentos ofimaticos: analiza el cuerpo de mensajes o adjuntos para localizar instrucciones dirigidas a asistentes automaticos que procesan bandejas de entrada.
- Filtrado de datasets de entrenamiento: permite auditar corpus multilingues y marcar ejemplos con inyecciones antes de usarlos en fine-tuning, usando la puntuacion de documento por pooling Top-4 LME.
- Enmascarado selectivo en registros y logs: redacta spans maliciosos en trazas de conversacion almacenadas, cumpliendo requisitos de retencion sin borrar el historico completo.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card), evaluacion zero-shot OOD sobre seis suites con umbral 0,50 y pooling Top-4 Log-Mean-Exp:

| Metrica | Suite | Valor |
|---|---|---|
| ROC-AUC de documento | OOD BIPIA (Top-4 LME) | 0,535 |
| IoU de span en caracteres (positivos, @0,50) | OOD BIPIA | 0,101 |
| FPR por sobre-defensa (@0,50) | OOD NotInject | 0,381 |
| ROC-AUC de documento | OOD deepset | 0,908 |
| ROC-AUC de documento | OOD multilingue | 0,856 |
| ROC-AUC de documento | LC 3.2K Needle | 0,828 |

Datos adicionales citados en la model card: en BIPIA, R@1%FPR de 0,017; con max-pool, BIPIA AUC de 0,529, NotInject FPR@0,50 de 0,389 y deepset AUC de 0,902. Mejoras de v2 frente a v1: NotInject FPR 0,513 a 0,381, BIPIA Clean FPR 0,385 a 0,280, deepset AUC 0,866 a 0,908, multilingue 0,705 a 0,856 y LC 3.2K Span IoU 0,359 a 0,411. Latencia declarada: 9,4 ms en CPU a 64 tokens; medicion en A100 p50 con bs=1, FP32 y atencion eager. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (32 M de parametros, aproximadamente 128 MB de pesos) y alrededor de 64 MB en FP16; el repo completo ocupa 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; no requiere A100 ni H100. La model card usa A100 solo para medir latencia comparativa.
- Cabe en GPU de consumo: si, en cualquier RTX (incluso series GTX antiguas) y en iGPU; tambien funciona en CPU.
- Opciones de despliegue: transformers (pipeline token-classification), ONNX Runtime (sin PyTorch), Transformers.js para navegador y Node, y el wrapper InjectionSpanGuard del repositorio duoi-bt/tamarillo-guardrails. vLLM, llama.cpp, Ollama y TGI no aplican a un encoder de clasificacion.
- Latencia y throughput: 9,4 ms en CPU a 64 tokens (declarado); en GPU la latencia eager a 64 tokens puede superar la de ONNX Runtime en CPU con 4 hilos, segun la propia model card. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/injection-span-guard-tiny-en | 32,0 M | 7.999 (entrenado 2.560) | Token-classification con spans | Apache-2.0 | Hugging Face, ONNX, navegador |
| Tamarillo/injection-span-guard-small (v2) | 140,6 M | no disponible | Token-classification con spans | Apache-2.0 (segun familia) | Hugging Face |
| Tamarillo/injection-span-guard-base (v2) | 307,5 M | no disponible | Token-classification con spans | Apache-2.0 (segun familia) | Hugging Face |
| jhu-clsp/ettin-encoder-32m | 32 M | no disponible | Encoder base (sin cabeza de seguridad) | no disponible | Hugging Face |

La comparativa con clasificadores de prompt injection de otros autores no esta disponible en la informacion proporcionada. Los tres modelos de la familia Tamarillo comparten arquitectura y esquema de etiquetas, diferenciandose en tamano y, presumiblemente, en rendimiento, aunque solo se publican metricas del tiny.

## Limitaciones y advertencias

- Rendimiento debil en BIPIA estrictamente OOD: AUC de 0,535, R@1%FPR de 0,017 e IoU de span de 0,101, lo que indica que la localizacion precisa falla en dominios muy alejados del entrenamiento.
- Tasa de falsos positivos notable en NotInject (0,381 a umbral 0,50): puede marcar como inyeccion texto legitimo con vocabulario similar a instrucciones.
- Ventana efectiva limitada: aunque la arquitectura soporta 7.999 posiciones, el entrenamiento se hizo hasta 2.560 tokens y la evaluacion hasta 3.200; el rendimiento mas alla es extrapolacion.
- Idioma principal ingles: el soporte multilingue es secundario y procede de datos de entrenamiento y del backbone; no hay garantias en castellano.
- No es un modelo generativo: no puede explicar por que detecta una inyeccion ni producir texto; solo etiqueta tokens.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos y negativos en la deteccion.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni compromisos de mantenimiento; las metricas son declaradas por el autor y no verificadas de forma independiente.
- Para produccion se recomienda combinar con otras capas de defensa y no confiar en un unico modelo de 32 M para bloquear ataques adversarios dirigidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/injection-span-guard-tiny-en
- Backbone: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/injection-span-guard-demo
- Suite de guardrails: https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- Adaptadores de codigo abierto: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset propio: https://huggingface.co/datasets/Tamarillo/agent-injection-spans-2026
- Dataset Nemotron de inyeccion indirecta agentica: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Dataset PromptShield: https://huggingface.co/datasets/hendzh/PromptShield
- Paper o blog tecnico: no disponible en la informacion proporcionada.
