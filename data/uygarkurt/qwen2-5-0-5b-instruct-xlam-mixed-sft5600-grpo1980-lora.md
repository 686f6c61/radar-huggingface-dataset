# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo1980-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo1980-lora es un adaptador LoRA desarrollado por Uygar Kurt que especializa el modelo base Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases: primero 5.600 actualizaciones de supervised fine-tuning (SFT) y después 1.980 actualizaciones de Group Relative Policy Optimization (GRPO) partiendo del adaptador SFT. El resultado es un adaptador único que no requiere cargar por separado el checkpoint SFT intermedio.

El modelo aborda un problema concreto en pipelines de agentes: los modelos pequenos tienden a invocar herramientas aunque no vengan al caso, generando llamadas erroneas. El entrenamiento con GRPO sobre el dataset xlam-tool-calling-mixed busca mejorar tanto la precision de la llamada (nombre de funcion y argumentos) como la decision de no llamar a ninguna herramienta cuando ninguna es pertinente. Es relevante para quienes despliegan agentes ligeros en entornos con recursos limitados, ya que el modelo base de 0,5B parametros puede ejecutarse en hardware de consumo.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. El repositorio tiene un tamano de 0,0 GB, 38 descargas y 0 likes en el momento de la consulta, y la licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA sobre el modelo base |
| Parametros totales | 0,5B en el modelo base (el adaptador LoRA anade un numero no especificado de parametros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, segun la documentacion de Qwen) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft, transformers |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |
| Etapas de entrenamiento | SFT 5.600 actualizaciones + GRPO 1.980 actualizaciones |
| Tiempo de entrenamiento | 0,9 h SFT + 1,1 h GRPO (2 h totales, sin carga de modelo ni evaluacion) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. El entrenamiento se realizo con la herramienta Post-Training Lab del autor sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera fase aplica SFT durante 5.600 actualizaciones (0,9 horas) para ensenar el formato de llamada a herramientas y el comportamiento de abstencion. La segunda fase continua ese adaptador con GRPO durante 1.980 actualizaciones (1,1 horas), usando recompensas para refinar la precision de las llamadas y la decision de no invocar herramientas irrelevantes.

El resultado es un unico adaptador que incorpora ambas fases; no es necesario cargar el adaptador SFT intermedio. La model card no detalla la composicion exacta del dataset, el numero de tokens vistos ni hiperparametros como tasa de aprendizaje o tamano de lote. Tampoco se especifica si se aplicaron tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas con nombre de funcion y argumentos en el formato entrenado.
- Abstencion selectiva: decide no invocar ninguna herramienta cuando las ofrecidas no son relevantes para la consulta.
- Razonamiento multi-paso limitado, heredado del modelo base y reforzado por GRPO en el dominio de herramientas.
- Capacidades basicas de matematicas e instrucciones generales, aunque con rendimiento modesto (ver benchmarks).
- No se documentan capacidades de vision, audio ni modo thinking explicito.
- Multilingue limitado: la model card declara solo ingles.

## Casos de uso

- Agentes de atencion al cliente con catalogo cerrado de herramientas: el adaptador puede decidir entre invocar una funcion (consultar pedido, cambiar direccion) o responder directamente cuando ninguna herramienta aplica, reduciendo llamadas erroneas en produccion.
- Enrutamiento de intenciones en asistentes de voz o chat: usar el modelo como clasificador ligero que emite una llamada estructurada o una abstención, con bajo coste de inferencia por su tamano de 0,5B.
- Orquestacion de pipelines RAG con herramientas: el modelo selecciona la funcion de recuperacion adecuada o se abstiene si la consulta no requiere busqueda externa.
- Prototipado rapido de agentes en hardware de consumo: permite iterar sobre esquemas de herramientas en una GPU consumer antes de escalar a modelos mayores.
- Filtrado de consultas en sistemas de tickets: decidir si una consulta debe enrutarse a una herramienta automatica o a un humano, usando la senal de irrelevancia entrenada.
- Educacion e investigacion en post-entrenamiento: sirve como ejemplo reproducible de SFT + GRPO sobre un modelo pequeno, con tiempos de entrenamiento de 2 horas en una GPU consumer segun el autor.
- Evaluacion de robustez de tool calling: banco de pruebas para comparar estrategias de abstencion en modelos ligeros.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el adaptador SFT inicial; la segunda, el adaptador SFT + GRPO de este repositorio.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 5.600 | 39,42% | 18,00% | 31,24% | 77,61% | 97,46% | 53,04% | 83,33% | 49,46% |
| SFT + GRPO 1.980 (este adaptador) | 39,15% | 17,60% | 31,24% | 78,40% | 97,29% | 56,78% | 83,33% | 52,41% |

Notas de la model card: xLAM ETC es la precision exacta de llamada a herramienta; xLAM FNA es la precision del nombre de funcion. Las puntuaciones xLAM usan el holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en fp16 ocupa aproximadamente 1 GB de pesos; en cuantizacion de 8 bits alrededor de 0,5 GB, y en 4 bits alrededor de 0,3 GB (estimaciones para el modelo base; el adaptador anade una cantidad marginal).
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM libre, como RTX 3060, RTX 4060, RTX 4090; tambien cabe en GPUs integradas o CPU para inferencia lenta.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama requieren fusionar el adaptador con el modelo base y convertir a GGUF; vLLM y TGI son viables tras fusionar el adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor reporta 2 horas totales de entrenamiento (SFT + GRPO) en una GPU consumer, lo que sugiere un coste de inferencia muy bajo, pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B | no disponible (base: 32.768) | Tool calling + abstencion via SFT + GRPO | no disponible | Hugging Face (38 descargas) |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 | Instrucciones generales, tool calling basico | Apache 2.0 (segun Qwen) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 | Instrucciones generales, tool calling | Apache 2.0 (segun Qwen) | Hugging Face |
| xLAM-1B (Salesforce) | 1B | no disponible | Tool calling especializado | no disponible en esta ficha | Hugging Face |

La comparativa se limita a modelos de la misma categoria (tool calling en modelos pequenos). No se dispone de benchmarks cruzados entre este adaptador y las alternativas en la informacion proporcionada; las cifras de la tabla de benchmarks son internas al estudio del autor.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- MMLU de 39,15% y MATH-500 de 17,60% indican capacidades de conocimiento general y matematicas muy limitadas; no es adecuado para tareas de razonamiento complejo.
- IFEval de 31,24% sugiere un seguimiento de instrucciones estricto deficiente.
- La tasa de irrelevancia (52,41%) indica que la abstencion aun falla en casi la mitad de los casos del subconjunto evaluado; no debe confiarse como unica barrera contra llamadas erroneas.
- Riesgo de alucinacion en argumentos de herramientas y en texto generado, comun en modelos de 0,5B.
- La licencia no esta declarada en la model card; es necesario verificar los terminos antes de uso comercial. El modelo base Qwen2.5-0.5B-Instruct se distribuye bajo Apache 2.0 segun su propia model card, pero el adaptador no especifica licencia.
- El adaptador requiere cargarse sobre el modelo base Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Los benchmarks son agregados especificos del estudio del autor y no directamente comparables con resultados publicos de terceros.
- Uso en produccion: conviene validar el formato de llamada y el comportamiento de abstencion con datos propios antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-grpo1980-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft5600-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
