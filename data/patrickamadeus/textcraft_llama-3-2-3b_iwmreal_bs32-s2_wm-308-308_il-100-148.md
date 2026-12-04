# patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.100.148

## Resumen

El modelo `textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.100.148` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face patrickamadeus. No se trata de un modelo base nuevo, sino de un checkpoint experimental entrenado en dos etapas sobre datos del entorno TextCraft, un benchmark de planificacion y ejecucion de tareas en un mundo de crafting por texto. El nombre codifica la receta de entrenamiento: una primera etapa de "world model" (IWMreal, 308 pasos completos) y una segunda de imitacion de trayectorias expertas (IL, snapshot en el paso 100 de 148).

La relevancia del modelo es acotada: es un artefacto de investigacion que documenta un experimento de entrenamiento concreto, no un modelo de proposito general. Su valor esta en que expone una receta reproducible (LlamaFactory SFT, lr 1e-5, cosine con 3% warmup, bf16, AdamW paginado de 8 bits, longitud maxima 4096) y un resultado medido sobre 170 objetivos sin trayectoria publicada del benchmark TextCraft, con una tasa de exito del 52,9%.

Al estar construido sobre Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only de Meta, con 3.606.752.256 parametros y licencia Llama 3.2. El checkpoint publicado es parcial: los pesos corresponden al paso 100 de una programacion de 148 pasos en la segunda etapa, y no se incluye el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: 128K tokens, no verificado en este checkpoint |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama-3.2-3B-Instruct, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Etapas de entrenamiento | WM.308.308 (completa) + IL.100.148 (snapshot en paso 100) |
| Batch efectivo | 32 filas por paso (bs32-s2) |
| Tamano del repo | 7,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo con LlamaFactory SFT, sin LoRA ni adaptadores. La primera etapa, etiquetada `WM.308.308`, entrena sobre 9.855 filas de "world model" del tipo (estado, accion) -> siguiente observacion, compuestas por resultados reales del entorno IWM y transiciones de experto (referencia D-131). Se completa una epoca (308 de 308 pasos). La segunda etapa, `IL.100.148`, entrena sobre 2.992 trayectorias expertas liberadas (`osunlp/early-experience`, fichero `textcraft/expert_sft.jsonl`), una fila por paso, y el checkpoint publicado es un snapshot en el paso 100 (1,07 epocas de una programacion de 148 pasos).

Los hiperparametros son: learning rate 1e-5, schedule cosine con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. No se documentan innovaciones arquitectonicas propias: el modelo no introduce atencion lineal, decodificacion especulativa ni modulos nuevos. La innovacion, si existe, es de receta de datos: la combinacion de una etapa de modelado del mundo seguida de una etapa de imitacion de trayectorias expertas sobre el mismo entorno.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Llama-3.2-3B-Instruct.
- Planificacion y ejecucion de tareas en el entorno TextCraft: seleccion de acciones de crafting a partir de un estado textual.
- Modelado de transiciones: la primera etapa entrena la prediccion de la siguiente observacion dada una accion.
- Imitacion de trayectorias expertas: la segunda etapa ajusta el modelo para reproducir secuencias de acciones de experto.
- Soporte de tool calling y function calling: no documentado en la model card; el modelo base lo soporta, pero este checkpoint no lo declara.
- Capacidades de agente multi-paso: parcialmente, en el dominio acotado de TextCraft (episodios de 20 rondas).
- Capacidades multilingues: no declaradas; el entrenamiento se realiza sobre datos en ingles del benchmark.
- Modo thinking, vision y audio: no disponibles.

## Casos de uso

- Investigacion en modelado del mundo para agentes: el checkpoint permite reproducir y analizar la etapa WM (prediccion de siguiente observacion) y comparar su efecto frente a un ajuste directo de imitacion.
- Evaluacion de recetas de entrenamiento en dos etapas: sirve como punto de comparacion para estudiar si el preentrenamiento con transiciones mejora la imitacion de trayectorias en tareas de planificacion.
- Agente de resolucion de tareas TextCraft: se puede desplegar para ejecutar los 170 objetivos del benchmark sin trayectoria publicada, con una tasa de exito reportada del 52,9%.
- Generacion de datos sinteticos de trayectorias: el modelo puede producir secuencias de acciones que sirvan como datos de aumento para entrenar otros agentes en el mismo entorno.
- Analisis de fallos en planificacion: al ser un snapshot intermedio (paso 100 de 148), permite estudiar la evolucion del comportamiento a lo largo del entrenamiento y diagnosticar modos de fallo.
- Base para ajustes posteriores en dominios de crafting o planificacion textual: al ser un full fine-tune de Llama-3.2-3B, se puede continuar el entrenamiento con SFT adicional sobre tareas relacionadas.
- Reproducibilidad de experimentos: la nomenclatura del nombre codifica la receta completa, lo que facilita replicar el pipeline con LlamaFactory.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| TextCraft | Tasa de exito | 52,9 | 170 objetivos sin trayectoria liberada, 1 episodio por objetivo, 20 rondas, temperatura 0,4 (referencia D-86); pesos en la actualizacion 100 de 148 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 9-10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en bf16 con contexto moderado, y en GPUs de 8-12 GB con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), Transformers con accelerate.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | TextCraft (exito) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMreal_bs32-s2 (este) | 3,6B | 4.096 (entrenamiento) | 52,9 | llama3.2 | Hugging Face, checkpoint parcial |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | no evaluado en TextCraft | llama3.2 | Hugging Face, oficial |
| Modelos de la familia TextCraft (osunlp/early-experience) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparacion con el modelo base no es directa: Llama-3.2-3B-Instruct no esta ajustado al entorno TextCraft y no se reporta su tasa de exito en la informacion disponible. No se dispone de datos de otros modelos comparables en la misma tarea.

## Limitaciones y advertencias

- Checkpoint parcial: los pesos corresponden al paso 100 de 148 de la segunda etapa; el modelo no ha completado su programacion de entrenamiento, por lo que su rendimiento final podria diferir del reportado.
- Sin estado del optimizador: no se puede reanudar el entrenamiento exactamente desde este punto sin reconstruir el estado.
- Dominio muy acotado: el ajuste esta especializado en TextCraft; su rendimiento en tareas generales de texto puede haberse degradado respecto al modelo base (riesgo de olvido catastrofico no evaluado).
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar acciones u observaciones inexistentes en el entorno; no se documentan mitigaciones.
- Sesgos: no se documenta ninguna evaluacion de sesgos; hereda los del modelo base y los de los datos de trayectorias expertas.
- Idiomas: no se declaran capacidades multilingues; el entrenamiento se realiza sobre datos en ingles.
- Licencia: Llama 3.2 impone restricciones de uso comercial (politica de uso aceptable de Meta); es necesario revisar los terminos antes de un despliegue en produccion.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay validacion externa ni issues reportados.
- Sin pipeline declarado: no se especifica la tarea de Hugging Face, lo que complica el uso directo con `pipeline()`.
- Fecha de creacion futura (2026-12-04) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMreal_bs32-s2_WM.308.308_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Politica de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy/
