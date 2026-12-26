# Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF

## Resumen

Qwen-AgentWorld-35B-A3B es un «modelo del mundo» de lenguaje (language world model) desarrollado por Qwen (Alibaba) cuyo objetivo es simular entornos de agentes: dado un historial de interacción y una acción propuesta, predice la siguiente respuesta del entorno (un terminal, una herramienta, una web, una app de Android o un sistema operativo). Es el primer modelo que cubre siete dominios de interacción agéntica en un único modelo, con arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos por token.

La variante que nos ocupa, Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF, es una cuantización en formato GGUF producida por Xylolabs y publicada el 23 de diciembre de 2026, pensada para su uso con llama.cpp en hardware con memoria limitada. El repositorio se actualizó por última vez el 26 de diciembre de 2026 y acumula 1.543 descargas.

Su relevancia radica en que permite ejecutar un simulador de entornos agéntico (no solo texto conversacional) en equipos locales: con Q4_K_M ocupa 22,12 GB y mantiene un 96,37 % de acuerdo top-1 con el modelo BF16 original, lo que lo hace viable en GPUs consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con mezcla de expertos (MoE); 40 capas, dimension oculta 2048 |
| Parametros totales | 35B (34.660.610.688 segun metadatos del Hub) |
| Parametros activos | 3B por token |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS (imatrix) |
| Idiomas soportados | no disponible (los evaluadores de cuantizacion incluyen texto en coreano y codigo) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

Otros datos del repositorio: tamano total de 135,0 GB, biblioteca `gguf`, pipeline `text-generation`, modelo base `Qwen/Qwen-AgentWorld-35B-A3B` (relacion `quantized`), embedding de tokens 248.320 (padded).

## Arquitectura y entrenamiento

El modelo es un transformer causal con arquitectura de mezcla de expertos: 35B de parámetros totales, 3B activos por token, 40 capas y dimensión oculta de 2048. Culmina un entrenamiento en tres etapas: preentrenamiento continuo (CPT) para inyectar conocimiento específico de entornos, ajuste supervisado (SFT) para activar el razonamiento de predicción del siguiente estado, y aprendizaje por refuerzo con GSPO para afinar la fidelidad de la simulación. El punto distintivo es que la modelización del entorno es el objetivo de entrenamiento desde la etapa CPT, no una adaptación a posteriori sobre un LLM generalista.

El desarrollo parte de Qwen3.5-35B-A3B-Base y aporta un bucle de pensamiento extenso antes de responder (etiquetas think), lo que el autor advierte que puede consumir varios miles de tokens de contexto. El repositorio de Qwen en GitHub publica una plantilla de prompt de sistema por cada uno de los siete tipos de entorno. No se detalla en la información disponible el volumen exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Simulación de las respuestas de entornos: terminal, herramientas (MCP / tool calling), búsqueda, ingeniería de software (SWE), Android, web y sistema operativo.
- Predicción del siguiente estado del entorno a partir del historial y de la acción del agente.
- Razonamiento de cadena larga (puede pensar varios miles de tokens antes de responder).
- Generalización zero-shot a entornos fuera de dominio (por ejemplo, OpenClaw).
- Perturbaciones controlables y construcción de entornos ficticios.
- Capacidad de agente base: la warm-up de RL sobre trayectorias de un turno y no agénticas transfiere a tareas agénticas multi-turno con tool calling en 7 benchmarks.
- Generación de texto, coreano y código (usados en la evaluación de las cuantizaciones).
- No es un modelo multimodal: el repositorio GGUF es solo texto, como el original.

## Casos de uso

- Entrenamiento por RL de agentes sin entorno real: el modelo actúa como simulador de terminal o de web y genera recompensas o transiciones en lugar de ejecutar código en un sandbox, reduciendo coste y riesgo de ejecución.
- Evaluación de agentes en CI/CD: Se pueden probar trayectorias multi-turno de tool calling contra respuestas simuladas reproducibles antes de desplegar contra APIs reales.
- Desarrollo de asistentes de programación: simula la salida de comandos de terminal y de herramientas de sistema para testear flujos de agentes de edición de código sin riesgo de dañar máquinas reales.
- Simulación de interacciones web y Android: genera respuestas plausibles de apps y sitios (clics, formularios, navegación) para validar agentes de automatización de UI antes de conectar los dispositivos o navegadores reales.
- Generación de datos sintéticos de trayectorias agénticas: el modelo puede producir historiales de interacción para alimentar el entrenamiento de otros agentes.
- Simulación de entornos fuera de dominio: la generalización zero-shot permite aproximar herramientas o servicios nuevos que no aparecían en el entrenamiento.
- Investigación en modelización del mundo de lenguaje: banco de pruebas para estudiar la fidelidad de simuladores de entorno, con perturbaciones controlables y entornos ficticios.

## Benchmarks y rendimiento

La model card de la cuantización publica métricas de fidelidad con respecto al BF16 sobre WikiText-2, chat en formato propio del modelo y texto en coreano y código no visto. La columna «Answers» cuenta aciertos a siete preguntas cortas, dos en coreano (BF16 = 7/7).

