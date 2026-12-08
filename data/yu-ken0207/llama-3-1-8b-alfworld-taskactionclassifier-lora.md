# yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA

## Resumen

Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA es un adaptador LoRA desarrollado por yu-ken0207 sobre el modelo base unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit. Su funcion es actuar como clasificador de acciones de alto nivel en el dominio de planificacion de tareas para robots domesticos: dado un paso descrito en lenguaje natural (extraido de ALFRED/ALFWorld), devuelve una de las 8 clases de accion de ALFRED (GotoLocation, PickupObject, PutObject, ToggleObject, HeatObject, CleanObject, CoolObject, SliceObject).

El adaptador forma parte de un conjunto de tres pequenos agentes de planificacion entrenados sobre datos de ALFRED/ALFWorld. Es un modelo altamente especializado, no un asistente general: su unico proposito es mapear descripciones de pasos a etiquetas de accion discretas. Esto lo hace relevante para pipelines de planificacion robotica donde se necesita un componente ligero que traduzca instrucciones en acciones ejecutables por un agente.

El entrenamiento se realizo en enero de 2025 con Unsloth 2024.12, sobre un dataset de 137.399 ejemplos extraidos del split `train` de ALFRED. El adaptador tiene un tamano de repositorio de 0,1 GB y se distribuye bajo la licencia Llama 3.1 Community License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder (Llama 3.1 8B Instruct, cuantizado 4-bit) |
| Parametros totales | 8B (modelo base); adaptador LoRA r=16 sobre proyecciones q/k/v/o |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1, hasta 128k tokens, pero no confirmado para este adaptador) |
| Tipos de cuantizacion | Base en 4-bit (bnb-4bit); adaptador LoRA en safetensors |
| Idiomas soportados | en, zh (instruccion en chino, entradas en ingles) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct cuantizado a 4-bit mediante bitsandbytes. La configuracion LoRA es r=16, alpha=16, dropout 0, aplicada unicamente sobre las proyecciones q/k/v/o. El entrenamiento consistio en 100 pasos con batch size 2 y acumulacion de gradientes x4 (aproximadamente 800 ejemplos vistos), learning rate 2e-4, optimizador AdamW 8-bit y semilla 3407.

Los datos provienen del dataset yu-ken0207/output_high_descs_with_actions (137.399 ejemplos), extraido del split `json_2.1.1/train` de ALFRED (MIT License). El prompt de entrenamiento sigue una plantilla estricta con indentacion de 8 espacios que termina en 7 espacios, y la instruccion esta en chino ("請閱讀高階描述（high_desc），並執行相應的行為（action）..."). La evaluacion se realizo sobre los splits `valid_unseen` (habitaciones no vistas en entrenamiento) y `valid_seen` (habitaciones vistas con tareas distintas).

## Capacidades

- Clasificacion de acciones de alto nivel: mapea una descripcion de paso a una de las 8 clases de accion de ALFRED.
- Generacion de texto restringida a etiquetas de accion discretas (no genera texto libre util).
- Comprension de instrucciones en chino (la instruccion del prompt esta en chino).
- Procesamiento de entradas en ingles (las descripciones de pasos estan en ingles).
- No soporta tool calling ni function calling de forma nativa.
- No soporta agentes multi-step de forma autonoma; es un componente de un pipeline mayor.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues limitadas a la combinacion chino-instruccion / ingles-entrada.

## Casos de uso

- Planificacion de tareas en robotica domestica simulada: dado un paso de alto nivel como "Pick up the clock from the back of the desk", el modelo devuelve la clase de accion (PickupObject) que un planificador posterior puede traducir a una accion ejecutable en el simulador ALFWorld.
- Componente de un pipeline de agentes de planificacion: al ser uno de tres agentes entrenados para ALFRED/ALFWorld, se integra como modulo de clasificacion dentro de un sistema mayor que descompone tareas complejas en pasos y asigna acciones.
- Evaluacion de modelos de planificacion: sirve como baseline especializado para comparar la capacidad de un LLM de mapear descripciones a acciones en entornos simulados.
- Investigacion en aprendizaje por imitacion: el adaptador puede usarse para estudiar como un LLM pequeno se adapta a una tarea de clasificacion cerrada con muy pocos pasos de entrenamiento (100 pasos).
- Generacion de datos etiquetados: puede clasificar descripciones de pasos en lote para anotar nuevos datasets de planificacion robotica en el dominio ALFRED.
- Prototipado rapido de clasificadores de acciones: gracias a su bajo coste de entrenamiento (800 ejemplos vistos) y tamano reducido (0,1 GB), es adecuado para experimentar con variantes de clasificacion de acciones antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los unicos datos disponibles son los de evaluacion del propio autor, comparando el modelo base (sin adaptador) con el adaptador LoRA, usando el mismo prompt de entrenamiento y decodificacion greedy.

| Metrica | valid_unseen (n = 5068): base → LoRA | valid_seen (n = 5570): base → LoRA |
|---|---:|---:|
| Precision (accuracy) | 0,0% → 95,8% | 0,0% → 97,1% |
| Respuesta fuera de las 8 clases | 100,0% → 0,3% | 100,0% → 0,1% |

Nota: el autor advierte que la puntuacion baja del modelo base se debe principalmente a que no responde en el formato esperado (la instruccion en chino no especifica el formato de respuesta), no a una incapacidad de clasificacion per se. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base se carga en 4-bit (bnb-4bit), lo que reduce el uso a aproximadamente 5-6 GB de VRAM para los pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base en 4-bit; RTX 3090, RTX 4090, A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 3070, RTX 4060 Ti) usando la cuantizacion 4-bit del base.
- Opciones de despliegue: transformers + PEFT (metodo documentado por el autor), vLLM con soporte de adaptadores LoRA, llama.cpp/Ollama si se convierte el modelo fusionado a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo genera como maximo 16 tokens nuevos por inferencia (max_new_tokens=16), lo que sugiere una latencia muy baja por peticion.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. El autor menciona que este adaptador es uno de tres pequenos agentes de planificacion para tareas domesticas entrenados sobre ALFRED/ALFWorld, pero no se detallan los otros dos ni sus caracteristicas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA | 8B (base) + LoRA r=16 | no disponible | llama3.1 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre una porcion pequena de ALFRED para un entorno domestico simulado; no esta pensado para robots reales ni para otros dominios tal cual.
- Solo se vieron entradas en ingles durante el entrenamiento (la instruccion esta en chino); no generaliza a otros idiomas de entrada.
- El prompt debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios; el prompt termina en 7 espacios). Cualquier desviacion puede degradar el rendimiento.
- Riesgo de alucinacion: aunque el modelo esta restringido a 8 clases, el 0,3% y 0,1% de respuestas fuera de clase en valid_unseen y valid_seen indica que puede emitir etiquetas invalidas.
- La evaluacion del modelo base con 0,0% de precision esta sesgada por el formato de respuesta, por lo que la comparacion base vs LoRA debe interpretarse con cautela.
- Restricciones de licencia: uso sujeto a la Llama 3.1 Community License y a la Llama 3.1 Acceptable Use Policy; revisar ambas antes de uso comercial.
- No es un modelo de proposito general: no debe usarse para generacion de texto libre, codigo, matematicas ni conversacion abierta.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/yu-ken0207/output_high_descs_with_actions
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/LlamaLoRAFinetuner
- Detalles de evaluacion: https://github.com/yu-ken0207/LlamaLoRAFinetuner#evaluation-before-and-after-fine-tuning
- Licencia Llama 3.1: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA/blob/main/LICENSE
- Politica de uso aceptable: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA/blob/main/USE_POLICY.md
