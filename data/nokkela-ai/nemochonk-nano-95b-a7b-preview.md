# nokkela-ai/NemoChonk-Nano-95B-A7B-Preview

## Resumen

NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje multimodal de tipo mixture-of-experts (MoE) con 95,2 mil millones de parámetros totales y 6,7 mil millones activos por token, publicado por nokkela-ai como fork independiente del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview. Se trata de la primera iteración de la familia NemoChonk, entrenada conjuntamente por Mistral y NVIDIA a través de la Nemotron Coalition. Acepta entradas de texto e imagen y produce texto, con una ventana de contexto de 1 millón de tokens.

Su relevancia radica en la relación entre capacidad y coste de inferencia: al activar solo 6,7B de parámetros por token, el modelo puede servirse en una única GPU H100 o H200 en precisión FP8, lo que lo hace apto para cargas de producción de alto volumen como asistentes conversacionales, generación de código, resumen de documentos extensos y flujos agénticos multi-paso. Incorpora además un mecanismo de esfuerzo de razonamiento configurable (low, high, max) que permite ajustar latencia frente a precisión por petición.

El modelo se distribuye bajo la licencia Mistral 5 Ecosystem Open-Weight License, con pesos en formato MXFP4, y soporta alrededor de 50 idiomas, entre ellos el castellano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer multimodal texto-imagen |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precisión nativa); FP8 para despliegue en H100/H200 |
| Idiomas soportados | ~50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | No disponible explícitamente; el repositorio ocupa 63,3 GB y la precisión declarada es MXFP4 |
| Tokenizer | n4-v6 (~262k vocabulario) |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado | 1x H100 o 1x H200 (FP8) |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura mixture-of-experts con 95,2B de parámetros totales de los que 6,7B se activan por token. Es multimodal en la entrada (texto e imagen) y solo texto en la salida, con tokenizer n4-v6 de aproximadamente 262k entradas de vocabulario. El contexto alcanza 1 millón de tokens, lo que permite procesar documentos extensos y sesiones agénticas prolongadas sin truncar.

El entrenamiento se realizó de forma conjunta entre Mistral y NVIDIA en el marco de la Nemotron Coalition, lo que supone el primer modelo preentrenado por ambos en esta colaboración. La precisión nativa de los pesos es MXFP4, y el despliegue recomendado usa FP8 sobre una H100 o H200. No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo expone un parámetro de esfuerzo de razonamiento (low, high, max) que ajusta el cómputo de razonamiento por petición, y parámetros de muestreo recomendados de temperature=1.0, top_p=1.0 y min_p=0.005.

## Capacidades

- Generación de texto en ~50 idiomas, incluido el castellano.
- Comprensión de imágenes como entrada (image-text-to-text), con salida en texto.
- Razonamiento multi-paso con esfuerzo configurable: low para latencia mínima, high por defecto y max para tareas complejas.
- Generación de código y tareas de agente de programación (evaluado en Terminal-Bench 4.1, FrontierCode 2.0 y SWE-Atlas-QnA-AA).
- Flujos agénticos y uso de herramientas: la model card recomienda descomponer tareas en pasos explícitos y definir las herramientas que el modelo puede invocar.
- Procesamiento de documentos extensos y conversaciones largas gracias a la ventana de 1M tokens.
- Capacidades multilingües amplias con cobertura de idiomas de Europa, Asia, Oriente Medio y África.
- No se menciona soporte de audio ni de salida de imagen.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener el historial completo de un cliente sin resumir ni truncar, y ajustar el esfuerzo de razonamiento a low para respuestas rápidas.
- Generación de código en producción: al puntuar en Terminal-Bench 4.1 y FrontierCode 2.0, puede integrarse en pipelines de CI/CD y en asistentes de programación que invocan herramientas (ejecución de tests, lectura de repositorios) mediante tool calling.
- Agentes de programación autónomos: la combinación de contexto de 1M tokens y esfuerzo de razonamiento max permite abordar tareas multi-paso sobre repositorios completos, con descomposición explícita de subtareas y llamadas a herramientas.
- Resumen y análisis de documentos largos: informes, contratos o expedientes que superan cientos de miles de tokens pueden procesarse en una sola pasada sin técnicas de chunking, con entrada de imágenes para documentos escaneados.
- Traducción multilingüe: con ~50 idiomas soportados, es adecuado para traducción y localización de contenido entre castellano y el resto de idiomas cubiertos.
- Copilotos empresariales con entrada visual: la modalidad image-text-to-text permite asistentes que interpretan capturas de pantalla, diagramas o documentos escaneados junto con instrucciones de texto.
- Investigación y fine-tuning local: al caber en una sola H100/H200, investigadores pueden ejecutar y ajustar un modelo de clase frontera en infraestructura propia.

## Benchmarks y rendimiento

