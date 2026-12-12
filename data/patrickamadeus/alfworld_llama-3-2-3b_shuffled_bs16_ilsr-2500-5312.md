# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.2500.5312

## Resumen

El modelo `alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.2500.5312`, publicado por el usuario patrickamadeus en Hugging Face, es un ajuste fino completo (full fine-tune) del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, especializado en la resolucion de tareas de hogar del benchmark ALFWorld (TextWorld). No se trata de un modelo de proposito general, sino de un checkpoint de investigacion orientado a agentes que deben navegar entornos textuales, manipular objetos y completar instrucciones de varios pasos.

El checkpoint corresponde al paso 2.500 de un calendario de 5.312 pasos, es decir, aproximadamente 0,94 epocas sobre un conjunto de 42.482 filas que combina 21.335 filas expertas liberadas por osunlp (alfworld/expert_sft.jsonl) y 21.147 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de resultados reales, mezcladas de forma aleatoria (variante "Shuffled"). El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, bf16, AdamW paginado de 8 bits y longitud maxima de 4.096 tokens.

Su relevancia es acotada pero clara para la comunidad de investigacion en agentes: ofrece un punto de referencia reproducible de un modelo de 3.600 millones de parametros con un 85,9% de exito en 128 episodios del split "seen" de ALFWorld, y su nomenclatura documenta de forma explicita la receta de entrenamiento (etapas, pasos, batch efectivo) para facilitar la comparacion entre experimentos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B no indicado en la informacion disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en bf16 es compatible con cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | paso 2.500 de 5.312 (0,94 epocas sobre 42.482 filas) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y las innovaciones habituales de la familia Llama 3, sobre el que se aplica un ajuste fino completo (no LoRA ni adaptadores). El entrenamiento se realizo con LlamaFactory en modo SFT supervisado, con learning rate 1e-5, calendario coseno con un 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo fue de 16 filas por paso, donde cada paso equivale a una actualizacion del optimizador.

El dataset de la primera etapa (ILSR) combina dos fuentes mezcladas aleatoriamente: 21.335 filas expertas publicadas por osunlp en el repositorio early-experience (alfworld/expert_sft.jsonl) y 21.147 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas producidas por el propio modelo base y de resultados reales, filtradas con el modelo base segun los criterios D-108 y D-128 y mezcladas entre estados segun D-148. El checkpoint publicado es una instantanea intermedia: los pesos estan en el paso 2.500 de un calendario de 5.312, por lo que el modelo no ha completado el entrenamiento programado. No se incluye el estado del optimizador, solo los pesos.

## Capacidades

