# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4000.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. Está especializado en la resolución de tareas de ALFWorld, un entorno de referencia (benchmark) de tareas domésticas basado en TextWorld, donde el modelo debe interpretar instrucciones en lenguaje natural y ejecutar secuencias de acciones sobre objetos y receptáculos de una casa simulada. No es un modelo de propósito general, sino un artefacto de investigación ligado a un experimento concreto de entrenamiento por imitación y reflexión.

El checkpoint publicado corresponde al paso 4.000 de una planificación de 5.308 pasos, es decir, una instantánea tomada a mitad del entrenamiento (aproximadamente 1,51 épocas sobre 42.457 filas). El autor documenta de forma explícita la convención de nombres, la composición del dataset y la procedencia del run, lo que facilita la reproducibilidad. Con 3.606.752.256 parámetros y un repositorio de 7,2 GB, es un modelo pequeño que cabe en GPUs de consumo y que está pensado para evaluarse en el benchmark ALFWorld, no para despliegues generales de chat.

Su relevancia radica en que ejemplifica una línea de trabajo sobre "experiencia imaginada" y reflexión: se combinan filas expertas liberadas con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) a partir de las alternativas del propio modelo base y sus resultados reales. El resultado reportado es un 85,2 % de éxito en 128 episodios del split visto de ALFWorld, un dato que debe interpretarse con cautela por el tamaño reducido de la muestra y por tratarse de una instantánea intermedia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en el repositorio (pesos en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (hereda el perfil del modelo base, sin documentar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only con atención causal estándar. Sobre esa base se aplica un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 2. El batch efectivo es de 16 filas por paso, y cada paso corresponde a una actualización del optimizador.

El dataset de la primera etapa, etiquetada como ILSR, combina dos fuentes mezcladas y barajadas: 21.335 filas expertas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados reales, filtradas con el modelo base según las decisiones D-108 y D-122 del proyecto. En total, 42.457 filas, lo que equivale a unas 1,51 épocas en el paso 4.000. El estado del optimizador no se publica; solo se incluyen los pesos y, en la carpeta `resume/`, la configuración exacta de entrenamiento, los hashes del dataset y el commit de git.

## Capacidades

- Generación de texto y razonamiento paso a paso en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Interpretación de instrucciones en lenguaje natural y planificación de secuencias de acciones sobre objetos y receptáculos.
- Aprendizaje por imitación combinado con reflexión sobre alternativas y resultados reales (filas de reflexión).
- Capacidad de operar como agente multi-paso dentro de un entorno simulado, seleccionando acciones válidas en cada turno.
- Herencia de las capacidades conversacionales del modelo base Llama-3.2-3B-Instruct, aunque no se documentan evaluaciones específicas tras el ajuste.
- Soporte de tool calling y function calling: no disponible de forma explícita en la documentación del ajuste.
- Capacidades multilingües: no documentadas para este checkpoint.

## Casos de uso

- Evaluación de agentes en ALFWorld: el modelo se usa para medir la tasa de éxito en episodios del split visto, con 50 pasos por episodio y temperatura 0,4, tal como reporta el autor. Es su uso principal y el único validado con números.
- Investigación en aprendizaje por imitación con reflexión: sirve para reproducir el experimento de mezclar filas expertas con filas de reflexión generadas por un modelo mayor y comparar curvas de éxito frente a variantes sin reflexión.
- Estudio de ajuste fino completo en modelos de 3B: útil para analizar el efecto de hiperparámetros como el learning rate 1e-5, el warmup del 3 % o el batch efectivo de 16 en tareas de agentes.
- Generación de trayectorias sintéticas para entornos TextWorld: el modelo puede producir secuencias de acciones que luego se filtran y se reutilizan como datos de entrenamiento de otros agentes.
- Baseline para comparativas de agentes domésticos: al ser un checkpoint intermedio documentado, permite comparar el rendimiento a 4.000 pasos frente al modelo base sin ajustar o frente a otras variantes del mismo run.
- Reproducibilidad de experimentos: la carpeta `resume/` con configuración, hashes y commit permite reentrenar o auditar el run en un entorno controlado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de éxito | 85,2 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el update 4.000 de 5.308 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; conviene reservar 10-12 GB para secuencias de hasta 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos, con margen adicional para el contexto.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2,5 GB de pesos, apta para GPUs de consumo con 8 GB o más.
- GPU recomendadas: A100 40/80 GB o H100 para evaluación por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 o superiores, especialmente con cuantización.
- Opciones de despliegue: vLLM y TGI para servir en bf16; llama.cpp y Ollama para cuantización GGUF; el formato publicado es safetensors, por lo que requiere conversión para llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6B | 4.096 | 85,2 (128 episodios, split visto) | llama3.2 | Hugging Face, 23 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K | no disponible en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Variantes de osunlp/early-experience | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparación con el modelo base es la más directa, pero no se dispone del resultado de ALFWorld del base sin ajustar en la información proporcionada, por lo que no puede cuantificarse la mejora atribuible al ajuste. Tampoco se dispone de datos de otras variantes del mismo run para comparar.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.308, no al final del entrenamiento; el rendimiento puede diferir del modelo completamente entrenado.
- Muestra de evaluación reducida: el 85,2 % se calcula sobre 128 episodios del split visto, sin resultados reportados en el split no visto, lo que limita la generalización de la cifra.
- Especialización estrecha: el ajuste está orientado a ALFWorld y no se documentan evaluaciones de chat general, código, matemáticas u otras tareas tras el fine-tune.
- Riesgo de alucinación: como todo modelo generativo, puede producir acciones o secuencias inválidas dentro del entorno; el filtrado con el modelo base en la generación de datos de reflexión sugiere que el autor ya detectó este problema.
- Idiomas no documentados: no se especifica qué idiomas mantiene tras el ajuste ni si el rendimiento multilingüe del base se preserva.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Ausencia del estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin el estado guardado en la máquina de entrenamiento.
- Sin datos de cuantización publicados: no se han validado versiones GGUF o de 4/8 bits, por lo que el rendimiento en cuantización es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Documentación de la convención de nombres: `HF_UPLOAD.md` en el repositorio del proyecto
- Documentos de diseño y decisiones: `report/DESIGN.md` y `report/DECISIONS.md` en el repositorio del proyecto