| Cuantizacion | Tamano | Mean KL | Top-1 | Answers |
|---|---:|---:|---:|---:|
| Xylolabs Q8_0 | 36,85 GB | 0,0020 | 98,40 % | 7/7 |
| Xylolabs Q5_K_M | 26,46 GB | 0,0046 | 97,53 % | 7/7 |
| Xylolabs Q4_K_M | 22,12 GB | 0,0088 | 96,37 % | 7/7 |
| Xylolabs IQ4_XS | 19,54 GB | 0,0126 | 95,69 % | 7/7 |
| Xylolabs Q3_K_M | 16,84 GB | 0,0278 | 93,64 % | 7/7 |
| Xylolabs IQ3_XXS | 13,21 GB | 0,0684 | 90,20 % | 7/7 |

El autor indica que, con un batch size distinto, el BF16 obtiene un mean KL de alrededor de 0,001, por lo que las cuantizaciones dentro de esa franja son equivalentes. Las pruebas se ejecutaron con llama.cpp sobre una NVIDIA H200, con todas las capas en GPU.

El modelo base cita múltiples benchmarks (no detallados aquí). Por dominio, no hay cifras publicadas en la información disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 ~37 GB, Q5_K_M ~26,5 GB, Q4_K_M ~22 GB, IQ4_XS ~19,5 GB, Q3_K_M ~17 GB, IQ3_XXS ~13,2 GB. La medición de referencia se hizo en H200 con todas las capas en GPU.
- GPU recomendadas: H200, H100 o A100 (40 GB o más) para Q8_0 y Q5_K_M; RTX 4090 o equivalentes de 24 GB para Q4_K_M e IQ4_XS; tarjetas de 16 GB o 24 GB con offload parcial para Q3_K_M / IQ3_XXS.
- Consumo consumer: sí cabe, en RTX 4090 / 5090 con Q4_K_M (22 GB), o en GPUs de 16-24 GB con cuantizaciones de 3 bits sacrificando calidad (top-1 90-94 %).
- Opciones de despliegue: llama.cpp (b13263 o posterior), `llama-server` (ejemplo con `-hf Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF:Q4_K_M -c 32768 --temp 0.6 --top-p 0.95 --top-k 20`). El modelo base es compatible con Transformers, vLLM y SGLang.
- Latencia y throughput: no disponible, más allá de la ejecución en H200 reportada.

## Comparativa con modelos similares

No se dispone de métricas comparativas contra otros simuladores de entorno agéntico en la información proporcionada.

| Modelo | Parametros | Contexto | Fidelidad | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen-AgentWorld-35B-A3B (base) | 35B / 3B activos | no disponible | BF16 = 7/7 | Apache-2.0 | safetensors |
| Xylolabs Q4_K_M (esta ficha) | mismo | no disponible | top-1 96,37 % vs BF16 | Apache-2.0 | GGUF |
| Xylolabs Q3_K_M | mismo | no disponible | top-1 93,64 % vs BF16 | Apache-2.0 | GGUF |

No se identifican en la información disponible modelos comparables de otros fabricantes en la misma tarea.

## Limitaciones y advertencias

- Riesgo de alucinación: al ser un modelo de lenguaje que simula entornos, puede producir respuestas plausibles pero incorrectas. La fidelidad baja notablemente en cuantizaciones por debajo de 4 bits (IQ3_XXS: 90,2 % top-1 frente a 98,4 % en Q8_0).
- Pensamiento de longitud variable: el modelo puede razonar varios miles de tokens antes de responder; si se le da un contexto justo, puede devolver respuestas incompletas o no terminar de pensar.
- Idiomas: la información disponible no detalla la cobertura multilingüe; se ha evaluado con coreano y código.
- Licencia Apache-2.0, igual que el original; el autor sólo advierte de consultar el archivo NOTICE para avisos adicionales.
- Requiere llama.cpp b13263 o superior.
- Ajustes de muestreo recomendados: temperatura 0,6, top-p 0,95, top-k 20 (los de Qwen).
- El GGUF es solo texto, como el modelo original; no hay soporte multimodal en esta cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen-AgentWorld-35B-A3B
- Modelo base Qwen3.5-35B-A3B-Base: https://huggingface.co/Qwen/Qwen3.5-35B-A3B-Base
- Informe técnico (arXiv): http://arxiv.org/abs/2606.24597
- Blog de Qwen: https://qwen.ai/blog?id=qwen-agentworld
- Demo interactiva: https://qwen.ai/blog?id=qwen-agentworld#interactive-demo-interactive-demo
- Repositorio Qwen-AgentWorld (prompts por entorno): https://github.com/QwenLM/Qwen-AgentWorld
- Prompts: https://github.com/QwenLM/Qwen-AgentWorld/tree/master/prompts
- Coleccion Hugging Face: https://huggingface.co/collections/Qwen/qwen-agentworld
- ModelScope: https://modelscope.cn/collections/Qwen/Qwen-AgentWorld
- Archivo BENCHMARKS.md del repo GGUF: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF/blob/main/accuracy-by-size.csv
- Licencia: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF/blob/main/LICENSE
- Avisos: https://huggingface.co/Xylolabs/Qwen-AgentWorld-35B-A3B-GGUF/blob/main/NOTICE
