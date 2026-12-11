# wythedee/SketchKT-PVKT

## Resumen

SketchKT-PVKT es un conjunto de adaptadores LoRA publicados por el autor wythedee para la tarea de Progress-Verified Knowledge Tracing (PVKT), presentada en el articulo SketchKT de la conferencia KDD 2027 (track Datasets and Benchmarks). El modelo no es un modelo de lenguaje generalista, sino un adaptador especializado que se monta sobre los modelos base Qwen/Qwen3.5-4B y Qwen/Qwen3.5-9B para resolver un problema concreto de analitica educativa: dado un problema de matematicas, sus conceptos de conocimiento y un boceto (sketch) del alumno con la respuesta enmascarada, el sistema genera razonamiento estructurado, recupera la respuesta enviada por el estudiante y predice si es correcta.

El repositorio contiene cuatro checkpoints (9B y 4B, cada uno en configuracion TrueRef y NoRef), con adaptadores de rango r=16 y lora_alpha=32. La diferencia entre TrueRef y NoRef es que la primera variante recibe la respuesta de referencia como entrada adicional, mientras que la segunda opera sin ella, lo que la hace mas realista en escenarios de produccion donde no se dispone de solucion canonica.

Es relevante para investigadores en educational data mining y para desarrolladores que construyen sistemas de evaluacion automatica de ejercicios matematicos, ya que combina capacidades multimodales (procesamiento de bocetos) con razonamiento estructurado y prediccion de correccion, y publica resultados medibles sobre un conjunto de test de 304 items.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder (Qwen3.5) |
| Parametros totales | no disponible (adaptador r=16, lora_alpha=32; base 4B o 9B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3.5) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la licencia del modelo base Qwen3.5) |
| Formato de pesos | safetensors (adaptadores PEFT/LoRA) |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango 16 y alpha 32 aplicados sobre Qwen3.5-4B y Qwen3.5-9B. El modelo no se entrena desde cero: hereda la arquitectura transformer decoder de Qwen3.5 y solo se ajustan las matrices de bajo rango del adaptador. El pipeline de inferencia espera una entrada multimodal compuesta por el enunciado del problema, los conceptos de conocimiento implicados y un boceto del alumno con la respuesta enmascarada; opcionalmente, en modo TrueRef, tambien la respuesta de referencia. La salida se estructura en tres bloques: razonamiento (etiquetas think), recuperacion de la respuesta del estudiante y prediccion de correccion.

El entrenamiento se realizo sobre el dataset SketchKT (wythedee/SketchKT), que acompana al articulo y esta sujeto a licencia CC BY-NC 4.0. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el propio paradigma PVKT: verificar el progreso del estudiante a partir de su boceto en lugar de solo clasificar la respuesta final, lo que permite trazabilidad del razonamiento y recuperacion explicita de la respuesta enviada.

## Capacidades

- Razonamiento estructurado sobre problemas de matematicas con salida en bloques diferenciados (etiquetas think, student_answer y answer).
- Recuperacion de la respuesta enviada por el estudiante a partir de un boceto con la respuesta enmascarada.
- Prediccion binaria de correccion (correcto/incorrecto) con justificacion intermedia.
- Procesamiento multimodal de bocetos manuscritos o digitales de resolucion de problemas.
- Operacion en dos modos: TrueRef (con respuesta de referencia) y NoRef (sin ella).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible mas alla del razonamiento interno del bloque think.
- Capacidades multilingues: no disponible (no se especifican idiomas).
- Capacidades especiales: modo de razonamiento explicito mediante etiquetas think y recuperacion de respuesta del alumno.

## Casos de uso

- Evaluacion automatica de ejercicios matematicos: el adaptador recibe el enunciado, los conceptos implicados y el boceto del alumno, y devuelve la respuesta recuperada mas la prediccion de correccion, lo que permite calificar sin necesidad de solucion canonica usando la variante NoRef.
- Plataformas de aprendizaje adaptativo: al predecir correccion y conceptos implicados, el sistema puede alimentar recomendaciones de refuerzo sobre los conceptos fallados, integrandose en el backend de un LMS.
- Investigacion en knowledge tracing: el checkpoint 9B TrueRef sirve como baseline reproducible (BAcc 76,40, F1 78,55) para comparar nuevos metodos sobre el test de 304 items.
- Deteccion de errores procedimentales: el bloque de razonamiento intermedio permite inspeccionar donde se desvia el boceto del alumno, util para generar feedback formativo en lugar de solo una nota.
- Tutoria automatica con explicacion: el modelo puede devolver la respuesta recuperada junto con el razonamiento, lo que facilita mensajes de correccion dirigidos al estudiante.
- Analitica de aula a gran escala: desplegado con vLLM sobre los checkpoints 4B NoRef, permite procesar lotes de bocetos de forma economica en hardware modesto.
- Validacion de bancos de ejercicios: ejecutando el modelo sobre problemas nuevos se puede detectar si los enunciados y conceptos asociados son ambiguos, midiendo la tasa de recuperacion exacta.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto principal de test de 304 items (porcentaje):

