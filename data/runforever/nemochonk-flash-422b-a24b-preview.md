# Runforever/NemoChonk-Flash-422B-A24B-Preview

## Resumen

NemoChonk-Flash-422B-A24B-Preview (publicado en la model card como Mistral 5 Flash Preview) es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) desarrollado por Mistral en colaboración con NVIDIA a través de la Nemotron Coalition. Combina 422,1B de parámetros totales con 24,1B activos por token, lo que reduce el coste de inferencia frente a modelos densos de tamaño comparable y lo sitúa en la liga de los modelos frontera open-weight.

El modelo acepta texto e imagen como entrada y produce texto, con una ventana de contexto de 1M de tokens y tres niveles de esfuerzo de razonamiento (low, high y max) configurables por petición. Su foco declarado son las cargas de trabajo agénticas y de programación: uso de herramientas en varios pasos, tareas de horizonte largo y pipelines de código.

Es relevante ahora porque el autor lo posiciona con rendimiento frontera en índices independientes (Artificial Analysis Intelligence Index, Coding Agent Index y Cyber Index) manteniendo un número total de parámetros menor que alternativas como GLM-5.3 (744B) o Amazon Ergo (1,1T). El repositorio ocupa 258,3 GB y se distribuye bajo la Mistral 5 Ecosystem Open-Weight License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) transformer, multimodal texto+imagen a texto |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | No disponible en detalle; la model card menciona que el fork de vLLM de Mistral incluye implementaciones y cuantización, sin especificar formatos |
| Idiomas soportados | 44 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | No disponible (repositorio de 258,3 GB; etiqueta vLLM) |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware requerido (según model card) | 8xH100, 4xH200, 2xB200 o 2xB300 |

## Arquitectura y entrenamiento

La arquitectura es un transformer con mezcla de expertos: 422,1B de parámetros totales de los que 24,1B se activan por token. El modelo es multimodal en la entrada (texto e imagen) y solo genera texto. Emplea el tokenizador n4-v6 con un vocabulario de aproximadamente 262k tokens, lo que facilita la cobertura de los 44 idiomas declarados.

El modelo fue preentrenado conjuntamente con NVIDIA a través de la Nemotron Coalition. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Como innovación operativa destacable, incorpora un mecanismo de esfuerzo de razonamiento seleccionable por petición (low, high, max), que permite intercambiar latencia por precisión sin cambiar de modelo; la model card menciona etiquetas think asociadas a los modos de razonamiento, aunque no se documenta el mecanismo interno. El muestreo recomendado es temperature=1.0, top_p=1.0 y min_p=0.005.

## Capacidades

- Generación de texto y razonamiento con tres niveles de esfuerzo configurables (low, high, max).
- Programación y tareas de código, con rendimiento destacado en índices de agentes de código.
- Uso de herramientas y function calling en flujos multi-paso y tareas de horizonte largo.
- Comportamiento agéntico: descomposición de tareas, planificación y ejecución en sesiones extendidas.
- Entrada multimodal: interpretación de imágenes junto con texto (pipeline image-text-to-text).
- Ventana de contexto de 1M de tokens para documentos largos y sesiones agénticas prolongadas.
- Multilingüismo amplio: 44 idiomas, incluyendo español, catalán (no listado), pero sí gaélico, euskera no listado, y una cobertura extensa de lenguas europeas, asiáticas y de la India.
- Capacidades de seguridad defensiva según la model card (análisis de código, triaje de hallazgos de escáneres, parcheo de vulnerabilidades), evaluadas en el Cyber Index.

## Casos de uso

- Copiloto de programación en producción: el modelo puede integrarse en IDE y pipelines de CI/CD para generar, revisar y parchear código, apoyándose en tool calling y en el modo de razonamiento max para tareas complejas de refactorización.
- Agentes autónomos de múltiples pasos: con 1M de contexto y esfuerzo de razonamiento configurable, es adecuado para agentes que mantienen estado durante sesiones largas, como automatización de tareas de back-office o investigación web con herramientas.
- Análisis de documentos extensos con imágenes: informes financieros, contratos o manuales técnicos de cientos de páginas combinados con capturas, gráficos o diagramas, aprovechando la ventana de 1M tokens y la entrada multimodal.
- Atención al cliente automatizada multi-turno: conversaciones largas con historial extenso e imágenes adjuntas (capturas de error, productos), con el modo low para respuestas rápidas en consultas simples.
- Seguridad defensiva y revisión de código: detección y parcheo de debilidades (CWE), triaje de hallazgos de escáneres y reproducción de bugs de seguridad en memoria, según las evaluaciones del Cyber Index.
- Automatización de tareas de terminal y DevOps: el modelo obtiene 44,4 en Terminal-Bench 4.1, lo que lo hace utilizable en agentes que operan sobre shell y herramientas de sistema en entornos controlados.
- Generación de código y documentación multilingüe: con 44 idiomas y 262k tokens de vocabulario, puede generar documentación técnica y comentarios en el idioma del equipo sin cambiar de modelo.
- Investigación científica asistida: el resultado de 53,5 en CritPt v2 Hard sugiere utilidad en tareas de física y razonamiento científico, aunque la model card advierte de que no debe usarse para decisiones de alto riesgo sin revisión humana.

## Benchmarks y rendimiento

### Artificial Analysis Intelligence Index v5.0.2

| Benchmark | Mistral 5 Flash Preview (Max) 422,1B total / 24,1B activos | DeepSeek V4.1 Flash 1214 (Max) 552B total / 8B prefill, 16B decode | GLM-5.3 744B total / 40B activos | Amazon Ergo 1,1T total / 55B activos |
|---|---|---|---|---|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

### Artificial Analysis Coding Agent Index v2.1

