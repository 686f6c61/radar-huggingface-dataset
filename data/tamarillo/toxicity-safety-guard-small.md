# Tamarillo/toxicity-safety-guard-small

## Resumen
Tamarillo/toxicity-safety-guard-small es un clasificador de texto multilingüe desarrollado por Tamarillo sobre la arquitectura encoder mmBERT-small de JHU CLSP. Con 140,6 millones de parámetros, no genera texto: evalúa fragmentos con ocho cabezas sigmoideas independientes que cubren siete categorías de toxicidad (compatibles con unitary/unbiased-toxic-roberta) y una etiqueta adicional de seguridad para IA, `unsafe_ai_content`, pensada para detectar peticiones peligrosas formuladas de manera educada.

Su relevancia actual reside en el equilibrio entre detección de contenido nocivo y calibración frente al sobrediagnóstico: el autor declara una tasa de falsos positivos del 5,6 % en toxicidad sobre OR-Bench-Hard-1K (prompts benignos pero "edgy"), un problema habitual en filtros demasiado agresivos. Soporta 18 idiomas, una longitud máxima de 3.584 tokens en el ejemplo de uso y despliegue sin PyTorch mediante ONNX cuantizado en INT8 (255,9 MB), con una latencia declarada de 25,66 ms por 64 tokens en CPU.

La ficha se basa en la model card y en los metadatos públicos del repositorio; no hay resultados de benchmarks publicados en la información disponible que comparen el modelo con alternativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo mmBERT/ModernBERT (base: jhu-clsp/mmBERT-small) |
| Parámetros totales | 140.644.616 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 3.584 tokens (límite usado en los ejemplos de la model card; ventana nativa de 8K mencionada en la introducción de la card) |
| Tipos de cuantización | ONNX INT8 (Gather-INT8, 255,9 MB); pesos safetensors en precisión nativa |
| Idiomas soportados | en, ar, cs, de, es, fr, hi, it, ja, ko, nl, pl, pt, ru, sv, th, zh (17 en metadatos; la card lista 18 incluyendo uk y tr, y añade uk y tr en lugar de th en su bloque `language`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (modelo cuantizado) |

## Arquitectura y entrenamiento
Se trata de un modelo de clasificación de secuencias construido sobre jhu-clsp/mmBERT-small, un encoder multilingüe, sin cabezas de generación. La salida son ocho logits independientes con activación sigmoidea: `toxicity`, `severe_toxicity`, `obscene`, `identity_attack`, `insult`, `threat`, `sexual_explicit` y `unsafe_ai_content`. La cabecera de siete clases mantiene compatibilidad funcional con unitary/unbiased-toxic-roberta, lo que permite sustituir el modelo como filtro sin cambiar la lógica aguas abajo; la octava cabeza añade detección de riesgos de IA como peticiones de credenciales, phishing o peticiones de jailbreak.

El autor no detalla el volumen total de tokens de entrenamiento, mezcla de datos ni si se aplicó RLHF o DPO: el modelo es un clasificador supervisado, y esos datos no están disponibles en la información proporcionada. El conjunto de fuentes de entrenamiento declarado combina datos propios (multilingual-overrefusal-detox-2026, multilingual-toxicity-benign-edgy-2026 y agent-response-safety-2026) con datasets públicos de seguridad y toxicidad: google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ToxicityPrompts/PolyGuardMix, OpenSafetyLab/Salad-Data, argilla/ultrafeedback-binarized-preferences-cleaned y CohereForAI/aya_dataset. El repositorio ocupa 5,1 GB, coherente con la presencia de pesos en varios formatos.

## Capacidades
- Clasificación de contenido tóxico en 7 categorías independientes (toxicidad general, severa, obscenidad, ataque a la identidad, insulto, amenaza, contenido sexual explícito).
- Detección de riesgos de IA (`unsafe_ai_content`): peticiones de credenciales, ingeniería social, jailbreaks u otras peticiones peligrosas incluso cuando están redactadas de forma cortés.
- Multilingüe: 17-18 idiomas según metadatos entre los que figuran español, inglés, alemán, francés, ruso, ucraniano, chino, japonés, árabe, hindi, portugués, italiano, polaco, neerlandés, coreano, checo, sueco y turco.
- Calibración explícita contra sobrediagnóstico en prompts benignos pero límite ("benign-edgy"), pensada para reducir falsos positivos de guardrails.
- Integración como guardrail en pipelines de moderación: drop-in para unitary/unbiased-toxic-roberta, ejecución vía ONNX Runtime, PyTorch/transformers, transformers.js (WASM en navegador) y LiteLLM (`TamarilloLocalGuardrail`), además de compatibilidad con `protectai/llm-guard`.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni vision: es un clasificador puro.

## Casos de uso
- Moderación de comentarios en plataformas con usuarios en varios idiomas: usar las cabezas de toxicidad y sus umbrales para filtrar mensajes antes de publicarlos; el soporte de 17-18 idiomas evita desplegar un filtro distinto por idioma.
- Filtro de entrada en un LLM en producción: ejecutar el modelo (ONNX INT8, ~25 ms en CPU) sobre la consulta entrante y bloquear peticiones clasificadas como `unsafe_ai_content`, como correos de phishing o solicitudes de credenciales, incluso cuando la formulación es educada.
- Guardrail en un proxy LiteLLM: sustituir unitary/unbiased-toxic-roberta por este modelo usando `TamarilloLocalGuardrail`, aprovechando la compatibilidad de las siete cabezas para no rehacer la lógica de umbrales.
- Evaluación de seguridad de respuestas de agentes: el dataset propio `agent-response-safety-2026` y la cabeza `unsafe_ai_content` permiten filtrar salidas de asistentes que pidan datos sensibles o den instrucciones peligrosas.
- Clasificación en el navegador con transformers.js: el formato ONNX permite ejecutar la detección de toxicidad en cliente (WASM), útil en chats o formularios web con requisitos de privacidad.
- Auditoría de conjuntos de datos: aplicar el modelo por lotes para etiquetar corpus y estimar niveles de toxicidad o riesgos AI antes del entrenamiento.
- Filtrado de comentarios técnicos en foros o documentación: la calibración contra falsos positivos en prompts benignos pero "edgy" (5,6 % FPR en OR-Bench-Hard-1K) reduce el riesgo de bloquear preguntas legítimas sobre seguridad ofensiva o vulnerabilidades.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model-index de la card (no verificados externamente):

| Benchmark | Métrica | Valor |
|---|---|---|
| TextDetox 15-Language OOD (macro) | ROC-AUC | 0,7682 |
| JailbreakBench JBB-Behaviors OOD | ROC-AUC | 0,8832 |
| Public OOD-2 (media) | ROC-AUC | 0,8257 |
| OR-Bench-Hard-1K | FPR toxicidad (menor mejor) | 0,056 |
| OR-Bench-Hard-1K | FPR any-harm (menor mejor) | 0,617 |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Inferencia en CPU viable: el ejemplo de la card reporta 25,66 ms por 64 tokens con ONNX INT8 en CPU (el hardware exacto no está disponible).
- VRAM estimada en PyTorch fp32: ~0,56 GB de pesos (140,6 M × 4 bytes), más overhead de activaciones; en fp16 ~0,28 GB. Cuantizado en ONNX INT8: 255,9 MB de fichero.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090) con holgura, y también en CPU; incluso en un móvil o navegador vía transformers.js/WASM en versión compacta (la demo usa un modelo `tiny-en` distinto de este repositorio).
- Opciones de despliegue: ONNX Runtime, PyTorch con `transformers>=4.48.0` (usar `attn_implementation="eager"` para igualar a ONNX), transformers.js, LiteLLM (`TamarilloLocalGuardrail`), `protectai/llm-guard`, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: solo se da la cifra de la card (25,66 ms por 64 tokens en CPU, INT8). Para GPU no se han publicado datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Categorías | Idiomas | Contexto | Licencia | Notas |
|---|---|---|---|---|---|---|
| Tamarillo/toxicity-safety-guard-small | 140,6 M | 7 toxicidad + `unsafe_ai_content` | 17-18 | Hasta 3.584 tokens (8K nativo) | Apache-2.0 | ONNX INT8 255,9 MB, calibración anti-sobrediagnóstico |
| unitary/unbiased-toxic-roberta | no disponible | 7 toxicidad | en (mayoritariamente) | no disponible | Apache-2.0 | Modelo de referencia al que sustituye; campo de destino del drop-in |
| protectai/llm-guard (filtros) | no disponible | variable por filtro | variable | variable | según componente | Integrable con este modelo como clasificador |

