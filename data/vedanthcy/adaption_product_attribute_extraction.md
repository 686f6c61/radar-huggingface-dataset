# vedanthcy/adaption_product_attribute_extraction

## Resumen

Adaption product attribute extraction es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario vedanthcy. No se trata de un modelo completo, sino de un conjunto de pesos de ajuste fino (adapter) que modifica el comportamiento del modelo base para una tarea concreta: la extraccion de atributos de producto. El adaptador se ha entrenado mediante SFT (supervised fine-tuning) con la plataforma AutoScientist de Adaption Labs, y se distribuye en formato PEFT con pesos safetensors.

El modelo base Qwen3.5-2B es un transformer de tipo decoder-only con aproximadamente 2.000 millones de parametros, desarrollado por el equipo Qwen de Alibaba. El adaptador anade pesos LoRA de rango 16 sobre los modulos de atencion y de la MLP (k_proj, q_proj, v_proj, o_proj, gate_proj, up_proj y down_proj), con alpha 32 y sin dropout. El repositorio ocupa 0,1 GB, lo que refleja que unicamente contiene los pesos del adaptador y no los del modelo base.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un ejemplo de adaptacion de bajo coste orientada a una tarea de extraccion de atributos, con un conjunto de datos pequeno (1.047 filas) y una evaluacion muy reducida (win rate del 57% frente al modelo base en el dominio general). Es util para quien quiera replicar el flujo de Adaption AutoScientist o evaluar si un adaptador LoRA de este tipo mejora a un Qwen3.5-2B sin ajustar en tareas de parsing de fichas de producto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-2B |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~2B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5-2B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (PEFT adapter) |
| Rango LoRA (r) | 16 |
| Alpha LoRA | 32 |
| Dropout LoRA | 0 |
| Modulos entrenados | k_proj, q_proj, v_proj, o_proj, gate_proj, up_proj, down_proj |
| Epocas | 6 |
| Learning rate | 5e-05 |
| Scheduler | cosine (0,5 ciclos) |
| Warmup ratio | 0,05 |
| Weight decay | 0 |
| Batch size | max |
| Train on inputs | false |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-2B, un transformer decoder-only con atencion multi-cabeza estandar. El ajuste se realiza con LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion (q, k, v, o) y sobre las proyecciones de la MLP (gate, up, down), sin dropout. El entrenamiento es SFT con formato de datos de chat, 6 epocas, learning rate 5e-05, scheduler coseno con 0,5 ciclos, warmup del 5%, weight decay 0 y gradient clipping a 1. No se especifica si se aplico RLHF o DPO; el autor indica unicamente SFT.

El conjunto de entrenamiento consta de 1.047 filas adaptadas con una distribucion de dominios muy desequilibrada: data-analysis-visualization (31%), code (23%), product-advice (16%), fashion-beauty (15%), marketing (10%), writing-editing-communication (2%), technology (1%), language (1%), y el resto de dominios con porcentajes cercanos a 0% (cooking, architecture-design, music, fitness-sports, games, science, animal-nature, transportation, corporate-business). Aunque el nombre del adaptador sugiere una tarea de extraccion de atributos de producto, la composicion del dataset mezcla dominios muy distintos, lo que puede diluir la especializacion. No se documenta el numero total de tokens de entrenamiento ni la composicion exacta de las muestras.

## Capacidades

- Extraccion de atributos de producto a partir de texto libre, segun la tarea declarada en el nombre del adaptador.
- Generacion de texto conversacional en formato chat (data_format: chat).
- Razonamiento basico y respuesta a instrucciones heredadas del modelo base Qwen3.5-2B.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: limitadas al ingles segun la model card (language: en).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.
- Capacidad de fusion con el modelo base mediante merge_and_unload para inferencia mas rapida.

## Casos de uso

