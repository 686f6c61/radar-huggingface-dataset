# RahulKate-173/cgr-pareto-gate-qwen3-0.6b-gsm8k

## Resumen

cgr-pareto-gate-qwen3-0.6b-gsm8k es un router de enrutamiento adaptativo de cómputo (confidence-gated reasoning) desarrollado por el usuario RahulKate-173 sobre el modelo base Qwen/Qwen3-0.6B. No es un modelo de lenguaje completo, sino un componente de enrutamiento entrenado sobre GSM8K que decide, para cada pregunta, si conviene responder con un borrador rápido sin modo thinking o activar la cadena de razonamiento (CoT) en modo thinking, usando únicamente señales internas de incertidumbre del modelo base.

El sistema se entrenó con una partición sin fugas de datos (gate_train/cal_val/thresh_val) y se evaluó una única vez sobre el conjunto de test de GSM8K (n=1319) con modelos, calibradores de Platt y umbral tau*=0.282 congelados. Según la model card, consigue 64,0% de exactitud con 671 tokens por pregunta, frente al 65,6% y 705 tokens de Always-CoT (-1,6 puntos de exactitud con -4,8% de tokens).

Su relevancia radica en la eficiencia computacional: demuestra que un modelo de 0,6B parámetros puede reducir el gasto de inferencia en tareas de razonamiento matemático sin sacrificar apenas precisión, un enfoque aplicable a despliegues con restricciones de presupuesto de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Router de gating (confidence-gated reasoning) sobre Qwen/Qwen3-0.6B; características internas + calibradores de Platt |
| Parametros totales | No disponible (el modelo base es un transformer de 0,6B; el router y los artefactos suman 0,2 GB en el repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | .pkl / .pt (artefactos del gate, scaler, calibradores, cost_model, config.json) |

## Arquitectura y entrenamiento

El componente es un router de confianza que clasifica cada pregunta en dos modos de respuesta: borrador rápido (fast, sin modo thinking) o cadena de razonamiento (CoT, thinking). La decisión se basa en un vector de 20 características internas (señales de incertidumbre del modelo base, excluyendo atajos por longitud de salida y sin autocoherencia), combinado con calibradores de Platt y un umbral congelado tau*=0.282. La regla de enrutamiento usa p_wrong (probabilidad de error), con p_gain = p_wrong × p_cot y p_utility = p_gain / predicted CoT tokens.

El entrenamiento se realizó sobre GSM8K-train con una partición leak-free en gate_train, cal_val y thresh_val. La model card menciona dos configuraciones "champions": fused para fast_wrong y fused para cot_correct. No se especifican el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO.

## Capacidades

- Enrutamiento adaptativo de cómputo: decide por pregunta entre modo rápido y modo thinking.
- Detección de errores del borrador rápido con AUROC de 0,844 en test.
- Calibración de probabilidad de error (ECE de 0,023 en test).
- Optimización del presupuesto de tokens: reduce el gasto de inferencia manteniendo la exactitud cercana a Always-CoT.
- Integración con el modelo base Qwen3-0.6B (reasoning CoT y modo no-thinking).
- Soporte de razonamiento matemático orientado a GSM8K (aritmética de varios pasos).
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo.

## Casos de uso

- Enrutamiento de consultas matemáticas en producción: el sistema evalúa la incertidumbre del borrador rápido y solo activa CoT cuando p_wrong supera tau*=0.282, ahorrando tokens en preguntas sencillas.
- Reducción de costes de inferencia en APIs: desplegado delante de Qwen3-0.6B, permite servir un volumen alto de peticiones con un presupuesto fijo de tokens por respuesta.
- Investigación en test-time compute: base para estudiar políticas de asignación de cómputo adaptativo y comparar con Always-Fast y Always-CoT.
- Sistemas de QA educativa: prioriza respuestas rápidas en ejercicios simples y razonamiento paso a paso en problemas complejos.
- Evaluación de calibración de modelos pequeños: los calibradores de Platt y las métricas ECE/AUROC sirven como referencia para medir fiabilidad de modelos de 0,5-1B.
- Prototipado de pipelines con presupuesto de latencia: el router permite configurar el umbral tau* según el SLA de latencia o el coste máximo por consulta.

## Benchmarks y rendimiento

| Sistema | Exactitud | Tokens medios/pregunta |
|---|---|---|
| Always-Fast | 48,6% | 142 |
| Always-CoT | 65,6% | 705 |
| Fast-Error Oracle | 72,1% | 563 |
| CGR (p_wrong congelado, tau*=0,282) | 64,0% | 671 |

Resultados adicionales: AUROC de detección de errores 0,844 y ECE de p_wrong calibrada 0,023 en test. Evaluación única sobre GSM8K-test (n=1319) con modelos y calibradores congelados. Frente a Always-CoT: -1,6 puntos de exactitud con -4,8% de tokens.

## Requisitos de hardware

- VRAM estimada: no disponible para el router; el modelo base Qwen3-0.6B requiere aproximadamente 1,2-2 GB en fp16/bf16 y menos de 1 GB en cuantización de 4 bits.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para el modelo base; el router (.pkl/.pt) es CPU-friendly.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también en CPU para el router.
- Opciones de despliegue: no disponible (la model card no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles; el ahorro estimado es del 4,8% en tokens medios por pregunta frente a Always-CoT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cgr-pareto-gate-qwen3-0.6b-gsm8k | No disponible (base 0,6B) | No disponible | 64,0% con 671 tokens/q | Apache-2.0 | Hugging Face (35 descargas) |
| Qwen/Qwen3-0.6B (siempre CoT) | 0,6B | No disponible | 65,6% con 705 tokens/q | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-0.6B (siempre rápido) | 0,6B | No disponible | 48,6% con 142 tokens/q | Apache-2.0 | Hugging Face |

No se dispone de datos de otros routers comparables en la información proporcionada.

## Limitaciones y advertencias

- El router está entrenado y evaluado únicamente sobre GSM8K; su generalización a otras tareas matemáticas o de razonamiento no está documentada.
- La ganancia en eficiencia es modesta (-4,8% de tokens) a cambio de una pérdida de 1,6 puntos de exactitud frente a Always-CoT.
- No hay información sobre sesgos, idiomas ni contextos largos; los idiomas soportados figuran como no disponibles.
- El umbral tau*=0,282 está congelado para la configuración evaluada; cambiarlo puede alterar el equilibrio precisión/coste.
- El sistema depende de las señales internas del modelo base Qwen3-0.6B; no es portable a otros modelos sin reentrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las dependencias del modelo base y de las herramientas de entrenamiento.
- Solo tiene 35 descargas y 0 likes; es un artefacto de investigación sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/RahulKate-173/cgr-pareto-gate-qwen3-0.6b-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
