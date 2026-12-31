# Thox-ai/ThoxNova-12B-Agent

## Resumen

ThoxNova-12B-Agent es un ajuste fino mediante LoRA de rango 8 sobre el modelo base google/gemma-4-12b-it, desarrollado por Thox-ai (THOX) y orientado a cargas de trabajo de agentes y llamada a herramientas (tool-calling). El repositorio distribuye tanto el adaptador PEFT (adapter_model.safetensors, 131 MB) como dos archivos GGUF listos para ejecutar con llama.cpp u Ollama (Q4_K_M de 7,38 GB y Q5_K_M de 8,55 GB), lo que permite desplegar el modelo en local sin necesidad de infraestructura en la nube.

El problema que aborda es el de los asistentes locales que deben invocar funciones de forma fiable y con respuestas breves: el ajuste reduce la longitud mediana de respuesta en tareas de razonamiento (de 586 a 326 tokens en GSM8K y de 932 a 550 en MATH) manteniendo la precisión en matemáticas. Sin embargo, la propia model card reconoce que el ajuste no supera al modelo base en exactitud de llamadas a herramientas (42,5 % frente a 49,3 %) ni en ARC-Challenge (82,0 % frente a 95,3 %), por lo que su relevancia radica más en el formato de salida compacto y en la disponibilidad de pesos GGUF que en una mejora de rendimiento bruto.