| Checkpoint | Modelo base | Configuracion | BAcc | Exact | F1 |
|---|---|---|---|---|---|
| pvkt-9b-trueref | Qwen/Qwen3.5-9B | TrueRef | 76,40 | 51,64 | 78,55 |
| pvkt-9b-noref | Qwen/Qwen3.5-9B | NoRef | 74,98 | 47,37 | 77,61 |
| pvkt-4b-trueref | Qwen/Qwen3.5-4B | TrueRef | 71,77 | 48,03 | 74,32 |
| pvkt-4b-noref | Qwen/Qwen3.5-4B | NoRef | 71,72 | 47,70 | 74,47 |

No se han publicado en la informacion disponible resultados frente a modelos externos (MMLU, GSM8K u otros benchmarks generales), solo la comparativa interna entre los cuatro checkpoints.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, los adaptadores son ligeros (repo de 0,6 GB) pero requieren cargar el modelo base completo (Qwen3.5-4B o 9B) en memoria.
- GPU recomendadas: para el checkpoint 9B, GPU con al menos 24 GB de VRAM en precision reducida (A100, H100, RTX 4090); para el 4B, GPU de 16 GB o superior.
- Cabe en GPU de consumo: el 4B es viable en RTX 4090 y, con cuantizacion, en GPUs de 12-16 GB; el 9B requiere cuantizacion agresiva o GPU de gama alta.
- Opciones de despliegue: el autor documenta evaluacion con vLLM (modulo pvkt.eval_vllm del repositorio ai-for-edu/SketchKT). Otros motores (llama.cpp, Ollama, TGI) no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SketchKT-PVKT (9B) | adaptador sobre 9B | no disponible | Knowledge tracing multimodal con razonamiento | Apache 2.0 | Hugging Face |
| SketchKT-PVKT (4B) | adaptador sobre 4B | no disponible | Knowledge tracing multimodal con razonamiento | Apache 2.0 | Hugging Face |
| Qwen3.5-9B (base) | 9B | no disponible | LLM generalista | licencia Qwen | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | LLM generalista | licencia Qwen | Hugging Face |

No se dispone de datos de benchmarks frente a otros sistemas de knowledge tracing (por ejemplo, DKT, AKT o SAINT) en la informacion proporcionada, por lo que la comparativa cuantitativa con alternativas de la misma tarea queda como no disponible.

## Limitaciones y advertencias

- Modelo altamente especializado: no es un LLM de proposito general; fuera de la tarea PVKT su comportamiento no esta validado.
- El dataset SketchKT se distribuye bajo CC BY-NC 4.0, lo que restringe el uso comercial de los datos, aunque los pesos del adaptador sean Apache 2.0.
- La licencia Apache 2.0 del adaptador esta sujeta a la licencia del modelo base Qwen3.5; es necesario revisar ambas antes de un despliegue comercial.
- El conjunto de test es pequeno (304 items), por lo que las metricas tienen alta varianza y deben interpretarse con cautela.
- El modo TrueRef depende de disponer de respuesta de referencia; en produccion suele ser mas realista NoRef, con metricas ligeramente inferiores.
- Riesgo de alucinacion en el bloque de razonamiento y en la recuperacion de la respuesta del alumno, especialmente con bocetos ambiguos o mala caligrafia.
- No se documentan sesgos demograficos, linguisticos ni de dominio; la evaluacion se limita a matematicas.
- Idiomas soportados no especificados: no hay garantia de funcionamiento fuera del idioma de entrenamiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion independiente por la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/wythedee/SketchKT-PVKT
- Dataset SketchKT: https://huggingface.co/datasets/wythedee/SketchKT
- Repositorio de codigo: https://github.com/ai-for-edu/SketchKT
- Paper (PDF): https://github.com/ai-for-edu/SketchKT/blob/main/paper/SketchKT_KDD2027.pdf
- DOI de la publicacion: 10.1145/3862868.3871577
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
