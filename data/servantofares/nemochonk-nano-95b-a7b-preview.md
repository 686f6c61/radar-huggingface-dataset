# servantofares/NemoChonk-Nano-95B-A7B-Preview

## Resumen
NemoChonk-Nano-95B-A7B-Preview es un modelo de lenguaje de tipo mixture-of-experts (MoE) publicado por el usuario servantofares en Hugging Face, que se presenta en la model card como "Mistral 5 Nano Preview", integrante de la familia NemoChonk y fruto de un preentrenamiento conjunto con NVIDIA a través de la Nemotron Coalition. El modelo combina 95,2B parámetros totales con 6,7B parámetros activos por token, lo que permite servir inferencia de clase frontera en una sola GPU H100 o H200.

Su propuesta de valor se apoya en tres ejes: una ventana de contexto de 1 millón de tokens, entrada multimodal (texto e imagen) con salida de texto, y un esfuerzo de razonamiento configurable por petición (low, high, max). Todo ello con una licencia de pesos abiertos del ecosistema Mistral 5 y soporte para aproximadamente 50 idiomas, lo que lo sitúa como candidato para cargas de producción de alto volumen y para investigación aplicada con recursos de GPU limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; detalles de capas no disponibles |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MXFP4 (precisión nativa); FP8 para despliegue en H100/H200; otras cuantizaciones no disponibles |
| Idiomas soportados | ~50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other) |
| Formato de pesos | No disponible (el repo ocupa 63,3 GB; la model card no detalla safetensors ni GGUF) |
| Tokenizer | n4-v6, vocabulario de ~262k tokens |
| Modalidades | Entrada de texto e imagen, salida de texto |
| Esfuerzo de razonamiento | Low / High / Max (por defecto: High) |
| Hardware recomendado | 1x H100 o 1x H200 en FP8 |

## Arquitectura y entrenamiento
La arquitectura es un transformer con mezcla de expertos (MoE) de 95,2B parámetros totales y 6,7B activos por token, lo que reduce el coste de inferencia a alta concurrencia manteniendo capacidad de modelo grande. El tokenizer n4-v6 con ~262k entradas y la precisión nativa MXFP4 apuntan a un diseño orientado a despliegue eficiente en hardware de datacenter. La model card no detalla el número de capas, la dimensión oculta, el número de expertos ni la estrategia de enrutamiento.

En cuanto al entrenamiento, se indica que es el primer modelo preentrenado conjuntamente con NVIDIA mediante la Nemotron Coalition, pero no se publican el volumen de tokens, la composición del dataset ni si hubo fases de RLHF, DPO o razonamiento con refuerzo. La innovación destacable documentada es el control de esfuerzo de razonamiento (low/high/max) por petición, que permite ajustar latencia frente a precisión, junto con la ventana de 1M tokens y la entrada multimodal.

## Capacidades
- Generación de texto y razonamiento con niveles de esfuerzo configurables (low, high, max).
- Comprensión de imágenes combinada con texto (entrada multimodal, salida textual).
- Generación y edición de código, con evaluación en benchmarks de agentes de programación (Terminal-Bench, SWE-Atlas, FrontierCode).
- Razonamiento matemático y científico (CritPt v2 Hard, Terminal-Bench-Science).
- Ventana de contexto de 1M tokens para documentos largos y sesiones agénticas extendidas.
- Soporte multilingüe en aproximadamente 50 idiomas, incluidos español, catalán no listado, euskera no listado, y una amplia cobertura de lenguas europeas, asiáticas y de la India.
- Capacidades de agente y razonamiento multi-paso, con recomendaciones explícitas para descomponer tareas y definir herramientas.
- Tool calling / function calling: la model card menciona flujos agénticos con definición de herramientas, aunque no detalla el protocolo exacto.
- Modo de razonamiento extendido ("thinking") mediante el nivel max, sin que se documenten etiquetas think concretas.

## Casos de uso
- Atención al cliente automatizada: con 1M tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentación de producto adjunta, y el nivel low permite respuestas rápidas en consultas simples.
- Generación de código en producción: su rendimiento en Terminal-Bench 4.1 (32,8 en el índice de inteligencia) y en FrontierCode 2.0 (28,2) lo hace apto para asistentes de código y pipelines de CI/CD con llamadas a herramientas.
- Agentes de automatización de terminal y DevOps: el modelo puede ejecutar tareas multi-paso en entornos de línea de comandos, con esfuerzo max para depuración compleja.
- Análisis de documentos largos: informes financieros, contratos o expedientes de cientos de miles de tokens caben en la ventana de 1M, con entrada de imágenes para escaneos y gráficos.
- Traducción y localización multilingüe: cobertura de ~50 idiomas, incluidos español, portugués, francés, alemán, árabe, hindi y lenguas de la India, adecuada para pipelines de localización.
- Copilotos con visión: extracción de información de capturas, diagramas o documentos escaneados combinada con razonamiento textual.
- Investigación y fine-tuning local: al caber en una H100/H200 y publicarse con licencia de pesos abiertos, es viable para experimentación académica y ajuste fino.
- Seguridad defensiva: la model card incluye un Cyber Index preliminar con evaluaciones de detección y parcheo de vulnerabilidades (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA), lo que sugiere uso en triaje de hallazgos de escáneres.

