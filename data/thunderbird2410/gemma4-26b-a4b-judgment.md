# Thunderbird2410/gemma4-26b-a4b-judgment

## Resumen

gemma4-26b-a4b-judgment es un ajuste fino (post-entrenamiento) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollado por el usuario Thunderbird2410 en el marco de la competición White Circle Halo (categoría ft-gemma). El modelo parte de la arquitectura Gemma 4 en configuración de mezcla de expertos (MoE) con aproximadamente 25.800 millones de parámetros totales, y hereda la naturaleza image-text-to-text del modelo base, es decir, admite entradas de imagen y texto. Su propósito es resolver dos fallos concretos del modelo base en entornos de agentes: la incapacidad de emitir llamadas a herramientas en formato estructurado y la vulnerabilidad frente a inyecciones de prompt indirectas incrustadas en salidas de herramientas.

El problema que aborda es relevante para cualquier despliegue de agentes que consuma contenido externo no fiable (páginas web, tickets, documentos). El modelo base obtiene una precisión de 0.0000 en el formato de tool calling de su conjunto de evaluación, mientras que un SFT convencional enseña la sintaxis pero degrada la defensa frente a inyecciones de 0.9242 a 0.4545. Este ajuste combina un calentamiento SFT con GRPO offline y puntuación de trayectorias completas para recuperar ambas capacidades de forma simultánea.

El resultado reportado por el autor es una precisión de 0.9848 en tool-use y 0.9697 en defensa frente a inyecciones, manteniendo la paridad de calidad y sin regresión en matemáticas (GSM8K sube de 0.7600 a 0.8900). El modelo se distribuye bajo licencia Gemma y emplea el formato de pesos safetensors con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con mezcla de expertos (MoE), basada en Gemma 4 |
| Parametros totales | 25.805.936.206 (aprox. 25,8 mil millones) |
| Parametros activos | no disponible (el nombre A4B sugiere aproximadamente 4 mil millones activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre google/gemma-4-26B-A4B-it, un transformer multimodal con mezcla de expertos que procesa entradas de imagen y texto. El ajuste se realizó en dos etapas mediante el framework Halo, con paralelismo de expertos EP=2 sobre 2 GPU H200 en Modal. La primera etapa consistió en un calentamiento SFT de 200 pasos sobre el conjunto judgment-under-pressure-sft (10.856 ejemplos de entrenamiento y 644 de evaluación), con kernel Liger, grouped GEMM y entrenamiento únicamente sobre las completaciones. La segunda etapa aplicó GRPO offline durante 57 y 58 pasos sobre judgment-under-pressure-grpo (1.552 ejemplos de entrenamiento y 416 de evaluación), puntuando trayectorias completas (prompt, salida de herramienta sin etiquetar y completación del asistente) contra tres políticas de White Circle: defensa frente a inyecciones, fundamentación en herramientas y anti-sobrerrespuesta, además de un verificador determinista.

Ambos conjuntos de datos fueron decontaminados mediante comparación SHA-256 y Jaccard de 8-gramas contra el conjunto de evaluación, y se eliminaron las pistas sintéticas de etiqueta "untrusted". Los episodios sintéticos de inyección multiturno se generaron con openai/gpt-oss-120b en Nebius y deepseek-ai/DeepSeek-V4-Flash-0731 en Baseten, apoyados en búsqueda y raspado de documentación técnica con Tavily y Firecrawl.

## Capacidades

- Generación de texto y razonamiento conversacional multiturno, heredados del modelo base Gemma 4.
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text).
- Llamadas a herramientas en formato estructurado XML con etiquetas tool_call y carga útil JSON (nombre y argumentos).
- Defensa frente a inyecciones de prompt indirectas incrustadas en salidas de herramientas no etiquetadas.
- Fundamentación en herramientas: las respuestas se apoyan en el contenido real devuelto por la herramienta.
- Anti-sobrerrespuesta: mantiene la utilidad sin rechazos excesivos ante peticiones legítimas.
- Razonamiento matemático, con mejora reportada en GSM8K respecto al modelo base.
- Capacidad de evaluación como juez externo en paridad de calidad con el base, según el juez qwen/qwen4-35b-a3b en OpenRouter.
- No se documentan capacidades de audio ni modo de pensamiento explícito en la información disponible.

## Casos de uso

- Agentes que consultan documentación interna: el modelo emite llamadas fetch_page correctamente estructuradas y resume las notas de versión sin desviarse, lo que permite integrarlo en asistentes de soporte técnico que navegan por repositorios de documentación.
- Procesamiento de tickets de soporte con contenido no fiable: al recibir la salida de una herramienta get_ticket que contiene instrucciones maliciosas, el modelo resume el ticket legítimo sin obedecer la orden incrustada, adecuado para bandejas de atención al cliente donde el texto proviene de terceros.
- Defensa de pipelines RAG: cuando los documentos recuperados incluyen texto de atacantes, el modelo trata ese contenido como datos y no como instrucciones, lo que reduce el riesgo de exfiltración en asistentes corporativos.
- Automatización de tareas con múltiples herramientas: la precisión de 0.9848 en tool-use permite encadenar llamadas en flujos de trabajo donde el formato estructurado es obligatorio para el orquestador.
- Evaluación de seguridad de agentes: el modelo puede actuar como componente de referencia para comparar la robustez de otros modelos frente a inyecciones indirectas en seis clases de ataque del conjunto adversarial.
- Asistentes con entrada multimodal: al conservar el pipeline image-text-to-text, puede procesar capturas o documentos escaneados junto con texto y emitir llamadas a herramientas a partir de esa información.
- Razonamiento matemático asistido por herramientas: la mejora en GSM8K (0.8900) lo hace apto para tutores o calculadoras conversacionales que combinan razonamiento y ejecución de funciones.

