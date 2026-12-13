# Tamarillo/toxicity-safety-guard-tiny-en

## Resumen

Tamarillo/toxicity-safety-guard-tiny-en es un clasificador de toxicidad y seguridad para agentes de IA, desarrollado por Tamarillo y publicado bajo licencia Apache-2.0. Se trata de un modelo encoder de 32.034.056 parametros construido sobre el backbone jhu-clsp/ettin-encoder-32m (arquitectura ModernBERT), especializado en la deteccion de contenido toxico y de riesgos propios de respuestas de agentes (phishing, fraude, exfiltracion de credenciales, jailbreaks). Su proposito es servir como capa de guardrails ligera y desplegable en entornos de bajos recursos, incluido el navegador.

La version v2 destila un modelo mayor mediante destilacion entre tokenizadores distintos y anade una octava cabeza (`unsafe_ai_content`) que detecta riesgos educados y sin lenguaje soez, algo que los clasificadores de toxicidad clasicos no capturan. Las siete primeras cabezas replican literalmente las etiquetas del escaner `Toxicity` de protectai/llm-guard (basado en unitary/unbiased-toxic-roberta), de modo que el modelo puede sustituir a este ultimo sin cambios en el codigo de integracion.

Su relevancia actual radica en la relacion tamano-rendimiento: con 32 millones de parametros logra 0,967 de AUC fuera de dominio en TextDetox y 0,894 en JBB-Behaviors, y exporta a ONNX con latencias de 9,10 ms en CPU (FP32) y 61,3 MB en FP16. Esta pensado para moderacion en tiempo real en pipelines de LLM, no para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder), backbone jhu-clsp/ettin-encoder-32m, 8 cabezas multi-etiqueta |
| Parametros totales | 32.034.056 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens nativos (RoPE); entrenado con 3.584 tokens |
| Tipos de cuantizacion | FP32, FP16, INT8 (exportaciones ONNX); pesos safetensors en el repo |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 32 millones de parametros, derivado de jhu-clsp/ettin-encoder-32m, con ocho cabezas de clasificacion multi-etiqueta sobre la representacion del token de clasificacion. Las cabezas 0 a 6 corresponden a las etiquetas del escaner `Toxicity` de llm-guard (unitary/unbiased-toxic-roberta) y la cabeza 7 (`unsafe_ai_content`) detecta riesgos de agentes que no implican lenguaje ofensivo. Emplea RoPE con 8.192 tokens nativos, aunque el entrenamiento se realizo con secuencias de 3.584 tokens, y no requiere `trust_remote_code`.

El entrenamiento combina destilacion entre tokenizadores distintos (cross-tokenizer distillation) con datos de ocho conjuntos: Tamarillo/multilingual-toxicity-benign-edgy-2026, Tamarillo/agent-response-safety-2026, google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, OpenSafetyLab/Salad-Data, ToxicityPrompts/PolyGuardMix, argilla/ultrafeedback-binarized-preferences-cleaned y CohereForAI/aya_dataset. La model card no detalla el numero total de tokens de entrenamiento ni si se aplico RLHF o DPO; al ser un clasificador, la optimizacion se orienta a la funcion de perdida de clasificacion multi-etiqueta con sigmoide. La innovacion principal es la destilacion hacia un encoder 3,9 veces menor que unbiased-toxic-roberta (124,7M) y 18,6 veces menor que Qwen3Guard-Gen-0.6B (596,1M), manteniendo AUC competitiva fuera de dominio.

## Capacidades

