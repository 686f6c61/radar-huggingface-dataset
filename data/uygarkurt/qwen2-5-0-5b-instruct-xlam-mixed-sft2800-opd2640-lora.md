# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd2640-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd2640-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se entrena en dos fases sobre el dataset uygarkurt/xlam-tool-calling-mixed: primero 2.800 actualizaciones de supervised fine-tuning (SFT) y despues 2.640 actualizaciones de on-policy distillation (OPD) usando Qwen2.5-3B-Instruct como profesor congelado. El objetivo declarado es especializar al modelo en tool calling estructurado y en la abstención cuando las herramientas ofrecidas son irrelevantes.

El modelo resuelve un problema concreto: dotar a un modelo de 0,5 mil millones de parametros de capacidades fiables de function calling en formato estructurado, un escenario donde los modelos pequenos suelen fallar. La innovacion principal es el uso de OPD sobre las propias respuestas generadas por el estudiante, aprendiendo de las probabilidades token a token del profesor de 3B, lo que permite mejorar la precision de llamadas a herramientas sin aumentar el tamano del modelo.

Es relevante ahora porque demuestra que es posible especializar un modelo pequeno en una tarea concreta con un coste de entrenamiento de 1,4 horas en una GPU de consumo. El repositorio contiene unicamente pesos de adaptador (no el modelo completo), con licencia no disponible y soporte declarado solo para ingles. El tamano del repo es de 0,0 GB, lo que es coherente con un adaptador LoRA de un modelo de 0,5B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen2.5-0.5B-Instruct soporta hasta 32.768 tokens, pero el adaptador se evaluo con prompts limitados a 640 tokens) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite cuantizaciones estandar de la familia Qwen2.5) |
| Idiomas soportados | ingles (segun la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de la familia Qwen2.5. El entrenamiento se realizo con Post-Training Lab, un framework del propio autor, en dos etapas secuenciales. La primera etapa consistio en 2.800 actualizaciones de SFT sobre el dataset mixto de tool calling, con una duracion de 0,4 horas. La segunda etapa continuo el adaptador SFT con 2.640 actualizaciones de OPD, con una duracion de 1,0 horas, sumando 1,4 horas totales de bucle de entrenamiento (excluyendo carga de modelos, preparacion de datos y evaluacion externa).

La innovacion tecnica central es la on-policy distillation: el estudiante (0,5B) genera sus propias respuestas y aprende de las probabilidades token a token que el profesor congelado (Qwen2.5-3B-Instruct) asigna a esas secuencias. Esto contrasta con la destilacion offline, donde el estudiante imita respuestas fijas del profesor. El dataset de entrenamiento, uygarkurt/xlam-tool-calling-mixed, combina datos de tool calling con ejemplos de abstención ante herramientas irrelevantes. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado, con una precision de nombre de funcion del 87,08% en el split de test del dataset mixto.
- Abstención ante herramientas irrelevantes: capacidad entrenada explicitamente para no invocar funciones cuando las herramientas ofrecidas no son pertinentes, aunque los resultados de evaluacion muestran una degradacion notable en esta metrica (vease la seccion de benchmarks).
- Razonamiento basico y matematicas: capacidades heredadas del modelo base, con rendimiento limitado por el tamano (MATH-500 del 17,00%).
- Soporte de function calling en el sentido de BFCL single-turn (56,83% en los subconjuntos seleccionados).
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se declaran capacidades de vision, audio, thinking mode ni agentes multi-paso.

## Casos de uso

- Enrutamiento de llamadas a herramientas en asistentes ligeros: el adaptador puede decidir que funcion invocar y con que argumentos en un pipeline de tool calling, con la ventaja de que el modelo de 0,5B cabe en cualquier GPU de consumo y permite despliegues de bajisima latencia.
- Filtrado de herramientas irrelevantes en sistemas RAG con function calling: el modelo fue entrenado para abstenerse cuando las herramientas no son pertinentes, lo que lo hace util como primera capa de decision antes de invocar un modelo mayor.
- Prototipado rapido de agentes en local: al ser un adaptador LoRA sobre un modelo de 0,5B, se puede cargar en un portatil con GPU modesta para iterar sobre esquemas de herramientas y prompts sin coste de API.
- Clasificacion y extraccion estructurada: el formato de salida de tool calling puede reutilizarse para extraer campos estructurados de texto en ingles en pipelines de procesamiento por lotes.
- Educacion e investigacion en post-entrenamiento: el repositorio documenta el flujo SFT + OPD con tiempos y metricas, lo que lo convierte en un caso de estudio reproducible para experimentos de destilacion on-policy en GPUs de consumo.
- Despliegue en el borde (edge): con 0,5B de parametros y un adaptador de bajo rango, es viable en dispositivos con recursos limitados para tareas de decision de llamadas a funciones en ingles.
- Baseline para comparativas de tool calling: util como referencia de un modelo pequeno especializado frente a modelos mayores en experimentos de evaluacion de function calling.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las puntuaciones son porcentajes. La primera fila es el adaptador SFT inicial; la segunda, el adaptador SFT + OPD objeto de esta ficha.

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Adaptador SFT inicial | SFT 2.800 | 39,80 | 18,40 | 29,57 | 75,88 | 95,76 | 51,76 | 83,33 | 58,83 | 0,4 |
| SFT + OPD (este adaptador) | OPD 2.640 | 39,89 | 17,00 | 28,65 | 67,64 | 87,08 | 56,83 | 100,00 | 9,45 | 1,4 |

Notas de la model card: xLAM ETC es la precision exacta de llamada a herramienta; xLAM FNA es la precision del nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de prompt de 640 tokens. BFCL single-turn FC resume subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance reportan los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab. No se han publicado resultados de benchmarks adicionales fuera de los recogidos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B en precision completa (fp16) ocupa aproximadamente 1 GB; en cuantizacion de 4 bits, alrededor de 0,3-0,5 GB. El adaptador LoRA anade una cantidad marginal de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM es suficiente (GTX 1650, RTX 3050, RTX 4060, RTX 4090). Para entrenamiento del adaptador, la model card indica que se realizo en una GPU de consumo (segun el titulo de la publicacion citada), aunque no se especifica el modelo exacto.
- Cabe en GPU consumer: si, practicamente en cualquier GPU dedicada moderna e incluso en algunas integradas con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador, llama.cpp y Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, vLLM y TGI para servir el modelo fusionado. El adaptador por si solo requiere cargar el modelo base Qwen2.5-0.5B-Instruct.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia muy baja en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B | no disponible (base hasta 32.768) | Especializado via LoRA; BFCL single-turn 56,83% | no disponible | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32.768 tokens | Generico, sin especializacion | Apache 2.0 (modelo base) | Hugging Face |
| Qwen/Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens | Generico | Apache 2.0 (modelo base) | Hugging Face |
| uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora (adaptador SFT previo) | 0,5B | no disponible | Especializado via SFT; BFCL single-turn 51,76% | no disponible | Hugging Face (adaptador PEFT) |

La comparativa se limita a los modelos referenciados en la informacion disponible. No se dispone de datos de benchmarks de los modelos base en las mismas metricas para una comparacion directa.

## Limitaciones y advertencias

- Degradacion en abstención: la metrica de Irrelevance cae del 58,83% en el adaptador SFT al 9,45% tras OPD, lo que indica que el modelo tiende a invocar herramientas incluso cuando no son relevantes. Es una advertencia critica para produccion.
- Perdida de precision en tool calling: xLAM ETC baja del 75,88% al 67,64% y xLAM FNA del 95,76% al 87,08% tras OPD, pese a la mejora en BFCL single-turn (51,76% a 56,83%). El balance entre metricas es inconsistente.
- Rendimiento limitado en conocimiento y matematicas: MMLU del 39,89% y MATH-500 del 17,00%, coherentes con un modelo de 0,5B; no es adecuado para tareas que requieran razonamiento profundo.
- IFEval bajo (28,65%), lo que sugiere poca fiabilidad en el seguimiento estricto de instrucciones complejas.
- Sesgos conocidos: no documentados en la model card; se heredan los sesgos del modelo base Qwen2.5-0.5B-Instruct y del dataset de entrenamiento.
- Riesgo de alucinacion: presente, especialmente en la generacion de argumentos de funciones y en respuestas fuera del dominio de tool calling.
- Limitacion de idioma: solo ingles declarado; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Restricciones de licencia: la licencia del adaptador es no disponible; la licencia del modelo base (Apache 2.0 para Qwen2.5-0.5B-Instruct) no cubre automaticamente los pesos del adaptador. Verificar antes de uso comercial.
- Evaluacion limitada: los benchmarks xLAM usan el split de test del propio dataset de entrenamiento (2.546 ejemplos, 743 omitidos por el limite de 640 tokens), lo que puede sobreestimar el rendimiento real. No hay evaluacion en conjuntos externos independientes.
- Contexto de evaluacion restringido: el limite de 640 tokens en los prompts evaluados sugiere que el adaptador no se probo en contextos largos, aunque el modelo base los soporte.
- Repositorio de 0,0 GB: contiene solo el adaptador; es necesario descargar el modelo base por separado.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-opd2640-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft2800-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Publicacion citada (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
