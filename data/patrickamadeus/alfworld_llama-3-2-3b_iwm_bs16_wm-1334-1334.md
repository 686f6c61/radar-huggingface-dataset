# patrickamadeus/alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334

## Resumen

`alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334` es un ajuste fino completo del modelo `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus` en Hugging Face. No es un modelo de propósito general, sino una etapa intermedia de un experimento de investigación sobre *implicit world modeling* (IWM) en el entorno ALFWorld, un benchmark de tareas domésticas en TextWorld. El modelo está entrenado para predecir la observación siguiente a partir de un par (estado, acción), es decir, para modelar la dinámica del entorno antes de pasar a una fase de imitación.

La relevancia de esta ficha es acotada: se trata de un checkpoint de una sola etapa (world-model), no del modelo final de la rama experimental. El autor indica explícitamente que el modelo final es `alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334`, que añade una etapa de imitación. Este checkpoint, por tanto, debe evaluarse como artefacto de investigación reproducible, no como modelo listo para producción.

Arquitectónicamente es un transformer decoder-only de 3.212.749.824 parámetros (dato real de los safetensors), con la ventana de contexto de Llama 3.2 (128.000 tokens en el modelo base) y licencia Llama 3.2. El ajuste se realizó con LlamaFactory en precisión bf16, con una longitud máxima de 4.096 tokens durante el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; 4.096 tokens de longitud máxima durante el entrenamiento |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16 en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT. Los hiperparámetros declarados son: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa entrenada es la de *world modeling*: el modelo aprende a predecir la observación real resultante de acciones alternativas en ALFWorld, con datos recogidos mediante *rewind*. El conjunto de datos es `osunlp/early-experience` (subconjunto `alfworld/`), usado sin modificaciones, con 192.008 filas de world-model. El checkpoint corresponde al paso 1.334 de 1.334, es decir, 0,11 épocas sobre esas 192.008 filas con batch efectivo de 16. La nomenclatura del nombre codifica cada etapa como `LABEL.step.steps`: aquí `WM.1334.1334` indica una etapa de world-model completada. La etapa de imitación (IL) no está incluida en este checkpoint.

## Capacidades

- Predicción de dinámica de entorno: dado un par (estado, acción) en formato textual de ALFWorld, genera la observación siguiente esperada.
- Modelado de acciones alternativas: entrenado con trayectorias recogidas por *rewind*, por lo que ha visto transiciones que no forman parte de la política óptima.
- Generación de texto autoregresiva heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento de sentido común sobre tareas domésticas textuales (objetos, ubicaciones, contenedores, acciones de manipulación).
- No se declaran capacidades de tool calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito en la información disponible.
- Capacidades multilingües: no declaradas; se asumen las del modelo base, sin verificación.

## Casos de uso

- Investigación en world models para agentes: usar el modelo como componente de predicción de transiciones dentro de un bucle de planificación en ALFWorld, comparando la observación predicha con la real.
- Reproducción de experimentos de *early experience*: el checkpoint permite reproducir la etapa de world-model del pipeline descrito por el autor antes de entrenar la etapa de imitación.
- Generación de datos sintéticos de transiciones: dado un estado y una acción candidata, el modelo produce una observación plausible que puede filtrarse y reutilizarse para aumentar el dataset de entrenamiento de un agente.
- Estudio de *reward-free* exploration: al modelar resultados de acciones alternativas, sirve para analizar qué acciones son informativas antes de disponer de recompensa.
- Evaluación de alineamiento entre simulación y realidad textual: comparar predicciones del modelo con las observaciones reales de ALFWorld para medir la fidelidad del world model.
- Baseline en experimentos de imitación: sirve como punto de partida congelado para medir la ganancia que aporta la etapa IL posterior.
- Docencia y divulgación: ejemplo reproducible de ajuste fino completo de un modelo de 3B con LlamaFactory sobre un dataset de investigación pequeño (192.008 filas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not evaluated: an intermediate stage", por lo que no hay métricas de ALFWorld ni de benchmarks generales para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,4 GB solo para pesos (3,21B × 2 bytes), más overhead de activaciones y caché KV; presupuesto práctico de 8 a 10 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5 a 4,5 GB de pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2 a 2,5 GB de pesos (requiere generar GGUF o AWQ a partir de los safetensors, no incluidos en el repo).
- GPU consumer: cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080 y RTX 4090 en bf16; en 4 bits cabe en GPUs de 6 a 8 GB.
- GPU de datacenter: A100, H100, L40S y similares sin problema; el modelo es pequeño para estos aceleradores.
- Opciones de despliegue: transformers con `device_map="auto"`, vLLM y TGI para servir en bf16; llama.cpp u Ollama tras convertir a GGUF. No se han publicado recetas específicas de despliegue en la model card.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (IWM WM, etapa 1) | 3,21B | 128k base; 4k en entrenamiento | SFT world-model sobre ALFWorld | llama3.2 | Hugging Face, 30 descargas |
| `alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334` (modelo final de la rama) | 3,21B | ídem | SFT world-model + imitación | llama3.2 | Referenciado en la model card; disponibilidad no verificada |
| `meta-llama/Llama-3.2-3B-Instruct` (base) | 3,21B | 128k | Preentrenamiento + SFT + RLHF | llama3.2 | Hugging Face, ampliamente disponible |

La comparación relevante es con el modelo base y con la versión final de la misma rama experimental. Frente al base, este checkpoint pierde capacidades generales de instrucción al especializarse en dinámica de ALFWorld; frente al modelo final con etapa IL, carece de la política de imitación. No se dispone de métricas para cuantificar estas diferencias.

## Limitaciones y advertencias

- Es un checkpoint intermedio: el autor declara que no ha sido evaluado y que el modelo final de la rama es el que incluye la etapa `IL`.
- Especialización estrecha: entrenado únicamente para predecir transiciones en ALFWorld; su uso como asistente general degradará el comportamiento del modelo base.
- Riesgo de alucinación alto en la predicción de observaciones: el modelo genera texto plausible, no una simulación determinista del entorno.
- Sesgos: no documentados; se heredan los del modelo base Llama 3.2 3B Instruct, sin evaluación específica.
- Idiomas: no declarados; el dataset de entrenamiento es en inglés (ALFWorld/TextWorld), por lo que el rendimiento en castellano no está verificado.
- Licencia Llama 3.2: impone restricciones de uso (política de uso aceptable, obligaciones de atribución y cláusulas para despliegues a gran escala); revisar antes de uso comercial.
- Dataset pequeño en épocas: 0,11 épocas sobre 192.008 filas; el ajuste es corto y puede no converger a un world model fiable.
- Reproducibilidad: depende de `osunlp/early-experience` y de LlamaFactory; no se publican scripts ni configuraciones en el repo.
- Sin pipeline declarado ni demo: no hay `pipeline_tag`, lo que dificulta el uso directo desde la interfaz de Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Modelo final de la rama (referenciado en la model card): https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWM_bs16_WM.1334.1334_IL.1334.1334
- LlamaFactory (framework de ajuste): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
