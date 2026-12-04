# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.94.94

## Resumen

`textcraft_Llama-3.2-3B_IL_bs32_IL.94.94` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` desarrollado por el usuario patrickamadeus como parte del repositorio de investigación `imagined-experience`. El modelo no es un asistente conversacional de propósito general, sino un agente entrenado por imitación (imitation learning) para resolver tareas del entorno TextCraft, un benchmark de fabricación de objetos a partir de recetas y recursos disponibles en un mundo de texto.

El entrenamiento se realizó con LlamaFactory en modalidad SFT sobre 2.992 filas de experto (pares estado-acción) extraídas de las trayectorias publicadas en el dataset `osunlp/early-experience`, durante una sola época (94 pasos de optimización con batch efectivo de 32). El checkpoint publicado corresponde al paso 94 de 94, es decir, el modelo está completamente entrenado según su calendario.

Su relevancia es acotada y experimental: sirve como baseline reproducible para investigar cómo la experiencia imaginada y el aprendizaje por imitación afectan al comportamiento de agentes LLM en entornos textuales. No está pensado para uso en producción ni para tareas fuera de TextCraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 (3,2 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3,2 mil millones de parámetros, un transformer decoder-only denso con atención causal estándar y tokenizador propio de la familia Llama 3. El ajuste es completo (no LoRA ni adaptadores): se actualizan todos los pesos del modelo base.

El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 5e-6, scheduler coseno con 3 % de warmup, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El dataset de entrenamiento consiste en 2.992 filas de un solo paso (estado → acción) derivadas de las trayectorias de experto del dataset `osunlp/early-experience`, lo que equivale a 1,01 épocas sobre ese conjunto. No se documenta uso de RLHF, DPO ni decodificación especulativa. La nomenclatura del nombre del modelo codifica cada etapa de entrenamiento con el formato `LABEL.paso.pasos_totales`, de modo que `IL.94.94` indica una etapa de imitation learning finalizada.

## Capacidades

- Generación de acciones en el entorno TextCraft: dado un estado textual del mundo (inventario, recetas, objetivos), el modelo produce la siguiente acción del agente.
- Razonamiento de un solo paso orientado a planificación de crafting dentro del benchmark.
- Aprendizaje por imitación de trayectorias de experto, lo que le permite replicar estrategias de resolución vistas en `osunlp/early-experience`.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación de texto, instrucciones generales), aunque no han sido evaluadas ni preservadas explícitamente tras el ajuste.
- No se documenta soporte de tool calling, function calling, agentes multi-paso genéricos, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Baseline de investigación en agentes textuales: sirve para comparar el efecto de la experiencia imaginada frente a la imitación pura en el entorno TextCraft, usando el protocolo D-86 del repositorio.
- Reproducción de experimentos: permite replicar los resultados del branch `repro/baseline` del repositorio `imagined-experience` sin reentrenar el modelo.
- Estudio de aprendizaje por imitación con pocos datos: con solo 2.992 filas de experto y una época, es un caso útil para analizar la eficiencia de muestras en agentes LLM.
- Evaluación de robustez en entornos de texto: el protocolo de 170 objetivos sin trayectoria publicada y 20 rondas permite medir generalización a metas no vistas.
- Docencia y divulgación: ejemplo didáctico de ajuste fino completo con LlamaFactory sobre un modelo de 3 B en una sola GPU.
- Análisis de nomenclatura y trazabilidad de experimentos: el esquema `LABEL.paso.pasos` del nombre del modelo puede reutilizarse como convención en pipelines de investigación reproducibles.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| TextCraft (protocolo D-86, 170 objetivos sin trayectoria, 20 rondas) | Tasa de éxito | 43,5 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV (con 4.096 tokens de contexto, en torno a 8-10 GB en total).
- VRAM estimada en cuantización de 8 bits: unos 3,5-4 GB de pesos.
- VRAM estimada en cuantización de 4 bits: unos 2-2,5 GB de pesos.
- GPU recomendadas: NVIDIA A100, H100 o L40S para despliegue en bf16 con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB o superiores en bf16; en GPUs de 8 GB requiere cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento TextCraft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32_IL.94.94 | 3,2 B | 4.096 | 43,5 % de éxito (protocolo D-86) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | no disponible | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1,2 B | 128.000 | no disponible | llama3.2 | Hugging Face |
| Modelos de agente TextCraft del paper original (early-experience) | no disponible | no disponible | no disponible en esta ficha | no disponible | GitHub / Hugging Face |

No se dispone de resultados comparables de otros modelos en el mismo protocolo (D-86) dentro de la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en el entorno TextCraft; su comportamiento fuera de ese dominio no está evaluado y probablemente sea deficiente.
- Riesgo alto de alucinación en tareas generales: el ajuste fino sobre datos de agente puede degradar las capacidades conversacionales e instructivas del modelo base.
- Contexto limitado a 4.096 tokens en entrenamiento; no se garantiza buen comportamiento más allá de esa longitud.
- Idiomas soportados no documentados; el dataset de entrenamiento está en inglés, por lo que el rendimiento en castellano es incierto.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones de atribución y políticas de uso aceptable.
- Solo 30 descargas y 0 likes en el momento de la ficha: modelo de investigación sin validación comunitaria.
- El protocolo de evaluación (D-86) es propio del autor y no está validado externamente; los resultados no son directamente comparables con otros papers.
- No se han publicado mediciones de latencia, throughput ni robustez frente a entradas adversarias.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.94.94
- Repositorio GitHub: https://github.com/patrickamadeus/imagined-experience
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Informe de resultados: `report/RESULTS.md` en el repositorio
- Registro de decisiones: `report/DECISIONS.md` en el repositorio
- Convención de nombres y subida: `HF_UPLOAD.md` en el repositorio
