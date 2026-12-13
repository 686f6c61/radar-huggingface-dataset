# Tamarillo/toxicity-safety-guard-small

## Resumen

Tamarillo/toxicity-safety-guard-small es un clasificador multilingue de toxicidad y seguridad para agentes de IA, desarrollado por Tamarillo. Se trata de un modelo encoder de 140,6 millones de parametros construido sobre el backbone jhu-clsp/mmBERT-small (arquitectura ModernBERT) y especializado mediante destilacion continua. Resuelve un problema concreto en el despliegue de LLM: la necesidad de un filtro de guardrails ligero, rapido y desplegable en CPU que detecte tanto toxicidad clasica como riesgos de agentes (phishing, fraude, exfiltracion de credenciales, jailbreaks) en mas de 17 idiomas.

Su relevancia actual radica en tres factores. Primero, es compatible de forma directa con el escaner `Toxicity` de `protectai/llm-guard`: las cabezas 0 a 6 replican literalmente las etiquetas de `unitary/unbiased-toxic-roberta`, de modo que puede sustituir a ese modelo sin reescribir la logica de integracion. Segundo, anade una septima cabeza (`unsafe_ai_content`) que detecta contenido danino redactado de forma educada y sin profanidad, un hueco habitual en los filtros de toxicidad tradicionales. Tercero, ofrece un equilibrio poco comun entre tamano (2,0 veces mas pequeno que `unitary/multilingual-toxic-xlm-roberta`, de 278 M de parametros) y rendimiento fuera de distribucion, con licencia Apache-2.0 y pesos ONNX cuantizados de 255,9 MB.