- Extraccion estructurada de fichas de producto: el adaptador puede recibir descripciones textuales de productos y devolver atributos normalizados (marca, modelo, color, talla, material) en formato JSON o similar, aprovechando el ajuste SFT sobre datos de product-advice y fashion-beauty.
- Normalizacion de catalogos de e-commerce: uso en pipelines de ingestion para convertir descripciones heterogeneas en campos estructurados antes de indexar en un buscador o base de datos.
- Enriquecimiento de datos de marketing: extraccion de atributos clave de textos promocionales (marketing, 10% del dataset) para clasificacion automatica de campanas.
- Preprocesado para analisis de datos: dado el peso del dominio data-analysis-visualization (31%), el adaptador puede emplearse para transformar texto no estructurado en tablas o estructuras listas para analisis.
- Asistencia en generacion de codigo de parsing: con el 23% de datos de code, puede apoyar en la generacion de expresiones regulares o scripts de extraccion de campos a partir de ejemplos.
- Prototipado rapido en entornos con recursos limitados: al ser un adaptador LoRA de 0,1 GB sobre un modelo de 2B, se puede desplegar en una unica GPU consumer para pruebas de concepto de extraccion de atributos antes de escalar a un modelo mayor.
- Evaluacion comparativa de tecnicas de adaptacion: util como referencia para medir el efecto de AutoScientist frente a un fine-tuning manual sobre el mismo dataset.

## Benchmarks y rendimiento

| Dominio | Win rate frente al modelo base |
|---|---|
| general | 57% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de evaluacion es el win rate del 57% en el dominio general frente al modelo base, medido sobre un conjunto de test held-out in-distribution y un conjunto de test especifico de dominio. No se detalla el tamano de dichos conjuntos ni la metodologia de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en si ocupa 0,1 GB; el modelo base Qwen3.5-2B requiere aproximadamente 4-5 GB en fp16, 2-3 GB en cuantizacion de 8 bits y 1,5-2 GB en 4 bits (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para el modelo base en fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU consumer: si, en tarjetas con 6 GB o mas de VRAM, especialmente con cuantizacion.
- Opciones de despliegue: transformers + peft (con merge_and_unload), vLLM (tras fusionar el adaptador), llama.cpp u Ollama (requiere conversion a GGUF del modelo fusionado), TGI (tras fusion).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Adaption product attribute extraction (este) | ~2B (base) + LoRA | no disponible | other | Hugging Face | Adaptador LoRA especializado en extraccion de atributos |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | no disponible | Hugging Face | Modelo base sin ajuste; el adaptador mejora un 57% en win rate general |
| Otros adaptadores LoRA sobre Qwen3.5-2B | ~2B (base) + LoRA | no disponible | variable | Hugging Face | No se dispone de datos comparativos concretos |

No se dispone de informacion suficiente para comparar con alternativas de la misma categoria (adaptadores de extraccion de atributos o modelos especializados de 2B). Los datos de la comparativa son limitados y se basan unicamente en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador se entrena sobre solo 1.047 filas, lo que limita su generalizacion y aumenta el riesgo de sobreajuste.
- La distribucion del dataset esta muy desequilibrada: mas del 50% de los datos corresponden a data-analysis-visualization y code, mientras que la tarea declarada (extraccion de atributos de producto) solo representa el 16% (product-advice) y el 15% (fashion-beauty). Esto puede reducir la especializacion real del adaptador en su tarea nominal.
- El unico dato de evaluacion es un win rate del 57% en el dominio general, sin detalle de tamano de test ni metricas absolutas (precision, recall, F1). No hay evidencia solida de mejora en extraccion de atributos.
- Idioma limitado al ingles; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Licencia "other": no se especifican los terminos exactos de uso comercial. Es imprescindible revisar la licencia del modelo base Qwen3.5-2B y la del adaptador antes de un despliegue en produccion.
- Riesgo de alucinacion inherente a los modelos de 2B, especialmente en tareas de extraccion donde se espera fidelidad al texto de entrada.
- No se documentan sesgos conocidos, pero el modelo base y el dataset de entrenamiento pueden introducirlos.
- El adaptador no incluye los pesos del modelo base; es necesario descargar Qwen/Qwen3.5-2B por separado.
- No hay informacion sobre tool calling, agentes ni razonamiento multi-paso especifica para este adaptador.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/vedanthcy/adaption_product_attribute_extraction
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Plataforma Adaption: https://adaptionlabs.ai
