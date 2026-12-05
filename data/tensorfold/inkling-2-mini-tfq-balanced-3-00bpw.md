# TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw

## Resumen

Inkling-2-Mini-TFQ-Balanced-3.00bpw es un checkpoint cuantizado del modelo base thinkingmachines/Inkling-2-Mini, publicado por TensorFold mediante su pipeline de cuantización TFQ (TensorFold Quantization). El modelo base es un Mixture-of-Experts de 26.400 millones de parámetros con un núcleo transformer "looped" de 3 pasadas (24 capas físicas que ejecutan 48 visitas lógicas, con las capas L06..L17 repetidas tres veces), 128 expertos enrutados por capa y una torre de visión, lo que le confiere capacidades multimodales image-text-to-text.

Esta variante concreta aplica una cuantización de 3,00 bits por peso (bpw) en formato TFP6 zero-LUT con ejecución nativa en int8 con signo y activaciones Hadamard de 128x128, reduciendo el peso del núcleo a 12,21 GiB (12,80 GiB incluyendo la cabeza MTP opcional). El objetivo es hacer viable el despliegue del modelo en GPUs de consumo de 16 GB y en Macs con Apple Silicon de 24 GB, manteniendo una fidelidad alta respecto al checkpoint original: KL de 0,014582 sobre el vocabulario completo de 200.058 tokens y un Top-1 del 96,49% en la evaluación held-out.

La relevancia actual del checkpoint reside en que permite ejecutar un MoE multimodal de 26,4B con decodificación especulativa nativa (MTP) en hardware de gama alta de consumo, con licencia Apache 2.0 y sin restricciones de uso comercial conocidas. El repo ocupa 13,7 GB e incluye 24 shards de pesos verificados con XXH64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo looped de 3 pasadas (24 capas físicas, 48 visitas lógicas), torre de visión y cabeza MTP de decodificación especulativa |
| Parametros totales | 1.927.460.352 (según safetensors del repo cuantizado); el modelo base se describe como 26,4B |
| Parametros activos | 128 expertos enrutados por capa (MoE); número de parámetros activos por token no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TFQ TFP6 zero-LUT, 3,00 bpw, con activaciones int8 Hadamard (tfp6_a8) o BF16 (tfp6_a16); niveles disponibles en la familia: 2,00, 2,50, 3,00, 4,00 y 4,50 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (24 shards verificados XXH64), más mtp.safetensors opcional |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura MoE con un núcleo transformer "looped": 24 capas físicas que se ejecutan en 48 visitas lógicas por token, repitiendo las capas L06..L17 tres veces. Cada capa contiene 128 expertos enrutados, con dimensión oculta H = 2304 e intermedia I = 1152. Incorpora atención, capas gated DeltaNet, attn_res, una torre de visión para entrada image-text-to-text, un vocabulario activo de 200.058 tokens con final_logit_softcapping de 30,0 y una cabeza MTP (multi-token prediction) para decodificación especulativa nativa.

El proceso de cuantización de TensorFold es específico para la estructura looped: ejecuta la pasada forward exacta de 48 visitas (con diferencia máxima absoluta de 0,00000000 frente al Inkling2LoopForCausalLM oficial) y acumula Hessianos aditivos ponderados por w² (H_up y H_down post-cuantización) junto con sensibilidades Jacobianas del Softcapped-SwiGLU a lo largo de las tres pasadas de L06..L17. Las 9.216 matrices MoE enrutadas (24 capas x 128 expertos x {gate, up, down}) se cuantizan desde el checkpoint oficial (L00..L19 en NVFP4 nativo y L20..L23 en MXFP8 nativo) mediante LDLQ-H de dos etapas y pulido de coordenadas en dos pasadas. El resto de componentes (atención, DeltaNet, attn_res, torre de visión, embeddings, lm_head y MTP) se mantiene verbatim del upstream. No se dispone de información sobre el dataset de entrenamiento del modelo base, número de tokens ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno en formato chat.
- Razonamiento multi-paso y resolución de problemas, con soporte de cadena de pensamiento mediante etiquetas think.
- Generación y comprensión de código (tag "coding" en el repo).
- Capacidades matemáticas: no confirmadas explícitamente en la información disponible.
- Visión image-text-to-text mediante torre de visión integrada.
- Decodificación especulativa nativa vía cabeza MTP (multi-token prediction).
- Ejecución en Apple Silicon, CUDA y ROCm según los tags del repo.
- Soporte de tool calling / function calling: no disponible en la información.
- Soporte de agentes: no disponible en la información.
- Capacidades multilingües: no disponible (idiomas no listados).

## Casos de uso