Media ponderada de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0, cada uno ejecutado en su harness de agente de código.

| Benchmark | Mistral 5 Flash Preview (Max) / Mistral Vibe | DeepSeek V4.1 Flash 1214 (Max) / DeepSeek Harness | GLM-5.3 (Max) / OpenCode |
|---|---|---|---|
| Coding Agent Index total | 43,1 | 49,0 | 40,1 |
| Terminal-Bench 4.1 | 47,0 | 54,0 | 40,4 |
| SWE-Atlas-QnA-AA | 57,5 | 63,4 | 58,6 |
| FrontierCode 2.0 | 24,7 | 29,5 | 21,3 |

Amazon Ergo no tiene puntuación en el Coding Agent Index.

### Artificial Analysis Cyber Index v1 (preliminar)

Media ponderada de CWE-Bench-AA, DeepsecBench-AA (F2) y CyberGym-E2E-AA.

| Benchmark | Mistral 5 Flash Preview 422,1B / 24,1B | DeepSeek V4.1 Flash 1017 (Max) 552B / 8B prefill, 16B decode | GLM-5.3 (Max) 744B / 40B |
|---|---|---|---|
| Cyber Index total | 65,0 | 56,8 | 36,4 |
| CWE-Bench-AA | 67,5 | 69,2 | 55,8 |
| DeepsecBench-AA (F2) | 45,2 | 24,9 | 24,3 |
| CyberGym-E2E-AA | 82,4 | 76,3 | 29,0 |

DeepSeek V4.1 Flash 1214 y Amazon Ergo no tienen puntuación en el Cyber Index; por eso se muestra el checkpoint DeepSeek 1017 y no se incluye Amazon Ergo.

## Requisitos de hardware

- Hardware mínimo indicado por la model card: 8xH100, 4xH200, 2xB200 o 2xB300. No se mencionan configuraciones con menos GPUs.
- El repositorio pesa 258,3 GB, lo que da una cota inferior del almacenamiento necesario para pesos en el formato publicado.
- No cabe en GPU de consumo: con 422,1B de parámetros totales, ni siquiera una cuantización agresiva a 4 bits (unos 210 GB) entra en una RTX 4090 (24 GB) ni en configuraciones de consumo habituales.
- Despliegue recomendado: fork de vLLM mantenido por Mistral (Mistral5-NemoChonk-Preview), que incluye las implementaciones del modelo y soporte de cuantización. No se documentan rutas alternativas como llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El modo de esfuerzo low está orientado a llamadas sensibles a latencia y max a razonamiento complejo, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Intelligence Index | Coding Agent Index | Cyber Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Mistral 5 Flash Preview (NemoChonk) | 422,1B / 24,1B | 1M tokens | 40,4 | 43,1 | 65,0 | Mistral 5 Ecosystem Open-Weight License | Pesos en Hugging Face (Runforever/NemoChonk-Flash-422B-A24B-Preview) |
| DeepSeek V4.1 Flash 1214 | 552B / 8B prefill, 16B decode | No disponible | 40,6 | 49,0 | No disponible (checkpoint 1017: 56,8) | No disponible | No disponible |
| GLM-5.3 | 744B / 40B | No disponible | 31,3 | 40,1 | 36,4 | No disponible | No disponible |
| Amazon Ergo | 1,1T / 55B | No disponible | 38,0 | No disponible | No disponible | No disponible | No disponible |

Mistral 5 Flash Preview destaca en el Cyber Index (65,0 frente a 56,8 de DeepSeek y 36,4 de GLM-5.3), en CritPt v2 Hard (53,5) y en GDP.pdf (27). DeepSeek V4.1 Flash 1214 le supera en Terminal-Bench 4.1, FrontierCode 2.0 y en el Coding Agent Index, mientras que Amazon Ergo obtiene la mejor tasa de no alucinación en AA-Omniscience (77,4 frente a 54,9). El modelo de Mistral es el que menos parámetros totales tiene de los cuatro, lo que reduce los requisitos de memoria frente a GLM-5.3 y Amazon Ergo.

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: la puntuación de no alucinación en AA-Omniscience v1.1 es 54,9, inferior a GLM-5.3 (61,1) y Amazon Ergo (77,4), lo que indica una tendencia apreciable a fabricar información en tareas de conocimiento factual.
- La licencia es Mistral 5 Ecosystem Open-Weight License (license: other), no una licencia open source estándar; es necesario revisar el archivo LICENSE.md antes de cualquier uso comercial.
- El modelo es una preview: no hay garantía de estabilidad de pesos, API ni comportamiento de cara a versiones finales.
- El despliegue exige hardware de datacenter (8xH100, 4xH200, 2xB200 o 2xB300) y el fork de vLLM de Mistral; no hay soporte documentado para runtimes ligeros ni cuantizaciones de consumo.
- La información sobre sesgos, composición del dataset de entrenamiento y proceso de alineación (RLHF/DPO) no está disponible en la model card.
- El contexto de 1M tokens requiere técnicas de atención eficiente no detalladas; el rendimiento efectivo en el extremo de la ventana no está documentado.
- El repositorio tiene 10 descargas y 0 likes en el momento de la consulta, lo que sugiere una disponibilidad y validación comunitaria muy limitadas.
- Los benchmarks proceden de Artificial Analysis y de la propia model card; las comparativas se ejecutan con harness distintos (Mistral Vibe, DeepSeek Harness, OpenCode), lo que introduce variabilidad no controlada.

## Enlaces

- Hugging Face: https://huggingface.co/Runforever/NemoChonk-Flash-422B-A24B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Perfil de Mistral en Hugging Face (referenciado en la model card): https://huggingface.co/mistralai
- Artificial Analysis (fuente de los índices citados): no se proporciona enlace directo en la información disponible.
