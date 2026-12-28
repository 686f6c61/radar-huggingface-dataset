# Xylolabs/LFM2.5-8B-A1B-GGUF

## Resumen

LFM2.5-8B-A1B-GGUF es la cuantización en formato GGUF del modelo LFM2.5-8B-A1B de LiquidAI, publicada por Xylolabs con cuantización asistida por imatrix. El modelo base es un modelo de lenguaje de arquitectura híbrida MoE con 8,3 mil millones de parámetros totales y 1,5 mil millones activos, diseñado específicamente para despliegue en dispositivo (on-device) en CPU y GPU. Esta versión GGUF permite ejecutar el modelo en llama.cpp, Ollama y otros runtimes compatibles con GGML, con opciones que van desde Q8_0 (9,01 GB) hasta Q2_K (3,37 GB).

El modelo resuelve el problema de desplegar un LLM competente en entornos con memoria limitada, manteniendo un rendimiento competitivo con modelos densos y MoE de mayor tamaño en tareas de instrucciones y agentes. Su relevancia actual radica en la combinación de contexto de 128.000 tokens, soporte para 10 idiomas y una ventana de memoria reducida gracias a los 1,5B parámetros activos. La cuantización imatrix de Xylolabs añade datos medidos de degradación (KL divergence y Top-1 agreement) frente al modelo BF16, lo que permite elegir el compromiso tamaño/precisión con datos concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 24 capas (18 conv de doble compuerta + 6 GQA) |
| Parametros totales | 8,3B (8.467.856.832 segun metadatos del Hub) |
| Parametros activos | 1,5B |
| Longitud de contexto | 128.000 tokens |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q5_K_S, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q3_K_S, Q2_K |
| Idiomas soportados | Ingles, arabe, chino, frances, aleman, italiano, japones, coreano, portugues, espanol |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | GGUF (imatrix) |

## Arquitectura y entrenamiento

LFM2.5-8B-A1B es un modelo híbrido MoE de 24 capas que combina 18 capas de convolución de doble compuerta con 6 capas de atención GQA (Grouped Query Attention). Esta mezcla reduce el coste computacional respecto a un transformer denso puro mientras mantiene capacidad de modelado de secuencias largas. El modelo se entrenó con un presupuesto de 38 billones de tokens y posteriormente se afinó con reinforcement learning para tareas de razonamiento, según la model card del modelo base.

La versión GGUF de Xylolabs se generó mediante cuantización imatrix (importancia de pesos calculada con datos de calibración), lo que preserva mejor la precisión en cuantizaciones bajas. La model card reporta métricas de divergencia KL frente al modelo BF16 en tres conjuntos (WikiText-2, chat y texto held-out). El modelo base tiene una ventana de contexto de 128.000 tokens y un vocabulario de 128.000 tokens. No se dispone de información detallada sobre la composición exacta del dataset de entrenamiento ni sobre si se aplicó DPO u otra técnica específica de alineación más allá del RL mencionado.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y seguimiento de instrucciones complejas, con modo de razonamiento (etiquetas think) según la model card del modelo base.
- Soporte de tool calling y function calling, orientado a agentes que encadenan llamadas a herramientas.
- Capacidades de agente multi-paso: la model card destaca "chaining tool calls" y seguimiento de instrucciones complejas en dispositivos.
- Multilingüe: 10 idiomas (inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués y español).
- Modelo solo texto (text-only), sin capacidades de visión ni audio.
- Despliegue en CPU y GPU con soporte declarado para llama.cpp, MLX, vLLM y SGLang (en el modelo base; esta versión GGUF está pensada para llama.cpp).

## Casos de uso

- Asistente personal en dispositivo: el modelo puede ejecutarse en un portátil o móvil con llama.cpp y una cuantización Q4_K_M (5,46 GB), gestionando conversaciones multi-turno con contexto de hasta 128.000 tokens sin depender de la nube.
- Agentes que encadenan herramientas: con soporte de tool calling y razonamiento multi-paso, puede orquestar llamadas a APIs en un flujo agéntico local, adecuado para automatización de tareas de escritorio.
- Atención al cliente multilingüe: los 10 idiomas soportados permiten atender consultas en español, inglés, árabe o japonés con un único despliegue, usando Q5_K_M (6,45 GB) para mayor fidelidad.
- Generación de código asistida en local: puede integrarse en editores o pipelines de CI/CD mediante llama.cpp, aprovechando la cuantización Q6_K (7,13 GB) para reducir la degradación de precisión.
- Procesamiento de documentos largos: la ventana de 128.000 tokens permite resumir o responder preguntas sobre informes extensos, contratos o bases de conocimiento, con cuantizaciones Q4_K_M o superiores.
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_S (4,04 GB) y Q2_K (3,37 GB) permiten ejecutar el modelo en GPUs consumer de 6-8 GB o en CPU con RAM moderada, a costa de una mayor divergencia KL (0,138 y 0,265 respectivamente).
- Evaluación y prototipado rápido: el formato GGUF con `llama-cli -hf` permite probar el modelo en segundos sin infraestructura, útil para investigadores que comparan cuantizaciones.

## Benchmarks y rendimiento

