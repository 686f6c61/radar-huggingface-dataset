# tahadhiab/llama-3.2-3b-sft-function-calling-qlora

## Resumen

`tahadhiab/llama-3.2-3b-sft-function-calling-qlora` es un adaptador QLoRA (r=16, alpha=32) entrenado mediante SFT sobre el modelo base `unsloth/Llama-3.2-3B-bnb-4bit`, que a su vez deriva de Llama 3.2 3B de Meta. Lo ha desarrollado el usuario de Hugging Face `tahadhiab` como proyecto de capstone, y su objetivo es especializar un modelo de 3.000 millones de parametros en la generacion de llamadas a funciones en JSON de un solo turno, un formato que el modelo base no domina de forma fiable.

El problema que aborda es concreto: los modelos base pequenos producen JSON invalido, eligen mal el nombre de la funcion o generan argumentos incorrectos cuando se les pide invocar herramientas. El adaptador se entrena con `completion-only loss masking` sobre el dataset `glaiveai/glaive-function-calling-v2` (3.000 ejemplos de entrenamiento, 300 de validacion y 300 de test) y consigue, segun los datos de la model card, un 100 % de JSON valido y un 97 % de coincidencia exacta de argumentos en el conjunto de test retenido.

Es relevante ahora porque demuestra que con un solo GPU consumer-profesional (NVIDIA Tesla T4 de 14,5 GiB) y menos de 25 minutos de entrenamiento se puede convertir un modelo de 3B en un invocador de funciones fiable para pipelines de agentes ligeros, con un consumo de VRAM pico inferior a 9 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador QLoRA (PEFT) |
| Parametros totales | 3.000 millones (modelo base); adaptador LoRA de rango 16 sobre el base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Llama 3.2 3B) |
| Tipos de cuantizacion | 4-bit NF4 con double quantization (base cargado con BitsAndBytes); adaptador en precision de entrenamiento |
| Idiomas soportados | ingles (`language: en` en la model card) |
| Licencia | Llama 3.2 Community License (pesos y adaptador); codigo de entrenamiento bajo Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamano del repo 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 acoplado a `unsloth/Llama-3.2-3B-bnb-4bit` (commit `cd129a0e0b128fe4fb01e1bdca5e9af6a0c9a5d6`), un checkpoint de Llama 3.2 3B cuantizado a 4 bits en formato NF4. El entrenamiento se realizo con QLoRA sobre una unica NVIDIA Tesla T4 de 14,562 GiB de VRAM con semilla 42, utilizando las librerias Unsloth y TRL. Se aplico `completion-only loss masking`, es decir, la perdida solo se calcula sobre la parte de completion (la llamada a funcion), no sobre el prompt con el esquema de herramientas.

El dataset es `glaiveai/glaive-function-calling-v2` (commit `e7f4b6456019f5d8bcb991ef0dd67d8ff23221ac`), dividido en 3.000 ejemplos de entrenamiento, 300 de validacion y 300 de test, con huellas SHA-256 disjuntas y 0 solapamiento de prompts. El formato de prompt es personalizado y no usa los tokens nativos de tool calling de Llama 3 Instruct: emplea secciones `### Tools:`, `### User:` y `### Function Call:` seguidas de un JSON con `name` y `arguments` y el token de fin `<|end_of_text|>` (ID 128001). Se realizo una ablacion controlada comparando r=8/alpha=16 (10,280 GiB de VRAM pico, 20,50 min) frente a r=16/alpha=32 (8,767 GiB, 24,27 min), seleccionando esta ultima por su mejor coincidencia de argumentos en validacion (292/300 frente a 291/300).

## Capacidades

- Generacion de llamadas a funciones en JSON estructurado de un solo turno, con nombre de funcion y argumentos.
- Salida controlada con parada limpia en EOS (100 % en el conjunto de test segun la model card).
- Razonamiento basico y generacion de texto en ingles heredados del modelo base Llama 3.2 3B.
- No se documenta soporte de tool calling nativo multipaso ni de conversaciones multi-turno con herramientas: el entrenamiento se limita a llamadas de un solo turno.
- No se documenta vision, audio ni modo de razonamiento extendido.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Enrutamiento de consultas a APIs internas: el modelo recibe el esquema de las herramientas disponibles y la consulta del usuario, y devuelve el nombre de la funcion y los argumentos en JSON listo para ejecutar. Es adecuado porque el entrenamiento prioriza precisamente la validez del JSON y la exactitud de argumentos.
- Extraccion estructurada de parametros: convertir peticiones en lenguaje natural en objetos JSON con campos tipados para alimentar formularios, colas de tareas o bases de datos.
- Agentes ligeros de un solo paso: como componente de decision en pipelines donde cada turno del usuario requiere seleccionar una herramienta y sus parametros, sin necesidad de razonamiento multi-turno.
- Prototipado rapido de asistentes con herramientas: al requerir menos de 9 GiB de VRAM pico, se puede desplegar en una T4 o en una GPU consumer para validar flujos de function calling antes de escalar a modelos mayores.
- Clasificacion y despacho en backend: dada una consulta, decidir que microservicio invocar y con que payload, reduciendo logica condicional manual.
- Evaluacion comparativa de tecnicas de fine-tuning: sirve como referencia reproducible (semilla 42, splits documentados, ablacion r=8 vs r=16) para medir el impacto de QLoRA en tareas de function calling.
- Generacion de borradores de llamadas para revision humana: en flujos donde un operador revisa la llamada propuesta antes de ejecutarla, el modelo aporta un JSON valido en el 100 % de los casos de test.

