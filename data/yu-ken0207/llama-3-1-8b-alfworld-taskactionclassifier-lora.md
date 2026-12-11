# yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA

## Resumen

El modelo `yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA` es un adaptador LoRA desarrollado por el usuario yu-ken0207 sobre la base de `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`. Su funcion es actuar como clasificador de acciones dentro del entorno simulado ALFWorld/ALFRED: recibe la descripcion de un paso de alto nivel (high-level description) y devuelve una de las ocho clases de accion que define ALFRED (`GotoLocation`, `PickupObject`, `PutObject`, `ToggleObject`, `HeatObject`, `CleanObject`, `CoolObject`, `SliceObject`). Forma parte de un conjunto de tres agentes de planificacion para tareas domesticas robotizadas.

El modelo no pretende ser un asistente general, sino un componente especializado dentro de una arquitectura de agente mayor: dado un paso descrito en lenguaje natural, decide la clase de accion a ejecutar. El adaptador se entrena sobre el split `train` de ALFRED y se evalua sobre `valid_seen` y `valid_unseen`, alcanzando precisiones del 97,1% y 95,8% respectivamente, muy superiores al modelo base sin adaptador (0,0% de acierto con el prompt de entrenamiento) y ligeramente por encima de una version del base con prompting few-shot (93,8% y 94,2%).

El interes actual del modelo radica en que demuestra como un adaptador LoRA pequeno (r=16, ~800 ejemplos vistos en entrenamiento) puede convertir un LLM generalista de 8B en un clasificador de acciones fiable para planificacion robotica, con una mejora sustancial sobre el base y una latencia y coste de despliegue muy reducidos. El contexto es el de Llama 3.1 (128k tokens), aunque el uso practico del adaptador se limita a prompts cortos y a la tarea concreta de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (PEFT) |
| Parametros totales | 8B en el modelo base; el adaptador LoRA es de rango 16 sobre proyecciones q/k/v/o (numero exacto de parametros del adaptador no disponible) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128k tokens en el base Llama 3.1 (no especificado en la model card del adaptador; uso practico limitado a prompts cortos) |
| Tipos de cuantizacion | Base cargado en 4-bit (bnb-4bit) segun el modelo base `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`; el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh (entradas de entrenamiento solo en ingles; la instruccion del prompt esta en chino) |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base en formato bnb-4bit |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, una version cuantizada en 4-bit del Llama 3.1 8B Instruct de Meta. El entrenamiento utiliza LoRA con rango 16, alpha 16, dropout 0, aplicado unicamente a las proyecciones q/k/v/o. Se realizan 100 pasos con batch size 2 y acumulacion de gradiente 4 (aproximadamente 800 ejemplos vistos), learning rate 2e-4, optimizador AdamW de 8 bits y semilla 3407. El entrenamiento se llevo a cabo en enero de 2025 con Unsloth 2024.12, transformers 4.47.1 y torch 2.5.1.

Los datos provienen del dataset `yu-ken0207/output_high_descs_with_actions` (137.399 ejemplos), extraido del split `json_2.1.1/train` de ALFRED (licencia MIT). Cada ejemplo empareja una descripcion de alto nivel de un paso con su clase de accion. No se menciona uso de RLHF ni DPO; el ajuste es supervisado sobre la tarea de clasificacion. El prompt de inferencia debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios y prompt que termina con 7 espacios), lo que constituye una restriccion tecnica relevante para el despliegue.

## Capacidades

- Clasificacion de acciones de ALFRED: dado un paso en lenguaje natural, devuelve una de las ocho clases (`GotoLocation`, `PickupObject`, `PutObject`, `ToggleObject`, `HeatObject`, `CleanObject`, `CoolObject`, `SliceObject`).
- Generacion de texto condicionada (pipeline `text-generation`), orientada a una respuesta corta y determinista.
- Uso con decodificacion greedy (`do_sample=False`) para maximizar la consistencia de la clasificacion.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; el adaptador es un componente de un agente mayor de planificacion.
- Capacidades multilingues: entradas en ingles (unico idioma visto en entrenamiento); la instruccion del prompt esta en chino.
- Capacidades especiales: ninguna adicional (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Clasificacion de pasos en un planificador de robot domestico: el adaptador recibe la descripcion de alto nivel de un paso y devuelve la clase de accion, que el planificador traduce despues a una primitiva ejecutable en el simulador ALFWorld.
- Evaluacion de pipelines de planificacion en ALFRED/ALFWorld: sirve como componente de referencia para medir la precision de clasificacion de acciones frente al modelo base o a variantes con prompting few-shot.
- Generacion de etiquetas de accion para nuevos datos: dado un conjunto de descripciones de pasos, el adaptador puede anotar automaticamente la clase de accion correspondiente, util para ampliar datasets de planificacion.
- Prototipado rapido de agentes de hogar: al ser un adaptador pequeno sobre un base 4-bit, permite montar un agente de planificacion completo con coste de inferencia bajo en una sola GPU.
- Investigacion en adaptacion LoRA para tareas de clasificacion: el modelo documenta un caso reproducible (codigo en `llama-lora-finetuner`) de como un adaptador de rango 16 mejora drasticamente el rendimiento del base en una tarea cerrada.
- Filtrado y validacion de instrucciones en entornos simulados: puede usarse para verificar que una descripcion de paso corresponde a una accion valida antes de ejecutarla en el simulador.
- Docencia y experimentacion con PEFT: por su tamano (0,1 GB de repo) y su receta de entrenamiento documentada, es adecuado como ejemplo practico de fine-tuning con LoRA sobre Llama 3.1.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificacion greedy, tres configuraciones del mismo Llama 3.1 8B Instruct 4-bit):

