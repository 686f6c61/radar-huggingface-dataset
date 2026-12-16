# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5000.5234

## Resumen

`alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5000.5234` es un ajuste fino completo (full fine-tune) del modelo instructivo Llama-3.2-3B de Meta, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente en el entorno ALFWorld (tareas domésticas de TextWorld), y forma parte de un experimento de investigación sobre "imagined experience" / world models denominado `imagined-experience`.

El entrenamiento se divide en dos etapas: primero, una etapa de world model (59.495 filas de transiciones estado-acción a observación siguiente, 1 época completa) y, después, una etapa de imitación de experto (21.335 filas expertas de ALFWorld, 3,75 épocas sobre un total planificado de 5.234 pasos). Los pesos publicados corresponden al paso 5.000 de 5.234, es decir, un snapshot intermedio del plan de entrenamiento.

Es relevante porque documenta de forma muy explícita la trazabilidad del entrenamiento (configuración, hashes de dataset y commit de git en `resume/`) y porque reporta un resultado concreto en ALFWorld (75,0 % de éxito sobre 128 episodios del split seen), lo que permite evaluar el efecto de combinar datos de world model con datos expertos en un modelo de 3B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.606.752.256 (3,61 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo de Llama-3.2-3B: no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible en la model card (heredados del modelo base Llama-3.2-3B-Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` con LlamaFactory SFT, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso (una actualización de optimizador por paso).

El entrenamiento tiene dos etapas secuenciales:

- **Etapa 1 (world model, `WM.3719.3719`)**: 59.495 filas de transiciones `(estado, acción) -> observación siguiente`, combinando transiciones expertas con la observación real siguiente y alternativas generadas por Llama-3.2-3B-Instruct con MemoSim r2 (Qwen3.8-27B-FP8 con memoria completa). Se completó 1,00 época (paso 3.719 de 3.719) partiendo de Llama-3.2-3B-Instruct.
- **Etapa 2 (imitación de experto, `IL.5000.5234`)**: 21.335 filas expertas publicadas (`osunlp/early-experience`, `alfworld/expert_sft.jsonl`). El snapshot publicado corresponde al paso 5.000 de un plan de 5.234 pasos (3,75 épocas sobre las filas expertas), inicializado desde los pesos de la etapa 1.

No se menciona RLHF, DPO ni decodificación especulativa en la información disponible. La innovación principal del trabajo es metodológica: la combinación de datos sintéticos de un world model con datos expertos reales, con trazabilidad completa de la configuración en el directorio `resume/` del repositorio.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Ejecución de tareas de agente de múltiples pasos en entornos textuales: el modelo predice la siguiente acción a partir de la observación actual.
- Predicción de observaciones siguientes (capacidad de world model aprendida en la etapa 1: `(estado, acción) -> observación siguiente`).
- Seguimiento de instrucciones heredado del modelo base Llama-3.2-3B-Instruct.
- Soporte multilingüe: no disponible en la información proporcionada (heredado del modelo base, sin verificación específica).
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- **Agente en entornos domésticos simulados (ALFWorld)**: el modelo está entrenado específicamente para resolver tareas de ALFWorld. Se usaría como política de agente que recibe la observación textual del entorno y emite la siguiente acción, con un bucle de hasta 50 pasos como en la evaluación reportada.
- **Investigación en world models para agentes**: la primera etapa de entrenamiento enseña al modelo a predecir la observación siguiente a partir de estado y acción. Esto permite usarlo como simulador ligero de transiciones en experimentos de planificación o de generación de experiencia imaginada.
- **Generación de datos sintéticos de trayectorias**: dado que el modelo puede predecir transiciones, puede emplearse para proponer alternativas de observación en pipelines de aumento de datos para entrenar otros agentes, análogo a como se generaron las filas de la etapa 1.
- **Ablaciones de entrenamiento con trazabilidad**: el repositorio incluye configuración exacta, hashes de dataset y commit de git, lo que lo hace adecuado como punto de partida reproducible para estudios comparativos de SFT con datos mixtos (world model + experto).
- **Prototipado de agentes en entornos textuales con hardware limitado**: con 3,61 B parámetros, el modelo cabe en GPU de consumo en cuantizaciones de 4-8 bits, lo que permite iterar rápidamente en entornos de desarrollo sin clústeres dedicados.
- **Evaluación de políticas de imitación de experto**: sirve como referencia para medir cuánto aporta cada etapa (world model frente a IL) en la tasa de éxito de ALFWorld, comparando snapshots intermedios del mismo plan de entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado |
|---|---|---|
| ALFWorld, split seen | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4 | 75,0 % de éxito (pesos en el paso 5.000 de 5.234) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: en bf16, aproximadamente 7,2 GB de pesos más overhead de activaciones y KV cache; en cuantización de 8 bits, alrededor de 3,6-4 GB; en 4 bits, alrededor de 2-2,5 GB. Son estimaciones a partir del tamaño de parámetros, no cifras publicadas por el autor.
- **GPU recomendadas**: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 o RTX 3090 para desarrollo e inferencia en bf16 con margen; RTX 4070/4080 o GPUs con 8-12 GB en cuantizaciones de 4-8 bits.
- **Cabe en GPU de consumo**: sí, en cuantizaciones de 4-8 bits en GPUs con 8 GB o más de VRAM.
- **Opciones de despliegue**: vLLM, TGI, llama.cpp y Ollama son compatibles con el formato safetensors de Llama 3.2 (previa conversión a GGUF para llama.cpp/Ollama). No se documentan configuraciones específicas en la información disponible.
- **Latencia y throughput estimados**: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alfworld_Llama-3.2-3B_IWMmemosim` (este modelo) | 3,61 B | 4.096 tokens (entrenamiento) | ALFWorld, world model + IL | llama3.2 | Hugging Face, 32 descargas |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 B (modelo base) | no disponible en la información proporcionada | Instrucciones generales | llama3.2 | Hugging Face, modelo oficial |
| `osunlp/early-experience` (fuente de datos expertos) | no disponible | no disponible | Agentes en ALFWorld | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- **Snapshot intermedio**: los pesos corresponden al paso 5.000 de 5.234, por lo que el modelo no ha completado el plan de entrenamiento. El estado del optimizador no está publicado.
- **Uso muy especializado**: el ajuste fino está orientado a ALFWorld y a la predicción de transiciones; el rendimiento en tareas generales de lenguaje puede degradarse respecto al modelo base.
- **Riesgo de alucinación en predicciones de observación**: el world model aprende transiciones a partir de datos sintéticos generados por otro modelo (Qwen3.8-27B-FP8 con MemoSim r2), por lo que puede heredar errores de esas observaciones alternativas.
- **Contexto limitado**: el entrenamiento usa una longitud máxima de 4.096 tokens; secuencias más largas no están cubiertas por el ajuste fino.
- **Idiomas**: no hay información sobre el soporte multilingüe tras el ajuste fino; el entrenamiento se realiza sobre textos de ALFWorld en inglés.
- **Licencia**: licencia `llama3.2`, que impone restricciones de uso comercial y obligaciones de atribución según los términos de la licencia de Llama 3.2. Debe revisarse antes de uso en producción.
- **Reproducibilidad parcial**: la configuración y los hashes están en `resume/`, pero el estado del optimizador y los datos generados por MemoSim r2 no se publican en el repositorio.
- **Sin pipeline declarado**: el campo `pipeline` no está disponible en los metadatos del Hub, lo que puede complicar la carga automática en algunas herramientas.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de la convención de nombres: `HF_UPLOAD.md` en https://github.com/patrickamadeus/imagined-experience