## Benchmarks y rendimiento

Artificial Analysis Intelligence Index v5.0.2 (Mistral 5 Nano Preview en modo Max):

| Benchmark | Nano 95B A7B | Inkling 2 Small (594B/17B) | Qwen4 35B A3B (xhigh) | Qwen3.8-Flash-Next (125B/6B) |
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

Artificial Analysis Coding Agent Index v2.1:

| Benchmark | Nano 95B A7B (Mistral Vibe) | GLM-5.3-Flash (320B/18B, Mistral Vibe) |
|---|---|---|
| Coding Agent Index total | 31,1 | 36,8 |
| Terminal-Bench 4.1 | 25,8 | 34,3 |
| SWE-Atlas-QnA-AA | 48,4 | 57,3 |
| FrontierCode 2.0 | 19,2 | 18,8 |

Nota de la model card: Artificial Analysis no ha publicado puntuaciones del Coding Agent Index para Inkling 2 Small, Qwen4 35B A3B ni Qwen3.8-Flash-Next; la comparación con GLM-5.3-Flash se hace por ser un modelo abierto considerablemente mayor. También se incluye un Cyber Index v1 preliminar (CWE-Bench-AA, DeepsecBench-AA, CyberGym-E2E-AA) cuyos valores numéricos no aparecen completos en la información disponible.

## Requisitos de hardware
- VRAM estimada: el modelo se sirve en una sola H100 o H200 en FP8; el repo ocupa 63,3 GB, por lo que el peso en MXFP4/FP8 ronda esa cifra y el margen para KV cache de 1M tokens exige GPU de 80 GB o superior.
- GPU recomendadas: NVIDIA H100 (80 GB) o H200 (141 GB) para producción; no se documenta soporte en GPUs de consumo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en tarjetas similares sin cuantización agresiva no documentada.
- Despliegue: la model card etiqueta el modelo con vLLM; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El nivel de esfuerzo low se describe como el más rápido y max como el más exhaustivo, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Intelligence Index 35,7; multimodal; 1 GPU H100/H200 |
| Inkling 2 Small | 594B / 17B | No disponible | No disponible | Intelligence Index 30,7; mejor en Omniscience y HLE |
| Qwen4 35B A3B | 35B / 3B (excluye embedding n-gram de 20B y cabeza MTP de 2B) | No disponible | No disponible | Intelligence Index 24,7 |
| Qwen3.8-Flash-Next | 125B / 6B (excluye embedding n-gram de 51B y cabeza MTP de 4B) | No disponible | No disponible | Intelligence Index 28,2 |
| GLM-5.3-Flash | 320B / 18B | No disponible | No disponible | Mejor en Coding Agent Index (36,8 frente a 31,1) |

## Limitaciones y advertencias
- La model card declara explícitamente que el modelo no está diseñado para diagnóstico médico, asesoramiento legal ni decisiones de alto riesgo sin revisión humana.
- Riesgo de alucinación: la puntuación de no-alucinación en AA-Omniscience v1.1 es 82,4, buena pero no perfecta; la precisión en ese mismo benchmark es baja (19,7), por lo que conviene verificar hechos.
- El rendimiento en tareas de conocimiento factual (Omniscience Accuracy 19,7 y HLE-Diamond 24,6) queda por debajo de Inkling 2 Small, lo que sugiere debilidad relativa en conocimiento enciclopédico frente a razonamiento y agentes.
- En el Coding Agent Index, GLM-5.3-Flash supera al modelo en Terminal-Bench y SWE-Atlas, aunque Nano gana en FrontierCode 2.0.
- Licencia "Mistral 5 Ecosystem Open-Weight License": es una licencia de pesos abiertos con condiciones específicas del ecosistema Mistral 5; deben revisarse los términos comerciales en LICENSE.md antes de uso en producción.
- El modelo es una "Preview" con fecha de creación 2026-12-18, sin descargas ni likes en el momento de la consulta; no hay evidencia de despliegue en producción ni de soporte comunitario.
- No se documentan sesgos conocidos, límites por idioma ni comportamiento de seguridad más allá del Cyber Index preliminar.
- El formato de pesos no está especificado, lo que complica la integración con herramientas distintas de vLLM.

## Enlaces
- Hugging Face: https://huggingface.co/servantofares/NemoChonk-Nano-95B-A7B-Preview
- Licencia (referenciada en la model card): LICENSE.md en el repositorio
- Perfil de Mistral en Hugging Face (mencionado en la model card): https://huggingface.co/mistralai
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código ni demos adicionales.
