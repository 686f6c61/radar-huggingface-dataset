# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el contexto del repositorio imagined-experience. El modelo esta especializado en la tarea WebShop, un entorno de compra online simulado en el que un agente debe navegar por un catalogo de productos, interpretar la pagina y ejecutar acciones para completar objetivos de compra expresados en lenguaje natural.

Se trata de un checkpoint intermedio: los pesos corresponden al paso 500 de un schedule de 5.062 pasos (aproximadamente 0,10 epocas sobre 20.246 filas). El entrenamiento combina 15.678 filas expertas del dataset Early Experience de WebShop con 4.568 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del brazo MemoSim, filtradas con el modelo base. La relevancia de este artefacto es acotada: es un experimento de investigacion sobre aprendizaje por experiencia imaginada, no un modelo de proposito general.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer decoder-only denso), con 3.212.749.824 parametros y una ventana de contexto heredada del modelo base. El ajuste se realizo con LlamaFactory SFT en precision bf16, learning rate 1e-5, schedule coseno con 3% de warmup, AdamW paginado de 8 bits y longitud maxima de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2 3B) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento; contexto nativo del base no especificado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base; no se documenta evaluacion multilingue) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | paso 500 de 5.062 (0,10 epocas sobre 20.246 filas) |
| Batch efectivo | 4 filas por paso |
| Precision de entrenamiento | bf16, AdamW paginado 8-bit |
| Learning rate | 1e-5, coseno con 3% warmup |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3,2 mil millones de parametros, y se somete a un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT. El entrenamiento usa learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El run se identifica como NR_RUN=srrwsmemoqinv, brazo MemoSimInv, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El dataset de la etapa ILSR combina dos fuentes mezcladas y barajadas: 15.678 filas expertas del split Early Experience de WebShop (osunlp/early-experience, fichero webshop/expert_sft.jsonl) y 4.568 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de resultados del brazo MemoSim, usando Qwen3.8-27B como modelo del mundo. Las alternativas invalidas se representan como la pagina sin cambios (MEMOSIM_INVALID=unchanged, decision D-125) y el conjunto se filtra con el modelo base (decisiones D-108 y D-122). El checkpoint publicado corresponde al paso 500 de un schedule de 5.062 pasos, es decir, un 0,10 de epoca sobre las 20.246 filas. El estado del optimizador no se publica; solo los pesos. El directorio resume/ contiene la configuracion exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto y razonamiento en el dominio de compra online simulada (WebShop): interpretar objetivos de compra, leer paginas de producto y emitir acciones de navegacion.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct, incluido el formato de chat del modelo base.
- Razonamiento multi-paso dentro de un episodio de agente (hasta 15 pasos por episodio en la evaluacion documentada).
- Aprendizaje por experiencia imaginada: el ajuste incorpora reflexiones generadas por un modelo del mundo (Qwen3.8-27B) sobre resultados del brazo MemoSim.
- Capacidades multilingues: no documentadas en la informacion disponible; se heredan las del modelo base sin evaluacion especifica.
- Tool calling / function calling: no documentado para este checkpoint; el modelo base lo soporta, pero el ajuste no lo preserva de forma verificada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes web: utilizar el checkpoint como referencia reproducible del brazo MemoSimInv en el paso 500 para comparar curvas de aprendizaje frente a otros brazos del mismo run.
- Entrenamiento por experiencia imaginada: emplear las filas de reflexion generadas por Qwen3.8-27B como ejemplo de destilacion de un modelo del mundo en un agente de 3B, util para estudiar como se transfiere el conocimiento simulado al comportamiento real.
- Baseline de WebShop: servir como punto de comparacion intermedio (no final) en experimentos de exito y score en WebShop, con la metrica documentada de 16,8 de exito y 39,7 de score.
- Analisis de checkpoints intermedios: estudiar que aprende el modelo en el 10% inicial del schedule (paso 500 de 5.062) frente al modelo base sin ajustar.
- Reproducibilidad de pipelines SFT: reutilizar la configuracion de LlamaFactory (lr 1e-5, bf16, AdamW 8-bit paginado, 4.096 tokens) como plantilla para otros entornos de agente.
- Estudio de filtrado de datos: evaluar el efecto de las decisiones D-108, D-122 y D-125 (filtrado con el modelo base y representacion de alternativas invalidas como pagina sin cambios) sobre el rendimiento final.
- Prototipado de agentes de compra en entornos controlados: probar politicas de navegacion en un simulador antes de trasladarlas a entornos reales, asumiendo las limitaciones de un checkpoint intermedio.

## Benchmarks y rendimiento

Los unicos resultados publicados corresponden a la evaluacion en WebShop con 256 episodios, siguiendo la validacion de verl-agent (semillas 1000+, 1.000 productos, objetivos sinteticos), 15 pasos por episodio y temperatura 0,4.

| Metrica | Valor (paso 500 de 5.062) |
|---|---|
| Exito (success) | 16,8 |
| Score | 39,7 |
| Episodios | 256 |
| Pasos por episodio | 15 |
| Temperatura | 0,4 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas estandar, ni comparaciones con el modelo base u otros brazos del mismo run.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o A10G suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 3090 (24 GB) y tarjetas con 12 GB o mas en bf16 con contexto corto; en 8 GB solo con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos requieren conversion a GGUF, no publicada), transformers con el chat template de Llama 3.2.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062 | 3,21 B | 4.096 (entrenamiento) | WebShop, brazo MemoSimInv, paso 500/5.062 | llama3.2 | Hugging Face (29 descargas, 1 like) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (nativo del base) | Proposito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen3.8-27B-FP8 (generador de reflexiones) | no disponible | no disponible | Modelo del mundo usado para generar las filas de reflexion | no disponible | no disponible en la informacion |

No se dispone de datos de rendimiento de los modelos comparables en WebShop dentro de la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 5.062 (0,10 epocas), por lo que el rendimiento esta muy por debajo del que cabria esperar del modelo al final del schedule.
- Especializacion estrecha: el ajuste esta orientado a WebShop; el rendimiento en tareas generales de texto, codigo o matematicas no esta documentado y probablemente se degrade respecto al modelo base.
- Sin datos de sesgo ni de alucinacion: no se han publicado evaluaciones de sesgo, toxicidad o tasas de alucinacion para este checkpoint.
- Idiomas no evaluados: se heredan los del modelo base, pero no hay validacion multilingue especifica.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso (incluida la politica de uso aceptable de Meta y obligaciones de atribucion); debe revisarse antes de cualquier uso comercial.
- Dependencia del modelo del mundo: las filas de reflexion se generaron con Qwen3.8-27B-FP8, de modo que el comportamiento del checkpoint esta condicionado por las caracteristicas y sesgos de ese generador.
- Filtrado con el modelo base: las decisiones D-108 y D-122 implican que los datos se filtraron con el propio Llama-3.2-3B, lo que puede introducir sesgo de seleccion hacia los patrones que el modelo base ya reconoce.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuracion y el estado guardados en la maquina de entrenamiento.
- Uso en produccion no recomendado: se trata de un artefacto de investigacion con muy pocas descargas y sin evaluacion fuera de WebShop.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.500.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset Early Experience de WebShop: https://huggingface.co/datasets/osunlp/early-experience
