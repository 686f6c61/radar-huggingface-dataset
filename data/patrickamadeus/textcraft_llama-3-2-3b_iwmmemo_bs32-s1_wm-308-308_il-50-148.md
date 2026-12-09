# patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s1_WM.308.308_IL.50.148

## Resumen

textcraft_Llama-3.2-3B_IWMmemo_bs32-s1_WM.308.308_IL.50.148 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en el entorno TextCraft, un benchmark de agentes basado en texto donde el modelo debe ejecutar acciones sobre un mundo simulado para alcanzar objetivos concretos. El entrenamiento combina dos fases: primero un modelo de mundo (world model) que aprende transiciones (estado, accion) -> siguiente observacion, y despues un ajuste supervisado sobre trayectorias de expertos.

El nombre del repositorio codifica todo el historial de entrenamiento: el benchmark (textcraft), el modelo base (Llama-3.2-3B), el brazo experimental (IWMmemo), el tamano de batch efectivo (32 filas por paso) y dos etapas con sus checkpoints. La primera etapa (WM.308.308) se completo sobre 9.855 filas de modelo de mundo; la segunda (IL.50.148) es una instantanea intermedia en el paso 50 de una agenda de 148 pasos, es decir, aproximadamente 0,53 epocas sobre 2.992 trayectorias de experto. Los pesos se publican sin el estado del optimizador.

El modelo es relevante para investigacion en agentes y planificacion porque muestra una receta concreta de entrenamiento en dos fases (modelo de mundo + imitacion) sobre un LLM pequeno de 3.600 millones de parametros. Su utilidad practica esta acotada al dominio TextCraft y a tareas de investigacion sobre world models en entornos de texto; no es un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo del modelo base |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (entrenamiento con max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.600 millones de parametros, y se somete a un ajuste fino completo (no LoRA) con LlamaFactory SFT. La configuracion de entrenamiento indicada es: learning rate 1e-5, agenda coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 32 filas por paso, donde un paso equivale a una actualizacion del optimizador.

El entrenamiento consta de dos etapas secuenciales. La etapa 1 (WM.308.308) entrena un modelo de mundo con 9.855 filas MemoSim-IWM que modelan transiciones (estado, accion) -> siguiente observacion, junto con transiciones de experto; se completa una epoca (308 de 308 pasos) partiendo del modelo base. La etapa 2 (IL.50.148) realiza imitacion sobre 2.992 trayectorias de experto liberadas (osunlp/early-experience textcraft/expert_sft.jsonl), con una fila por paso; los pesos publicados corresponden al paso 50 de 148 (0,53 epocas), por lo que es una instantanea intermedia y no el modelo final de la agenda. No se documentan innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, etc.); la contribucion es la receta de entrenamiento en dos fases.

## Capacidades

- Generacion de texto y razonamiento en el dominio de agentes textuales.
- Planificacion y ejecucion de acciones multi-paso dentro del entorno TextCraft (hasta 20 rondas por episodio segun la evaluacion reportada).
- Modelado de mundo: prediccion de la siguiente observacion dada una accion y un estado, aprendido en la etapa 1.
- Imitacion de trayectorias de experto para resolver objetivos del benchmark.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles; el entrenamiento se realiza sobre datos de TextCraft en ingles presumiblemente, pero no se confirma.

## Casos de uso

- Investigacion en agentes basados en LLM: el modelo sirve como referencia reproducible para estudiar el efecto de un modelo de mundo previo sobre la imitacion de trayectorias en un benchmark controlado como TextCraft.
- Experimentos de planificacion en entornos de texto: se puede integrar en un bucle de agente que reciba observaciones y emita acciones sobre el simulador TextCraft durante un maximo de 20 rondas por episodio.
- Modelado de mundo para simulacion: la etapa 1 permite usar el modelo para predecir transiciones (estado, accion) -> siguiente observacion en entornos de texto estructurados, util para entrenar o evaluar planificadores.
- Aprendizaje por imitacion: sirve como punto de partida para estudiar como escala el rendimiento con el numero de pasos de la agenda (la instantanea esta en el paso 50 de 148, lo que permite comparar checkpoints intermedios).
- Evaluacion de recetas de ajuste fino completo en modelos de 3B: util para comparar hiperparametros (lr 1e-5, batch 32, bf16, paged AdamW 8-bit) en tareas de agentes.
- Reproduccion de resultados: dado que el nombre codifica etapas, pasos y datos, el modelo facilita replicar el experimento y verificar la curva de exito a lo largo del entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos sin trayectoria liberada, 1 episodio por objetivo, 20 rondas, temperatura 0,4) | Tasa de exito | 45,9 (pesos en la actualizacion 50 de 148) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 10-12 GB para contextos moderados.
- En cuantizacion de 8 bits: alrededor de 3,6 GB de pesos; en 4 bits: alrededor de 1,8 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090 (24 GB) tambien suficiente.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y potencialmente en GPUs de 12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repositorio solo incluye safetensors, por lo que la conversion es responsabilidad del usuario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IWMmemo (este modelo) | 3,6 B | no disponible (entrenado a 4.096) | Agentes TextCraft, world model + imitacion | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Llama-3.2-1B-Instruct | 1,2 B | 128.000 tokens | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |

La comparacion con el modelo base es la mas directa: este ajuste sacrifica generalidad por especializacion en TextCraft y no documenta el rendimiento del base en el mismo benchmark, por lo que no es posible cuantificar la mejora. No se dispone de datos de otros ajustes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es una instantanea intermedia (paso 50 de 148 en la etapa de imitacion), no el modelo final de la agenda; el rendimiento puede mejorar con los pesos del paso 148.
- Los pesos se publican sin estado del optimizador, lo que impide reanudar el entrenamiento desde el checkpoint.
- Especializacion estrecha: el modelo esta entrenado para TextCraft y no se han evaluado capacidades generales (conocimiento, codigo, matematicas, multilingue).
- No se documentan sesgos conocidos, pero al derivar de Llama 3.2 hereda los sesgos del modelo base y de los datos de entrenamiento.
- Riesgo de alucinacion en la prediccion de observaciones del modelo de mundo, especialmente fuera de la distribucion de estados vistos en entrenamiento.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; es necesario revisar los terminos de la licencia Llama 3.2 antes de cualquier despliegue en produccion.
- Solo se publican pesos en safetensors; no hay versiones GGUF ni cuantizadas oficiales.
- El contexto de entrenamiento es de 4.096 tokens; no se garantiza un comportamiento correcto con secuencias mas largas aunque la arquitectura base soporte 128.000.
- No se documentan idiomas soportados; el uso fuera del ingles puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IWMmemo_bs32-s1_WM.308.308_IL.50.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias de experto citado: osunlp/early-experience (textcraft/expert_sft.jsonl)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado en la informacion disponible papers, blogs, repositorios o demos adicionales asociados a este modelo.
