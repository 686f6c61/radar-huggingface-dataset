# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd880-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd880-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. El adaptador especializa un modelo muy pequeno (0,5 mil millones de parametros) en tool calling estructurado y en la capacidad de abstenerse de invocar herramientas cuando estas no son relevantes para la consulta del usuario. Se entrena en dos fases: un ajuste supervisado (SFT) de 8.400 actualizaciones seguido de una destilacion on-policy (OPD) de 880 actualizaciones, usando Qwen2.5-3B-Instruct como profesor congelado.

El modelo resuelve un problema concreto: que un SLM de bolsillo sea fiable generando llamadas a funciones en formato estructurado, algo critico para pipelines de agentes donde el coste por token importa. La innovacion principal es la fase OPD, en la que el estudiante aprende de las probabilidades por token del profesor sobre sus propias respuestas generadas, lo que en la practica dispara la precision de las llamadas a herramientas (de 74,51% a 80,71% en exactitud de tool-call) y especialmente la relevancia (de 55,56% a 94,44%).

Es relevante ahora porque demuestra que con un presupuesto de entrenamiento minimo (1,6 horas en una GPU de consumo, segun el paper asociado) se puede especializar un modelo de 0,5B en una tarea concreta con resultados competitivos, sin necesidad de infraestructura de gran escala. El repositorio contiene unicamente los pesos del adaptador (0,0 GB reportados), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero la model card no lo confirma para este adaptador) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B parametros. El entrenamiento se realizo con la herramienta Post-Training Lab del autor y el dataset uygarkurt/xlam-tool-calling-mixed. La primera fase consistio en 8.400 actualizaciones de SFT (1,3 horas de entrenamiento), que produjeron un adaptador intermedio. La segunda fase continuo ese adaptador con 880 actualizaciones de destilacion on-policy (OPD, 0,3 horas), usando Qwen2.5-3B-Instruct como profesor congelado: el estudiante genera sus propias respuestas y aprende de las probabilidades por token que el profesor asigna a esas respuestas.

La innovacion tecnica destacable es precisamente la combinacion SFT + OPD en un modelo tan pequeno. La OPD no requiere un dataset de respuestas etiquetadas adicional, sino que aprovecha la senal densa del profesor sobre trayectorias generadas por el propio estudiante, lo que corrige el sesgo de exposicion del SFT clasico. El coste total de entrenamiento reportado es de 1,6 horas en bucle de entrenamiento, excluyendo carga de modelo, preparacion de datos y evaluacion externa, lo que sugiere que se ejecuto en una GPU de consumo.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones con nombre de funcion y argumentos, evaluado con exactitud de tool-call del 80,71% en el split de test del dataset mixto.
- Precision de nombre de funcion del 96,90% (xLAM FNA), lo que indica que casi siempre elige la herramienta correcta cuando la invoca.
- Abtencion ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando ninguna es pertinente, con un 46,26% de acierto en el subconjunto de irrelevancia (frente al 88,59% del adaptador SFT previo, que sobreinvocaba).
- Razonamiento basico y matematicas limitadas: MMLU 38,34% y MATH-500 18,60%, coherentes con un modelo de 0,5B.
- Seguimiento de instrucciones basico: IFEval 29,21% en precision estricta a nivel de prompt.
- Capacidades multilingues: solo ingles declarado; no se garantiza comportamiento en otros idiomas.
- No se mencionan capacidades de vision, audio, thinking mode ni agentes multi-paso complejos en la informacion disponible.

## Casos de uso

- Enrutamiento de funciones en agentes ligeros: el modelo puede decidir que herramienta invocar en un pipeline de agentes con un catalogo acotado de funciones, con la ventaja de que su bajo coste permite ejecutarlo en cada turno sin penalizar latencia ni presupuesto. Su 96,90% de precision de nombre de funcion lo hace adecuado para esta tarea.
- Abtencion controlada en asistentes: cuando las herramientas ofrecidas no cubren la consulta, el modelo puede responder sin invocar funciones, evitando llamadas erroneas a APIs. La fase OPD entreno explicitamente esta capacidad, aunque el 46,26% de acierto en irrelevancia exige validacion adicional en produccion.
- Extraccion de parametros de llamadas: dado un esquema de funcion, el modelo rellena los argumentos a partir del texto del usuario; util para integrar en backends de bajo coste donde un modelo mayor seria sobredimensionado.
- Prototipado rapido de pipelines de tool calling: al ser un adaptador LoRA sobre un modelo de 0,5B, se puede cargar en una GPU de consumo o incluso en CPU para pruebas de integracion antes de escalar a un modelo mayor.
- Filtrado y clasificacion de intenciones con salida estructurada: el modelo puede clasificar la intencion del usuario y mapearla a una funcion o a una respuesta de abtencion, como paso previo a un modelo mayor en una arquitectura de cascada.
- Educacion e investigacion en post-entrenamiento: el adaptador y su receta (SFT + OPD con profesor de 3B) sirven como referencia reproducible para estudiar destilacion on-policy en modelos pequenos, con tiempos de entrenamiento documentados de 1,6 horas.
- Despliegue en entornos con recursos muy limitados: al tratarse de un adaptador sobre 0,5B, cabe en GPUs de gama baja o en CPU con cuantizacion del modelo base, aunque la model card no documenta cuantizaciones especificas.

