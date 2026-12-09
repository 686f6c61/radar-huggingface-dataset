# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft19600-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft19600-lora es un adaptador LoRA de tipo SFT (supervised fine-tuning) desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. El adaptador especializa un modelo muy pequeno (0,49 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se entrena sobre el dataset uygarkurt/xlam-tool-calling-mixed y se publica como pesos PEFT, no como modelo completo.

El interes del trabajo es metodologico: demuestra que es posible especializar un modelo de 0,5B en una tarea concreta de function calling con 19.600 actualizaciones SFT en 3,1 horas sobre una unica GPU de consumo, y que la mejora en la tarea objetivo (exact tool-call del 63,84% al 82,82%) compensa una ligera perdida en capacidades generales (MMLU del 42,04% al 38,19%). Es relevante para quienes necesitan agentes ligeros desplegables en entornos con recursos muy limitados.

El adaptador mantiene la arquitectura transformer decoder-only del Qwen2.5-0.5B-Instruct, con contexto nativo de 32.768 tokens en el modelo base. El repositorio es de 0,0 GB (solo safetensors del adaptador) y esta etiquetado en ingles. No se declara licencia explicita en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,49 mil millones (modelo base Qwen2.5-0.5B-Instruct); parametros del adaptador no disponibles |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se publica en safetensors; el modelo base admite cuantizacion GGUF/AWQ/GPTQ) |
| Idiomas soportados | en (ingles declarado) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar sobre el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-0.5B-Instruct es un transformer decoder-only con atencion por query/key/value agrupadas (GQA), RoPE y capas densas, sin mezcla de expertos. Sobre el se aplica un adaptador LoRA entrenado con la libreria PEFT y el framework Post-Training Lab del autor. El entrenamiento consiste en 19.600 actualizaciones SFT sobre el dataset mixto uygarkurt/xlam-tool-calling-mixed, que combina ejemplos de llamada a herramientas con ejemplos de abstencion ante herramientas irrelevantes. El tiempo de entrenamiento reportado es de 3,1 horas en el bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

No se especifican en la informacion disponible el rango del LoRA, el alpha, el learning rate, el tamano de batch ni la composicion exacta del dataset. Tampoco se documenta el uso de RLHF o DPO; el entrenamiento es exclusivamente SFT. La innovacion principal es la inclusion explicita de ejemplos de irrelevancia para ensenar al modelo a no invocar herramientas cuando no procede, lo que se refleja en la metrica de Irrelevance (67,65% frente a 66,93% del base) y en la mejora de FNA (97,81% frente a 90,03%).

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato JSON con nombre de funcion y argumentos, especialidad principal del adaptador.
- Abstencion ante herramientas irrelevantes: el modelo aprende a no invocar funciones cuando la consulta no encaja con las herramientas ofrecidas.
- Razonamiento basico y matematicas elementales, con capacidad limitada por el tamano del modelo base.
- Generacion de codigo sencillo, aunque no es la especialidad del adaptador.
- Capacidades multilingues limitadas: solo se declara ingles.
- No se documentan capacidades de vision, audio, modo thinking explicito ni soporte de agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Enrutado de herramientas en agentes ligeros: el adaptador decide que funcion invocar y con que argumentos en pipelines de function calling, con exact tool-call del 82,82% en el holdout xLAM, suficiente para tareas de enrutado de baja criticidad.
- Despliegue en dispositivos de borde: al tratarse de un adaptador sobre un modelo de 0,5B, puede ejecutarse en CPU o en GPUs integradas para asistentes locales con llamadas a APIs.
- Filtrado de consultas irrelevantes: la mejora en la metrica de irrelevancia permite usarlo como primera capa que descarta peticiones fuera de dominio antes de invocar un modelo mayor.
- Prototipado rapido de agentes: sirve como banco de pruebas de bajo coste para disenar esquemas de herramientas y validar prompts antes de escalar a modelos mayores.
- Educacion e investigacion: ejemplo reproducible de SFT con LoRA sobre una GPU de consumo en 3,1 horas, util para cursos y experimentos de post-entrenamiento.
- Clasificacion de intencion con salida estructurada: el modelo puede mapear una consulta a una de un conjunto cerrado de funciones, con la ventaja de que se abstiene cuando ninguna encaja.
- Preprocesado en pipelines RAG: puede decidir si una pregunta requiere recuperacion externa (llamada a herramienta de busqueda) o puede responderse directamente.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el modelo base Qwen2.5-0.5B-Instruct; la segunda, el adaptador SFT.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04% | 15,80% | 26,80% | 63,84% | 90,03% | 50,28% | 77,78% | 66,93% |
| SFT (este adaptador) | 38,19% | 17,20% | 30,13% | 82,82% | 97,81% | 56,78% | 83,33% | 67,65% |

Notas metodologicas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta y xLAM FNA es exactitud del nombre de funcion; ambas se calculan sobre el holdout calls-only con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada: el modelo base en FP16 ocupa aproximadamente 1 GB; en cuantizacion de 4 bits, alrededor de 0,4-0,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; A100, H100 o RTX 4090 son sobredimensionadas para este modelo y solo tendrian sentido para lotes grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador sobre el modelo base; llama.cpp u Ollama si se fusiona el adaptador con el base y se convierte a GGUF; vLLM y TGI son compatibles con el modelo base fusionado, aunque el adaptador requeriria fusion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja en GPU y aceptable en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,49B | 32.768 | Especializado (xLAM ETC 82,82%) | no disponible | Hugging Face, 38 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,49B | 32.768 | Generico (xLAM ETC 63,84%) | Apache 2.0 (segun el modelo base, no verificado en esta ficha) | Hugging Face, ampliamente usado |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Generico, mejor razonamiento | Apache 2.0 (segun el modelo base) | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Limitado | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos de la misma categoria (menos de 2B parametros). El adaptador ofrece mejor exactitud en tool calling que su base a costa de menor MMLU. No se dispone de datos de benchmarks del adaptador frente a Qwen2.5-1.5B-Instruct o SmolLM2-1.7B-Instruct en las mismas condiciones, por lo que la comparacion de rendimiento entre familias no esta disponible.

## Limitaciones y advertencias

- Solo se declara soporte de ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Perdida de capacidades generales: MMLU cae del 42,04% al 38,19% respecto al base, lo que indica cierto olvido catastrofico en conocimiento general.
- Riesgo de alucinacion: como todo modelo de 0,5B, puede generar llamadas a funciones inexistentes o argumentos mal formados fuera de la distribucion de entrenamiento.
- Licencia no declarada en la informacion disponible: antes de uso comercial es imprescindible verificar la licencia del adaptador y la del modelo base Qwen2.5-0.5B-Instruct.
- Es un adaptador, no un modelo autonomo: requiere descargar y cargar el modelo base Qwen2.5-0.5B-Instruct, lo que anade dependencia y pasos de despliegue.
- Los benchmarks son agregados propios del autor sobre subconjuntos seleccionados, no resultados estandarizados de terceros; la comparabilidad con otras publicaciones es limitada.
- Capacidad de razonamiento multi-paso y de agentes complejos muy limitada por el tamano del modelo base.
- El repositorio tiene muy poca traccion (38 descargas, 0 likes) y no ha pasado por una validacion independiente.
- No se documentan sesgos especificos, pero el modelo base puede heredar sesgos de sus datos de entrenamiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft19600-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