| Split | Metrica | Base, prompt de entrenamiento | Base, prompted (few-shot) | Con LoRA |
|---|---|---:|---:|---:|
| valid_unseen (n = 5068) | Accuracy | 0,0% | 94,2% | **95,8%** |
| valid_unseen | Respuesta fuera de las 8 clases | 100,0% | 0,4% | **0,3%** |
| valid_seen (n = 5570) | Accuracy | 0,0% | 93,8% | **97,1%** |
| valid_seen | Respuesta fuera de las 8 clases | 100,0% | 0,3% | **0,1%** |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base se carga en 4-bit (bnb-4bit), por lo que se estima un consumo de aproximadamente 5-6 GB de VRAM para los pesos, mas overhead de activaciones y contexto. El adaptador LoRA anade un consumo marginal.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para el base 4-bit; A100, H100 o RTX 4090 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070 en adelante), al usar el base cuantizado en 4-bit.
- Opciones de despliegue: transformers + peft (receta oficial de la model card), vLLM con soporte de adaptadores LoRA, TGI con adaptadores, o llama.cpp/Ollama si se convierte el adaptador a GGUF (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA) | 8B base + LoRA r=16 | 128k (base) | Clasificacion de 8 acciones ALFRED | Llama 3.1 Community | Hugging Face (27 descargas) |
| Llama 3.1 8B Instruct (base, few-shot) | 8B | 128k | Clasificacion via prompting | Llama 3.1 Community | Hugging Face |
| Llama 3.1 8B Instruct (base, prompt de entrenamiento) | 8B | 128k | Clasificacion sin formato de respuesta | Llama 3.1 Community | Hugging Face |

No se dispone de datos de otros adaptadores comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado sobre una porcion pequena de ALFRED para un entorno domestico simulado; no esta pensado para robots reales ni para otros dominios tal cual.
- Solo se vieron entradas en ingles durante el entrenamiento (la instruccion del prompt esta en chino); el rendimiento en otros idiomas no esta validado.
- El prompt de inferencia debe coincidir caracter por caracter con la plantilla de entrenamiento (indentacion de 8 espacios, prompt que termina con 7 espacios); cualquier desviacion puede degradar la clasificacion.
- Riesgo de alucinacion: aunque el modelo esta disenado para devolver una de las 8 clases, en `valid_unseen` un 0,3% de las respuestas quedan fuera de las clases validas; en produccion conviene validar la salida contra el conjunto de clases permitidas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restricciones de licencia: uso sujeto a la Llama 3.1 Community License y a la Llama 3.1 Acceptable Use Policy; revisar las condiciones para uso comercial.
- El adaptador tiene muy pocas descargas (27) y ningun like, lo que sugiere poca validacion por parte de la comunidad; conviene reproducir la evaluacion antes de usarlo en produccion.
- Al ser un adaptador PEFT, requiere cargar el modelo base `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, lo que anade dependencia de Unsloth y de bitsandbytes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Dataset de entrenamiento: https://huggingface.co/datasets/yu-ken0207/output_high_descs_with_actions
- Codigo de entrenamiento y evaluacion: https://github.com/yu-ken0207/llama-lora-finetuner
- Resultados detallados: https://github.com/yu-ken0207/llama-lora-finetuner#scores-per-step-for-the-first-three-agents
- Licencia Llama 3.1: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA/blob/main/LICENSE
- Acceptable Use Policy: https://huggingface.co/yu-ken0207/Llama-3.1-8B-ALFWorld-TaskActionClassifier-LoRA/blob/main/USE_POLICY.md