El modelo tiene 12B parámetros según la denominación del modelo base, contexto no especificado en la información disponible, licencia Apache 2.0 en el repositorio (con enlace a la licencia de Gemma 4 para el modelo base) y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 12B IT) con adaptador LoRA de rango 8 |
| Parametros totales | 12B (según denominación del modelo base; recuento de parámetros no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M (archivos GGUF publicados); adaptador en safetensors |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (repositorio); licencia Gemma 4 para el modelo base |
| Formato de pesos | Safetensors (adaptador PEFT), GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 entrenado mediante SFT sobre google/gemma-4-12b-it, según indican los tags del repositorio (lora, sft, agent, tool-calling). THOX realizó el ajuste fino y la conversión a GGUF; el modelo base es de Google. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO adicionales.

La innovación destacable no está en la arquitectura, sino en la optimización de la verbosidad: el ajuste recorta la longitud mediana de las respuestas (326 tokens en GSM8K frente a 586 del base; 550 en MATH frente a 932; y 2 tokens en ARC frente a 299) sin degradar la precisión en matemáticas. En ARC-Challenge la brevedad extrema (2 tokens) coincide con una caída de 13 puntos, lo que sugiere que el modelo responde con la letra directamente en lugar de razonar. El chat template se incluye con los archivos del modelo y debe usarse en lugar de construir el formato de prompt manualmente.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (thinking) activado por defecto en la evaluación publicada.
- Llamada a herramientas / function calling: 87 % de llamadas nativas cuando se necesita una herramienta y 100 % de abstención cuando ninguna herramienta aplica.
- Razonamiento matemático (GSM8K 90,7 %, MATH niveles 1-4 72,7 %) y preguntas de ciencia (ARC-Challenge 82,0 %).
- Respuestas compactas orientadas a agentes, con reducción de tokens de salida frente al modelo base.
- Capacidades multilingües: no disponibles (solo inglés).
- Capacidades de visión, audio o multimodal: no disponibles en la información proporcionada.
- Compatible con endpoints (tag endpoints_compatible) y despliegue local-first mediante Ollama y llama.cpp.

## Casos de uso

- Automatización de agentes locales con invocación de funciones: el modelo está ajustado para emitir llamadas a herramientas en formato nativo y abstenerse cuando ninguna herramienta encaja (100 % en el conjunto de 100 preguntas sin herramienta aplicable), lo que lo hace adecuado para orquestadores de agentes que ejecutan acciones sobre APIs locales.
- Asistentes de escritorio con presupuesto de tokens ajustado: la reducción de tokens de salida (326 frente a 586 en GSM8K) disminuye el coste computacional y la latencia en entornos de un solo equipo, donde cada token generado cuenta.
- Razonamiento matemático en local: mantiene la precisión del base en GSM8K (90,7 %) y MATH L1-4 (72,7 %) con respuestas más cortas, útil para tutores o calculadoras asistidas que necesitan respuestas concisas.
- Pipelines de CI/CD con comprobaciones asistidas: al integrarse como archivo GGUF en Ollama, puede invocarse desde scripts para resumir errores de build o sugerir correcciones con llamadas a herramientas del sistema.
- Prototipado de agentes multi-paso en inglés: el soporte de tool calling y el formato de chat incluido permiten construir bucles de razonamiento y acción sin depender de APIs externas.
- Evaluación comparativa de adaptadores LoRA: al publicar el adaptador (131 MB) junto a los GGUF, sirve como referencia reproducible para estudiar el efecto del SFT en verbosidad y exactitud de llamadas frente al base.
- Despliegue en equipos de sobremesa con GPU: los pesos Q4_K_M (7,38 GB) caben en GPUs de consumo de 8-12 GB de VRAM, permitiendo inferencia local sin servidor.

## Benchmarks y rendimiento

Evaluación estándar de THOX (150 ítems por conjunto, semilla por ítem, thinking activado, prompt de sistema plano, Ollama 0.40.26, Apple M4 Pro):

| Test | Base (gemma-4-12b-it) | ThoxNova-12B-Agent |
|---|---|---|
| GSM8K accuracy | 90,7 % | 90,7 % |
| MATH L1-4 accuracy | 72,7 % | 72,7 % |
| ARC-Challenge accuracy | 95,3 % | 82,0 % |
| Tool calls: native call made | 99,3 % | 87,0 % |
| Tool calls: exact match | 49,3 % | 42,5 % |
| No call when no tool fits | 100,0 % | 100,0 % |
| GSM8K median reply tokens | 586 | 326 |
| MATH median reply tokens | 932 | 550 |
| ARC median reply tokens | 299 | 2 |

El propio autor advierte que el modelo puntúa por debajo del base en ARC-Challenge, llamadas nativas y coincidencia exacta de llamadas. Los conjuntos pequeños tienen márgenes de ±4 puntos (150 ítems) y ±7 puntos (50 ítems). Todas las pruebas se realizaron en inglés.

## Requisitos de hardware

- VRAM estimada: el archivo Q4_K_M (7,38 GB) necesita 9.390 MB en el contexto más pequeño probado, según la model card; el Q5_K_M (8,55 GB) requiere más.
- GPU recomendadas: no especificadas por el autor; por tamaño, GPUs con 12 GB o más de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4090) para Q4_K_M con contexto reducido; A100/H100 para contextos largos o mayor throughput.
- GPU de consumo: sí cabe en GPUs de consumo de 12 GB o más con Q4_K_M; no está dimensionado para los dispositivos THOX ThoxMini y ThoxClip (7 GB disponibles para el modelo), según indica la model card.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxnova-12b-agent`), llama.cpp, Transformers + PEFT para el adaptador.
- Latencia y throughput: no disponibles; las mediciones se hicieron en un Apple M4 Pro Mac con Ollama 0.40.26, sin cifras de tokens por segundo publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxNova-12B-Agent | 12B (base Gemma 4 12B IT) | No disponible | GSM8K 90,7 %; tool calls exact 42,5 % | Apache 2.0 (repo) / Gemma 4 (base) | Hugging Face, GGUF, Ollama |
| google/gemma-4-12b-it (base) | 12B | No disponible | GSM8K 90,7 %; MATH 72,7 %; ARC 95,3 %; tool calls exact 49,3 % | Gemma 4 | Hugging Face |
| ThoxNova-12B-Core | 12B (base Gemma 4 12B IT) | No disponible | No disponible | Apache 2.0 (repo) | Hugging Face (adaptador distinto) |

El modelo base supera al ajuste en ARC-Challenge y en exactitud de llamadas a herramientas, aunque el ajuste produce respuestas más cortas. ThoxNova-12B-Core comparte base pero usa un adaptador y archivos diferentes, según aclara la model card.

## Limitaciones y advertencias

- El ajuste rinde por debajo del modelo base en ARC-Challenge (82,0 % frente a 95,3 %), en llamadas nativas (87,0 % frente a 99,3 %) y en coincidencia exacta de llamadas (42,5 % frente a 49,3 %).
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La model card declara explícitamente que no es un asistente público alineado en seguridad y que no debe usarse para decisiones médicas, legales, financieras o de seguridad sin revisión humana, ni para controlar dispositivos físicos sin paso de confirmación.
- Riesgo de alucinación inherente al modelo base; no se publican evaluaciones de fidelidad factual.
- La licencia del repositorio es Apache 2.0, pero el modelo base Gemma 4 tiene su propia licencia (enlace en la model card); conviene verificar compatibilidad para uso comercial.
- Los conjuntos de evaluación son pequeños (150 ítems por conjunto, ±4 puntos de margen), por lo que diferencias cercanas deben tratarse como empates.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.
- No está dimensionado para los dispositivos THOX ThoxMini y ThoxClip (7 GB disponibles); el Q4_K_M requiere 9.390 MB.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxNova-12B-Agent
- Modelo base: https://huggingface.co/google/gemma-4-12b-it
- ThoxNova-12B-Core: https://huggingface.co/Thox-ai/ThoxNova-12B-Core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Recursos gráficos del repositorio: hero-family.png, assets/thoxnova-12b-agent-badges.svg, assets/thoxnova-12b-agent-stack.svg, assets/thoxnova-12b-agent-accuracy.svg, assets/thoxnova-12b-agent-tools.svg, assets/thoxnova-12b-agent-tokens.svg (en la raíz del repositorio de Hugging Face)