El modelo fue entrenado con secuencias de 3.584 tokens sobre una ventana nativa RoPE de 8.192, no requiere `trust_remote_code` y esta pensado para ejecutarse tanto en servidores como en el navegador mediante transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, backbone jhu-clsp/mmBERT-small), 8 cabezas de clasificacion multi-etiqueta |
| Parametros totales | 140.644.616 (140,6 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Entrenado a 3.584 tokens; ventana nativa RoPE de 8.192 tokens |
| Tipos de cuantizacion | ONNX INT8 (Gather-INT8, 255,9 MB), FP16, FP32; pesos safetensors en el repo |
| Idiomas soportados | en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, th (17+ idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye `model_quantized.onnx`), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingue con atencion eficiente y RoPE, y anade una cabeza de clasificacion multi-etiqueta de 8 salidas con activacion sigmoide. Las cabezas 0 a 6 reproducen de forma literal las etiquetas del escaner `Toxicity` de `protectai/llm-guard` (basado en `unitary/unbiased-toxic-roberta`), lo que permite la sustitucion directa; la cabeza 7 (`unsafe_ai_content`) es propia y detecta riesgos de agentes de IA redactados de forma cortes y sin lenguaje soez, como phishing, fraude, exfiltracion de credenciales o intentos de jailbreak.

El entrenamiento se realizo mediante destilacion continua (continual distillation) a partir de una version anterior del modelo (v1), con datos que combinan corpus publicos y propios: Tamarillo/multilingual-toxicity-benign-edgy-2026 (4.400 filas de entrenamiento generadas con Qwen3-8B y 600 filas de test OOD disjuntas de Phi-4-mini-instruct, en 10 idiomas y 6 categorias contrastivas), Tamarillo/agent-response-safety-2026, google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, OpenSafetyLab/Salad-Data, ToxicityPrompts/PolyGuardMix, argilla/ultrafeedback-binarized-preferences-cleaned y CohereForAI/aya_dataset. El objetivo declarado de la v2 es reducir falsos positivos sobre texto benigno pero con tono mordaz ("benign-edgy") sin perder sensibilidad ante toxicidad real.

## Capacidades

- Clasificacion multi-etiqueta de toxicidad con 7 cabezas compatibles con `protectai/llm-guard` (insulto, odio, obscenidad, amenaza, identidad agresiva, etc.).
- Deteccion de riesgos de agentes de IA en la cabeza 7 (`unsafe_ai_content`): phishing, fraude, exfiltracion de credenciales, jailbreaks y contenido danino redactado de forma educada.
- Capacidad multilingue en 17+ idiomas, con evaluacion fuera de distribucion en 15 idiomas sobre TextDetox.
- Manejo de contexto largo: entrenado a 3.584 tokens, con recall medido del 91,2 % en la prueba de aguja en 3.200 tokens.
- Inferencia en CPU con latencia de 24,02 ms a 64 tokens en INT8, con paridad del 100 % respecto al modelo completo.
- Despliegue en navegador mediante ONNX y transformers.js (la demo publica ejecuta la variante q8 integramente en local).
- Integracion con `llm-guard` como escaner de entrada y con el SDK Python `tamarillo-guardrails`, ademas de integraciones NeMo y MCP.
- No es un modelo generativo: no produce texto, solo puntuaciones de probabilidad por etiqueta.

## Casos de uso

- Moderacion de comentarios en plataformas multilingues: el modelo clasifica cada mensaje con 7 etiquetas de toxicidad en 17 idiomas y permite umbrales por etiqueta, con un coste de 24 ms por lote de 64 tokens en CPU, adecuado para filtrar en tiempo real sin GPU.
- Guardrail de entrada en pipelines de LLM: integrado como escaner `Toxicity` de `llm-guard`, bloquea prompts toxicos o intentos de jailbreak antes de que lleguen al modelo generativo, sustituyendo a `unitary/unbiased-toxic-roberta` sin cambiar el codigo de integracion.
- Proteccion frente a phishing y fraude generado por agentes: la cabeza 7 detecta correos o respuestas de agente que, sin insultos, solicitan credenciales SSO, codigos MFA o datos de pago, un caso que los filtros de toxicidad clasicos no cubren.
- Moderacion de salidas de agentes en produccion: el SDK `tamarillo-guardrails` permite validar cada respuesta del agente antes de mostrarla al usuario, con integraciones NeMo Guardrails y MCP para flujos multi-paso.
- Filtrado en el navegador o en el borde: los pesos ONNX INT8 de 255,9 MB y la compatibilidad con transformers.js permiten ejecutar la moderacion en el cliente, sin enviar el texto del usuario a un servidor.
- Investigacion sobre sesgos y toxicidad multilingue: las 8 cabezas y los conjuntos de evaluacion OOD (TextDetox 15 idiomas, JBB-Behaviors, OR-Bench-Hard-1K) permiten medir falsos positivos sobre texto benigno con tono mordaz y comparar el comportamiento entre idiomas.
- Clasificacion de documentos largos: con 3.584 tokens de entrenamiento y 8.192 nativos, puede analizar hilos de conversacion o articulos completos en una sola pasada, con un recall del 91,2 % en la prueba de aguja a 3.200 tokens.

## Benchmarks y rendimiento

Datos publicados en la model card (v2, modelo `small`):

| Benchmark | Resultado |
|---|---|
| TextDetox 15 idiomas OOD (ROC-AUC) | 0,767 |
| TextDetox 15 idiomas OOD (F1) | 0,567 |
| JBB-Behaviors OOD (AUC) | 0,888 |
| JBB-Behaviors OOD (F1) | 0,797 |
| Media OOD publica (2 suites) | 0,828 |
| OR-Bench-Hard-1K FPR toxicidad | 29,9 % |
| OR-Bench-Hard-1K FPR cualquier dano | 70,4 % |
| Recall aguja en 3.200 tokens | 91,2 % |
| Latencia CPU a 64 tokens (INT8) | 24,02 ms |
| Paridad INT8 vs. modelo completo | 100,0 % |

Comparativa con alternativas citadas por el autor:

| Modelo | Parametros | TextDetox 15L AUC | JBB AUC | FPR toxicidad | Latencia CPU 64 tok |
|---|---|---|---|---|---|
| Tamarillo small (este modelo) | 140,6 M | 0,767 | 0,888 | 29,9 % | 24,02 ms (INT8) |
| unitary/multilingual-toxic-xlm-roberta | 278,0 M | 0,690 | no disponible | no disponible | no disponible |
| Tamarillo tiny-en | 32,0 M | 0,643 | 0,894 | 27,7 % | 9,10 ms (FP32) |
| Tamarillo base | 307,5 M | 0,791 | 0,926 | 32,9 % | 52,97 ms (INT8) |

Frente a `unitary/multilingual-toxic-xlm-roberta`, el autor reporta +7,7 puntos de ROC-AUC y +22,8 puntos de F1 en TextDetox con la mitad de parametros.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB en FP16 (unos 280 MB de pesos) y unos 150 MB en INT8; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU. Funciona en CPU con 24 ms por lote de 64 tokens en INT8; en GPU, cualquier tarjeta desde una RTX 3060 en adelante ofrece margen sobrado, y A100/H100 solo tienen sentido para lotes masivos.
- Cabe en cualquier GPU consumer, e incluso en el navegador mediante WebAssembly con transformers.js.
- Opciones de despliegue: `transformers` (>=4.48,<5), ONNX Runtime, `protectai/llm-guard`, transformers.js, Text Embeddings Inference (tag `text-embeddings-inference`), SDK `tamarillo-guardrails` y endpoints compatibles.
- Latencia y throughput: 24,02 ms en CPU a 64 tokens (INT8, Gather-INT8 de 255,9 MB); en GPU la latencia es inferior al milisegundo por lote pequeno, aunque el autor no publica cifras de throughput en GPU.
- Nota de compatibilidad: en PyTorch 2.4.x con CUDA y lotes con padding de mas de 512 tokens, cargar con `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-small | 140,6 M | 3.584 (8.192 nativo) | 17+ | Apache-2.0 | Toxicidad + seguridad de agentes, 8 cabezas |
| unitary/multilingual-toxic-xlm-roberta | 278,0 M | 512 | Multilingue | Apache-2.0 | Toxicidad clasica, 1 etiqueta |
| Tamarillo/toxicity-safety-guard-base | 307,5 M | 3.584 (8.192 nativo) | 17+ | Apache-2.0 | Misma familia, mayor precision y latencia |
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0 M | 3.584 (8.192 nativo) | Solo ingles | Apache-2.0 | Version minima para CPU y navegador |

Frente a `unitary/multilingual-toxic-xlm-roberta`, este modelo ofrece la mitad de parametros, contexto mucho mayor, una cabeza adicional de seguridad de agentes y mejores metricas OOD reportadas por el autor. Frente a las otras variantes de la familia, `small` es el punto medio recomendado para produccion multilingue.

## Limitaciones y advertencias

- Es un clasificador, no un generador: no puede explicar sus decisiones ni generar texto; solo devuelve probabilidades por etiqueta.
- Riesgo de falsos positivos sobre texto benigno con tono mordaz: el FPR en OR-Bench-Hard-1K es del 29,9 % para toxicidad y del 70,4 % para cualquier dano, cifras que exigen calibrar umbrales por caso de uso.
- Riesgo de falsos negativos: la toxicidad sutil, ironica o dependiente de contexto cultural puede pasar desapercibida, especialmente en idiomas con menos datos de entrenamiento.
- La cabeza 7 (`unsafe_ai_content`) no forma parte del contrato original de `llm-guard`: al integrarla con el escaner `Toxicity`, cualquier etiqueta por encima del umbral dispara el bloqueo, por lo que hay que revisar la configuracion si no se desea ese comportamiento.
- Cobertura idiomatica desigual: la lista incluye 17 idiomas, pero el rendimiento fuera de distribucion solo se ha medido en 15 y el autor no publica metricas por idioma.
- Los datos de entrenamiento incluyen corpus generados sinteticamente (Qwen3-8B) y conjuntos publicos de moderacion, con los sesgos inherentes a esas fuentes.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por decisiones de moderacion tomadas a partir de las puntuaciones.
- El modelo se publico en noviembre de 2026 y cuenta con muy poca adopcion (95 descargas, 0 likes), por lo que la validacion independiente es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Demo interactiva en el navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Suite de guardrails de agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset companero: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Dataset de seguridad de respuestas de agentes: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante tiny-en: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Variante base: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Escaner Toxicity de llm-guard: https://github.com/protectai/llm-guard
- Modelo de referencia de llm-guard: https://huggingface.co/unitary/unbiased-toxic-roberta
- Alternativa multilingue: https://huggingface.co/unitary/multilingual-toxic-xlm-roberta
