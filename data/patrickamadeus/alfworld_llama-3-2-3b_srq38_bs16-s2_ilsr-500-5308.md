# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.5308

## Resumen

`alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de agente en el entorno ALFWorld (TextWorld, tareas domesticas). Lo publica el usuario de Hugging Face patrickamadeus como parte del repositorio de investigacion `imagined-experience`, en la rama `repro/srreal`, y corresponde a un checkpoint intermedio: el paso 500 de un schedule de 5.308 actualizaciones de optimizador.

El modelo no es una arquitectura nueva: mantiene el transformer decoder-only de Llama 3.2 3B Instruct con 3.606.752.256 parametros y una ventana de contexto de 4.096 tokens (la longitud maxima usada durante el entrenamiento). Su interes es experimental: forma parte de un estudio sobre entrenamiento con filas de "experiencia imaginada" (reflexiones generadas por un modelo mayor, Qwen3.8-27B-FP8, a partir de las alternativas del propio modelo base y sus resultados reales) mezcladas con datos de experto del dataset `osunlp/early-experience`.

La relevancia es acotada y muy especifica: sirve como evidencia reproducible de que un modelo de 3B puede alcanzar un 74,2 % de exito en 128 episodios del split *seen* de ALFWorld tras solo 0,19 epocas sobre 42.457 filas. No es un modelo de proposito general ni un asistente conversacional; es un artefacto de investigacion con licencia Llama 3.2 y 26 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados de Llama 3.2 Instruct: principalmente ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso de entrenamiento | 500 de 5.308 (0,19 epocas) |
| Batch efectivo | 16 filas por paso |
| Prefijo / brazo experimental | SRq38 / SRreal |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer denso con atencion causal estandar, sin mezcla de expertos ni componentes de estado recurrente. El ajuste se realizo con LlamaFactory en modo SFT, full fine-tune, learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 2.

Los datos de la etapa 1 (`ILSR`) combinan 21.335 filas de experto liberadas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) con 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas que produce el propio modelo base y sus resultados reales en el entorno, filtradas con el modelo base (decisiones D-108 y D-122 del proyecto). El total son 42.457 filas mezcladas y barajadas, lo que explica que el checkpoint del paso 500 represente solo 0,19 epocas. No se documenta RLHF ni DPO; el entrenamiento es SFT supervisado puro.

La innovacion tecnica del trabajo no esta en el modelo sino en el pipeline de datos: la generacion de "experiencia imaginada" (reflexiones sobre alternativas y sus consecuencias) por parte de un modelo mayor, filtrada y mezclada con trayectorias de experto. El nombre del repositorio codifica cada etapa como `LABEL.step.steps`; al ser 500 distinto de 5.308, los pesos son una instantanea a mitad de schedule y no un modelo terminado.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados de Llama 3.2 3B Instruct.
- Razonamiento de agente multi-paso en entornos textuales: el modelo fue entrenado especificamente para ALFWorld, con acciones como `go to`, `take`, `put`, `examine` y `use`.
- Planificacion de tareas domesticas compuestas (por ejemplo, "calienta una manzana y ponla en el frigorifico") a partir de observaciones en lenguaje natural.
- Formato de interaccion tipo ReAct implícito en los datos de entrenamiento (pensamiento, accion, observacion), aunque no se documenta soporte formal de tool calling.
- No se documenta soporte de function calling estructurado, vision, audio ni modo de razonamiento explicito con etiquetas think.
- Capacidades multilingues no evaluadas; el entrenamiento se realizo sobre datos en ingles.
- No se documenta soporte de agentes con herramientas externas mas alla del bucle textual de ALFWorld.

## Casos de uso

- **Investigacion en aprendizaje por imitacion con datos sinteticos**: reproducir el experimento del repositorio `imagined-experience` para medir el efecto de mezclar reflexiones generadas por un modelo mayor con trayectorias de experto. El checkpoint del paso 500 permite comparar curvas de aprendizaje intermedias.
- **Baseline de agentes en ALFWorld**: usar el modelo como referencia de 3B parametros con 74,2 % de exito en el split *seen* para comparar contra variantes con mas datos, RL o modelos mayores.
- **Ablaciones de datos de reflexion**: sustituir las 21.122 filas de reflexion por otras fuentes y reentrenar desde el mismo checkpoint para aislar su contribucion, gracias a que el repo incluye `resume/` con la configuracion exacta, hashes de dataset y commit de git.
- **Prototipado de agentes textuales en entornos de hogar simulados**: ejecutar el modelo contra TextWorld o ALFWorld para validar políticas de exploracion antes de invertir en modelos mayores.
- **Destilacion hacia modelos mas pequenos**: las trayectorias que genera este modelo pueden servir como datos de entrenamiento para modelos de menor tamano en tareas de manipulacion textual.
- **Evaluacion de robustez de agentes de 3B**: medir la degradacion del exito al variar temperatura (el resultado publicado usa 0,4), numero de pasos (50) o semillas, usando el checkpoint como sujeto de estudio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split *seen*) | Tasa de exito | 74,2 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos del update 500 de 5.308 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. No se dispone de comparaciones numericas con modelos similares dentro de la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos de 4.096 tokens.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB. Estas cuantizaciones no estan publicadas en el repo y habria que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40 GB u H100 para evaluacion por lotes a maxima longitud; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia individual en bf16 sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4060 Ti (16 GB) en bf16; en 4 bits cabe en GPUs de 8 GB.
- Opciones de despliegue: vLLM y TGI para serving con safetensors; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repositorio.
- Latencia y throughput: no disponibles. El resultado publicado usa 50 pasos por episodio con temperatura 0,4, lo que implica decodificacion autoregresiva secuencial y limita el throughput en comparacion con tareas de una sola pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld *seen* | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | 4.096 | 74,2 % (128 episodios) | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible en la informacion | llama3.2 | Hugging Face |
| Modelos de agente especificos para ALFWorld (p. ej. variantes de la familia AgentLM o fine-tunes de Mistral) | no disponible | no disponible | no disponible | variable | variable |

No se dispone de datos publicados en la informacion proporcionada para establecer comparaciones numericas con alternativas de la misma categoria. La comparacion con el modelo base es conceptual: el fine-tune pasa de un asistente general a un agente especializado, a costa de reducir la longitud de contexto efectiva a 4.096 tokens y de perder capacidades conversacionales generales no evaluadas.

## Limitaciones y advertencias

- **Checkpoint intermedio, no modelo final**: los pesos corresponden al paso 500 de 5.308; el autor no publica el modelo terminado ni garantiza que este snapshot sea el mejor de la curva.
- **Especializacion estrecha**: entrenado exclusivamente para ALFWorld; su rendimiento fuera de ese entorno o en conversacion general no esta evaluado y probablemente sea inferior al del modelo base.
- **Contexto reducido**: aunque Llama 3.2 3B soporta 128 K tokens, el entrenamiento uso 4.096; no hay garantia de comportamiento correcto mas alla de esa longitud.
- **Idioma**: los datos de entrenamiento estan en ingles; no se documenta soporte ni evaluacion en castellano.
- **Riesgo de alucinacion**: en tareas de agente, el modelo puede emitir acciones no validas o inventar objetos; el resultado del 74,2 % implica un 25,8 % de fallos en el split evaluado.
- **Licencia Llama 3.2**: uso comercial permitido bajo los terminos de la licencia Llama 3.2, que incluye restricciones de uso aceptable y obligaciones de atribucion ("Built with Llama"); requiere revision legal antes de produccion.
- **Sesgos**: no evaluados; hereda los del modelo base y los del dataset `osunlp/early-experience`.
- **Reproducibilidad**: el repo incluye `resume/` con configuracion, hashes y commit, pero el estado del optimizador no se publica, por lo que reanudar el entrenamiento exacto no es posible solo con estos pesos.
- **Sin cuantizaciones oficiales**: no hay GGUF ni AWQ publicados; cualquier despliegue en llama.cpp u Ollama requiere conversion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
