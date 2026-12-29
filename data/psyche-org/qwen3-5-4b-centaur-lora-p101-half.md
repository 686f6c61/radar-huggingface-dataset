# psyche-org/qwen3.5-4b-centaur-lora-p101-half

## Resumen

`qwen3.5-4b-centaur-lora-p101-half` es un adaptador LoRA publicado por la organizacion `psyche-org` sobre el modelo base `Qwen/Qwen3.5-4B-Base` (revision `1001bb4d826a52d1f399e183466143f4da7b741b`). Su proposito no es la generacion de texto generalista, sino predecir respuestas humanas en experimentos de comportamiento: se ha entrenado durante una epoca sobre el dataset `psyche-org/centaur-psych-101-size-half-studies-full-sessions`, compuesto por 91.126 transcripciones.

La particularidad del entrenamiento es que las respuestas humanas del texto de entrenamiento van marcadas con el literal indicado en la model card (un delimitador de respuesta) y la funcion de perdida se calcula unicamente sobre los tokens de respuesta. El adaptador forma parte de una curva de escala: la misma receta se aplica sobre conjuntos de entrenamiento anidados R1, R2 y R3 y a varios tamanos de modelo, lo que permite estudiar como evoluciona el rendimiento en funcion de los datos y los parametros.

El repositorio ocupa 3,9 GB e incluye, ademas de los pesos del adaptador final, snapshots intermedios guardados al cruzar umbrales acumulados de tokens de entrenamiento (de 5 M a 500 M), junto con `training-manifest.json` y `train-audit.json` para auditar la ejecucion. Es relevante ahora como pieza de investigacion reproducible en modelado de conducta humana, no como modelo de produccion conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer causal Qwen3.5 (`Qwen3_5ForCausalLM`) |
| Parametros totales | No disponible (el adaptador usa LoRA de rango 64; el modelo base es de 4B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 131.072 tokens por transcripcion durante el entrenamiento |
| Tipos de cuantizacion | No disponible (pesos en safetensors del adaptador; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; requiere cargar el modelo base) |

Configuracion LoRA declarada: rango 64, alpha 64, rsLoRA activado, dropout 0 y 10 tipos de modulo objetivo.

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 64 con rsLoRA habilitado, sin dropout, aplicado sobre 10 tipos de modulos del modelo base Qwen3.5, de 4.000 millones de parametros. El entrenamiento se realizo durante una epoca sobre 91.126 transcripciones del dataset `centaur-psych-101-size-half-studies-full-sessions` (revision `7644bf2d679d8cf94dfb16ada0578d76b62600e9`), con contexto de hasta 131.072 tokens por transcripcion y 2.848 pasos de optimizador (acumulacion de gradiente 32, micro-batch 1). La tasa de aprendizaje fue de 5e-05 con planificador lineal y 143 pasos de calentamiento, semilla 3407 y normalizacion de perdida por paso.

El volumen total de entrenamiento fue de 542.934.789 tokens, de los cuales 13.873.201 corresponden a tokens de respuesta repartidos en 10.413.889 respuestas. La funcion de perdida se calcula solo sobre los tokens de respuesta, identificados mediante un delimitador especifico en la model card; este delimitador no se reproduce aqui. La innovacion tecnica principal es metodologica: la existencia de snapshots a 5 M, 10 M, 20 M, 50 M, 100 M, 200 M y 500 M tokens acumulados (pasos 28 a 2.631) permite trazar curvas de aprendizaje por volumen de datos, ademas de la curva de escala por tamano de modelo. No hay informacion sobre RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Prediccion de respuestas humanas en experimentos de comportamiento: el modelo genera la continuacion tras el delimitador de respuesta, entrenado para reproducir la distribucion de respuestas humanas registradas en transcripciones.
- Procesamiento de transcripciones muy largas, de hasta 131.072 tokens por ejemplo de entrenamiento.
- Generacion de texto autoregresiva sobre el modelo base Qwen3.5-4B (pipeline `text-generation`), etiquetada como conversacional en los metadatos.
- Analisis de sesiones de estudio y cuestionarios extensos, al haber sido expuesto a 91.126 transcripciones completas.
- Revision del comportamiento del entrenamiento mediante los manifiestos y snapshots intermedios incluidos en el repositorio.

No se mencionan en la informacion disponible capacidades de tool calling, function calling, razonamiento en varios pasos con agentes, vision, audio, modo de pensamiento (etiquetas think) ni un listado concreto de idiomas soportados.

## Casos de uso

- Simulacion de participantes en experimentos psicologicos: el adaptador predice como responderian sujetos humanos con perfiles y sesiones de estudio similares a los del dataset, lo que permite pre-probar disenos de estudio antes del reclutamiento.
- Investigacion de curvas de escala: los snapshots de 5 M a 500 M tokens permiten analizar en que punto la perdida sobre tokens de respuesta se satura y como cambia la fidelidad conductual con mas datos.
- Analisis de sesiones de cuestionarios: con contexto de hasta 131.072 tokens se pueden procesar transcripciones completas de estudios y evaluar si el modelo reproduce patrones de respuesta observados.
- Auditar y reproducir resultados hacia atras: el campo de perdida se calcula por paso y los manifiestos `training-manifest.json` y `train-audit.json` documentan el pipeline, util para replicar la receta sobre otros datasets conductuales.
- Estudio de sesgos en respuestas humanas: al entrenarse sobre respuestas reales marcadas, el modelo puede usarse para detectar sesgos sistematicos presentes en los datos originales y comparar distribuciones generadas frente a las humanas.
- Investigacion academica sobre el uso de modelos fundacionales en ciencias del comportamiento: el repo ofrece un caso documentado de adaptacion PEFT a un corpus de 542,9 millones de tokens con perdida restringida a la respuesta, un material didactico y metodologico para laboratorios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA por si solo ocupa una fraccion del repositorio de 3,9 GB; los snapshots intermedios anaden peso adicional al espacio en disco.
- Para la inferencia es imprescindible cargar conjuntamente el modelo base `Qwen/Qwen3.5-4B-Base` (4.000 millones de parametros), cuyo requisito de VRAM no se detalla en la informacion disponible.
- En el contexto de 131.072 tokens citado para el entrenamiento hay que reservar memoria adicional significativa para la cache KV; la estimacion exacta no esta disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; placas de 24 GB como la RTX 4090 deberian ser suficientes para el modelo base en cuantizacion FP16 sin el contexto maximo, pero esta cifra es una estimacion y no un dato publicado. Para vLLM o TGI con contexto largo se recomienda una GPU dimensionalmente adecuada, aunque no se especifica ninguna en el repositorio.
- opciones de despliegue: la model card muestra integracion con `peft` y `transformers` (`PeftModel.from_pretrained` sobre `Qwen3_5ForCausalLM`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- latencia y throughput: no disponibles.

## Limitaciones y advertencias

- Licencia y vector de idiomas no disponibles en los metadatos; antes de un uso comercial o publico del adaptador hay que verificar los terminos del modelo base y del dataset de entrenamiento.
- El modelo esta afinado para predecir respuestas humanas; fuera de ese dominio puede degradarse respecto al base y presenta riesgo de alucinacion cuando no hay datos parecidos en el corpus de entrenamiento.
- La ventana de 131.072 tokens es solo un dato de entrenamiento; el rendimiento real en contextos muy largos no se ha medido ni publicado.
- El sesgo del adaptador hereda el sesgo de las 91.126 transcripciones humanas, que se desconocen en detalle; los resultados no deben interpretarse como psicologia general.
- El delimitador de respuesta y el protocolo exacto de inferencia dependen de la model card del dataset; en la informacion disponible no se proporcionan ejemplos de prompts de inferencia.
- Modelo recien publicado (creado el 29 de diciembre de 2026) sin descargas ni valoraciones, por lo que no hay evidencia de la comunidad sobre su calidad.
- Influencias estadisticas: 10.413.889 respuestas de 91.126 transcripciones implican una media de unas 114 respuestas por transcripcion; esto no limita el numero de respuestas por transmision, pero el sesgo de duracion debe considerarse al comparar estudios.
- No se aportan evidencias de evaluacion independiente; no usar en produccion sin validacion propria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/psyche-org/qwen3.5-4b-centaur-lora-p101-half
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base (revision `1001bb4d826a52d1f399e183466143f4da7b741b`)
- Dataset de entrenamiento: https://huggingface.co/datasets/psyche-org/centaur-psych-101-size-half-studies-full-sessions (revision `7644bf2d679d8cf94dfb16ada0578d76b62600e9`)
- Articulo enciclopedico sobre Psiche en la mitologia (fuente web de referencia, sin relacion tecnica con el modelo): https://fr.wikipedia.org/wiki/Psych%C3%A9_(mythologie)