## Benchmarks y rendimiento

Resultados reportados en la model card (porcentajes). La primera fila es el adaptador SFT previo que inicializa la OPD; la segunda es este adaptador SFT + OPD.

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| SFT inicial | SFT 8.400 | 37,91% | 18,00% | 29,21% | 74,51% | 88,18% | 46,24% | 55,56% | 88,59% | 1,3 |
| SFT + OPD (este) | OPD 880 | 38,34% | 18,60% | 29,21% | 80,71% | 96,90% | 57,85% | 94,44% | 46,26% | 1,6 |

Notas de la evaluacion segun el autor: xLAM ETC es exactitud exacta de tool-call; xLAM FNA es exactitud de nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de function calling de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se hicieron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision FP16 ocupa aproximadamente 1 GB de pesos; el adaptador LoRA anade unos pocos MB. En cuantizacion de 4 bits el modelo base se situa por debajo de 0,5 GB, aunque la model card no documenta cuantizaciones especificas.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM es suficiente para FP16; una RTX 3060, RTX 4060 o superior es mas que suficiente. Para entrenamiento del adaptador, el autor reporta 1,6 horas de bucle de entrenamiento, lo que sugiere una GPU consumer unica.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con peft (carga del adaptador sobre el base), vLLM (soporte de LoRA), TGI con adaptadores, llama.cpp/Ollama tras fusionar el adaptador con el modelo base y convertir a GGUF. La model card solo menciona transformers y peft.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA SFT+OPD) | 0,5B | no disponible | Especializado (xLAM ETC 80,71%, FNA 96,90%) | no disponible | Hugging Face, 43 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun Qwen) | Generico, sin especializacion | Apache 2.0 (segun Qwen) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor usado en OPD) | 3B | 32.768 tokens (segun Qwen) | Generico | Apache 2.0 (segun Qwen) | Hugging Face |
| Adaptador SFT previo del mismo autor | 0,5B | no disponible | SFT sin OPD (xLAM ETC 74,51%, FNA 88,18%) | no disponible | Hugging Face |

La comparativa con el modelo base y con el profesor se basa en datos publicos de Qwen; la model card no incluye una comparacion directa con ellos en los mismos benchmarks. No se dispone de resultados de modelos de terceros (por ejemplo, Hermes o xLAM nativos) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es de 0,5B parametros: MMLU 38,34% y MATH-500 18,60% reflejan capacidad de razonamiento y matematicas muy limitada; no es adecuado para tareas que requieran conocimiento factual amplio o calculo complejo.
- IFEval de 29,21% en precision estricta indica un seguimiento de instrucciones debil; las respuestas pueden desviarse del formato pedido.
- La abtencion es imperfecta: el 46,26% en el subconjunto de irrelevancia significa que en mas de la mitad de los casos con herramientas irrelevantes el modelo podria invocar alguna funcion de forma erronea. En produccion conviene anadir una capa de validacion.
- Solo se declara soporte de ingles; el comportamiento en castellano u otros idiomas no esta garantizado ni evaluado.
- La licencia no esta disponible en la informacion proporcionada: no se puede asumir uso comercial sin verificar los terminos del repositorio y los del modelo base.
- El adaptador depende del modelo base Qwen2.5-0.5B-Instruct; la licencia final es la combinacion de ambas, y el autor no la explicita.
- Las evaluaciones xLAM usan el split de test del propio dataset de entrenamiento mixto, con 743 ejemplos descartados por el limite de 640 tokens de prompt; los resultados pueden no generalizar a otros catalogos de herramientas.
- BFCL Single-turn FC y las metricas de relevancia son agregados propios del estudio, no comparables directamente con los numeros oficiales de BFCL.
- Riesgo de alucinacion en argumentos de funciones: el modelo puede inventar valores de parametros no presentes en la consulta, algo no medido en los benchmarks reportados.
- El repositorio reporta 0,0 GB de tamano y 43 descargas; es un artefacto de investigacion con poca validacion externa.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd880-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor usado en OPD: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper asociado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