- Generacion de texto y razonamiento de varios pasos orientado a la resolucion de tareas de hogar en ALFWorld (localizar objetos, abrir receptaculos, limpiar, calentar, enfriar, examinar).
- Planificacion de acciones secuenciales en entornos textuales con observaciones parciales.
- Aprendizaje por reflexion: el entrenamiento incorpora filas de reflexion generadas a partir de alternativas del propio modelo y resultados reales, lo que refuerza la correccion de trayectorias fallidas.
- Capacidades heredadas del modelo base Llama 3.2 3B Instruct: generacion de texto, respuesta a instrucciones, razonamiento basico y codigo, aunque el ajuste fino puede haber degradado parcialmente estas habilidades generales.
- Soporte de tool calling: no confirmado en la informacion disponible para este checkpoint; el modelo base Llama 3.2 3B no destaca por function calling nativo.
- Soporte de agentes y razonamiento multi-paso: si, es precisamente el objetivo del ajuste (tareas de agente en ALFWorld).
- Capacidades multilingues: no disponibles; el entrenamiento se realizo sobre datos en ingles (ALFWorld es un benchmark en ingles).
- Capacidades especiales: no se documentan modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en agentes de texto: servir como linea base reproducible para comparar recetas de SFT (expertas frente a reflexion, mezcladas o no) en ALFWorld, gracias a la nomenclatura detallada del checkpoint y a la disponibilidad de los datos de entrenamiento.
- Evaluacion de estrategias de reflexion: el modelo permite estudiar el efecto de incorporar filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) sobre el rendimiento de un modelo de 3B en tareas de manipulacion de objetos.
- Punto de partida para ajustes posteriores: al ser un full fine-tune de Llama 3.2 3B Instruct, puede reutilizarse como inicializacion para etapas adicionales de SFT o RL en dominios de agente similares (WebShop, ScienceWorld, BabyAI).
- Experimentos de destilacion: el par (datos expertos + reflexiones de un modelo grande) permite estudiar destilacion de comportamiento agente hacia modelos pequenos desplegables en una sola GPU.
- Generacion de trayectorias sinteticas: el modelo puede producir rollouts de acciones en ALFWorld para aumentar el conjunto de datos de entrenamiento de otros agentes.
- Docencia y prototipado: con 3.600 millones de parametros y pesos en safetensors, es viable ejecutarlo en GPUs de consumo para demostraciones de agentes basados en LLM sin infraestructura dedicada.
- Analisis de robustez: util para medir como se degrada el rendimiento de un agente de 3B cuando se entrena con datos mezclados de forma aleatoria frente a datos ordenados por estado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split seen, 128 episodios, 50 pasos, temperatura 0,4) | Tasa de exito | 85,9 (pesos en la actualizacion 2.500 de 5.312) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se dispone de comparaciones numericas con otros checkpoints de la misma familia en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda entre 10 y 12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos, con margen adicional para activaciones.
- VRAM estimada en cuantizacion de 4 bits: en torno a 2,5 GB de pesos, viable en GPUs de consumo con 8 GB o mas.
- GPUs recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) para inferencia en bf16 con comodidad; RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia cuantizada.
- Cabe en GPU de consumo: si, en modelos con 8 GB o mas usando cuantizacion de 4 u 8 bits, y en 12-16 GB en bf16.
- Opciones de despliegue: vLLM y TGI para servido en bf16; llama.cpp y Ollama para cuantizacion GGUF en local; transformers con accelerate para scripts de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.2500.5312 | 3,6 B | 4.096 tokens (entrenamiento) | 85,9% exito (seen, 128 episodios) | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K tokens (nativo) | no evaluado en la informacion disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Otros checkpoints de la misma familia patrickamadeus | no disponible | no disponible | no disponible | llama3.2 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de otros modelos comparables (por ejemplo, agentes basados en Llama 3.1 8B o Qwen2.5 7B ajustados para ALFWorld) que permitan una comparacion numerica fiable. Cualquier cifra de terceros deberia verificarse contra sus respectivas model cards.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.500 de 5.312, por lo que el modelo no ha completado el calendario de entrenamiento y su rendimiento final podria diferir del reportado.
- Dominio muy restringido: entrenado exclusivamente para ALFWorld (tareas de hogar en TextWorld); su uso como modelo de proposito general probablemente degrade el rendimiento respecto al modelo base.
- Idioma: los datos de entrenamiento estan en ingles; no hay evidencia de capacidades multilingues y el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: como todo LLM, puede generar acciones invalidas o inventar objetos y receptaculos no presentes en la observacion; en un entorno de agente esto se traduce en fallos de tarea.
- Sesgos: no se documentan analisis de sesgo; el modelo hereda los sesgos de Llama 3.2 3B Instruct y de los datos expertos y de reflexion utilizados.
- Licencia: se aplica la Llama 3.2 Community License, que impone restricciones de uso comercial (entre ellas, la obligacion de identificar el uso de Llama y ciertas limitaciones para empresas con mas de 700 millones de usuarios mensuales). Es necesario revisar los terminos completos antes de cualquier despliegue comercial.
- Reproducibilidad: el estado del optimizador no se incluye, por lo que no es posible reanudar el entrenamiento exactamente desde este punto.
- Procedencia incompleta: la seccion "Provenance" de la model card aparece vacia, lo que limita la trazabilidad de los datos y del proceso de filtrado.
- Sin garantias de produccion: no hay informacion sobre latencia, throughput ni estabilidad en despliegues reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.2500.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Repositorio de verl-agent: https://github.com/langfengQ/verl-agent
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Benchmark ALFWorld: https://alfworld.github.io/
