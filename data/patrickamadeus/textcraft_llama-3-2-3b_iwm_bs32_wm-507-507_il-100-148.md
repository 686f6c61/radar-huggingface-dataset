# patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.100.148

## Resumen

`patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.100.148` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, entrenado por el usuario patrickamadeus dentro del proyecto `imagined-experience`. El modelo está especializado en el entorno de benchmark TextCraft, una tarea de planificación y ejecución de recetas de crafting en un mundo de texto, donde el agente debe razonar sobre estados, acciones y observaciones sucesivas. No se trata de un modelo de propósito general, sino de un checkpoint de investigación orientado a evaluar técnicas de modelado del mundo implícito (implicit world modeling, IWM) combinadas con imitación de trayectorias expertas.

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con 3.606.752.256 parámetros totales, ventana de contexto nativa de 128.000 tokens en la familia Llama 3.2 (aunque el entrenamiento se realizó con longitud máxima de 4.096 tokens). El nombre del repositorio codifica el pipeline de entrenamiento: dos etapas, una primera de modelado del mundo con 16.200 filas (state, action) → next observation durante 507 pasos, y una segunda de imitación de 2.992 trayectorias expertas durante 100 de 148 pasos programados. El checkpoint subido es una instantánea intermedia de la segunda etapa.

Su relevancia es acotada pero clara para la comunidad de investigación en agentes y aprendizaje por imitación: publica pesos, configuración exacta, hashes de dataset y commit de git, lo que permite reproducir y auditar el experimento. El resultado declarado en TextCraft es un 46,5 % de éxito sobre 170 objetivos sin trayectoria liberada, con 20 rondas por episodio y temperatura 0,4. No es un modelo para producción generalista, sino una pieza de un estudio empírico sobre cómo el modelado del mundo previo al ajuste por imitación afecta al rendimiento de un agente de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parámetros totales | 3.606.752.256 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens nativos en la familia Llama 3.2; entrenado con max length 4.096 |
| Tipos de cuantización | no disponible en la model card (pesos en safetensors, compatibles con cuantización posterior vía GPTQ/AWQ/GGUF) |
| Idiomas soportados | no disponibles en la model card; hereda el perfil multilingüe de Llama 3.2 (8 idiomas oficiales: inglés, alemán, francés, italiano, portugués, hindi, español y tailandés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repositorio | 7,2 GB |
| Tipo de ajuste | full fine-tune (no LoRA) |
| Precisión de entrenamiento | bf16 con paged AdamW 8-bit |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atención por causalidad estándar, normalización RMSNorm, activación SwiGLU y RoPE para codificación posicional. El ajuste es completo (todos los pesos se actualizan, no hay adaptadores), lo que explica el tamaño del repositorio de 7,2 GB en bf16. El entrenamiento se realizó con LlamaFactory en modo SFT, learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El pipeline tiene dos etapas explícitas. La primera, denominada IWM (implicit world modeling), entrena al modelo para predecir la siguiente observación dado un estado y una acción, usando 16.200 filas liberadas del dataset `osunlp/early-experience` (`textcraft/iwm_sft.jsonl`), durante 507 pasos con batch efectivo de 32, lo que equivale a 1,00 épocas. La segunda etapa, IL (imitation learning), ajusta sobre 2.992 trayectorias expertas del mismo dataset (`textcraft/expert_sft.jsonl`), una fila por paso, y el checkpoint publicado corresponde al paso 100 de 148 programados (1,07 épocas). La innovación metodológica no está en la arquitectura, sino en el orden de entrenamiento: primero modelar las consecuencias de acciones alternativas (recogidas mediante rewind) y después imitar al experto. El estado del optimizador no se publica; solo los pesos y la carpeta `resume/` con configuración, hashes de dataset y commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct, aunque el ajuste fino sobre TextCraft puede haber desplazado la distribución hacia ese dominio.
- Planificación y ejecución de acciones en el entorno TextCraft: interpretar el estado del mundo, seleccionar acciones válidas y encadenar pasos hacia un objetivo de crafting.
- Modelado del mundo implícito: predecir la observación resultante de una acción dada, capacidad entrenada explícitamente en la primera etapa.
- Aprendizaje por imitación de trayectorias expertas: reproducir secuencias de acciones plausibles en tareas de múltiples pasos.
- Soporte de tool calling y function calling: heredado del modelo base Instruct, aunque no se ha verificado su preservación tras el ajuste específico de dominio.
- Capacidades multilingües: heredadas del modelo base, sin evaluación específica publicada para este checkpoint.
- No se documentan capacidades de visión, audio, thinking mode ni decodificación especulativa en la información disponible.

## Casos de uso

- Investigación en agentes de texto: el modelo sirve como punto de comparación para estudiar el efecto del modelado del mundo previo a la imitación en tareas de planificación, usando el entorno TextCraft y las 170 metas sin trayectoria liberada.
- Reproducción de experimentos de aprendizaje por imitación: al publicarse configuración, hashes de dataset y commit de git, permite replicar el pipeline de dos etapas (IWM + IL) y medir la contribución de cada fase.
- Evaluación de técnicas de world modeling: la primera etapa del entrenamiento convierte al modelo en un predictor de transiciones (estado, acción) → observación, útil para estudiar dinámicas de entornos textuales.
- Baseline para ajuste fino en dominios de crafting o planificación simbólica: sirve como punto de partida para fine-tunes sobre entornos similares con acciones discretas y estados observables.
- Estudio de olvido catastrófico: al ser un full fine-tune de un modelo Instruct, permite medir cuánto se degradan las capacidades generales (razonamiento, código, matemáticas) tras un ajuste de dominio estrecho.
- Docencia y experimentación con LlamaFactory: la receta completa (lr 1e-5, coseno con 3 % warmup, paged AdamW 8-bit, bf16, max length 4.096) es replicable en una sola GPU de 24 GB con técnicas de ahorro de memoria.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de éxito | 46,5 | 170 metas sin trayectoria liberada, 1 episodio por meta, 20 rondas, temperatura 0,4, pesos en el update 100 de 148 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se ofrecen comparaciones con otros checkpoints del mismo proyecto ni con el modelo base sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para secuencias cortas.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB; en 4 bits (GGUF Q4_K_M o similar), alrededor de 2,5 GB.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB); para cuantización 4/8 bits, cualquier GPU consumer con 8 GB o más.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; al ser un Llama 3.2 3B estándar, es compatible con el ecosistema habitual.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del backend, pero un 3B en bf16 sobre una RTX 4090 suele superar las decenas de tokens por segundo en generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWM (este) | 3,6 B | 128 k nativos, 4 k entrenado | TextCraft, world modeling + imitación | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 k | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 k | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Gemma-2-2B-it | 2,6 B | 8 k | Propósito general, instrucciones | Gemma license | Hugging Face |

