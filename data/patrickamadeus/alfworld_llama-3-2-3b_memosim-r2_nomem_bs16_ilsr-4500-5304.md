# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4500.5304

## Resumen

`alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4500.5304` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario `patrickamadeus`. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia basado en TextWorld que plantea tareas domésticas en lenguaje natural (localizar objetos, moverlos, encender aparatos) mediante instrucciones textuales y acciones discretas. No se trata de un modelo de propósito general, sino de un artefacto de investigación orientado a agentes que operan en entornos textuales.

El entrenamiento combina filas expertas del conjunto `osunlp/early-experience` (21.335 ejemplos) con 21.086 filas de reflexión generadas por un modelo Qwen de 27B en FP8, que simula resultados alternativos mediante la técnica MemoSim-r2. El ajuste se realizó con LlamaFactory en modalidad SFT, precisión bf16 y AdamW 8-bit paginado, con una longitud máxima de 4.096 tokens.

El checkpoint publicado corresponde al paso 4.500 de una programación de 5.304 pasos, es decir, un 84,8 % del entrenamiento planificado. El autor reporta una tasa de éxito de 81,2 en 128 episodios del split "seen" de ALFWorld. Su relevancia es acotada: sirve como referencia reproducible de un pipeline de ajuste para agentes textuales, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base: 131.072 tokens |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible (heredados del base Llama-3.2, mayoritariamente inglés) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct: transformer decoder-only con atención por grupos (GQA), normalización RMSNorm pre-norm, activación SwiGLU y RoPE. El ajuste es completo (no LoRA ni adaptadores), con learning rate 1e-5, programación coseno con 3 % de warmup por etapa, bf16, AdamW 8-bit paginado, semilla 0 y longitud máxima de 4.096 tokens. El nombre del checkpoint codifica la receta: una única etapa (`ILSR.4500.5304`) que mezcla filas expertas y filas de reflexión barajadas, con batch efectivo de 16 filas por paso y 1,70 épocas sobre 42.421 filas totales.

La innovación metodológica es la generación de datos de reflexión mediante MemoSim-r2: un modelo Qwen de 27B en FP8 redacta trayectorias alternativas a partir de las opciones descartadas por el modelo base, simula sus resultados y filtra las muestras con el propio modelo base (criterios D-108 y D-128). No se reporta RLHF ni DPO; el entrenamiento es SFT supervisado puro. No se documentan técnicas de decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y razonamiento de tipo agente en entornos textuales: selección de acciones discretas a partir de observaciones en lenguaje natural.
- Planificación multi-paso dentro de ALFWorld: navegación entre habitaciones, manipulación de objetos y cumplimiento de instrucciones compuestas.
- Seguimiento de instrucciones en formato de diálogo (heredado del base Instruct).
- Capacidad de reflexión implícita: el modelo fue entrenado con filas que incluyen alternativas y resultados simulados, lo que favorece la corrección de trayectorias erróneas.
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no documentadas; se asume el perfil del base, predominantemente inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes textuales: reproducir experimentos de ALFWorld con un checkpoint intermedio (paso 4.500 de 5.304) para estudiar la curva de aprendizaje y el efecto del filtrado de datos de reflexión.
- Evaluación de pipelines de datos sintéticos: comparar el rendimiento de un ajuste con filas MemoSim-r2 frente a un ajuste solo con filas expertas, usando este checkpoint como referencia.
- Generación de trayectorias de demostración: el modelo puede producir secuencias de acciones plausibles en tareas domésticas textuales que sirvan como datos de entrenamiento para modelos más pequeños.
- Estudio de generalización en el split "seen" de ALFWorld: con una tasa reportada de 81,2, sirve para analizar qué tipos de tarea doméstica resuelve y cuáles falla.
- Base para ajustes posteriores en otros entornos TextWorld: al ser un full fine-tune sobre Llama-3.2-3B-Instruct, puede reajustarse con LoRA para dominios similares con coste moderado.
- Docencia y divulgación: ejemplo didáctico de receta completa (nombre de checkpoint, mezcla de datos, hiperparámetros) para explicar cómo se documenta un ajuste fino reproducible.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, 50 pasos, temperatura 0,4, checkpoint paso 4.500 | 81,2 % de éxito |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible. No se ofrecen comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos más overhead de activaciones y caché KV; en la práctica, unos 9-11 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,5 GB (aunque no se publican cuantizaciones oficiales).
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas; RTX 4070 Ti (12 GB) suficiente para bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en cualquier GPU con 12 GB o más en bf16, y en GPUs de 8 GB con cuantización de 8 bits.
- Opciones de despliegue: llama.cpp, Ollama y vLLM son compatibles con la arquitectura Llama 3.2; TGI también, aunque el repo no incluye configuraciones específicas.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia |
|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_MemoSim-r2) | 3,6 B | 4.096 (entrenamiento) | Agentes ALFWorld | llama3.2 |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 131.072 | Propósito general | llama3.2 |
| osunlp/early-experience (modelos asociados) | variable | no disponible | Agentes ALFWorld | no disponible |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 | Propósito general | Apache 2.0 |

La comparación directa con alternativas de la misma categoría (ajustes para ALFWorld) no está disponible en la información proporcionada. Frente al base Llama-3.2-3B-Instruct, este modelo sacrifica contexto nativo (4.096 frente a 131.072 tokens) y generalidad a cambio de especialización en tareas domésticas textuales.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.500 de 5.304, por lo que no representan el modelo final de la programación. El autor lo indica explícitamente.
- Especialización estrecha: el ajuste está orientado a ALFWorld; su rendimiento fuera de ese entorno (chat general, código, matemáticas) no está documentado y previsiblemente degradado respecto al base.
- Contexto de entrenamiento limitado a 4.096 tokens: aunque la arquitectura soporta ventanas mayores, el ajuste no se realizó con ellas y el comportamiento más allá de ese límite es incierto.
- Riesgo de alucinación en la selección de acciones: en entornos con estado, una acción inválida puede abortar el episodio; no se reportan métricas de validez de acción distintas de la tasa de éxito.
- Sesgos: no documentados; se heredan los del base Llama-3.2, entrenado predominantemente en inglés.
- Idiomas: no se declaran idiomas soportados; el uso en castellano no está validado.
- Licencia Llama 3.2: restringe el uso comercial a entidades con menos de 700 millones de usuarios mensuales y exige atribución ("Built with Llama"); conviene revisar los términos completos antes de desplegar en producción.
- Procedencia incompleta: la model card se corta en la sección "Provenance", sin enlaces a paper, repositorio de código ni dataset de evaluación.
- Trazabilidad de datos sintéticos: las filas de reflexión fueron generadas por un modelo Qwen de 27B; no se detalla el proceso de verificación más allá de los criterios D-108 y D-128.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4500.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (entorno de referencia): no disponible en la información proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la información proporcionada
- Paper o blog del método MemoSim-r2: no disponible en la información proporcionada
