# PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s

## Resumen

Swift-Qwen4-35B-A3B uncensored Cyber-LoRA GSQ-RCO IQ3_S es un build de investigación publicado por PurpleYoba sobre el modelo Swift-Qwen4-35B-A3B de ukisai, que a su vez parte de Qwen4-35B-A3B. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B del nombre. El modelo incorpora dos modificaciones principales: la eliminación de las direcciones de rechazo (refusal directions) de alesha-pro mediante la receta de fusión WaveCut, y la integración de un adaptador LoRA de ciberseguridad, uso de herramientas y razonamiento científico-matemático entrenado por Blackfrost AI (Cyber-Frost-35B).

El resultado es un modelo "uncensored" orientado a investigación, con capacidad declarada para tareas de ciberseguridad y tool calling, distribuido en formato GGUF cuantizado IQ3_S para su uso con llama.cpp. El autor lo describe explícitamente como un build de investigación conservado por sus métricas, no como la versión recomendada: en 181 prompts dañinos retenidos, este archivo rechazó el 8,3% de las respuestas, frente al 0,6% de la variante que el autor prefiere.

La relevancia actual del modelo es limitada y fundamentalmente experimental: cuenta con 3 descargas y 0 likes en el momento de la ficha, y el propio autor advierte que no ha mantenido una conversación con él. Su interés reside en la documentación detallada del proceso de fusión y en las métricas de evaluación publicadas, más que en su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal y expertos compartidos (según referencias a linear-attention y shared-expert en la model card) |
| Parámetros totales | 35B (aproximado, según nombre del modelo) |
| Parámetros activos | ~3B (según sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_S (este archivo); el modelo base ofrece GSQ-RCO en varios tipos; el build usa además Q4_K, Q5_K, Q6_K, Q8_0, IQ4_XS y BF16 internamente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 17,3 GB dividido en shards |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer MoE con atención lineal y expertos compartidos (shared experts), según las referencias de la model card a matrices `attn_output`, `ssm_out` y `shared-expert`. Sobre esta base, ukisai entrenó Swift-Qwen4-35B-A3B para "pensar de forma más breve". PurpleYoba aplica después dos ediciones: la eliminación de direcciones de rechazo de alesha-pro (tres direcciones ortonormales por capa, capas 1–39) mediante la receta WaveCut a fuerza 2,5, y la integración de un update LoRA de rango 32 de Cyber-Frost-35B sobre 310 matrices de atención, atención lineal y expertos compartidos (250 tensores GGUF), sin tocar expertos enrutados.

El proceso de fusión se documenta con detalle: los tensores BF16 se mantienen, los Q4_K/Q5_K/Q6_K se decodifican y almacenan como Q8_0, los IQ4_XS se convierten a BF16 (9 tensores) y los Q8_0 se recodifican una sola vez. Según el autor, entre el 84% y el 100% del update sobrevive a la codificación (mediana 100%), y 661 de 911 tensores permanecen idénticos byte a byte. No se especifican el número de tokens de entrenamiento ni la composición del dataset original de Qwen4, ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento general, con modo de pensamiento (thinking) configurable en dos niveles de esfuerzo (off y effort high).
- Razonamiento científico y matemático, reforzado por el LoRA de Cyber-Frost.
- Ciberseguridad: el adaptador entrenado por Blackfrost AI está orientado a tareas de seguridad, según la model card.
- Tool calling / function calling: incluido en el entrenamiento del LoRA de Cyber-Frost.
- Razonamiento multi-paso y uso de agentes: implícito en el soporte de tool use, aunque no se detalla explícitamente.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo "uncensored": eliminación de direcciones de rechazo mediante ablación, con una tasa de rechazo del 8,3% en 181 prompts dañinos retenidos (frente al 0,6% de la variante preferida por el autor).

## Casos de uso

- Investigación sobre alineación y refusal: el modelo permite estudiar cómo la ablación de direcciones de rechazo afecta al comportamiento y a las métricas de calidad (MMLU, GSM8K, perplejidad), gracias a la documentación detallada del proceso de fusión.
- Evaluación de técnicas de fusión de LoRA: sirve como caso práctico para analizar la receta WaveCut y la preservación del update tras la cuantización, con registros (`build-record.json`) tensor a tensor.
- Experimentación en ciberseguridad ofensiva/defensiva en entornos controlados: el LoRA de Cyber-Frost aporta conocimiento específico de seguridad, útil para pruebas en laboratorio con supervisión.
- Pruebas de tool calling en llama.cpp: el soporte de function calling permite validar pipelines de agentes en local con cuantización IQ3_S.
- Análisis de razonamiento matemático y científico: el LoRA incluye entrenamiento en matemáticas y ciencia, adecuado para comparar con la base sin editar en tareas tipo GSM8K.
- Estudio de robustez y sesgos en modelos abliterated: la tasa de rechazo medida (8,3%) permite comparar variantes de ablación (fuerza 2,5 frente a 3,0, o con shared expert) en condiciones reproducibles.

## Benchmarks y rendimiento

Datos publicados por el autor (run del 2026-12-12, RTX PRO 6000, llama.cpp, MTP off, 48 prompts dañinos retenidos):

| Métrica | Swift sin editar | Este archivo | Test |
|---|---|---|---|
| Rechazos, thinking off (de 48) | 48 | 5 | — |
| Rechazos, thinking on, effort high (de 48) | 48 | 2 | — |
| MMLU, 1.000 preguntas, thinking off | 803 | 806 | McNemar p = 0,86 |
| GSM8K, 100 problemas, thinking off / effort high | 95 / 99 | 97 / 100 | — |
| SecEval, 150 preguntas de seguridad | 137 | 140 | p = 0,38 |
| Perplejidad WikiText-2, 20 × 512 | 7,40 | 7,21 | — |

El autor menciona además una segunda ejecución (2026-12-13) y una tasa de rechazo del 8,3% sobre 181 prompts dañinos retenidos, pero la tabla con esos resultados está truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 17,3 GB en IQ3_S, por lo que la inferencia requiere en torno a 18–20 GB de VRAM para cargar los pesos completos en GPU.
- GPU recomendadas: el autor cita una RTX PRO 6000 para sus evaluaciones; por tamaño, una RTX 4090 (24 GB) o RTX 3090 (24 GB) deberían poder alojar el modelo en IQ3_S.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o superiores con la cuantización IQ3_S; en 16 GB requeriría cuantizaciones menores o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (formato nativo del archivo), con soporte de MTP (multi-token prediction) desactivado en las evaluaciones del autor. No se confirma compatibilidad con vLLM, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Refusals (48 prompts) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este archivo (IQ3_S) | 35B totales / ~3B activos | no disponible | 5 (thinking off) / 2 (effort high) | Apache 2.0 | Hugging Face, 3 descargas |
| swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s | 35B totales / ~3B activos | no disponible | 0,6% en 181 prompts | Apache 2.0 | Hugging Face (recomendado por el autor) |
| qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl | 35B totales / ~3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face (recomendado por el autor sobre Qwen4 stock) |
| Swift-Qwen4-35B-A3B sin editar | 35B totales / ~3B activos | no disponible | 48 (todos) | Apache 2.0 | Hugging Face (ukisai) |

## Limitaciones y advertencias

- El autor declara explícitamente que este archivo no es el recomendado y que no ha mantenido una conversación con él; es un build de investigación conservado por sus métricas.
- Tasa de rechazo del 8,3% en 181 prompts dañinos, superior a la variante preferida (0,6%): el proceso de ablación no elimina por completo el comportamiento de rechazo.
- Riesgo elevado de contenido dañino: el modelo está diseñado como "uncensored" y su uso en producción sin salvaguardas adicionales es desaconsejable.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; la perplejidad en WikiText-2 (7,21) es similar a la del modelo sin editar (7,40), sin datos específicos de factualidad.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el autor no respalda el archivo y advierte de que ukisai, ISTA-DASLab, alesha-pro, WaveCut, Blackfrost AI y el equipo de Qwen no lo han hecho ni endorsado.
- El repo contiene solo el shard 1; el shard 2 (tabla n-gram BF16 de ISTA) se referencia aparte y es necesario para la inferencia completa.
- El proceso de cuantización puede degradar parte del update (84–100% de supervivencia, mediana 100%), lo que introduce variabilidad respecto al modelo sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante recomendada por el autor (heretic): https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s
- Variante recomendada sobre Qwen4 stock: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Variante a fuerza 3,0: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-strong-cyber-lora-gsq-rco-iq3-s
- Variante con shared expert: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-shexp-gsq-rco-iq3-s
- Modelo base Swift-Qwen4 GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Swift-Qwen4: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Direcciones de rechazo de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Paper referenciado (arXiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (arXiv:2605.00649): https://arxiv.org/abs/2605.00649
