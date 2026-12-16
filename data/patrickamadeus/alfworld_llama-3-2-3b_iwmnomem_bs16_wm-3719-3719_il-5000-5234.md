# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5000.5234` es un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario `patrickamadeus`, especializado en tareas de agente sobre el entorno ALFWorld (TextWorld, tareas del hogar descritas en texto). El modelo se entrena en dos etapas sucesivas: primero como *world model* (predecir la siguiente observación a partir de estado y acción) y después con filas de experto para imitar políticas de actuación (*imitation learning*).

El checkpoint publicado corresponde al paso 5.000 de un calendario de 5.234 pasos, por lo que los pesos son una instantánea intermedia y no el modelo final. El autor reporta una tasa de éxito de 74,2 sobre 128 episodios del split *seen* de ALFWorld, con 50 pasos de interacción y temperatura 0,4.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible (configuración exacta, hashes de dataset y commit de git en `resume/`) para estudiar cómo el entrenamiento con *imagined experience* y un world model auxiliar afecta al rendimiento como agente en entornos textuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.606.752.256 (3,61 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (`max length 4,096 tokens`) |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (hereda los idiomas del modelo base, no documentados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | `meta-llama/Llama-3.2-3B-Instruct` |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura del Llama 3.2 3B Instruct (transformer decoder-only con RoPE y GQA), sin cambios estructurales. El ajuste se realiza con LlamaFactory SFT en precisión bf16, optimizador paged AdamW 8-bit, learning rate 1e-5, calendario coseno con 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por actualización de optimizador.

El entrenamiento consta de dos etapas secuenciales:

- **Etapa 1 (world model, `WM.3719.3719`)**: 59.495 filas de transición `(estado, acción) -> siguiente observación`, compuestas por transiciones expertas con la observación real y por alternativas generadas por el propio `Llama-3.2-3B-Instruct` con el mismo simulador sin memoria (`MEMOSIM_MEMORY=none`). Se completó 1,00 época en 3.719 pasos.
- **Etapa 2 (imitation learning, `IL.5000.5234`)**: 21.335 filas expertas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con 3,75 épocas planificadas en 5.234 pasos. El checkpoint publicado es el paso 5.000, es decir, una instantánea intermedia.

El brazo experimental se etiqueta `IWMnomem` dentro de la ablación IWM del repositorio `github.com/patrickamadeus/imagined-experience`.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados del modelo base Llama 3.2 3B Instruct.
- Actuación como agente en entornos textuales del tipo ALFWorld: el modelo recibe observaciones del simulador y emite acciones (comandos) en formato textual.
- Predicción de la siguiente observación a partir de estado y acción (capacidad de *world model* adquirida en la etapa 1).
- Razonamiento multi-paso dentro de un episodio de hasta 50 pasos de interacción, según la configuración de evaluación del autor.
- Soporte de tool calling y function calling: no documentado específicamente en la model card (el modelo base lo soporta, pero no se ha verificado tras el ajuste).
- Capacidades multilingües: no documentadas.
- Modo *thinking*, visión, audio: no disponibles.

## Casos de uso

- **Investigación en agentes textuales sobre ALFWorld**: el modelo sirve como punto de comparación en ablaciones sobre *imagined experience* y world models auxiliares, gracias a la trazabilidad completa de configuración, hashes de dataset y commit de git incluida en `resume/`.
- **Evaluación reproducible de políticas de imitación**: con 74,2 de éxito sobre 128 episodios del split *seen* (semillas 1000+, 50 pasos, temperatura 0,4), permite reproducir el protocolo de validación de `verl-agent` y comparar variantes del brazo IWM.
- **Generación sintética de transiciones para entrenamiento**: la etapa de world model puede reutilizarse para proponer observaciones alternativas en un simulador sin memoria y aumentar datasets de imitación.
- **Prototipado de agentes domésticos en texto**: tareas de manipulación de objetos descritas en lenguaje natural (coger, colocar, abrir, limpiar) en un entorno simulado, útil para validar pipelines de planificación antes de pasar a entornos reales.
- **Estudio de olvido catastrófico y especialización**: al ser un ajuste fino completo sobre un modelo instruct de 3B, permite medir cuánto rendimiento general se pierde al especializar en una única tarea de agente.
- **Base para destilación o ajuste posterior**: los pesos safetensors en bf16 (7,2 GB) son un punto de partida para continuar el entrenamiento desde el paso 5.000 o para cuantizar y desplegar en entornos con recursos limitados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de exito | 74,2 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 5.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 7,2 GB en bf16 (tamano del repo); en cuantizacion 8 bits, en torno a 4 GB; en 4 bits, en torno a 2,5 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- **GPU recomendadas**: A100, H100 o L40S para inferencia en bf16 con margen; RTX 4090 (24 GB) para bf16 con contexto de 4.096 tokens; RTX 3090 (24 GB) equivalente.
- **Consumer GPU**: cabe en GPUs de 8 GB o mas si se cuantiza a 8 o 4 bits; en bf16 completo requiere al menos 8-10 GB efectivos.
- **Opciones de despliegue**: vLLM y TGI para servido en bf16; llama.cpp, Ollama y LM Studio para cuantizaciones GGUF (no publicadas por el autor, habria que generarlas); transformers con `device_map="auto"` para pruebas.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5000.5234` | 3,61 B | 4.096 (entrenamiento) | Agente ALFWorld + world model | llama3.2 | Hugging Face, 32 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 B | 128.000 (base) | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| `osunlp/early-experience` (checkpoints ALFWorld) | no disponible | no disponible | Agente ALFWorld | no disponible | Hugging Face, dataset y modelos asociados |
| `verl-agent` (politicas de referencia) | no disponible | no disponible | Agente en entornos textuales | no disponible | GitHub / Hugging Face |

## Limitaciones y advertencias

- **Checkpoint intermedio**: los pesos corresponden al paso 5.000 de un calendario de 5.234 pasos; no es el modelo final de la etapa 2.
- **Especializacion estrecha**: el ajuste fino completo sobre un unico dominio (ALFWorld) puede degradar capacidades generales del modelo base; no hay evaluaciones que cuantifiquen ese olvido.
- **Riesgo de alucinacion**: el modelo base Llama 3.2 3B tiende a alucinar; el ajuste en tareas de agente no elimina ese riesgo fuera del dominio de entrenamiento.
- **Contexto limitado**: el entrenamiento usa 4.096 tokens, por debajo de la ventana nativa del modelo base; no se ha verificado el comportamiento con contextos mas largos.
- **Idiomas**: no documentados; el dataset ALFWorld es en ingles, por lo que el rendimiento fuera del ingles es incierto.
- **Licencia llama3.2**: impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; no es una licencia permisiva tipo Apache 2.0 o MIT.
- **Reproducibilidad parcial**: la configuracion exacta, hashes de dataset y commit de git estan en `resume/`, pero el estado del optimizador no se publica, lo que impide reanudar el entrenamiento de forma exacta.
- **Sin cuantizaciones oficiales**: no hay GGUF ni AWQ publicados por el autor; cualquier despliegue en consumer GPU requiere generarlas.
- **Uso en produccion**: no recomendado fuera de contextos de investigacion o experimentacion controlada, dado el bajo numero de descargas, la ausencia de evaluaciones de seguridad y el caracter intermedio del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.5000.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Referencia de validacion (verl-agent): https://github.com/volcengine/verl-agent (citado en la model card como `verl-agent`)