## Benchmarks y rendimiento

Resultados del conjunto de test retenido (n=300, decodificacion greedy determinista, `do_sample=False`, `max_new_tokens=256`, `eos_token_id=128001`):

| Metrica | Antes de SFT (modelo base) | Despues de SFT (r=16, alpha=32) | Cambio |
|---|---:|---:|---:|
| JSON valido | 246/300 (82,0 %) | 300/300 (100,0 %) | +18,0 % |
| Precision del nombre de funcion | 169/300 (56,3 %) | 300/300 (100,0 %) | +43,7 % |
| Coincidencia exacta de argumentos | 0/300 (0,0 %) | 291/300 (97,0 %) | +97,0 % |
| Parada limpia en EOS | 209/300 (69,7 %) | 300/300 (100,0 %) | +30,3 % |

Ablacion controlada en validacion (n=300):

| Ejecucion | Variable cambiada | VRAM pico | Tiempo de entrenamiento | JSON valido | Nombre de funcion | Coincidencia de argumentos |
|---|---|---:|---:|---:|---:|---:|
| Run 1 (r=8) | r=8, alpha=16 | 10,280 GiB | 20,50 min (1.229,9 s) | 300/300 (100,0 %) | 300/300 (100,0 %) | 291/300 (97,0 %) |
| Run 2 (r=16, seleccionada) | r=16, alpha=32 | 8,767 GiB | 24,27 min (1.456,2 s) | 300/300 (100,0 %) | 300/300 (100,0 %) | 292/300 (97,3 %) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el modelo base se carga en 4 bits NF4 con double quantization y adaptador PEFT; el entrenamiento consumio 8,767 GiB pico en una Tesla T4 de 14,562 GiB, por lo que la inferencia en 4 bits cabe holgadamente en GPU de 8-12 GiB.
- GPU recomendadas: NVIDIA Tesla T4 (14,5 GiB) para entrenamiento e inferencia; cualquier GPU con 8 GiB o mas para inferencia en 4 bits.
- Cabe en GPU consumer: si, en tarjetas de 8 GiB o superiores con soporte de BitsAndBytes 4-bit.
- Opciones de despliegue: Transformers + PEFT + BitsAndBytes (procedimiento documentado en la model card con `PeftModel.from_pretrained`); no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al ser un adaptador PEFT no se puede usar directamente en llama.cpp sin fusion y conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Librerias: `transformers`, `peft`, `bitsandbytes`, `torch`; el adaptador se entrena con `unsloth` y `trl`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahadhiab/llama-3.2-3b-sft-function-calling-qlora | 3B base + LoRA r=16 | no disponible (heredado del base) | SFT de un turno con formato JSON personalizado | Llama 3.2 Community License | Hugging Face, 0 descargas, 4 likes |
| unsloth/Llama-3.2-3B-bnb-4bit (modelo base) | 3B | no disponible | Sin entrenamiento especifico; 56,3 % de precision de nombre y 0 % de argumentos exactos en test | Llama 3.2 Community License | Hugging Face |
| Llama 3.2 3B Instruct de Meta | 3B | no disponible | Tool calling nativo con tokens de instruccion | Llama 3.2 Community License | Hugging Face / Meta |

La comparativa directa de rendimiento frente a instructivos de 3B con tool calling nativo no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Formato no estandar: el adaptador usa un formato de prompt personalizado (`### Tools:`, `### User:`, `### Function Call:`) y no los tokens nativos de tool calling de Llama 3 Instruct; integrarlo en frameworks que esperan el formato oficial requiere adaptar la plantilla.
- Un solo turno: el entrenamiento se limita a function calling de un turno; no hay garantias de coherencia en conversaciones multi-turno ni en encadenamiento de varias llamadas.
- Idioma: solo ingles documentado; el rendimiento en castellano u otros idiomas no esta verificado.
- Alucinacion: aunque el JSON valido alcanza el 100 % en test, un 3 % de los casos no reproduce exactamente los argumentos; el modelo puede inventar nombres de funcion o argumentos fuera de esquema en entradas fuera de distribucion.
- Sesgos: no se documenta analisis de sesgos; el dataset Glaive puede arrastrar sesgos de su composicion.
- Licencia: los pesos y el adaptador estan sujetos a la Llama 3.2 Community License, con sus restricciones de uso comercial y de redistribucion aplicables a modelos derivados de Llama.
- Madurez: 0 descargas y 4 likes en Hugging Face; es un proyecto de capstone sin validacion comunitaria ni mantenimiento garantizado.
- Cuantizacion: el adaptador se ha entrenado sobre un base en 4 bits NF4; la inferencia en otras precisiones (fp16/bf16) o la fusion del adaptador sobre el modelo completo no estan documentadas.
- Sin benchmarks estandar: no hay resultados de MMLU, HumanEval o GSM8K publicados que permitan situar el modelo en el panorama general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/llama-3.2-3b-sft-function-calling-qlora
- Repositorio GitHub: https://github.com/tahadeab-ai/sft-function-calling-capstone
- Notebook en Kaggle (v5): https://www.kaggle.com/code/tahadhiab/sft-function-calling-capstone
- Dataset: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-bnb-4bit
