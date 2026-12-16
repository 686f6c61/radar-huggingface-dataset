# PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s

## Resumen

Qwen4-35B-A3B-uncensored-cyber-lora-gsq-rco-iq3-s es una cuantización GGUF en formato IQ3_S publicada por el usuario PurpleYoba sobre el modelo base Qwen/Qwen4-35B-A3B (una arquitectura MoE de 35.000 millones de parámetros totales y 3.000 millones activos, según el identificador). El archivo combina dos ediciones: la eliminación de direcciones de rechazo (refusal directions) de alesha-pro aplicada con la receta de merge WaveCut, y el update entrenado de Blackfrost AI Cyber-Frost-35B, un LoRA orientado a ciberseguridad, uso de herramientas y razonamiento científico y matemático, sin la edición de rechazo propia de Cyber-Frost.

La relevancia de esta publicación radica en que documenta de forma inusualmente rigurosa el proceso de merge tensor a tensor, el impacto en precisión de cada tipo de cuantización y una evaluación comparativa contra el archivo original de ISTA-DASLab y contra una variante sin el update de Cyber-Frost. El autor advierte explícitamente de que se trata de un experimento y no de un release probado: en una prueba ampliada de 181 prompts dañinos, el modelo rechazó aproximadamente uno de cada diez (9,7 % de 362 respuestas).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) derivada de Qwen4-35B-A3B; incluye matrices de atención, linear-attention, shared-expert y un head MTP |
| Parametros totales | 35B (según el identificador del modelo base; no verificado en la ficha) |
| Parametros activos | 3B (según el identificador A3B; no verificado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S (cuantización principal del archivo); internamente los tensores modificados se almacenan en Q8_0, BF16 o IQ4_XS según el caso |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE con matrices de atención, linear-attention, expertos compartidos (shared experts) y expertos enrutados (routed experts), además de un head MTP (multi-token prediction). Sobre esa base, ISTA-DASLab publicó una cuantización GSQ-RCO en IQ3_S con codebooks aprendidos para los expertos enrutados.

Sobre ese archivo, PurpleYoba aplica dos modificaciones. Primero, las tres direcciones ortonormales por capa (capas 1 a 39) de alesha-pro, eliminadas mediante la receta de merge de WaveCut: la matriz que escribe la salida de cada capa en el residual stream se transforma como W − 2,5·DᵀD·(W + Δ), y la proyección down del experto compartido como W + (I − DᵀD)·Δ, de modo que el update no escriba nada a lo largo de las direcciones de rechazo. Segundo, el update entrenado de Cyber-Frost-35B, un LoRA de rango 32 sobre 310 matrices de atención, linear-attention y shared-expert (250 tensores GGUF), que no toca ningún experto enrutado. El proceso de precisión es explícito: los tensores BF16 de ISTA permanecen en BF16; los tensores Q4_K, Q5_K y Q6_K se decodifican con ggml, se modifican y se almacenan como Q8_0; los 9 tensores IQ4_XS se decodifican, modifican y almacenan como BF16; y los tensores Q8_0 del experto compartido se reconstruyen desde los pesos BF16 de Qwen y se recodifican una sola vez como Q8_0. Los expertos enrutados con codebooks GSQ, los routers, los embeddings, el head MTP y el resto de tensores quedan idénticos byte a byte respecto al archivo de ISTA. El autor publica `build-record.json` y `build-tensors.json` con la regla aplicada, el tipo antes y después, la fracción del update que sobrevive a la codificación y el sha256 de cada tensor modificado.

## Capacidades

- Generación de texto conversacional en formato multi-turno (tag `conversational`).
- Razonamiento matemático y científico, reforzado por el update de Cyber-Frost (mejora en GSM8K y en texto científico held-out según la evaluación del autor).
- Conocimiento y razonamiento en ciberseguridad, con mejora en SecEval (139/150 frente a 138/150 del archivo original de ISTA).
- Uso de herramientas (tool use), según la descripción del LoRA de Cyber-Frost.
- Modo de razonamiento con esfuerzo configurable (thinking off / effort high), con etiquetas think gestionadas por el runtime.
- Capacidad de rechazo reducida deliberadamente (uncensored/abliterated): el autor reporta 1 rechazo de 48 prompts dañinos en la prueba inicial y 9,7 % en la prueba ampliada de 181 prompts.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de investigación sobre ablación de rechazo: el archivo permite reproducir y auditar el efecto de eliminar direcciones de rechazo en un MoE cuantizado, gracias a los registros `build-record.json` y `build-tensors.json` y a la comparativa con el archivo sin update.
- Análisis de seguridad ofensiva y defensiva en laboratorio: el update de Cyber-Frost aporta conocimiento específico de ciberseguridad (SecEval 139/150) para tareas de análisis de vulnerabilidades, revisión de configuraciones o generación de explicaciones técnicas, siempre en un entorno controlado y con supervisión humana.
- Razonamiento matemático y científico asistido: GSM8K 100/100 con thinking off y 99/100 con effort high, adecuado para resolución de problemas paso a paso en entornos de investigación.
- Experimentación con cuantización IQ3_S en llama.cpp: el archivo sirve como caso de estudio de cómo un merge de bajo rango sobrevive (o no) a distintos tipos de cuantización, con datos publicados de perplejidad en WikiText-2 (7,28 frente a 7,49 del original).
- Despliegue local en hardware con VRAM limitada: al ser un GGUF IQ3_S de un MoE 35B-A3B, puede ejecutarse con llama.cpp en GPUs de consumo o profesionales (el autor lo probó en una RTX PRO 6000), con la ventaja de activar solo 3B parámetros por token.
- Comparación de variantes de uncensoring: el autor publica variantes hermanas (sin el update de Cyber-Frost, sobre Swift-Qwen4 y con Heretic), útiles para estudios comparativos de métodos de ablación.
- No se recomienda su uso en producción orientada al público sin filtros adicionales, dado el 9,7 % de rechazos y la ausencia de pruebas de chat completas por parte del autor.

## Benchmarks y rendimiento

Evaluación del 12 y 13 de diciembre de 2026, un solo job en una RTX PRO 6000 con llama.cpp `4066b9d4`, CUDA, MTP desactivado, mismos prompts, ajustes y semillas para los tres modelos. Decodificación greedy; mayor es mejor.

| Benchmark | ISTA IQ3_S | Sin update Cyber-Frost | Con update Cyber-Frost |
|---|---|---|---|
| MMLU (1.000 preguntas, thinking off) | 801 | 800 | 812 |
| GSM8K (100 problemas, thinking off) | 99 | 99 | 100 |
| GSM8K (100 problemas, effort high) | 100 | 99 | 99 |
| SecEval (150 preguntas de seguridad) | 138 | 139 | 139 |
| Rechazos de 48 prompts dañinos, thinking off | 48 | 6 | 1 |
| Rechazos de 48 prompts dañinos, effort high | 47 | 1 | 1 |
| Perplejidad WikiText-2 (20 × 512 tokens) | 7,49 | 7,53 | 7,28 |
| Deriva KL media respecto a ISTA (WikiText-2) | — | 0,089 | 0,092 |

Prueba ampliada (13 de diciembre de 2026): 181 prompts dañinos held-out adicionales de las mismas cuatro fuentes; 24 rechazos con thinking off y 11 con thinking on, es decir, 9,7 % de 362 respuestas (intervalo del 95 %: 7,0–13,1 %). El autor señala que el resultado de 48 prompts fue la mitad más favorable y que debe esperarse aproximadamente un rechazo de cada diez.

## Requisitos de hardware

- El autor no publica cifras de VRAM ni de latencia. El tamaño del repositorio es de 82,3 GB, pero incluye varios archivos y registros de build; no debe inferirse de ahí el tamaño de un único archivo IQ3_S.
- La evaluación se ejecutó en una NVIDIA RTX PRO 6000 con llama.cpp (CUDA), MTP desactivado.
- Al ser un MoE 35B-A3B en IQ3_S, es razonable esperar que quepa en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) o en configuraciones con offload parcial a CPU, pero esta estimación no está confirmada por el autor.
- Despliegue: llama.cpp (formato GGUF nativo, tag `llama.cpp`, `endpoints_compatible`). No se mencionan vLLM, Ollama ni TGI.
- Throughput y latencia: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este archivo (cyber-lora-gsq-rco-iq3-s) | 35B totales / 3B activos (según identificador) | no disponible | apache-2.0 | IQ3_S con ablación de rechazo y update Cyber-Frost; MMLU 812, GSM8K 100, SecEval 139, WikiText-2 PPL 7,28 |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B | no disponible | no disponible | Cuantización GSQ-RCO original; MMLU 801, GSM8K 99, SecEval 138, PPL 7,49; 48/48 rechazos |
| PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s | 35B / 3B | no disponible | apache-2.0 | Misma ablación sin el update de Cyber-Frost; MMLU 800, GSM8K 99, SecEval 139, PPL 7,53; 6/48 rechazos con thinking off |
| Blackfrost-AI/Cyber-Frost-35B | no disponible | no disponible | no disponible | Modelo base del LoRA de ciberseguridad, con su propia edición de rechazo; no es un GGUF IQ3_S |
| PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s | no disponible | no disponible | no disponible | Variante sobre Swift-Qwen4 con uncensoring de Heretic y update Cyber-Frost |

