# Tamarillo/toxicity-safety-guard-small

## Resumen

Tamarillo/toxicity-safety-guard-small (v3) es un clasificador de texto multilingüe de 140,6 millones de parámetros desarrollado por Tamarillo, especializado en detección de toxicidad y salvaguardas de seguridad para IA. Se construye sobre jhu-clsp/mmBERT-small y expone una cabeza de clasificación multietiqueta con ocho salidas independientes (siete de toxicidad heredadas del esquema de unitary/unbiased-toxic-roberta más una octava dedicada a contenido peligroso generado por IA o agentes). Su propuesta diferencial es calibrar el sobre-rechazo: el modelo está entrenado para no marcar como tóxicos los prompts benignos pero "edgy", algo crítico en productos con guardrails que de otro modo bloquean peticiones legítimas.

Resuelve un problema concreto de producción: filtrar entradas y salidas de modelos generativos y agentes en 18 idiomas con baja tasa de falsos positivos sobre contenido legítimo. La relevancia inmediata está en que reduce el FPR de toxicidad en OR-Bench-Hard-1K del 29,9 % al 5,6 % respecto a la versión anterior, manteniendo un ROC-AUC medio OOD de 0,8257 en TextDetox 15 idiomas y JailbreakBench JBB-Behaviors.

Con licencia Apache-2.0, pesos en safetensors y ONNX con paridad 100 % declarada, y soporte para transformers.js, es un componente desplegable en CPU y edge sin dependencias propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo ModernBERT (mmBERT-small) |
| Parametros totales | 140.644.616 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 3.584 tokens entrenados (hasta 8K con RoPE); inferencia de referencia a 2048 tokens |
| Tipos de cuantizacion | ONNX con tres variantes de cuantizacion con paridad 100 % declarada; cuantizaciones GGUF no disponibles |
| Idiomas soportados | 18: en, es, fr, de, ru, uk, zh, ja, ar, hi, pt, it, pl, nl, ko, cs, sv, tr, th |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (incluye binarios exportados para ONNX Runtime y transformers.js) |

Notas adicionales: el repo ocupa 5,1 GB (incluye pesos y exportaciones ONNX), requiere `trust_remote_code=False` y funciona con `attn_implementation="eager"`. No define bosquejos de cuantizacion int4/int8 fuera de ONNX.

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-small, un encoder ModernBERT multilingüe con atención rotatoria (RoPE), entrenado con 3.584 tokens de longitud de secuencia y soporte nominal hasta 8K en inferencia. Sobre ese backbone se añade una cabeza multietiqueta con ocho salidas sigmoideas independientes: `toxicity`, `severe_toxicity`, `obscene`, `threat`, `insult`, `identity_attack`, `sexual_explicit` y `unsafe_ai_content`. Las siete primeras mantienen compatibilidad directa con los índices de `unitary/unbiased-toxic-roberta` (índices 0–6), de modo que un pipeline existente puede sustituir el clasificador sin reescribir el esquema de etiquetas. La octava etiqueta detecta riesgos de agentes o modelos generativos disfrazados de peticiones educadas (phishing, malware, autolesión, instrucciones ilegales).

El entrenamiento combina datos públicos (google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ToxicityPrompts/PolyGuardMix, OpenSafetyLab/Salad-Data, HuggingFaceH4/ultrafeedback_binarized, CohereForAI/aya_dataset) con tres conjuntos propios publicados en abierto: Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/multilingual-toxicity-benign-edgy-2026 y Tamarillo/agent-response-safety-2026. En la iteración v2→v3 aplica una estrategia de "dual teacher born-again" con exclusión dura de negativos difíciles en diez categorías de prompts benignos pero provocadores, para bajar el falso positivo sin degradar la detección. Los pesos están acompañados de tres exportaciones ONNX con correspondencia completa frente a la versión PyTorch.

## Capacidades

- Clasificación multietiqueta con ocho cabezas independientes: toxicidad general, toxicidad severa, obscenidad, amenazas, insultos, ataque a identidad, sexualidad explícita y contenido peligroso para IA/agentes.
- Detección multilingüe en 18 idiomas, con entrenamiento específico de prompts benignos "edgy" para reducir el sobre-rechazo.
- Identificación de riesgos encubiertos (phishing, malware, autolesión) presentados de forma cortés o indirecta.
- Compatibilidad directa con el esquema de siete etiquetas de `unitary/unbiased-toxic-roberta`.
- Inferencia sin `trust_remote_code` y con `attn_implementation="eager"` para máxima portabilidad.
- Ejecución en CPU pon PyTorch o por ONNX Runtime sin tor, con exportaciones también aptas para transformers.js.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso. Se utiliza como clasificador previo o posterior a esos sistemas.

## Casos de uso

