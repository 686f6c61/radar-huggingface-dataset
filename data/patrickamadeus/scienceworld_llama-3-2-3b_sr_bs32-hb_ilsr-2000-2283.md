# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283

## Resumen

scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo esta especializado en el entorno de agentes ScienceWorld, un benchmark de tareas cientificas interactivas donde un agente debe manipular objetos y ejecutar experimentos mediante acciones textuales. La nomenclatura del repositorio codifica la receta de entrenamiento: benchmark ScienceWorld, variante SR (self-reflection, Early Experience), batch efectivo de 32 filas por paso y un checkpoint intermedio en el paso 2.000 de una schedule de 2.283 pasos.

El modelo parte de la arquitectura Llama 3.2 de 3.000 millones de parametros (3.606.752.256 parametros reales segun los pesos safetensors), con atencion por grupos (GQA) y una ventana de contexto nativa de 131.072 tokens en la familia Llama 3.2, aunque el entrenamiento se realizo con longitud maxima de 4.096 tokens. El ajuste se hizo con LlamaFactory mediante SFT supervisado, learning rate 1e-5, schedule coseno con 3% de warmup, bf16 y AdamW paginado de 8 bits.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion que documenta una receta concreta de entrenamiento con datos de auto-reflexion sobre el benchmark ScienceWorld. El autor reporta un 65,0% de exito en los 200 juegos de test de AgentGym con 30 rondas y temperatura 0,4, lo que lo convierte en una referencia util para quien investigue agentes LLM en entornos cientificos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), atencion GQA, RoPE |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento; ventana nativa de la familia Llama 3.2 no confirmada en la model card |
| Tipos de cuantizacion | no disponible en la model card (pesos publicados en safetensors bf16) |
| Idiomas soportados | no disponible (heredados del modelo base, sin evaluacion especifica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Checkpoint | paso 2.000 de 2.283 (0,88 epocas sobre 73.044 filas) |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.606 millones de parametros. No se introduce ningun cambio arquitectonico respecto al base: se mantienen las capas de atencion con GQA, las embeddings rotatorias y la cabeza de lenguaje originales. El ajuste se realizo con LlamaFactory en modalidad SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

La innovacion esta en la composicion del dataset, no en la arquitectura. La etapa documentada (ILSR.2000.2283) combina 38.119 muestras de experto, donde las respuestas anteriores se sustituyen por su reflexion publicada cuando existe (referencia D-133), con 34.925 reflexiones publicadas como objetivos, usando el historial como swB_expert_refl. En total, 73.044 filas barajadas conjuntamente, de las que se completan 0,88 epocas en 2.283 pasos con batch efectivo de 32. El checkpoint publicado corresponde al paso 2.000, es decir, un snapshot a mitad de schedule; solo se incluyen los pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento desde este punto sin reinicializar el optimizador.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas cientificas interactivas de ScienceWorld (manipulacion de objetos, ejecucion de experimentos, lectura de resultados).
- Razonamiento multi-paso orientado a agentes: el entrenamiento con rondas de 30 pasos y datos de reflexion favorece la planificacion secuencial de acciones.
- Auto-reflexion (self-reflection): el modelo ha sido entrenado con trayectorias que incluyen reflexiones intermedias, por lo que tiende a producir razonamiento explicito antes de actuar.
- Seguimiento de instrucciones heredado de Llama-3.2-3B-Instruct, incluyendo formato conversacional con roles de sistema, usuario y asistente.
- Capacidad multilingue heredada del base, no evaluada ni garantizada en este fine-tune.
- Soporte de tool calling: no documentado en la model card; el base lo soporta parcialmente, pero este ajuste no lo ha sido entrenado especificamente para ello.
- Capacidades de vision, audio o thinking mode: no disponibles.

## Casos de uso

- Investigacion en agentes LLM para entornos cientificos simulados: el modelo sirve como baseline reproducible para experimentos sobre ScienceWorld, ya que la receta de entrenamiento y el checkpoint estan documentados con detalle en la nomenclatura del repositorio.
- Evaluacion de tecnicas de self-reflection: al haberse entrenado con reflexiones publicadas como objetivos, permite comparar el efecto de la auto-reflexion frente a SFT puro sobre las mismas trayectorias de experto.
- Generacion de trayectorias sinteticas para aumento de datos: el modelo puede producir secuencias de acciones y reflexiones en el formato de ScienceWorld que luego se filtran y reutilizan en entrenamientos posteriores.
- Estudio de recetas de ajuste fino con LlamaFactory: el repositorio documenta hiperparametros completos (lr, schedule, warmup, precision, optimizador, semilla), lo que lo hace util como referencia metodologica.
- Prototipado de agentes con contexto moderado: con 4.096 tokens de entrenamiento, encaja en escenarios donde el historial de interaccion cabe en esa ventana, como simulaciones de laboratorio de pocas rondas.
- Despliegue en hardware de consumo para experimentacion: al tratarse de un modelo de 3B en safetensors, es viable en GPU consumer con cuantizacion, adecuado para pruebas academicas sin infraestructura dedicada.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ScienceWorld (AgentGym, 200 juegos de test) | Tasa de exito | 65,0 | 30 rondas, temperatura 0,4 (D-84), checkpoint paso 2.000 de 2.283 |
| ScienceWorld (139 juegos no vistos) | Tasa de exito | no disponible | mencionado en la model card pero sin cifra reportada |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: en torno a 4 GB de pesos; en 4 bits, alrededor de 2,2-2,5 GB.
- GPU recomendadas para bf16: A100, H100, L40S o RTX 4090 (24 GB) con margen amplio.
- GPU consumer: cabe en RTX 4090, RTX 3090, RTX 4080 y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: llama.cpp y Ollama requieren conversion a GGUF (no incluida en el repo); vLLM y TGI pueden cargar los safetensors directamente; tambien es viable con transformers y bitsandbytes para cuantizacion en carga.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6B | 4.096 en entrenamiento | Agentes ScienceWorld con self-reflection | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 nativo | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 nativo | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Otros fine-tunes de ScienceWorld sobre Llama-3.2-3B | ~3,6B | 4.096 en entrenamiento | Agentes ScienceWorld (variantes de receta) | llama3.2 | Depende del autor |

La comparacion directa con alternativas de la misma categoria es limitada: no hay datos publicados de benchmarks de proposito general para este checkpoint, y las variantes de la misma familia de recetas (distintos ARM o labels) no aparecen con resultados en la informacion disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.000 de 2.283, no al final del entrenamiento; el rendimiento puede diferir del modelo completamente entrenado.
- Sin estado del optimizador: no es posible reanudar el entrenamiento desde este checkpoint sin reinicializar el optimizador, lo que afecta a la reproducibilidad exacta.
- Especializacion estrecha: el ajuste esta orientado a ScienceWorld; su rendimiento en tareas generales puede degradarse respecto al base Llama-3.2-3B-Instruct.
- Riesgo de alucinacion: como todo LLM, puede inventar acciones, objetos o resultados de experimentos no presentes en el entorno; en agentes esto se traduce en acciones invalidas.
- Sesgos: no documentados por el autor; hereda los sesgos del corpus de entrenamiento del base y de las trayectorias de ScienceWorld, sin evaluacion especifica.
- Idiomas: no se ha evaluado el comportamiento multilingue tras el fine-tune; el entrenamiento se realizo presumiblemente en ingles (ScienceWorld es un benchmark en ingles).
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la Llama 3.2 Community License antes de cualquier despliegue en produccion.
- Contexto limitado en entrenamiento: 4.096 tokens, insuficiente para historiales de agente largos o documentos extensos, aunque la ventana nativa del base sea mayor.
- Trazabilidad limitada: el autor no publica el dataset, el codigo de entrenamiento ni una evaluacion completa; la reproducibilidad depende de la descripcion textual de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-hB_ILSR.2000.2283
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- LlamaFactory (framework de entrenamiento citado): https://github.com/hiyouga/LLaMA-Factory
- ScienceWorld (benchmark): https://github.com/allenai/scienceworld
- AgentGym (entorno de evaluacion citado): https://github.com/WooooDyy/AgentGym
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