La model card de esta cuantización proporciona métricas de fidelidad frente al modelo BF16 (divergencia KL y acuerdo Top-1), no benchmarks de tareas estándar como MMLU o HumanEval. Los datos disponibles son:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 9,01 GB | 0,02599 | 0,02713 | 0,01693 | 0,02335 | 94,02% |
| Q6_K | 7,13 GB | 0,02903 | 0,02842 | 0,01911 | 0,02552 | 93,56% |
| Q5_K_M | 6,45 GB | 0,03700 | 0,03550 | 0,02237 | 0,03163 | 92,80% |
| Q5_K_S | 6,10 GB | 0,04050 | 0,03760 | 0,02556 | 0,03455 | 92,36% |
| Q4_K_M | 5,46 GB | 0,05426 | 0,05405 | 0,04040 | 0,04957 | 90,40% |
| Q4_K_S | 5,15 GB | 0,06347 | 0,06842 | 0,04685 | 0,05958 | 89,73% |
| IQ4_XS | 4,83 GB | 0,07437 | 0,05991 | 0,05708 | 0,06379 | 89,05% |
| Q3_K_M | 4,38 GB | 0,12642 | 0,10229 | 0,10580 | 0,11150 | 85,39% |
| Q3_K_S | 4,04 GB | 0,15861 | 0,12499 | 0,13119 | 0,13826 | 83,61% |
| Q2_K | 3,37 GB | 0,29477 | 0,22801 | 0,27240 | 0,26506 | 77,55% |

Las cuantizaciones por debajo de 4,5 bpw (marcadas con asterisco en la model card) están destinadas a entornos con memoria muy limitada. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,37 GB (Q2_K) y 9,01 GB (Q8_0) solo para los pesos; hay que añadir memoria para el contexto KV, que con 32.000 tokens y Q8_0 cabe en una GPU de 12 GB según la model card.
- GPU recomendadas: el modelo base está optimizado para inferencia en dispositivo; en GPU, una RTX 4090 (24 GB) ejecuta sin problemas Q8_0 con contexto largo, y una RTX 3060 (12 GB) puede ejecutar Q8_0 con 32K de contexto.
- Cabe en GPU consumer: sí, desde GPUs de 6-8 GB con cuantizaciones Q3/Q4; Q4_K_M (5,46 GB) entra en tarjetas de 8 GB con contexto moderado.
- Opciones de despliegue: llama.cpp (soporte nativo GGUF, comando `llama-cli -hf Xylolabs/LFM2.5-8B-A1B-GGUF:Q4_K_M`), Ollama (importando el GGUF) y cualquier runtime compatible con GGML. El modelo base declara soporte para vLLM y SGLang, pero esta versión GGUF está orientada a llama.cpp.
- Latencia y throughput: no se han publicado cifras concretas en la información disponible; la model card del modelo base afirma "unmatched throughput" en su clase de tamaño en CPU y GPU, pero sin números medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| LFM2.5-8B-A1B-GGUF (este) | 8,3B total / 1,5B activos | 128.000 | lfm1.0 | GGUF en Hugging Face |
| LFM2.5-8B-A1B (base) | 8,3B total / 1,5B activos | 128.000 | lfm1.0 | Pesos completos en Hugging Face |
| LFM2.5-8B-A1B-Base | 8,3B total / 1,5B activos | 128.000 | lfm1.0 | Pesos completos para fine-tuning |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, Llama, Qwen o Mistral de tamaño similar); la model card solo menciona que el modelo es "competitivo con modelos densos y MoE mucho más grandes" sin ofrecer la tabla comparativa completa, que remite a BENCHMARKS.md del repositorio.

## Limitaciones y advertencias

- Riesgo de alucinación: la model card del modelo base menciona explícitamente el índice AA-Omniscience, que penaliza las respuestas incorrectas y las alucinaciones; el modelo puede generar contenido factualmente incorrecto.
- Degradación por cuantización: en cuantizaciones por debajo de 4,5 bpw (IQ4_XS, Q3_K_M, Q3_K_S, Q2_K) la divergencia KL aumenta notablemente (hasta 0,265 en Q2_K) y el acuerdo Top-1 cae al 77,55%, lo que puede afectar tareas sensibles a la precisión.
- Idioma: aunque soporta 10 idiomas, no se han publicado evaluaciones por idioma en la información disponible; el rendimiento en idiomas distintos del inglés puede ser inferior.
- Licencia: LFM Open License v1.0 (lfm1.0), que es una licencia "other" no estándar; es necesario revisar sus términos antes de uso comercial, ya que puede incluir restricciones específicas.
- Modelo solo texto: no soporta visión, audio ni otras modalidades.
- Contexto largo: aunque la ventana es de 128.000 tokens, el uso de contexto muy largo incrementa el consumo de memoria KV y puede degradar la calidad; la model card solo garantiza Q8_0 con 32K en 12 GB.
- Formato GGUF: esta versión está pensada para llama.cpp y runtimes GGML; no es directamente utilizable en vLLM o SGLang sin conversión.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-8B-A1B
- Modelo base (Base): https://huggingface.co/LiquidAI/LFM2.5-8B-A1B-Base
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-8b-a1b
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/lfm2.5-8b-a1b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Tensix BFP GPTQ (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-GGUF/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/LFM2.5-8B-A1B-GGUF/blob/main/accuracy-by-size.csv
- Artificial Analysis (evaluación Omniscience): https://artificialanalysis.ai/evaluations/omniscience
- Papers citados en los tags: arXiv:2511.23404 y arXiv:2607.15232
