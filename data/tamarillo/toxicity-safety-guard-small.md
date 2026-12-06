# Tamarillo/toxicity-safety-guard-small

## Resumen

Tamarillo/toxicity-safety-guard-small es un clasificador de toxicidad y seguridad de contenido para aplicaciones de IA, desarrollado por el usuario Tamarillo. Es un modelo encoder de tipo ModernBERT (familia mmBERT) afinado desde jhu-clsp/mmBERT-small, con 140.644.616 parámetros, publicado bajo licencia Apache-2.0. Su funcionamiento es multi-etiqueta: emite ocho cabezas de clasificación, de las cuales las siete primeras replican literalmente las del escáner `Toxicity` de `protectai/llm-guard` (basado en `unitary/unbiased-toxic-roberta`), lo que permite sustituir el modelo original sin cambiar el código de integración. La octava cabeza (`unsafe_ai_content`) detecta riesgos de seguridad generados por agentes de IA que no son tóxicos en sentido léxico: phishing educado, fraude, exfiltración de credenciales y jailbreaks.

El modelo está entrenado con 3.584 tokens de longitud efectiva y soporta hasta 8.192 tokens nativos gracias al RoPE de su backbone. Cubre 17 idiomas y se distribuye con pesos safetensors y ONNX (incluida una variante Gather-INT8 de 255,9 MB), además de soporte para transformers.js. La relevancia actual reside en su orientación a guardrails de producción: es un 2,0× más pequeño que `unitary/multilingual-toxic-xlm-roberta` (278,0M) y, según la model card, lo supera en el conjunto OOD TextDetox de 15 idiomas con +7,7 pp de ROC-AUC (0,767 frente a 0,690) y +22,8 pp de F1 (0,567 frente a 0,340).

La versión v2 incorpora destilación continua desde el modelo base y una reducción drástica de falsos positivos sobre texto benigno: el FPR de toxicidad en OR-Bench-Hard-1K baja del 55,9 % (v1) al 29,9 %, y el FPR de cualquier daño del 88,4 % al 70,4 %. Con 24,02 ms de latencia en CPU a 64 tokens, está pensado para filtrado en línea de entradas y salidas de LLM, no para generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, backbone mmBERT-small), clasificación multi-etiqueta con 8 cabezas |
| Parametros totales | 140.644.616 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (RoPE); entrenado con 3.584 tokens |
| Tipos de cuantizacion | ONNX FP16, ONNX Gather-INT8 (255,9 MB); safetensors en precisión completa |
| Idiomas soportados | 17: en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (incluye variante cuantizada INT8), compatible con transformers.js |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT de 8 cabezas de atención sobre el backbone jhu-clsp/mmBERT-small, adaptado a clasificación multi-etiqueta de secuencias. La cabeza de clasificación produce 8 logits independientes que se activan con sigmoid; las cabezas 0 a 6 son idénticas en semántica a las de `unitary/unbiased-toxic-roberta` para garantizar compatibilidad directa con el escáner `Toxicity` de llm-guard, y la cabeza 7 (`unsafe_ai_content`) es específica para riesgos de agentes. El entrenamiento se realizó con 3.584 tokens de longitud, aunque el modelo conserva 8.192 tokens nativos por RoPE.

