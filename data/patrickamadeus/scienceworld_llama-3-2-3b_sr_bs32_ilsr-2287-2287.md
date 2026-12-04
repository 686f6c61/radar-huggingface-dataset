# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSR.2287.2287

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32_ILSR.2287.2287 es un ajuste fino completo (full fine-tune) del modelo instructivo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El modelo está entrenado para resolver tareas del benchmark ScienceWorld, un entorno de texto interactivo en el que un agente debe ejecutar experimentos científicos mediante comandos en lenguaje natural. Forma parte de un estudio más amplio sobre "experiencia temprana" (early experience) e "experiencia imaginada" recogido en el repositorio github.com/patrickamadeus/imagined-experience.

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso de aproximadamente 3.210 millones de parámetros, con una ventana de contexto nativa de 128.000 tokens (el entrenamiento se realizó con longitud máxima de 4.096 tokens). El ajuste se llevó a cabo con LlamaFactory en modalidad SFT, precisión bf16, learning rate 5e-6, scheduler coseno con 3% de warmup y AdamW paginado de 8 bits, sobre un total de 73.184 filas (38.119 filas de experto de un solo paso y 35.065 filas de reflexión liberadas) durante 2.287 pasos con batch efectivo de 32.

Su relevancia es acotada y experimental: no es un modelo de propósito general, sino un artefacto de investigación que documenta una receta concreta de entrenamiento sobre ScienceWorld. La propia model card señala que la regla de calcular la pérdida únicamente sobre la última respuesta de cada fila (denominada D-70) provoca un resultado bajo (24,0 de éxito), y remite a un modelo "allturns" como alternativa. Es, por tanto, un punto de referencia reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens nativos en Llama 3.2 3B; entrenado con max length 4.096 tokens |
| Tipos de cuantizacion | no disponible en la model card (los pesos se publican en safetensors; admite cuantizacion estandar a posteriori, no verificada) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin confirmacion en la ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Llama 3.2 3B Instruct original: transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y activación SwiGLU. No introduce modificaciones estructurales; el trabajo se concentra en el ajuste fino supervisado. El entrenamiento se ejecutó con LlamaFactory en modo full fine-tune (no LoRA), con learning rate 5e-6, programación coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos provienen del conjunto osunlp/early-experience y se organizaron en una única etapa denominada ILSR (self-reflection): 38.119 filas de experto de un solo paso combinadas y mezcladas con 35.065 filas de reflexión liberadas, sumando 73.184 filas recorridas en 2.287 pasos (una época completa con batch efectivo de 32). La innovación metodológica documentada es el cálculo de la pérdida únicamente sobre la última respuesta de cada fila (regla D-70), que según el autor es la causa directa del bajo rendimiento final (referencias D-95 y D-101 en el repositorio). No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto y razonamiento paso a paso orientado a entornos interactivos de texto.
- Ejecución de comandos y acciones dentro del benchmark ScienceWorld (manipulación de objetos, realización de experimentos, respuesta a preguntas científicas).
- Capacidad de auto-reflexión inducida por el entrenamiento con filas de reflexión (etiqueta SR, self-reflection).
- Herencia de las capacidades generales de Llama 3.2 3B Instruct: instrucciones, código y matemáticas básicas (no evaluadas específicamente en esta ficha).
- Soporte de tool calling: no documentado en la model card; se desconoce si se preserva tras el ajuste.
- Soporte de agentes multi-paso: parcial, limitado al dominio de ScienceWorld y condicionado por el límite de pasos del prompt.
- Capacidades multilingües: no disponibles ni verificadas.
- Modo thinking explícito, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de texto para entornos científicos simulados: el modelo sirve como referencia reproducible para medir el efecto de la receta de entrenamiento (pérdida solo en la última respuesta) frente a variantes como el modelo allturns.
- Reproducción de experimentos de "early experience" e "imagined experience": encaja en pipelines de evaluación sobre ScienceWorld donde se comparan distintas estrategias de datos y de cálculo de pérdida.
- Baseline para ajustes finos posteriores: al ser un full fine-tune de Llama 3.2 3B, puede servir como punto de partida para estudiar olvido catastrófico o transferencia a otros benchmarks de razonamiento.
- Estudio de auto-reflexión en modelos pequeños: las filas de reflexión permiten analizar si un modelo de 3B mejora su planificación al ser entrenado con trazas reflexivas.
- Evaluación de robustez de agentes con ventana deslizante: la model card reporta 40,0 de éxito con ventana deslizante frente a 24,0 sin ella, lo que lo hace útil para estudiar el efecto del truncado de contexto en agentes.
- Docencia y divulgación: ejemplo didáctico de convención de nombres de checkpoints y de trazabilidad de experimentos (etapas, pasos, épocas) en un repositorio de Hugging Face.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| ScienceWorld, test estándar | 24,0 de éxito (127 de 200 episodios terminados por el límite del prompt) |
| ScienceWorld, con ventana deslizante | 40,0 |
| ScienceWorld, con límite elevado | 43,5 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la información disponible. No se ofrecen comparaciones numéricas con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; presupuesto práctico de 8-10 GB.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB.
- GPU recomendadas: A100 o H100 para evaluación por lotes a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; los pesos se distribuyen en safetensors, por lo que requiere conversión a GGUF para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este modelo) | 3,21 B | 128k nativo, entrenado a 4.096 | SFT full fine-tune sobre ScienceWorld, 73.184 filas | llama3.2 | Hugging Face, 19 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128k | SFT + RLHF de propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Variante "allturns" del mismo autor | 3,21 B (presumiblemente) | no disponible | SFT con pérdida en todos los turnos | llama3.2 | Referenciada en la model card, sin ficha detallada en la información disponible |

La comparación con otros modelos de 3B especializados en agentes de texto no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en su propio benchmark: 24,0 de éxito en el test estándar, atribuido por el autor a la regla de pérdida solo en la última respuesta (D-70, D-95, D-101).
- 127 de 200 episodios de evaluación terminaron por agotar el límite del prompt, lo que indica problemas de terminación y de gestión de la ventana de contexto.
- El ajuste se hizo con longitud máxima de 4.096 tokens pese a que el modelo base soporta 128k; el comportamiento más allá de esa longitud no está validado.
- Especialización estrecha: el modelo está entrenado para ScienceWorld y puede degradar sus capacidades generales de instrucción, código o matemáticas respecto al base.
- Riesgo de alucinación en la generación de comandos y acciones del entorno, no cuantificado en la model card.
- Sesgos: no documentados; se heredan los del corpus de Llama 3.2 y los del dataset osunlp/early-experience, sin evaluación específica.
- Idiomas: no declarados; no hay evidencia de soporte multilingüe tras el ajuste.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, con obligaciones de atribución ("Built with Llama") y restricciones de la política de uso aceptable.
- Artefacto de investigación con 19 descargas y 0 likes: no hay garantías de mantenimiento ni de soporte.
- La fecha de creación del repositorio (2026-11-29) es posterior a la del conocimiento habitual; conviene verificar la integridad de los pesos antes de usarlos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32_ILSR.2287.2287
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Rama de reproducción del baseline: https://github.com/patrickamadeus/imagined-experience/tree/repro/baseline
- Resultados del proyecto: https://github.com/patrickamadeus/imagined-experience/blob/main/report/RESULTS.md
- Decisiones del proyecto: https://github.com/patrickamadeus/imagined-experience/blob/main/report/DECISIONS.md
- Convención de nombres: https://github.com/patrickamadeus/imagined-experience/blob/main/HF_UPLOAD.md
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
