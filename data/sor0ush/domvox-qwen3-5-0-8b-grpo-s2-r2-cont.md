# Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-r2-cont

## Resumen

domvox Qwen3.5-0.8B GRPO es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario Sor0ush, orientado a una tarea muy concreta: la narración "Read-Aloud" con conciencia de maquetación, es decir, convertir tablas HTML y expresiones matemáticas en KaTeX/MathML en prosa hablada natural. El modelo se distribuye en dos formatos: un grafo ONNX cuantizado en q4 de aproximadamente 667 MB, pensado para ejecutarse íntegramente en el navegador con Transformers.js v4 (WebGPU o WASM CPU), y los pesos completos en BF16 (model.safetensors, unos 1,75 GB) compatibles con transformers y vLLM.

El ajuste se realizó mediante GRPO (Group Relative Policy Optimization) con TRL, partiendo de una fase previa de SFT y continuando con un entrenamiento de Stage-2 (run `grpo-s2-r2-cont`, semilla 79443156, LoRA r=16, alpha=32, lr=6e-6, beta=0.05, temperatura 0.75, G=8, 19 de 180 pasos). La relevancia del modelo radica en que demuestra que un modelo de 0,87 mil millones de parámetros puede alcanzar tasas de acierto cercanas al 90 % en una tarea estructurada de conversión tabla/matemáticas a prosa, quedando por debajo de un profesor frontera (GLM-5.4) pero muy por encima del modelo base y de la línea base SFT.

La arquitectura subyacente es la de Qwen3.5-0.8B, un transformer decoder-only con 873.438.784 parámetros totales (dato de los metadatos del Hub). El tamaño reducido y el formato ONNX q4 permiten su despliegue en entornos sin GPU dedicada, incluidos navegadores web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen/Qwen3.5-0.8B) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX q4 (grafo OPT) y BF16 (safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) y ONNX (q4) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3.5-0.8B y se ha especializado mediante un pipeline de ajuste en dos fases. La primera fase consistió en un SFT que elevó la tasa de acierto del judge `spoken_clarity` del 18,38 % (base) al 68,65 %, y la tasa de paridad numérica del 47,03 % al 89,73 %. La segunda fase, de la que resulta esta versión, aplica GRPO con LoRA (rango 16, alpha 32), tasa de aprendizaje 6e-6, beta 0,05, temperatura 0,75 y 8 generaciones por prompt (G=8), entrenando 19 pasos de un máximo de 180 (época parcial 0,21).

El entrenamiento se detuvo por límite de tiempo (115 minutos) y no por degradación, tal y como documenta el autor: las métricas seguían mejorando (0,8814 → 0,9091 → 0,9268) con un KL de 0,0273. La función de recompensa (`v2_balanced`) combina dos componentes: un judge calibrado basado en DeepSeek-V4.1-Flash que evalúa la claridad de la prosa hablada (`J`) y un verificador determinista de paridad numérica (`NP`) que comprueba que los datos de tabla o matemáticas se preservan al convertirse en texto. El conjunto de evaluación es el dataset de salida `Sor0ush/domvox-grpo-benchmark`, con n=185 casos de retención (held-out T-19). La innovación técnica destacable es la combinación de un verificador determinista estricto con un judge calibrado como señales de recompensa, lo que permite optimizar simultáneamente la naturalidad del habla y la fidelidad numérica.

## Capacidades

- Generación de texto orientada a la conversión de datos estructurados en prosa hablada.
- `table-to-speech`: lectura natural de tablas HTML, transformando filas y columnas en frases entendibles para un oyente.
- `math-to-speech`: verbalización de expresiones KaTeX o MathML en notación matemática hablada.
- Conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecución en navegador mediante Transformers.js v4 con WebGPU (sin necesidad de `shader-f16`) y fallback a WASM CPU.
- Despliegue servidor con transformers y vLLM a partir de los pesos BF16.
- Razonamiento de dominio acotado: la tarea de "layout-aware Read-Aloud" narrativa.
- No se documentan capacidades de visión reales, audio, tool calling, function calling ni agentes de múltiples pasos en la información disponible.

## Casos de uso

- Accesibilidad web: convertir tablas comparativas de documentación técnica en narración para lectores de pantalla. El modelo procesa HTML y devuelve prosa, lo que evita la lectura literal de celdas.
- Lectura de informes financieros en voz alta: una tabla de resultados trimestrales se verbaliza manteniendo la paridad numérica (componente `NP` del entrenamiento), reduciendo errores en cifras clave.
- Explicación de fórmulas en plataformas educativas: expresiones LaTeX/KaTeX se convierten en frases como "el seno de x al cuadrado" para tutorías por voz.
- Asistentes de voz offline en el navegador: gracias al formato ONNX q4 (667 MB) y WebGPU, se integra en aplicaciones web sin enviar datos a un servidor, útil por privacidad.
- Lectura de fichas técnicas y hojas de producto: tablas de especificaciones de vehículos, medicamentos o hardware convertidas en resumen hablado para un canal de atención.
- Documentación científica accesible: artículos con muchas ecuaciones se transforman en explicaciones narradas para podcasts o audiolibros científicos.
- Integración en pipelines de accesibilidad en CI/CD: generación automática de descripciones habladas de tablas al publicar documentación en HTML.
- Resumen verbal de paneles de datos: dado un fragmento de tabla con métricas, generar un párrafo narrado que un bot de voz pueda leer.

