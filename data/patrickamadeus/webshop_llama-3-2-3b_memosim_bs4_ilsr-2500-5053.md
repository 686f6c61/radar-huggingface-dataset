# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado especificamente a la tarea de compra online simulada del benchmark WebShop. No es un modelo de proposito general, sino un checkpoint intermedio de un entrenamiento supervisado (SFT) para agentes que deben navegar un entorno de comercio electronico, buscar productos y completar objetivos de compra expresados en lenguaje natural.

El modelo forma parte de una linea de experimentacion denominada "imagined experience" (repositorio github.com/patrickamadeus/imagined-experience), cuyo brazo concreto se etiqueta como MemoSim. Los pesos publicados corresponden al paso 2.500 de una planificacion de 5.053 pasos, es decir, aproximadamente 0,49 epocas sobre un conjunto de 20.212 filas. Se trata, por tanto, de una instantanea intermedia y no de un modelo final convergido.

Con 3.212.749.824 parametros y una ventana de entrenamiento de 4.096 tokens, el modelo hereda la arquitectura transformer densa de Llama 3.2 3B Instruct y la licencia Llama 3.2. Su relevancia es acotada: sirve como referencia reproducible de un experimento de investigacion sobre entrenamiento de agentes con datos de reflexion generados por un modelo mayor (Qwen3.8-27B-FP8), no como un modelo listo para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.2 3B Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; la ventana nativa de Llama 3.2 3B es mayor, pero no se documenta en la informacion disponible) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin documentar en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer denso con atencion causal estandar. No se introduce ninguna modificacion arquitectonica: se reutilizan los pesos del modelo base y se entrenan todos los parametros. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El dataset de la etapa 1 (ILSR) combina 15.678 filas expertas publicadas en osunlp/early-experience (webshop/expert_sft.jsonl) con 4.534 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del brazo MemoSim, filtradas con el modelo base segun las decisiones D-108 y D-122 del proyecto. En total, 20.212 filas barajadas, con un batch efectivo de 4 filas por paso de optimizacion. El checkpoint publicado corresponde al paso 2.500 de 5.053, por lo que el entrenamiento no ha finalizado. El repositorio incluye un directorio `resume/` con la configuracion exacta, hashes del dataset y el commit de git, lo que facilita la reproducibilidad.

## Capacidades

- Generacion de texto y razonamiento basico heredados de Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: busqueda de productos, navegacion por resultados y seleccion de articulos para cumplir un objetivo de compra.
- Interpretacion de objetivos de compra en lenguaje natural dentro de la simulacion.
- Capacidad de reflexion sobre resultados previos, inducida por las filas de reflexion incluidas en el entrenamiento.
- Soporte de tool calling y function calling: no documentado especificamente para este checkpoint.
- Capacidades multilingues: no documentadas; se asumen las del modelo base, sin verificacion.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes de compra simulada: el modelo puede evaluarse directamente en el benchmark WebShop con la configuracion descrita (256 episodios, 15 pasos, temperatura 0,4) para reproducir el resultado publicado de exito 28,5 y puntuacion 55,1.
- Punto de partida para ajustes posteriores: al ser un checkpoint intermedio, sirve como inicializacion para continuar el entrenamiento o para comparar curvas de aprendizaje frente al modelo base.
- Estudio de destilacion de reflexiones: permite analizar como afectan las filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) al comportamiento de un modelo de 3B en tareas de decision secuencial.
- Reproducibilidad de experimentos: junto con el directorio `resume/`, facilita replicar exactamente el entrenamiento y verificar resultados.
- Evaluacion de estrategias de filtrado de datos: las decisiones D-108 y D-122 documentan filtros aplicados con el modelo base; el checkpoint permite medir su impacto.
- Analisis de alineacion en entornos sinteticos: util para estudiar como un modelo pequeno sigue instrucciones de compra dentro de un simulador con productos y objetivos sinteticos.
- Baseline en comparativas de agentes: sirve como referencia de un modelo de 3B ajustado especificamente para WebShop frente a agentes basados en modelos mayores o en prompting.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temperatura 0,4) | Success rate | 28,5 |
| WebShop (misma configuracion) | Score | 55,1 |

Los resultados corresponden a los pesos en la actualizacion 2.500 de 5.053. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5 a 4,5 GB.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 2 a 3 GB.
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas con 4 a 6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repo solo distribuye safetensors, por lo que la conversion es responsabilidad del usuario.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053 | 3,21 B | 4.096 tokens (entrenamiento) | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face, 27 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 tokens (nativo) | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens | Proposito general | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 tokens | Proposito general | MIT | Hugging Face |

La comparacion con modelos de proposito general es solo orientativa: este checkpoint esta entrenado exclusivamente para WebShop y no se ha evaluado en tareas generales. No se dispone de datos de rendimiento de los modelos alternativos en WebShop dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.500 de 5.053, por lo que el modelo no ha completado su planificacion de entrenamiento y su rendimiento puede ser inferior al de un modelo final.
- Especializacion estrecha: el ajuste esta orientado a WebShop; el rendimiento en tareas generales de texto, codigo o matematicas puede haberse degradado respecto al modelo base.
- Riesgo de alucinacion: en entornos de agente, puede generar acciones o selecciones de producto invalidas; el propio resultado de exito del 28,5% indica una tasa elevada de fallo.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Llama 3.2 3B Instruct.
- Limitaciones de idioma: no se documenta que idiomas conserva tras el ajuste; el entrenamiento se realizo sobre datos de WebShop en ingles.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; conviene revisar los terminos antes de cualquier despliegue.
- Reproducibilidad dependiente del repositorio externo: la configuracion completa y los hashes estan en el repositorio de GitHub, no en Hugging Face; sin acceso a el, la replicacion es limitada.
- Sin pipeline declarado: la model card no especifica una tarea de pipeline, lo que complica el uso directo con herramientas automaticas.
- Uso en produccion no recomendado: se trata de un artefacto de investigacion con muy pocas descargas y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.2500.5053
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark WebShop: no disponible en la informacion proporcionada
- Paper de WebShop: no disponible en la informacion proporcionada