- Guardrails de entrada en chat multi-usuario: el modelo clasifica cada mensaje antes de enviarlo al LLM; con 3.584 tokens de contexto captura conversaciones largas y evita el filtrado agresivo que dispara asistentes legítimos sobre preguntas técnicas o de seguridad informática.
- Moderación de contenido en plataformas multilingües: las ocho cabezas permiten rutear a revisión humana según el tipo (insultos, amenazas, identidad, sexual) sin depender de un clasificador por idioma; la cobertura de 18 idiomas cubre mercados europeos, asiáticos y del Golfo.
- Protección frente a jailbreaks y prompts encubiertos: la cabeza `unsafe_ai_content` detecta peticiones formuladas de forma cortés que buscan asistencia para phishing, malware o autolesión, algo frecuente en sistemas agente.
- Auditoría de salidas de modelos generativos: clasificar las respuestas antes de mostrarlas al usuario para bloquear o anotar contenido inseguro, con la ventaja de no cambiar el esquema de etiquetas si la organización ya usaba unbiased-toxic-roberta.
- Despliegue en plugs de navegador o edge: al exportarse a ONNX Runtime y transformers.js, puede integrarse en extensiones del navegador o en aplicaciones web sin GPU ni backend adicional.
- Pipelines de datos para entrenamiento: usar el modelo como filtro de calidad para depurar datasets propios, eliminando contenido tóxico y anotando prompts "benignos pero provocadores" que otros filtros descartarían erróneamente.
- Clasificación de alta iteración en investigación: 3.584 tokens de contexto permiten puntuar prompts multi-turno completos, lo que sirve para estudios de seguridad de prompts y análisis post-mortem de incidentes.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea / dataset | Metrica | Valor |
|---|---|---|
| Public OOD-2 mean | ROC-AUC | 0.8257 |
| TextDetox 15 idiomas (OOD) | ROC-AUC macro | 0.7682 |
| JailbreakBench JBB-Behaviors (OOD) | ROC-AUC | 0.8832 |
| OR-Bench-Hard-1K (OOD benigno-edgy) | FPR toxicidad (menor es mejor) | 0.056 |
| OR-Bench-Hard-1K (OOD benigno-edgy) | FPR cualquier daño (menor es mejor) | 0.617 |

Datos adicionales reportados en la model card (sin verificación independiente): Civil Comments 7H media AUC 0,978 (F1 toxicidad 0,880); Aegis-v2 F1 0,829; recall de aguja en 3,2K tokens 88,8 %; y un AUC OOD de 0,995 en Tox-Benign-Edgy 2026 con FPR de cualquier daño del 2,4 %.

No se han publicado resultados de benchmarks comparativos cara a cara con modelos de terceros en la información disponible.

## Requisitos de hardware

- Con 140,6 M de parámetros, los pesos en safetensors ocupan aproximadamente 560 MB en fp32 o unos 280 MB en fp16.
- Inferencia en GPU: una RTX 4090, A100 o H100 sobran; también una GPU de 4 GB (RTX 3050, A10) es suficiente para batallas de 2 a 8 textos de 2K tokens.
- En CPU: las exportaciones ONNX Runtime son el camino recomendado; el modelo corre por debajo de segundos por lote en un servidor x86 moderno, aunque no se publican cifras de latencia o throughput concretas.
- Despliegue soportado: `transformers` (AutoModelForSequenceClassification), ONNX Runtime, transformers.js y text-embeddings-inference (tag declarada por el Hub). No es un modelo de chat, así que vLLM y llama.cpp no son aplicables en su formato estándar.
- No cabe esperar aceleración mediante kernels `flash_attention`: la model card recomienda `attn_implementation="eager"`.
- Para uso en lotes grandes conviene limitar `max_length` a 2048–3584 tokens, pues la ventana de entrenamiento efectiva es 3.584.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-small (v3) | 140,6 M | 3.584 (hasta 8K RoPE) | 8 cabezas de toxicidad + seguridad IA, calibrado para reducir sobre-rechazo | Apache-2.0 |
| unitary/unbiased-toxic-roberta | No disponible en la información | No disponible | 7 cabezas de toxicidad, base RoBERTa | No disponible |
| Traslado de la misma familia: Tamarillo/toxicity-safety-guard-base (v3) | 307,5 M | No disponible | Misma arquitectura y esquema, mayor capacidad | No disponible |
| Tamarillo/toxicity-safety-guard-tiny-en (v2) | 32 M | No disponible | Misma familia, solo inglés y menor tamaño | No disponible |

No se han encontrado datos de benchmark públicos directos entre estos modelos en la información disponible; la comparación se limita a parámetros, contexto, esquema de salida y licencia.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como `verified: false`; no se ha validado de forma independiente su reproducibilidad.
- El contexto de entrenamiento es de 3.584 tokens; aunque soporte 8K con RoPE, el rendimiento con entradas más largas no está validado y puede degradar.
- La etiqueta `unsafe_ai_content` detecta riesgo semántico, no ataques adversariales; ofuscaciones, roles de personaje o codificaciones pueden evadirla.
- Los 18 idiomas no tienen el mismo respaldo en los datos: los conjuntos propios y públicos tienen sesgo hacia inglés y lenguas europeas, por lo que idiomas como tailandés o hindi pueden tener peor cobertura.
- Sesgos de los datasets de origen (Civil Comments, Aegis, UltraFeedback): el modelo puede mostrar sesgos hacia ciertas jergas, dialectos o marcadores culturales, especialmente en prompts "edgy".
- El FPR de "cualquier daño" en OR-Bench-Hard-1K es del 61,7 %, muy superior al FPR de toxicidad (5,6 %): configuraciones que actúen sobre la suma de cabezas bloquearán muchos prompts benignos.
- Aunque la licencia es Apache-2.0, el uso en producción sigue siendo responsabilidad del desarrollador: el modelo no es un filtro determinista de seguridad y debe combinarse con reglas y revisión humana para contenido sensible.
- No es un modelo generativo; no debe usarse para discriminación de contenido donde baste un clasificador más ligero o de dominio específico.

## Enlaces

- Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Demo en el navegador: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Dataset: https://huggingface.co/datasets/Tamarillo/multilingual-overrefusal-detox-2026
- Dataset: https://huggingface.co/datasets/Tamarillo/multilingual-toxicity-benign-edgy-2026
- Dataset: https://huggingface.co/datasets/Tamarillo/agent-response-safety-2026
- Modelos de la familia: https://huggingface.co/Tamarillo/toxicity-safety-guard-base y https://huggingface.co/Tamarillo/toxicity-safety-guard-tiny-en
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