## Benchmarks y rendimiento

| Modelo (brazo) | Judge spoken_clarity | numeric_parity | Ambos pasados | starter_holdout Judge |
|---|---:|---:|---:|---:|
| base_qwen3.5_0.8b | 18,38 % | 47,03 % | 16,22 % | 12,5 % |
| finetuned_onnx (línea base SFT) | 68,65 % | 89,73 % | 65,95 % | 37,5 % |
| teacher_frontier (GLM-5.4) | 92,43 % | 99,46 % | 91,89 % | 81,2 % |

El propio modelo GRPO reporta, como triage local de Stage-2, los siguientes datos: NP local 96,8 %, determinista 95,1 % y acierto conjunto ("Both") 89,7 %. No se publican resultados en benchmarks generalistas como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Inferencia en BF16 (model.safetensors, ~1,75 GB): se recomienda una GPU con al menos 4 GB de VRAM efectivos si se cuantiza en memoria, o ~4–6 GB para BF16 completo con margen para KV cache. Cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070/4090, y en GPUs de centro de datos A100/H100 (con infrautilización evidente).
- Inferencia ONNX q4 (~667 MB): ejecutable en WebGPU (sin `shader-f16`) o WASM CPU; cabe en cualquier navegador moderno con GPU integrada o discreta de gama media.
- Cabe en GPU de consumo: sí, en prácticamente cualquier tarjeta de los últimos 6 años con 4 GB o más de VRAM para BF16, y sin GPU en el caso del ONNX q4 en CPU/navegador.
- Opciones de despliegue: Transformers.js v4 (navegador, WebGPU/WASM), `transformers` (Python), vLLM (según la model card, compatible), y potencialmente llama.cpp/Ollama si se generan GGUF a partir del safetensors (no documentado por el autor).
- Latencia y throughput: no disponible. El modelo es de tamaño pequeño, por lo que se espera baja latencia en GPU y ejecución interactiva en navegador, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Renderizado benchmark T-19 | Licencia | Disponible |
|---|---|---|---|---|---|
| domvox Qwen3.5-0.8B GRPO (este) | 873 M | No disponible | Both 89,7 % (triage local Stage-2) | Apache-2.0 | Hugging Face, ONNX y safetensors |
| Qwen/Qwen3.5-0.8B (base) | 873 M | No disponible | Both 16,22 % | Apache-2.0 | Hugging Face |
| finetuned_onnx (línea base SFT del propio proyecto) | 873 M | No disponible | Both 65,95 % | Apache-2.0 | ONNX en la misma familia |
| GLM-5.4 (profesor frontera) | No disponible (mucho mayor) | No disponible | Both 91,89 % | No disponible | No disponible como teacher |

La comparativa se limita al entorno de la tarea específica del proyecto (conversión tabla/matemáticas a prosa); no hay datos públicos de comparación con otros modelos de accesibilidad web o table-to-speech.

## Limitaciones y advertencias

- Especialización muy estrecha: el modelo está optimizado para table-to-speech y math-to-speech. Su rendimiento en otras tareas de purpose general es desconocido y probablemente inferior al del Qwen3.5-0.8B base.
- Dependencia de un judge calibrado (DeepSeek-V4.1-Flash) y de un verificador determinista para evaluar; las métricas reportadas no provienen de benchmarks estándar (MMLU, etc.) y no son directamente comparables con otras publicaciones.
- Riesgo de alucinación en datos numéricos: aunque se entrena con paridad numérica determinista, la tasa de fallo conjunto "Both" quedó en 89,7 % en triage local y 65,95–68,65 % en las métricas de retención T-19/SFT; en producción conviene verificar siempre las cifras.
- El entrenamiento se detuvo de forma parcial (19/180 pasos, límite de tiempo), por lo que el modelo no está completamente convergido; el autor indica que continúa mejorando.
- Idiomas soportados no documentados; el corpus de entrenamiento se describe en inglés funcional y no se garantiza multilingüismo.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; aun así, la información de entrenamiento y dataset de recompensa no está totalmente detallada, lo que traslada al usuario la responsabilidad sobre los datos que introduzca.
- Modelo de tamaño pequeño (0,87 B parámetros): su capacidad de razonamiento profundo y su ventana de contexto (no disponible) pueden ser insuficientes para tablas muy grandes o documentos extensos.
- Publicado con 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de uso en producción ni validación externa.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-r2-cont
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset de benchmark y guía de continuación Stage-2: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
- Transformers.js (biblioteca oficial de ejecución en navegador): https://huggingface.co/docs/transformers.js
- Repositorio TRL (utilizado para SFT/GRPO): https://github.com/huggingface/trl
- No se han encontrado papers, blogs o demos adicionales en la información proporcionada.
