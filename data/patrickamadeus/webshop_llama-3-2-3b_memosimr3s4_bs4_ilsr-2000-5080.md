# patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2000.5080

## Resumen

webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2000.5080 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado a tareas de agente en entornos de compra online. El modelo se entrena sobre el benchmark WebShop, un entorno de comercio electronico simulado en el que el agente debe navegar por un catalogo de productos, interpretar objetivos en lenguaje natural y ejecutar acciones de busqueda y seleccion hasta completar una compra. No es un modelo de proposito general, sino un checkpoint experimental de investigacion sobre aprendizaje por experiencia imaginada.

El checkpoint publicado corresponde al paso 2.000 de un schedule de 5.080 pasos, es decir, aproximadamente 0,39 epocas sobre un conjunto de 20.319 filas que combina 15.678 filas expertas del dataset Early Experience de osunlp y 4.641 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del mundo simulado MemoSim (r3, con reglas de dominio S4). El entrenamiento se realizo con LlamaFactory en modo SFT, con precision bf16, AdamW paginado de 8 bits y una longitud maxima de 4.096 tokens.

Su relevancia es acotada: se trata de un artefacto de investigacion reproducible (incluye configuracion exacta, hashes de dataset y commit de git en el directorio resume/) con muy poca traccion en Hugging Face (26 descargas, 1 like). Resulta util para quienes estudien agentes LLM en entornos interactivos y estrategias de aumento de datos mediante reflexion sintetica, no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso max length de 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3.212 millones de parametros. El ajuste es completo (no LoRA ni adaptadores), realizado con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso, lo que implica un regimen de entrenamiento con muy pocas muestras por actualizacion.

El dataset de la etapa ILSR combina 15.678 filas expertas del split webshop/expert_sft.jsonl de osunlp/early-experience con 4.641 filas de reflexion sintetizadas por Qwen3.8-27B-FP8 como modelo de mundo sobre resultados de MemoSim r3 (con reglas de dominio S4, sin U2, decision D-126), filtradas con el modelo base (decisiones D-108 y D-122). La innovacion metodologica no esta en la arquitectura, sino en el pipeline de generacion de datos: se usan experiencias simuladas y reflexiones filtradas para aumentar las trayectorias expertas disponibles en WebShop. El checkpoint publicado es una instantanea intermedia (paso 2.000 de 5.080), por lo que el entrenamiento no esta finalizado.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama-3.2-3B-Instruct.
- Ejecucion de acciones de agente en el entorno WebShop: busqueda de productos, navegacion por resultados y seleccion de articulos.
- Interpretacion de objetivos de compra en lenguaje natural y planificacion de pasos intermedios.
- Seguimiento de instrucciones conversacionales multi-turno (capacidad del modelo base).
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; se hereda, en su caso, del modelo base.
- Capacidades multilingues: no disponibles de forma declarada.
- Capacidades especiales (vision, audio, modo thinking): no disponibles; el modelo no las incorpora.

## Casos de uso

- Investigacion en agentes LLM para comercio electronico: el modelo sirve como punto de partida reproducible para estudiar politicas de navegacion en WebShop, con configuracion y hashes documentados en resume/.
- Evaluacion de aumento de datos por reflexion sintetica: permite comparar el efecto de las 4.641 filas de reflexion generadas por Qwen3.8-27B frente a entrenar solo con las filas expertas, en un entorno controlado.
- Reproduccion de experimentos: al incluir el commit de git, la configuracion exacta y los hashes del dataset, es adecuado para replicar el resultado de 24,2 de exito y 41,8 de score en WebShop.
- Baseline para ajustes posteriores: sirve como inicializacion para continuar el schedule hasta los 5.080 pasos o para probar otras estrategias de datos en el mismo benchmark.
- Analisis de comportamiento de agentes de 3B: util para medir hasta que punto un modelo pequeno puede resolver tareas de planificacion de varios pasos en entornos con acciones discretas.
- Generacion de trayectorias sinteticas: el modelo puede emplearse para producir rollouts en WebShop que alimenten pipelines de destilacion o filtrado, dado su coste de inferencia reducido.

## Benchmarks y rendimiento

Resultados publicados por el autor en WebShop (256 episodios, seeds 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4), con los pesos del paso 2.000 de 5.080:

| Metrica | Valor |
|---|---|
| Tasa de exito (success) | 24,2 |
| Score | 41,8 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos; en la practica, entre 8 y 10 GB contando cache KV para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB; en 4 bits, en torno a 2-2,5 GB (estimaciones a partir del numero de parametros, no verificadas para este checkpoint).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 en una sola GPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers; al ser un Llama 3.2 estandar en safetensors, la compatibilidad con el ecosistema es directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimR3S4 (este) | 3,21 B | no disponible (entreno a 4.096) | SFT en WebShop con reflexiones sinteticas | llama3.2 | Hugging Face, checkpoint intermedio |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens | SFT + RLHF de proposito general | llama3.2 | Hugging Face, oficial |
| Modelos de agente especificos para WebShop | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada; la unica metrica publicada es la del propio checkpoint en WebShop.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 5.080, por lo que el modelo no ha completado su schedule de entrenamiento y su rendimiento final puede diferir.
- Especializacion estrecha: el ajuste esta orientado a WebShop; su comportamiento fuera de ese entorno no esta evaluado y puede degradarse respecto al modelo base.
- Riesgo de alucinacion: como todo LLM, puede generar acciones o atributos de producto inexistentes; en WebShop el entorno acota las acciones validas, pero en uso libre el riesgo persiste.
- Sesgos: no se documenta ninguna evaluacion de sesgos; hereda los del corpus de Llama 3.2 y los del dataset de WebShop.
- Idiomas: no se declaran idiomas soportados; el entrenamiento se realizo sobre datos en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia llama3.2: el uso comercial esta sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, la clausula de 700 millones de usuarios mensuales y obligaciones de atribucion); conviene revisarla antes de cualquier despliegue comercial.
- Reproducibilidad: el estado del optimizador no se publica, solo los pesos y la configuracion en resume/, lo que limita la reanudacion exacta del entrenamiento.
- Traccion minima: 26 descargas y 1 like; no hay validacion independiente del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimR3S4_bs4_ILSR.2000.5080
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal; report/DESIGN.md, report/DECISIONS.md, HF_UPLOAD.md)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience (webshop/expert_sft.jsonl)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