La comparación directa es limitada: este checkpoint es un artefacto de investigación de dominio estrecho, no un modelo de propósito general. Frente a Llama-3.2-3B-Instruct, la diferencia principal es el ajuste completo sobre TextCraft, que probablemente mejora el rendimiento en esa tarea pero puede degradar capacidades generales. Frente a Qwen2.5-3B-Instruct y Gemma-2-2B-it, la diferencia es de licencia y de contexto, no de especialización.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para uso en producción generalista; su rendimiento fuera de TextCraft no se ha evaluado y probablemente esté degradado respecto al modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 100 de 148 de la segunda etapa, por lo que no es el resultado final del schedule de entrenamiento.
- Riesgo de alucinación: como todo modelo generativo, puede producir observaciones o acciones inexistentes en el entorno; en TextCraft esto se traduce en acciones inválidas o planes fallidos.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad para este checkpoint; hereda los sesgos de Llama 3.2 3B Instruct y añade los del dataset de TextCraft.
- Idiomas: el ajuste se realizó sobre un dataset en inglés; el multilingüismo del modelo base puede haberse degradado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue.
- Reproducibilidad: el estado del optimizador no se publica, solo los pesos y la configuración; la reproducibilidad exacta del entrenamiento depende de los hashes de dataset y del commit de git indicados en `resume/`.
- Sin datos de benchmarks generales: no hay MMLU, HumanEval ni GSM8K publicados, lo que impide comparar su calidad global con otros modelos de 3B.
- Contexto efectivo limitado: aunque la arquitectura soporta 128 k tokens, el entrenamiento usó 4.096, por lo que el rendimiento más allá de esa longitud no está garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWM_bs32_WM.507.507_IL.100.148
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de referencia: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de Llama 3.2: https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