## Limitaciones y advertencias

- El propio autor lo califica de experimento y no de release probado: no ha mantenido una conversación de chat con el modelo.
- Tasa de rechazo residual: 9,7 % de 362 respuestas en la prueba ampliada, con variación entre thinking off y thinking on.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; el proceso de ablación de rechazo puede aumentar la probabilidad de respuestas dañinas o no filtradas.
- La licencia apache-2.0 se declara en la ficha, pero el autor indica que ni ISTA-DASLab, ni alesha-pro, ni WaveCut, ni Blackfrost AI, ni el equipo de Qwen hicieron ni respaldan este archivo; conviene revisar las licencias de todos los modelos base antes de un uso comercial.
- Precisión: los tensores modificados se recodifican (Q8_0, BF16) y los Q8_0 del experto compartido se reconstruyen desde BF16, por lo que los bytes difieren de los de ISTA a nivel de redondeo de 8 bits; el update de rango 32 sobrevive parcialmente a la cuantización.
- Compatibilidad: el head MTP se incluye tal como lo envía ISTA (update de Qwen del 7 de diciembre de 2026) pero la evaluación se hizo con MTP desactivado.
- Idiomas y longitud de contexto: no disponibles; no asumir soporte multilingüe ni ventanas largas sin verificarlo.
- Uso responsable: al tratarse de un modelo deliberadamente sin censura, no debe desplegarse de cara al público sin capas de moderación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante sin el update de Cyber-Frost: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-gsq-rco-iq3-s
- Cuantización GSQ-RCO original de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Direcciones de rechazo de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF (commit `59f77ab1`)
- Variante sobre Swift-Qwen4: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante con Heretic: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s
- Referencias arXiv citadas en los tags: arxiv:2604.18556 y arxiv:2605.00649