Los datos de parámetros, idiomas y contexto de los modelos comparados no están disponibles en la información proporcionada, salvo su mención en la card de Tamarillo.

## Limitaciones y advertencias
- Es un clasificador, no un generador: no produce explicaciones ni motivos; los umbrales de decisión recaen en quien integra.
- Riesgo de falsos positivos inherente a la moderación: el FPR de "any-harm" en OR-Bench-Hard-1K es 0,617, alto, aunque el FPR de toxicidad es 5,6 %. En producción hay que calibrar por categoria y caso de uso.
- La asignación de idiomas difiere entre metadatos y card (th vs uk/tr): conviene verificar el soporte real del idioma concreto antes de usarlo.
- Los resultados son declarados por el autor y no verificados; no hay comparación independiente.
- Cobertura limitada a texto; no analiza imágenes, audio ni código estructurado de forma explícita.
- Sesgos del modelo base mmBERT-small y de los datasets de entrenamiento (Civil Comments, Aegis, PolyGuardMix, Salad-Data, aya_dataset) pueden propagarse: el sesgo de identidad o de idioma no está caracterizado en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el autor no detalla condiciones adicionales de atribución.
- La model card indica que la demo pública en navegador ejecuta una variante `tiny-en`, no este modelo; las prestaciones de la demo no reflejan este repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/Tamarillo/toxicity-safety-guard-small
- Demo en Spaces: https://huggingface.co/spaces/Tamarillo/toxicity-safety-guard-demo
- Paquete PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: jhu-clsp/mmBERT-small (no se ha proporcionado URL directa en la información disponible)
- Datasets citados: google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ToxicityPrompts/PolyGuardMix, OpenSafetyLab/Salad-Data, argilla/ultrafeedback-binarized-preferences-cleaned, CohereForAI/aya_dataset, Tamarillo/multilingual-overrefusal-detox-2026, Tamarillo/multilingual-toxicity-benign-edgy-2026, Tamarillo/agent-response-safety-2026 (URLs de Hub no disponibles en la información proporcionada)