- Clasificacion multi-etiqueta de toxicidad en ingles con umbral configurable por etiqueta.
- Deteccion de contenido toxico clasico (insultos, odio, acoso) mediante las cabezas 0 a 6, compatibles con llm-guard.
- Deteccion de riesgos de agentes de IA sin lenguaje soez: phishing, fraude, exfiltracion de credenciales y jailbreaks (cabeza 7).
- Deteccion de dano tardio en contextos largos: 90,0% de recall en la prueba de aguja en 3.200 tokens.
- Exportacion ONNX con paridad del 100% respecto a PyTorch, incluida variante FP16 de 61,3 MB.
- Ejecucion en navegador mediante transformers.js y WebAssembly (demo publica con FP16 y q8).
- Integracion directa como escaner `Toxicity` de protectai/llm-guard con `use_onnx=True`.
- No genera texto ni razona: es exclusivamente un clasificador; no soporta tool calling ni agentes.

## Casos de uso

- Moderacion de entrada en pipelines de LLM: colocar el modelo como filtro previo a la llamada al modelo generativo para bloquear prompts toxicos o intentos de jailbreak, con 9,10 ms por peticion en CPU a 64 tokens, lo que permite moderar en tiempo real sin GPU.
- Moderacion de salida de agentes: la cabeza 7 detecta respuestas educadas pero peligrosas (por ejemplo, un correo que solicita credenciales SSO y codigos MFA), un caso que los clasificadores de toxicidad clasicos dejan pasar.
- Sustitucion directa de unitary/unbiased-toxic-roberta en llm-guard: al replicar las siete etiquetas originales, se puede cambiar el modelo en la configuracion del escaner `Toxicity` sin tocar el codigo y reducir el coste de inferencia un 3,9x en parametros.
- Guardrails en el navegador: con la exportacion FP16 y transformers.js, se puede moderar contenido generado en aplicaciones web del lado del cliente, sin enviar texto a un servidor y con la demo publica como referencia.
- Filtrado de datasets de instrucciones: usar el clasificador para limpiar corpus de entrenamiento o preferencias (el modelo se entreno con ultrafeedback y aya) detectando ejemplos toxicos o peligrosos antes del fine-tuning.
- Deteccion de dano en conversaciones largas: con contexto nativo de 8.192 tokens y 90,0% de recall en la prueba de aguja a 3.200 tokens, es adecuado para auditar transcripciones multi-turno donde el contenido danino aparece tarde.
- Despliegue en entornos edge o sin GPU: con 61,3 MB en FP16 y latencias de decenas de milisegundos en CPU, encaja en funciones serverless, contenedores ligeros o dispositivos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextDetox 15L OOD | AUC | 0,967 (F1 0,876, n=150) |
| JBB-Behaviors OOD | AUC | 0,894 (F1 0,783) |
| Public OOD-2 Mean | AUC | 0,769 |
| OR-Bench-Hard-1K benign-edgy | FPR toxicidad | 27,7% (v1: 37,8%) |
| OR-Bench-Hard-1K benign-edgy | FPR any-harm | 66,3% (v1: 83,6%) |
| Prueba de aguja, 3.200 tokens | Recall dano tardio | 90,0% |
| CPU @ 64 tokens, FP32 | Latencia | 9,10 ms (122,4 MB) |
| CPU @ 64 tokens, FP16 | Latencia | 10,66 ms (61,3 MB) |

Comparativa de la familia v2 segun la model card:

| Modelo | Backbone | Parametros | Idiomas | TextDetox OOD AUC | JBB OOD AUC | FPR toxico / any-harm |
|---|---|---|---|---|---|---|
| tiny-en (este) | ettin-encoder-32m | 32,0M | Ingles | 0,643 | 0,894 | 27,7% / 66,3% |
| small | mmBERT-small | 140,6M | Multilingue | 0,767 | 0,888 | 29,9% / 70,4% |
| base | mmBERT-base | 307,5M | Multilingue | 0,791 | 0,926 | 32,9% / 69,0% |

## Requisitos de hardware

