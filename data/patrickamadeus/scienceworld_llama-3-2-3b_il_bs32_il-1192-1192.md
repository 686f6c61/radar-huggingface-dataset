# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_IL.1192.1192

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32_IL.1192.1192 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el autor patrickamadeus sobre el conjunto de datos osunlp/early-experience. El modelo está especializado en resolver tareas del entorno interactivo ScienceWorld, un benchmark de razonamiento científico y manipulación de objetos mediante acciones textuales, y se entrena mediante imitation learning sobre trayectorias de experto (pares estado-acción).

El modelo conserva los 3.212.749.824 parámetros del Llama-3.2-3B-Instruct original y se distribuye en formato safetensors con licencia llama3.2. Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación para experimentos de agente en ScienceWorld dentro del repositorio imagined-experience del autor, con solo 19 descargas y ningún like en el momento de la consulta.

La ficha se basa únicamente en la model card y los metadatos de Hugging Face disponibles. No se han publicado detalles sobre composición del dataset de ajuste, idiomas soportados ni benchmarks comparativos con otros modelos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo del modelo base no disponible en la información) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16 presumiblemente) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repo | 12,9 GB |
| Benchmark de entrenamiento | ScienceWorld (osunlp/early-experience) |
| Etapas de entrenamiento | 1: IL (imitation learning), 1.192 pasos de 1.192 (1,00 épocas sobre 38.119 filas) |
| Batch efectivo | 32 filas por paso |
| Learning rate | 5e-6, schedule coseno con 3% warmup |
| Precisión | bf16 |
| Optimizador | paged AdamW 8-bit |
| Framework | LlamaFactory SFT |
| Semilla | 0 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212 millones de parámetros con atención causal estándar. El ajuste es un full fine-tune (no LoRA ni adaptadores), realizado con LlamaFactory SFT en precisión bf16, optimizador paged AdamW 8-bit, learning rate 5e-6, schedule coseno con 3% de warmup, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consiste en una única etapa de imitation learning (IL) sobre 38.119 filas de un paso (estado → acción) extraídas de las trayectorias de experto del dataset osunlp/early-experience. La etapa se completó en 1.192 pasos de optimización con batch efectivo de 32 filas, lo que equivale a 1,00 época sobre el conjunto. La pérdida se calcula únicamente sobre la última respuesta de cada fila (decisión D-70 del proyecto). No se documentan etapas de RLHF, DPO ni decodificación especulativa. La nomenclatura IL.1192.1192 indica que la etapa terminó (los dos números coinciden); si no coincidieran, los pesos serían una instantánea intermedia.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de acciones en el entorno ScienceWorld: dado un estado textual del entorno, el modelo predice la siguiente acción del experto.
- Razonamiento multi-paso en tareas científicas interactivas (medir, mezclar, calentar, observar resultados) dentro del protocolo de 30 rondas del autor.
- Capacidad de agente en entornos simulados con observaciones textuales y acciones discretas.
- Soporte de tool calling y function calling: no documentado en la información disponible (el modelo base Llama 3.2 lo soporta, pero no se verifica en este ajuste).
- Capacidades multilingües: no documentadas; el ajuste se realiza sobre un dataset en inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes sobre ScienceWorld: el modelo sirve como política de imitación de referencia para comparar contra variantes entrenadas con imagined experience u otras estrategias dentro del repositorio del autor.
- Evaluación de benchmarks de agentes: reproduce el protocolo del autor (AgentGym, 200 partidas de test, 30 rondas, temperatura 0,4) para obtener la métrica de éxito de 74,0 (66,9 en partidas no vistas).
- Baseline de imitation learning: útil para estudiar el efecto de distintas cantidades de datos de experto (38.119 filas, 1 época) frente a otros regímenes de entrenamiento.
- Reproducibilidad de experimentos: al estar etiquetado con pasos, batch y semilla, permite replicar el ajuste con LlamaFactory y el dataset osunlp/early-experience.
- Estudio de sobreajuste en entornos simulados: la diferencia entre éxito en partidas vistas (74,0) y no vistas (66,9) permite analizar la generalización del ajuste.
- Docencia e investigación académica: modelo pequeño (3B) que cabe en hardware modesto para experimentos de agentes sin necesidad de infraestructura grande.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test, 30 rondas, temperatura 0,4) | Tasa de éxito | 74,0 |
| ScienceWorld (partidas no vistas) | Tasa de éxito | 66,9 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible. No se dispone de comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos (3,21B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto de 4.096 tokens.
- Cuantización a 8 bits: alrededor de 3,5-4 GB de pesos; a 4 bits: alrededor de 2 GB. No se han publicado versiones GGUF ni cuantizadas en el repo.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con contexto completo; A100 40/80 GB o H100 para servir varias instancias o batch mayor.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB o superiores en bf16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: vLLM, TGI o llama.cpp (previa conversión a GGUF, no incluida en el repo); también transformers con el pipeline estándar de Llama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,21B | 4.096 (entrenamiento) | ScienceWorld, imitation learning | llama3.2 | Hugging Face, 19 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (modelo base) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes de ScienceWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la misma categoría (ajustes de Llama-3.2-3B para ScienceWorld) en la documentación proporcionada.

## Limitaciones y advertencias

- Modelo de investigación altamente especializado: su rendimiento fuera de ScienceWorld no está evaluado y probablemente degrade respecto al modelo base.
- Riesgo de sobreajuste al conjunto de experto: la caída de 74,0 a 66,9 en partidas no vistas sugiere cierta pérdida de generalización.
- Solo se ha evaluado con el protocolo del autor (AgentGym, 200 partidas, 30 rondas, temperatura 0,4); otros protocolos pueden dar resultados distintos.
- Idiomas soportados no documentados; el dataset de ajuste está en inglés, por lo que el rendimiento en castellano no está verificado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; en un entorno de agente, una acción alucinada puede invalidar la partida.
- Sin información sobre sesgos, datos de preentrenamiento ni evaluaciones de seguridad específicas de este ajuste.
- El repositorio tiene un tamaño de 12,9 GB, lo que incluye posiblemente checkpoints intermedios u otros artefactos; conviene revisar los archivos antes de descargar.
- No se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de gama baja sin trabajo adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32_IL.1192.1192
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción: https://github.com/patrickamadeus/imagined-experience/tree/repro/baseline
- Resultados del proyecto: https://github.com/patrickamadeus/imagined-experience/blob/main/report/RESULTS.md
- Decisiones del proyecto: https://github.com/patrickamadeus/imagined-experience/blob/main/report/DECISIONS.md
- Convención de nombres: https://github.com/patrickamadeus/imagined-experience/blob/main/HF_UPLOAD.md