Resultados publicados en la model card (Artificial Analysis Intelligence Index v5.0.2):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B total / 6,7B activos | Inkling 2 Small 594B total / 17B activos | Qwen4 35B A3B (xhigh) 35B total / 3B activos | Qwen3.8-Flash-Next 125B total / 6B activos |
|---|---|---|---|---|
| Intelligence Index total | 35,7 | 30,7 | 24,7 | 28,2 |
| AA-Briefcase v1.1 | 54,6 | 51,4 | 49,4 | 53,2 |
| AutomationBench-AA | 70,2 | 45,6 | 57,9 | 55,9 |
| GDP.pdf | 23,6 | 25,2 | 15,6 | 15,6 |
| FrontierCode 2.0-AA | 28,2 | 25,4 | 16,1 | 27,1 |
| Terminal-Bench 4.1 | 32,8 | 13,6 | 21,2 | 24,2 |
| Terminal-Bench-Science 0.1 | 18,1 | 5,7 | 5,2 | 7,1 |
| CritPt v2 Hard | 40,0 | 35,0 | 13,5 | 24,5 |
| AA-Omniscience v1.1 Accuracy | 19,7 | 33,8 | 18,9 | 23,5 |
| AA-Omniscience v1.1 Non-hallucination | 82,4 | 73,3 | 79,6 | 53,2 |
| HLE-Diamond | 24,6 | 28,7 | 11,1 | 16,3 |

Resultados del Artificial Analysis Coding Agent Index v2.1 (media de Terminal-Bench 4.1, SWE-Atlas-QnA-AA y FrontierCode 2.0):

| Benchmark | Mistral 5 Nano Preview (Max) 95,2B / 6,7B | GLM-5.3-Flash (Max) 320B / 18B |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Inkling 2 Small, Qwen4 35B A3B y Qwen3.8-Flash-Next no tienen puntuación publicada en el Coding Agent Index v2.1.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 63,3 GB en MXFP4; el despliegue recomendado en FP8 cabe en una única H100 o H200 (80 GB de VRAM).
- GPU recomendadas: 1x H100 o 1x H200 en FP8, según la model card.
- No se indica compatibilidad con GPU de consumo; con 95,2B de parámetros totales y 63,3 GB de pesos, no cabe en tarjetas consumer de 24 GB sin cuantización adicional no documentada.
- Opciones de despliegue: el tag del modelo indica vLLM; no se documentan otros motores (llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput: no disponible. La model card solo indica que el esfuerzo de razonamiento low ofrece las respuestas más rápidas y que el coste de inferencia es bajo por activar 6,7B de parámetros.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (este modelo) | 95,2B / 6,7B | 1M tokens | Mistral 5 Ecosystem Open-Weight License | Hugging Face (fork nokkela-ai del base de Mistral) |
| Inkling 2 Small | 594B / 17B | No disponible | No disponible | No disponible |
| Qwen4 35B A3B | 35B / 3B (excluye 20B de embedding n-gram y 2B de cabeza MTP) | No disponible | No disponible | No disponible |
| Qwen3.8-Flash-Next | 125B / 6B (excluye 51B de embedding n-gram y 4B de cabeza MTP) | No disponible | No disponible | No disponible |
| GLM-5.3-Flash | 320B / 18B | No disponible | No disponible | No disponible |

En el Intelligence Index v5.0.2, este modelo obtiene 35,7 frente a 30,7 de Inkling 2 Small, 24,7 de Qwen4 35B A3B y 28,2 de Qwen3.8-Flash-Next, con la ventaja de ser el de menor número de parámetros activos. En el Coding Agent Index v2.1 queda por detrás de GLM-5.3-Flash (31,1 frente a 36,8), aunque le supera en FrontierCode 2.0 (19,2 frente a 18,8).

## Limitaciones y advertencias

- La model card declara explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni otras decisiones de alto riesgo sin revisión humana.
- En AA-Omniscience v1.1 Accuracy obtiene 19,7, el segundo peor de la comparativa (solo supera a Qwen4 35B A3B con 18,9) y muy por debajo de Inkling 2 Small (33,8), lo que sugiere menor conocimiento factual cerrado; su tasa de no alucinación es alta (82,4), la mejor de la tabla.
- En GDP.pdf (23,6) queda por detrás de Inkling 2 Small (25,2), lo que indica margen de mejora en tareas de razonamiento sobre documentos.
- En HLE-Diamond obtiene 24,6 frente a 28,7 de Inkling 2 Small.
- La licencia Mistral 5 Ecosystem Open-Weight License es de tipo "other" con condiciones específicas; es necesario revisar LICENSE.md antes de uso comercial en producción.
- La ventana de 1M tokens no implica rendimiento uniforme en todo el rango; no se han publicado evaluaciones de degradación con la longitud de contexto.
- Es un modelo en estado Preview y un fork independiente de nokkela-ai (0 descargas y 0 likes en el momento de la consulta); no hay garantía de mantenimiento ni de paridad con el modelo base de Mistral.
- No se documentan sesgos conocidos ni el número de tokens de entrenamiento en la información disponible.

## Enlaces

- Hugging Face (fork): https://huggingface.co/nokkela-ai/NemoChonk-Nano-95B-A7B-Preview
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Perfil de Mistral en Hugging Face: https://huggingface.co/mistralai
- Banner del fork: https://raw.githubusercontent.com/NokkelaAI/nokkela-huggingface-fork-banner/main/nokkela-fork-banner.svg