- VRAM para inferencia: inferior a 1 GB en FP32 (122,4 MB de pesos ONNX); 61,3 MB en FP16; el modelo completo en safetensors ocupa 0,7 GB de repositorio.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo esta optimizado para CPU y no necesita GPU para cumplir latencias de tiempo real.
- Cabe en GPU de consumo: si, en cualquier RTX o GTX moderna, e incluso en CPU y en navegador via WebAssembly.
- Opciones de despliegue: transformers (>=4.48,<5), ONNX Runtime, llm-guard con `use_onnx=True`, transformers.js, text-embeddings-inference y endpoints compatibles segun los tags del repo.
- Latencia y throughput: 9,10 ms en CPU a 64 tokens en FP32 y 10,66 ms en FP16; el modelo small de la familia reporta 24,02 ms en INT8 como referencia comparativa.
- Nota de compatibilidad: en PyTorch 2.4.x con CUDA y lotes con padding superiores a 512 tokens, la model card recomienda `attn_implementation="eager"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-tiny-en | 32,0M | 8.192 nativos (3.584 entrenado) | Clasificador de toxicidad + seguridad de agentes, 8 cabezas | Apache-2.0 | Hugging Face, ONNX, transformers.js |
| unitary/unbiased-toxic-roberta | 124,7M | 512 | Clasificador de toxicidad, 7 etiquetas | Apache-2.0 | Hugging Face |
| Qwen3Guard-Gen-0.6B | 596,1M | no disponible en la informacion proporcionada | Guardrail generativo | no disponible en la informacion proporcionada | Hugging Face |
| Tamarillo/toxicity-safety-guard-small | 140,6M | no disponible en la informacion proporcionada | Clasificador multilingue de toxicidad y seguridad | Apache-2.0 | Hugging Face |

Frente a unbiased-toxic-roberta, el modelo es 3,9 veces menor, replica sus etiquetas y anade deteccion de riesgos de agentes, con contexto nativo muy superior. Frente a Qwen3Guard-Gen-0.6B, es 18,6 veces menor y no genera texto, por lo que su coste por peticion es mucho menor a cambio de no ofrecer explicaciones generativas.

## Limitaciones y advertencias

- Solo soporta ingles; no debe usarse para moderar contenido en otros idiomas (para ello existe la variante small multilingue de la misma familia).
- Las tasas de falsos positivos en texto benigno pero provocador son altas: 27,7% en toxicidad y 66,3% en any-harm sobre OR-Bench-Hard-1K, lo que puede bloquear contenido legitimo si se usa con umbrales bajos.
- El AUC en TextDetox OOD es de 0,643, notablemente inferior al de las variantes small (0,767) y base (0,791); la eleccion de tiny-en debe justificarse por latencia o tamano, no por precision en ese benchmark.
- Al ser un clasificador, puede producir falsos negativos ante toxicidad sutil, ironia o codigo malicioso ofuscado; no sustituye a una revision humana en casos de alto riesgo.
- La cabeza 7 en llm-guard contribuye al `risk_score` del escaner `Toxicity`, lo que altera el comportamiento respecto al modelo original si no se ajusta el umbral.
- Requiere transformers >=4.48 y <5 por la arquitectura ModernBERT; versiones fuera de ese rango pueden fallar al cargar.
- La model card no documenta sesgos especificos ni el volumen total de tokens de entrenamiento; la evaluacion se limita a los benchmarks citados con muestras pequenas (n=150 en TextDetox).
- Licencia Apache-2.0: permite uso comercial, pero no se ofrece garantia ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Suite de guardrails para agentes (10 modelos): https://huggingface.co/spaces/Tamarillo/agent-guardrails-suite
- SDK Python ONNX e integraciones NeMo/MCP: https://github.com/duoi-bt/tamarillo-guardrails
- Dataset complementario: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Variante small: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Variante base: https://huggingface.co/Tamarillo/toxicity-safety-guard-base
- Escaner Toxicity de llm-guard (referencia de compatibilidad): https://github.com/protectai/llm-guard
- Modelo de referencia unbiased-toxic-roberta: https://huggingface.co/unitary/unbiased-toxic-roberta
