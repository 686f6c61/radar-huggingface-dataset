# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-pass1_ILallturns.64.64

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-pass1_ILallturns.64.64 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint de investigación derivado de un proceso de entrenamiento por imitación (IL, *imitation learning*) sobre el entorno ScienceWorld, un benchmark de razonamiento científico y resolución de tareas multi-paso en texto. El nombre del repositorio codifica los hiperparámetros del experimento: tamaño de batch 32, una pasada, todos los turnos y un schedule de 64 pasos.

El modelo conserva la arquitectura y el tamaño del Llama-3.2-3B-Instruct original (3.606.752.256 parámetros según los pesos en safetensors), por lo que hereda sus capacidades generales de generación de texto, razonamiento e instrucción, pero ha sido especializado mediante aprendizaje por imitación para tareas de agente en ScienceWorld. Es relevante como artefacto de investigación reproducible: el autor documenta el commit de git, los hashes del dataset y la configuración exacta en el directorio `resume/`, lo que facilita la replicación del experimento.

No obstante, se trata de un checkpoint de paso 64 de un schedule de 64 pasos, con cero descargas y cero likes en el momento de la consulta, sin model card extendida ni resultados de evaluación publicados. Su interés es fundamentalmente académico y de reproducibilidad, no de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajustado mediante imitation learning |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Llama-3.2-3B-Instruct base, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.600 millones de parámetros con atención causal estándar y pesos en safetensors. Sobre esa base, el autor aplica un ajuste fino por imitación (IL) en el entorno ScienceWorld, un conjunto de tareas interactivas de razonamiento científico donde un agente debe ejecutar acciones textuales para resolver objetivos. El nombre del checkpoint indica batch size 32, una pasada (pass1), uso de todos los turnos (ILallturns) y un schedule de 64 pasos, siendo este el paso final (step 64 de 64).

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO adicionales. El autor sí especifica que el estado del optimizador permanece en la máquina de entrenamiento y que el directorio `resume/` contiene la configuración exacta, los hashes del dataset y el commit de git (rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience, run NR_RUN=srrswil1p). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto e instrucción general, heredadas del Llama-3.2-3B-Instruct base.
- Razonamiento multi-paso orientado a agentes en entornos textuales, específicamente entrenado sobre ScienceWorld.
- Ejecución de acciones secuenciales en formato de turnos (el sufijo `ILallturns` sugiere entrenamiento sobre todos los turnos de cada episodio).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no documentado para este checkpoint.
- Modo thinking, visión o audio: no disponible.
- Capacidades de código y matemáticas: no evaluadas en la información disponible.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint sirve como referencia reproducible de un experimento IL sobre ScienceWorld, permitiendo comparar políticas entrenadas con distintos hiperparámetros.
- Reproducción de experimentos: gracias al directorio `resume/` con configuración, hashes de dataset y commit de git, un investigador puede reentrenar o auditar el proceso paso a paso.
- Baseline para evaluación de agentes científicos: útil para medir la brecha entre un modelo de 3B ajustado por IL y modelos mayores o entrenados con RL en tareas de razonamiento científico.
- Estudio de dinámica de entrenamiento: al ser el paso 64 de 64, permite analizar el estado final de un schedule corto y su comportamiento en tareas de múltiples turnos.
- Punto de partida para ajustes posteriores: puede servir como inicialización para experimentos de RL o DPO sobre ScienceWorld u otros entornos textuales.
- Docencia y divulgación: ejemplo didáctico de cómo se documenta un checkpoint de investigación (nombrado de hiperparámetros, trazabilidad de dataset y código).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 10-12 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en FP16 con concurrencia; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia local en FP16 sin problemas.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se publican GGUF en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este) | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigación IL sobre ScienceWorld |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base; instrucción general, sin especialización en agentes |
| Llama-3.2-1B-Instruct | 1,2B | 128k (según model card oficial) | llama3.2 | Hugging Face | Alternativa más ligera para entornos con poca VRAM |
| Qwen2.5-3B-Instruct | 3,1B | 32k (según model card oficial) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia más permisiva |

## Limitaciones y advertencias

- Checkpoint de investigación con cero descargas y sin evaluación publicada: no hay evidencia de rendimiento fuera del entorno ScienceWorld.
- Entrenamiento muy corto (64 pasos, una pasada): riesgo alto de sobreajuste al formato de ScienceWorld y de degradación de capacidades generales del modelo base.
- No se documentan sesgos conocidos, pero al derivar de Llama-3.2-3B-Instruct hereda los sesgos del modelo base y de sus datos de preentrenamiento.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de razonamiento científico fuera de distribución.
- Idiomas soportados no documentados; el ajuste fino puede haber reducido la competencia multilingüe del base.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; conviene revisar los términos completos antes de cualquier despliegue en producción.
- No se publican cuantizaciones GGUF ni adaptadores LoRA; el uso requiere descargar los pesos completos (7,2 GB) y convertirlos.
- El estado del optimizador no está incluido, lo que limita la reanudación exacta del entrenamiento desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-pass1_ILallturns.64.64
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del autor: https://github.com/patrickamadeus/imagined-experience (rama `repro/srreal`)
- ScienceWorld (entorno de referencia): no se proporciona enlace en la información disponible.
