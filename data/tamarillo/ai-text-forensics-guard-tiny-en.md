# Tamarillo/ai-text-forensics-guard-tiny-en

## Resumen

Tamarillo/ai-text-forensics-guard-tiny-en es un clasificador de texto en inglés para detección de texto generado por IA, desarrollado por Tamarillo y publicado bajo licencia Apache-2.0. Se construye sobre el backbone ModernBERT `jhu-clsp/ettin-encoder-32m` (32,0M de parámetros) y se distribuye como `ModernBertForSequenceClassification` estándar con dos etiquetas (`0: human`, `1: ai_generated`), sin necesidad de `trust_remote_code`.

El modelo está diseñado para despliegue en entornos con recursos limitados: sidecars de CPU (8,65 ms por 64 tokens en INT8) e inferencia 100 % en navegador mediante ONNX FP16 (61,3 MB) y transformers.js. Soporta documentos largos hasta 2.048 tokens de entrenamiento (8.192 tokens nativos de RoPE) y se ha optimizado explícitamente para reducir falsos positivos en escritura humana no nativa (ESL) y para resistir ataques de parafraseo con «humanizadores» de LLM.

Su relevancia actual radica en la combinación de tamaño reducido, latencia baja en CPU y métricas de detección fuera de distribución (OOD) competitivas con modelos mucho mayores: declara 0,9756 de ROC-AUC medio en la suite OOD-6, frente a 0,9751 del modelo `base-en` de 395,8M del mismo autor, con una velocidad 18 veces mayor en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertForSequenceClassification (classifier_pooling="mean") |
| Parametros totales | 32.031.746 (32,0M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens de entrenamiento; 8.192 tokens nativos de RoPE |
| Tipos de cuantizacion | FP32 (122,4 MB), FP16 (61,3 MB), INT8 (67,2 MB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 32,0M de parámetros, inicializado desde `jhu-clsp/ettin-encoder-32m`, con cabeza de clasificación de secuencia y pooling por media. Emplea RoPE nativo con ventana de 8.192 tokens, aunque el entrenamiento se limita a 2.048 tokens. No requiere código remoto (`trust_remote_code`) y es compatible con `text-embeddings-inference` y `transformers.js`.

El entrenamiento combina destilación de conocimiento «born-again» con dos profesores (50 % `base-en` v3 con SVD de *Effort* y 50 % `tiny-en` v2.1), destilación de características en la penúltima capa a 1.024 dimensiones (peso 0,30), KL emparejada sobre pares humanizados (peso 0,30) y BCE con ponderación de falsos positivos (`fp_weight=1.40`). Los datos provienen de `Tamarillo/ai-text-forensics-2026`, `liamdugan/raid`, `yaful/MAGE` y `ChristophSchuhmann/essays-with-instructions`. Los tres exports ONNX (FP32, FP16 e INT8) se verifican con una paridad del 100,0 % frente al modelo original en sondas cortas y de 2.048 tokens.

## Capacidades

- Clasificación binaria de texto: `0` humano, `1` generado por IA.
- Detección de texto generado por LLM en inglés, incluido texto sometido a parafraseo con «humanizadores».
- Robustez fuera de distribución frente a modelos generadores no vistos (Phi-4-mini, DeepSeek-R1-8B, GPT-4, Mistral Chat) y dominios no vistos (recetas, poesía).
- Evaluación de documentos largos, con detección de segmentos de IA añadidos tras texto humano extenso más allá de 512/768 tokens.
- Baja tasa de falsos positivos en escritura humana no nativa (IELTS/ESL).
- Inferencia en navegador (WASM, ONNX FP16) y en CPU de baja latencia.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Moderación de contenido en plataformas educativas: detectar ensayos o trabajos generados por IA antes de la revisión humana, con la ventaja de un FPR@0,50 del 3,8 % en redacciones IELTS de estudiantes no nativos, lo que reduce el riesgo de sancionar a autores humanos.
- Verificación editorial y periodística: clasificar manuscritos o artículos recibidos para señalar posibles textos generados por IA, aprovechando la ventana de 2.048 tokens para analizar secciones largas sin trocear.
- Sidecar de CPU en pipelines de ingesta documental: procesar lotes de documentos a 8,65 ms por 64 tokens en INT8, integrable en servicios backend sin GPU.
- Filtrado de datasets de entrenamiento: eliminar muestras generadas por IA de corpus recopilados antes de entrenar modelos propios, usando el modelo como criba rápida en CPU.
- Detección en cliente (navegador): formularios web o extensiones que evalúan texto localmente con ONNX FP16 (61,3 MB) sin enviar datos a un servidor, útil por privacidad y cumplimiento.
- Monitorización de contenido generado en foros y redes: clasificar publicaciones en tiempo real para marcar cuentas o mensajes sospechosos de automatización, con la robustez OOD frente a modelos generadores no vistos.
- Auditoría de seguridad de IA: analizar respuestas de LLM en pruebas de red teaming para verificar si un sistema está devolviendo texto humanizado o generado, gracias a la resistencia frente a ataques de parafraseo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`) sobre conjuntos estrictamente OOD con softmax sin calibrar (`T = 1.0`):

| Metrica | Valor |
|---|---|
| OOD-6 Mean ROC-AUC | 0,9756 |
| OOD-6 Mean TPR@5% FPR | 0,89068 |
| OOD RAID Unseen Domains ROC-AUC | 0,8943 |
| OOD RAID Unseen Domains TPR@5% FPR | 0,5467 |
| OOD Long-Context Tail Stress ROC-AUC | 0,8662 |
| OOD IELTS ESL Human FPR@0.50 (menor es mejor) | 0,0383 |

La suite OOD-6 incluye Humanizer-2026 (n=1.200), DeepSeek-R1-8B (n=1.554), RAID Unseen Models (n=970), RAID Unseen Domains (n=1.200), RAID Unseen Attacks (n=796) y ensayos externos dmitva (n=1.600). La evaluación de larga longitud usa n=400 y la de IELTS ESL n=1.200. El autor declara además 0,952 de Macro-F1 y 0,990 de TPR@5% en la tarea Humanized AI vs. ESL.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en todas las cuantizaciones (122,4 MB FP32, 61,3 MB FP16, 67,2 MB INT8).
- Cabe en cualquier GPU de consumo, incluida una RTX 4090, y también en CPU sin GPU.
- Latencia declarada en CPU: 8,65 ms por 64 tokens en INT8; 8,95 ms en FP32. El modelo `base-en` de 395,8M tarda 159 ms en las mismas condiciones, 18 veces más.
- Despliegue: transformers, ONNX Runtime, transformers.js (WASM en navegador), text-embeddings-inference, endpoints compatibles del Hub. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un clasificador encoder de este tamaño.
- Throughput: no disponible de forma explícita; puede estimarse a partir de la latencia por 64 tokens en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OOD-6 ROC-AUC | FPR ESL@0.50 | Licencia |
|---|---|---|---|---|---|
| Tamarillo tiny-en (v3) | 32,0M | 2.048 (8.192 RoPE) | 0,9756 | 3,8 % | Apache-2.0 |
| Tamarillo base-en (v3) | 395,8M | no disponible | 0,9751 | no disponible | Apache-2.0 |
| Tamarillo small-en | 149,6M | no disponible | no disponible | no disponible | Apache-2.0 |
| desklib (referencia del autor) | no disponible | no disponible | no disponible | 49,5 % | no disponible |
| fakespot (referencia del autor) | no disponible | no disponible | no disponible | 24,8 % | no disponible |

El modelo `tiny-en` iguala o supera ligeramente al `base-en` de 395,8M en OOD-6 (0,9756 frente a 0,9751) con 12,4 veces menos parámetros y 18 veces menos latencia en CPU. Frente a los detectores de referencia citados por el autor, reduce el FPR en escritura ESL de forma notable (3,8 % frente a 49,5 % de desklib y 24,8 % de fakespot). No se han encontrado en la información disponible comparativas con otros detectores de texto IA de terceros.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está evaluado.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); deben tratarse con cautela.
- La detección de texto IA en dominios no vistos sigue siendo limitada: TPR@5% FPR de 0,5467 en RAID Unseen Domains y 0,63 en Long-Context Tail Stress, lejos del 0,89 medio de OOD-6.
- Riesgo de falsos positivos en textos humanos no nativos, aunque reducido (3,8 % a umbral 0,50); en producción conviene calibrar el umbral según el coste de cada error.
- Riesgo de evasión mediante parafraseo adversarial no cubierto por los conjuntos de evaluación; el propio autor documenta ataques de «humanizer».
- Un clasificador binario no explica sus decisiones; no debe usarse como prueba concluyente en contextos disciplinarios o legales sin revisión humana.
- Licencia Apache-2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de aviso de cambios si se modifica el modelo.
- La ventana de entrenamiento (2.048 tokens) es menor que la nativa (8.192); el comportamiento más allá de 2.048 tokens no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-text-forensics-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- Dataset de forense abierto: https://huggingface.co/datasets/Tamarillo/ai-text-forensics-2026
- Demo en navegador: https://huggingface.co/spaces/Tamarillo/ai-text-forensics-guard-demo
- Suite multimodal de forense: https://huggingface.co/spaces/Tamarillo/multimodal-forensics-suite
- SDK y scripts: https://github.com/duoi-bt/tamarillo-guardrails
- Modelo hermano small-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-small-en
- Modelo hermano base-en: https://huggingface.co/Tamarillo/ai-text-forensics-guard-base-en