- Asistente de código en local: el modelo puede generar y revisar código en un portátil con GPU de 16 GB o Mac de 24 GB, aprovechando su naturaleza MoE para mantener calidad de generación con solo 12,21 GiB de huella de pesos.
- Análisis de capturas y diagramas: gracias a la torre de visión y al pipeline image-text-to-text, permite extraer texto, describir interfaces o interpretar diagramas técnicos en flujos de documentación.
- Chat multi-turno con contexto largo: la huella reducida deja entre 3,2 y 3,8 GiB de margen para KV cache en GPUs de 16 GB y más de 11 GiB en GPUs de 24 GB, lo que permite conversaciones extensas con historial.
- Prototipado de agentes con decodificación especulativa: la cabeza MTP acelera la generación de tokens y reduce la latencia en bucles de razonamiento, útil para experimentar con pipelines de agentes sin infraestructura dedicada.
- Inferencia en estaciones de trabajo Apple Silicon: al residir completamente en memoria unificada de 24 GB, permite ejecutar el modelo en Macs para tareas de generación y análisis sin GPU dedicada.
- Evaluación comparativa de cuantizaciones: al existir cinco niveles (2,00 a 4,50 bpw) con métricas KL y Top-1 publicadas, sirve para estudiar el compromiso entre calidad y memoria en despliegues reales.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 permite integrar el modelo en productos comerciales sin obligaciones de apertura.

## Benchmarks y rendimiento

| Metrica | Balanced 3.00 bpw | Compact 2.50 bpw | Pro 4.00 bpw | Ultra 4.50 bpw |
|---|---|---|---|---|
| Model-Text KL | 0,014582 | 0,024393 | 0,004024 | 0,002631 |
| Top-1 | 96,49% | 95,44% | 98,18% | 98,56% |
| Top-5 | 99,963% | 99,922% | 99,998% | 99,998% |
| Delta PPL | +0,497% | +1,205% | -0,079% | +0,009% |
| Paradas prematuras | 0 / 46.262 | 0 | 0 | 0 |
| Huella núcleo / total | 12,21 / 12,80 GiB | 10,79 / 11,38 GiB | 15,06 / 15,65 GiB | 16,48 / 17,08 GiB |

La evaluación se realizó sobre 50 secuencias de 2.048 tokens (102.350 predicciones next-token, incluidas 46.262 de texto de asistente) en cinco dominios held-out (chat, código y otros). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,21 GiB para el núcleo sin MTP; 12,80 GiB incluyendo mtp.safetensors.
- GPU de 16 GB (RTX 5080, RTX 4080, RTX 5060 Ti 16 GB): cabe con 3,2-3,8 GiB de margen para KV cache.
- GPU de 24 GB (RTX 3090, RTX 4090): cabe con más de 11 GiB de margen para contexto largo y MTP.
- Apple Silicon de 24-32 GB: residente al 100% en memoria unificada.
- Opciones de despliegue: el repo no lista frameworks concretos; los tags mencionan CUDA, ROCm y Apple Silicon, y el formato TFQ TFP6 requiere el runtime de TensorFold (no es GGUF estándar). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; la cabeza MTP ofrece decodificación especulativa que puede reducir la latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini TFQ Balanced 3.00 bpw | 26,4B (MoE) | no disponible | TFQ TFP6 3,00 bpw | Apache 2.0 | Hugging Face (TensorFold) |
| Inkling-2-Mini TFQ Compact 2.50 bpw | 26,4B (MoE) | no disponible | TFQ TFP6 2,50 bpw | Apache 2.0 | Hugging Face (TensorFold) |
| Inkling-2-Mini TFQ Pro 4.00 bpw | 26,4B (MoE) | no disponible | TFQ TFP6 4,00 bpw | Apache 2.0 | Hugging Face (TensorFold) |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE) | no disponible | BF16 / NVFP4 / MXFP8 nativo | Apache 2.0 | Hugging Face (Thinking Machines) |

No se dispone de datos de benchmarks comparativos con modelos de otras familias (por ejemplo, alternativas MoE de tamaño similar) en la información proporcionada.

## Limitaciones y advertencias

- El campo inference del repo está marcado como false: requiere el runtime TFQ de TensorFold, no es un formato estándar (no GGUF) y puede no funcionar con frameworks convencionales.
- El campo idiomas no está disponible; no se puede garantizar cobertura multilingüe ni calidad fuera del inglés.
- La longitud de contexto no está documentada, lo que dificulta dimensionar el KV cache en producción.
- Riesgo de alucinación inherente a los modelos generativos; no se publican evaluaciones de factualidad.
- Sesgos conocidos: no documentados en la información disponible.
- La cuantización a 3,00 bpw introduce una degradación medible (ΔPPL +0,497%, Top-1 96,49% frente al 100% teórico); para tareas sensibles a la fidelidad conviene valorar el nivel Pro o Ultra.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base puede tener condiciones adicionales no reflejadas en esta ficha; conviene revisar la model card de thinkingmachines/Inkling-2-Mini.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria de la integridad funcional más allá de la verificación XXH64 de los shards.

## Enlaces

- Modelo cuantizado: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Balanced-3.00bpw
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Variante Compact 2.50 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Compact-2.50bpw
- Variante Micro 2.00 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Micro-2.00bpw
- Variante Pro 4.00 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Pro-4.00bpw
- Variante Ultra 4.50 bpw: https://huggingface.co/TensorFold/Inkling-2-Mini-TFQ-Ultra-4.50bpw
- Variante Inkling-2-Small (587B): https://huggingface.co/TensorFold/Inkling-2-Small-TFQ-Compact-2.32bpw
