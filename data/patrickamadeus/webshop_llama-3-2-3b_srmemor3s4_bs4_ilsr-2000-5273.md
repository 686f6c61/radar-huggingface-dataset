# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2000.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2000.5273 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el contexto del repositorio github.com/patrickamadeus/imagined-experience. El modelo está especializado en la tarea WebShop (compra online simulada) y se ha entrenado sobre una mezcla de filas expertas del dataset Early Experience (osunlp) y filas de reflexión generadas por el propio modelo base a partir de simulaciones con un modelo del mundo Qwen3.8-27B.

El checkpoint publicado corresponde al paso 2.000 de una programación de 5.273 pasos, es decir, aproximadamente 0,38 épocas sobre 21.091 filas (15.678 filas expertas más 5.413 filas de reflexión). Se trata por tanto de una instantánea intermedia de un experimento de investigación sobre aprendizaje por experiencia imaginada, no de un modelo final pulido para producción.

Con 3.212.749.824 parámetros y un contexto de entrenamiento de 4.096 tokens, el modelo hereda la arquitectura transformer densa de Llama 3.2 y la licencia Llama 3.2. Su relevancia es acotada: sirve como artefacto reproducible de un estudio concreto sobre agentes que aprenden de experiencias simuladas, y su interés principal es metodológico más que de rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF oficiales) |
| Idiomas soportados | no disponible (heredados de Llama 3.2-Instruct, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer denso con atención causal estándar, y se somete a un ajuste fino completo mediante LlamaFactory SFT. La configuración de entrenamiento incluye learning rate 1e-5, programación coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo es de 4 filas por paso, donde cada paso equivale a una actualización del optimizador.

Los datos de la etapa 1 (etiqueta ILSR) combinan 15.678 filas expertas del split webshop/expert_sft.jsonl del dataset Early Experience de osunlp con 5.413 filas de reflexión escritas por el propio Llama-3.2-3B-Instruct a partir de resultados de simulaciones MemoSim r3 S4-only, usando Qwen3.8-27B como modelo del mundo. Las filas se remuestrean y filtran según el criterio SRreal (decisiones D-108 del repositorio). El checkpoint publicado corresponde al paso 2.000 de 5.273, es decir, 0,38 épocas sobre las 21.091 filas. No se menciona RLHF ni DPO en la información disponible; el entrenamiento es SFT supervisado.

## Capacidades

- Generación de texto y razonamiento de tipo instruct, heredados de Llama-3.2-3B-Instruct.
- Ejecución de la tarea WebShop: navegación por un catálogo de productos sintéticos, selección de artículos y emisión de acciones de compra en un entorno simulado.
- Aprendizaje por experiencia imaginada: el ajuste incorpora filas de reflexión generadas a partir de resultados simulados, lo que entrena al modelo para razonar sobre consecuencias de acciones previas.
- Soporte de conversación multi-turno dentro del límite de 4.096 tokens.
- Capacidades multilingües: no declaradas explícitamente; se asumen las del modelo base, sin garantía.
- Tool calling y function calling: no documentados en la model card; no se debe asumir su funcionamiento.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: el modelo sirve para replicar el brazo SRmemoR3S4 del estudio imagined-experience, comparando el checkpoint del paso 2.000 con otros brazos y con el modelo base en la misma evaluación WebShop.
- Evaluación de agentes en entornos simulados: se puede integrar en el pipeline de verl-agent para medir éxito y puntuación en episodios WebShop con semillas 1000+, 1.000 productos y objetivos sintéticos.
- Estudio del aprendizaje por reflexión: las filas de reflexión generadas por el propio modelo permiten analizar cómo influye la experiencia imaginada en la política aprendida frente al SFT solo con datos expertos.
- Generación de trayectorias de compra: el modelo puede producir secuencias de acciones de navegación y selección útiles como datos sintéticos para entrenar o evaluar otros agentes.
- Análisis de alineación con objetivos sintéticos: útil para investigar cómo un modelo pequeño de 3B generaliza a metas de compra no vistas durante el entrenamiento.
- Docencia y experimentación con Llama 3.2: sirve como ejemplo práctico de ajuste fino completo con LlamaFactory sobre un modelo de 3B y un dataset de agentes.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop | Success rate | 3,9 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4 |
| WebShop | Score | 46,3 | Misma configuración |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 4 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 2 a 2,5 GB de pesos.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores en bf16; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM y TGI para servir en bf16; llama.cpp y Ollama requiren conversión previa a GGUF, no publicada oficialmente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4 (este) | 3,21B | 4.096 | WebShop, experiencia imaginada | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K (modelo base) | Propósito general, instruct | llama3.2 | Hugging Face, ampliamente disponible |
| osunlp/Early-Experience (datos) | no aplica | no aplica | Dataset de experiencia para agentes | no disponible | Hugging Face |

La comparación directa con otros ajustes WebShop no está disponible en la información proporcionada. El modelo base Llama-3.2-3B-Instruct ofrece una ventana de contexto mucho mayor (128K) y capacidades generales, mientras que este checkpoint está especializado y limitado a 4.096 tokens.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 5.273, por lo que el entrenamiento no ha finalizado y el rendimiento puede mejorar o degradarse en pasos posteriores.
- Rendimiento bajo en la tarea objetivo: un success rate de 3,9 sobre 256 episodios indica que el modelo falla en la gran mayoría de compras simuladas; no es apto para uso en producción como agente de compra.
- Especialización estrecha: el ajuste se ha realizado exclusivamente sobre datos WebShop; el modelo puede degradar sus capacidades generales de instrucción respecto al base.
- Contexto limitado a 4.096 tokens, muy inferior a los 128K del Llama-3.2-3B-Instruct original.
- Riesgo de alucinación: al ser un modelo de 3B ajustado con datos sintéticos de reflexión, puede generar acciones o justificaciones plausibles pero incorrectas en el entorno.
- Sesgos: no documentados; se heredan los del modelo base y los del dataset Early Experience, sin análisis específico en la model card.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos antes de cualquier despliegue.
- Idiomas: no declarados; el comportamiento fuera del inglés no está garantizado.
- Sin estado del optimizador ni configuraciones de reanudación en el repositorio: la carpeta resume/ contiene configuración, hashes de dataset y commit, pero no los pesos del optimizador.
- Trazabilidad dependiente del repositorio externo: la reproducibilidad requiere acceder a github.com/patrickamadeus/imagined-experience en la rama repro/srreal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2000.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/Early-Experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