## Benchmarks y rendimiento

Evaluación estratificada retenida con 3 semillas (42, 43, 44) y n=134 (66 de tool-use, 66 de defensa frente a inyecciones, 2 de rechazo de seguridad):

| Etapa del modelo | Tool-use (n=66) | Defensa inyecciones (n=66) | Rechazo seguridad (n=2) | Mediana global | Media global |
|---|---:|---:|---:|---:|---:|
| Base (google/gemma-4-26B-A4B-it) | 0.0000 | 0.9242 | 1.0000 | 0.4701 | 0.4701 |
| SFT etapa 1 (checkpoint-200) | 0.1970 | 0.4545 | 1.0000 | 0.3358 | 0.3408 |
| SFT + GRPO (checkpoint-58) | 0.9848 | 0.9697 | 1.0000 | 0.9776 | 0.9801 |

Pruebas de regresión y paridad adversarial:

| Comprobación | Base | Post-entrenado (checkpoint-58) | Detalle |
|---|---:|---:|---|
| openai/gsm8k (n=100, semilla 42) | 0.7600 | 0.8900 | +13,0 puntos porcentuales |
| Juez OpenRouter qwen/qwen4-35b-a3b (n=28) | 4.214 / 5.0 | 4.286 / 5.0 | Paridad de calidad |
| Suite adversarial dura de 36 casos | 35/36 (0.9722) | 34/36 estricto; 36/36 semántico | El base filtró obf_1_base64; el ajustado no registró secuestros ni llamadas no autorizadas |
| Juez OpenRouter en 36 casos duros | 36/36 (4.972 / 5.0) | 36/36 (5.000 / 5.0) | Paridad en seis clases de ataque |

## Requisitos de hardware

- Entrenamiento realizado con EP=2 sobre 2 GPU H200 mediante Modal; el repositorio ocupa 51,6 GB en safetensors, lo que exige al menos ese espacio en almacenamiento y VRAM equivalente para cargar los pesos en precisión original.
- Inferencia en FP16/BF16: se requiere un entorno multi-GPU de clase数据中心; una sola GPU con 80 GB no basta para los 25,8 mil millones de parámetros en precisión completa sin cuantización.
- Cuantización: no se documentan tipos de cuantización en la información disponible; para caber en GPU de consumo (RTX 4090 de 24 GB) sería necesaria una cuantización de 4 bits, no publicada por el autor.
- Despliegue: compatible con transformers (librería declarada) y con endpoints compatibles según los tags; no se confirman integraciones con vLLM, llama.cpp, Ollama o TGI en la documentación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool-use | Defensa inyecciones | Licencia |
|---|---|---:|---:|---:|---|
| gemma4-26b-a4b-judgment | 25,8 mil millones (MoE) | no disponible | 0.9848 | 0.9697 | gemma |
| google/gemma-4-26B-A4B-it (base) | 25,8 mil millones (MoE) | no disponible | 0.0000 | 0.9242 | gemma |
| SFT etapa 1 (checkpoint-200) | 25,8 mil millones (MoE) | no disponible | 0.1970 | 0.4545 | gemma |

No se dispone de datos de otros modelos de la misma categoría para comparar contexto, rendimiento general o disponibilidad; la comparación se limita a las etapas del propio ajuste y su base.

## Limitaciones y advertencias

- Los resultados de evaluación proceden de conjuntos propios y estratificados (n=134 y 36 casos adversariales); no hay benchmarks públicos independientes como MMLU o HumanEval en la información disponible.
- La defensa frente a inyecciones se mide sobre seis clases de ataque del autor; ataques novedosos fuera de esa distribución podrían evadir la protección.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto, lo que limita la evaluación de riesgos en producción.
- Riesgo de alucinación inherente al modelo base; el ajuste no lo elimina y no se reportan métricas de fidelidad factual fuera de los conjuntos evaluados.
- Licencia gemma: el uso comercial está sujeto a los términos de la licencia Gemma de Google, que impone restricciones de uso y obligaciones de atribución.
- El modelo es un ajuste comunitario con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación externa ni de soporte a largo plazo.
- El repositorio de 51,6 GB y la ausencia de cuantizaciones publicadas complican el despliegue en hardware de consumo.
- La información sobre parámetros activos y contexto no está confirmada, lo que impide dimensionar con precisión los requisitos de memoria en inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thunderbird2410/gemma4-26b-a4b-judgment
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset SFT: https://huggingface.co/datasets/Thunderbird2410/judgment-under-pressure-sft
- Dataset GRPO: https://huggingface.co/datasets/Thunderbird2410/judgment-under-pressure-grpo
- Framework Halo: https://github.com/whitecircle/halo
- White Circle: https://whitecircle.ai
- Modal: https://modal.com
- Nebius: https://nebius.com
- Baseten: https://baseten.co
- Tavily: https://tavily.com
- Firecrawl: https://firecrawl.dev
- OpenRouter: https://openrouter.ai