El pipeline de datos combina conjuntos públicos y propios: `Tamarillo/multilingual-toxicity-benign-edgy-2026` (4.400 filas de entrenamiento generadas con Qwen3-8B y 600 filas de test OOD estrictamente disjuntas generadas con Phi-4-mini-instruct, en 10 idiomas y 6 categorías contrastivas), `Tamarillo/agent-response-safety-2026`, `google/civil_comments`, `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `OpenSafetyLab/Salad-Data`, `ToxicityPrompts/PolyGuardMix`, `argilla/ultrafeedback-binarized-preferences-cleaned` y `CohereForAI/aya_dataset`. La v2 se describe como «continual-distilled»: destilación sobre el modelo base con énfasis en separar texto benigno de texto tóxico (categorías contrastivas benign/edgy), lo que explica la mejora de FPR frente a v1. La model card no detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en 8 dimensiones: las 7 cabezas compatibles con llm-guard más la cabeza `unsafe_ai_content`.
- Detección de riesgos de IA no profanos: phishing, fraude, exfiltración de credenciales, jailbreaks y peticiones de ingeniería social redactadas de forma educada.
- Moderación multilingüe en 17 idiomas, con evaluación OOD específica en 15 idiomas (TextDetox).
- Distinción entre contenido tóxico y contenido «edgy» o sensible pero legítimo (categorías contrastivas del dataset propio), orientada a reducir falsos positivos.
- Integración directa como escáner de entrada y salida en `protectai/llm-guard` mediante configuración drop-in.
- Exportación ONNX (FP16 e INT8) y ejecución en navegador vía transformers.js y WebAssembly.
- Clasificación de respuestas de agentes de IA, no solo de prompts de usuario.
- Capacidad de recuperación en ventanas largas: 91,2 % de recall en la prueba de aguja en 3.200 tokens.
- No genera texto ni razona de forma generativa: es exclusivamente un clasificador.

## Casos de uso

- Filtrado de entrada en asistentes conversacionales: se ejecuta sobre cada mensaje del usuario antes de enviarlo al LLM principal; con 24,02 ms en CPU a 64 tokens, puede actuar como barrera síncrona sin añadir latencia perceptible.
- Moderación de salida de LLM en producción: se aplica a la respuesta generada para bloquear contenido tóxico o peligroso antes de mostrarlo, usando la cabeza 7 para detectar respuestas educadas pero dañinas (instrucciones de phishing, fraude).
- Sustitución directa del escáner `Toxicity` de llm-guard: al replicar las 7 cabezas de `unitary/unbiased-toxic-roberta`, se puede cambiar el modelo en la configuración del scanner sin modificar el pipeline existente, reduciendo el tamaño y ganando multilingüismo.
- Seguridad de agentes autónomos: monitorización de las respuestas intermedias de un agente multi-paso para detectar exfiltración de credenciales o intentos de jailbreak en llamadas a herramientas, gracias a la cabeza `unsafe_ai_content`.
- Moderación de comunidades multilingües: clasificación de comentarios en foros o redes en 17 idiomas con un único modelo, evitando desplegar un clasificador por idioma.
- Filtrado en el navegador o en el borde: la variante ONNX INT8 de 255,9 MB y el soporte transformers.js permiten ejecutar la moderación en cliente, sin enviar el texto del usuario a un servidor.
- Evaluación de datasets de entrenamiento: puntuación por lotes de corpus para detectar y filtrar muestras tóxicas antes de usarlas en el ajuste de un LLM.
- Guardrail en pipelines RAG: clasificación de documentos recuperados y de la respuesta final para evitar que contenido tóxico entre en el contexto o salga al usuario.

## Benchmarks y rendimiento

Datos publicados en la model card (v2):

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextDetox 15 idiomas (OOD) | ROC-AUC | 0,767 |
| TextDetox 15 idiomas (OOD) | F1 | 0,567 |
| JBB-Behaviors (OOD) | AUC | 0,888 |
| JBB-Behaviors (OOD) | F1 | 0,797 |
| Public OOD-2 (media) | AUC | 0,828 |
| OR-Bench-Hard-1K | FPR toxicidad | 29,9 % |
| OR-Bench-Hard-1K | FPR cualquier daño | 70,4 % |
| Prueba de aguja 3.200 tokens | Recall | 91,2 % |
| CPU, 64 tokens (Gather-INT8) | Latencia | 24,02 ms |
| Paridad INT8 vs. referencia | — | 100,0 % |

Comparación con `unitary/multilingual-toxic-xlm-roberta` (278,0M) en TextDetox 15 idiomas OOD: +7,7 pp ROC-AUC (0,767 frente a 0,690) y +22,8 pp F1 (0,567 frente a 0,340).

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en FP16 (unos 280 MB de pesos más activaciones); en INT8, unos 256 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060 y superiores. Para lotes grandes, A10G o A100.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con 4 GB o más; también en CPU.
- Despliegue: transformers (>=4.48,<5), ONNX Runtime, llm-guard con backend ONNX, transformers.js en navegador, Text Embeddings Inference (el repo incluye la etiqueta `text-embeddings-inference`); vLLM y llama.cpp no aplican por ser un clasificador, no un modelo generativo.
- Latencia: 24,02 ms en CPU a 64 tokens con Gather-INT8; 9,10 ms en el modelo tiny-en FP32 como referencia de la familia. El throughput escala con el tamaño de lote; la model card no publica cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Backbone | Parametros | Idiomas | TextDetox OOD (AUC) | JBB OOD (AUC) | FPR toxicidad OR-Bench | Licencia |
|---|---|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-small | mmBERT-small | 140,6M | 17 | 0,767 | 0,888 | 29,9 % | Apache-2.0 |
| Tamarillo/toxicity-safety-guard-tiny-en | ettin-encoder-32m | 32,0M | inglés | 0,643 | 0,894 | 27,7 % | Apache-2.0 |
| Tamarillo/toxicity-safety-guard-base | mmBERT-base | 307,5M | multilingüe | 0,791 | 0,926 | 32,9 % | Apache-2.0 |
| unitary/multilingual-toxic-xlm-roberta | XLM-RoBERTa | 278,0M | multilingüe | 0,690 | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un clasificador, no un generador: no produce texto ni razona; su uso es exclusivamente de filtrado y puntuación.
- El FPR de «cualquier daño» en OR-Bench-Hard-1K es del 70,4 %, elevado para producción si se usa la cabeza 7 sin umbral ajustado; conviene calibrar el umbral por caso de uso.
- Riesgo de falsos negativos en toxicidad sutil, ironía o contextos culturales no representados en los datos de entrenamiento.
- La cabeza 7 en llm-guard contribuye al `risk_score` del escáner `Toxicity`; para un cribado estrictamente tóxico hay que recortar `probs[:7]` manualmente.
- La model card advierte de que las arquitecturas ModernBERT/mmBERT/Ettin requieren `transformers>=4.48,<5`; en PyTorch 2.4.x con CUDA y lotes con padding de más de 512 tokens hay que pasar `attn_implementation="eager"`.
- El modelo se entrenó con 3.584 tokens; aunque soporta 8.192 nativos, el rendimiento más allá de esa longitud no está validado.
- Idiomas con menor cobertura en los datos (th aparece en la lista de idiomas pero no en la model card; uk y otros tienen representación limitada) pueden degradar la precisión.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni auditoría externa; los benchmarks son autopublicados.
- Los resultados de benchmarks proceden de la propia model card y no se han replicado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Variante tiny-en: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Variante base: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Escáner Toxicity de llm-guard (referencia de compatibilidad): https://github.com/protectai/llm-guard
- Modelo de referencia de llm-guard: https://huggingface.co/unitary/unbiased-toxic-roberta
