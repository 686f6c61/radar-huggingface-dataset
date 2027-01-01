# tahadhiab/llama-3.2-3b-sft-function-calling-qlora

## Resumen

`tahadhiab/llama-3.2-3b-sft-function-calling-qlora` es un adaptador QLoRA publicado en Hugging Face que especializa el modelo base `unsloth/Llama-3.2-3B-bnb-4bit` (derivado de Llama 3.2 3B de Meta) en la generacion de llamadas a funciones en formato JSON de un solo turno. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab como proyecto final ("capstone") de SFT, y se distribuye como adaptador PEFT (0,1 GB) que debe cargarse sobre el modelo base cuantizado en 4 bits.

El problema que resuelve es concreto: convertir consultas de usuario y un esquema de herramientas en una llamada a funcion bien formada, con nombre correcto y argumentos exactos. Segun los resultados del propio autor sobre 300 ejemplos de test, el adaptador eleva la tasa de JSON valido del 82,0 % al 100,0 %, la precision del nombre de funcion del 56,3 % al 100,0 % y el acierto exacto de argumentos del 0,0 % al 97,0 %.

Es relevante ahora por su perfil de coste: el entrenamiento completo se hizo en una unica NVIDIA Tesla T4 de 14,562 GiB de VRAM con QLoRA (`r=16, alpha=32`), lo que demuestra que el ajuste de tool use en modelos de 3B es viable en hardware de gama media. No obstante, el adaptador usa una plantilla propia distinta de los tokens nativos de tool calling de Llama 3 Instruct, por lo que su integracion exige respetar ese formato exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B) con adaptador LoRA sobre atencion y proyecciones; el modelo base se carga en 4 bits NF4 |
| Parametros totales | 3B en el modelo base; el adaptador LoRA con `r=16, alpha=32` no desglosa su numero de parametros en la informacion disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base Llama 3.2 3B (el autor no la documenta) |
| Tipos de cuantizacion | Base en 4 bits NF4 con doble cuantizacion (`bnb_4bit_quant_type="nf4"`, `bnb_4bit_use_double_quant=True`, calculo en float16); adaptador en safetensors sin cuantizar |
| Idiomas soportados | Ingles (etiqueta `language: en` declarada); el resto no disponible |
| Licencia | Llama 3.2 Community License para pesos y adaptadores; codigo de entrenamiento y evaluacion bajo Apache-2.0 |
| Formato de pesos | Adaptador PEFT en `safetensors`; requiere el base `unsloth/Llama-3.2-3B-bnb-4bit` para inferencia |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.2 3B, un transformer decoder-only de Meta con 3.000 millones de parametros. El ajuste es QLoRA con rango `r=16` y `alpha=32`, sobre el checkpoint base `unsloth/Llama-3.2-3B-bnb-4bit` (revision `cd129a0e0b128fe4fb01e1bdca5e9af6a0c9a5d6`), con el modelo congelado en 4 bits NF4 y calculo en float16. Se uso mascara de perdida solo sobre la completacion (completion-only loss masking), es decir, los tokens de la plantilla de entrada no contribuyen a la funcion de perdida, de modo que el modelo aprende unicamente a emitir la llamada a funcion.

Los datos proceden de `glaiveai/glaive-function-calling-v2` (revision `e7f4b6456019f5d8bcb991ef0dd67d8ff23221ac`), dividido con `seed=42` en 3.000 ejemplos de entrenamiento, 300 de validacion y 300 de test, con huellas SHA-256 disjuntas y cero solapamiento de prompts. El formato es una plantilla propia para modelo base, no los tokens nativos de tool calling de Llama 3 Instruct:

- Bloque `### Tools:` con el esquema de herramientas en JSON.
- Bloque `### User:` con la consulta.
- Bloque `### Function Call:` con `{"name": "<func_name>", "arguments": {...}}` seguido de `<|end_of_text|>`.

Se realizo una ablacion controlada sobre el conjunto de validacion comparando `r=8, alpha=16` (20,50 min, 10,280 GiB de pico) frente a `r=16, alpha=32` (24,27 min, 8,767 GiB de pico). El run con `r=16` se selecciono por obtener 292/300 de acierto exacto de argumentos frente a 291/300 con `r=8`. No se documenta uso de RLHF ni DPO; el entrenamiento es SFT puro.

## Capacidades

- Generacion de llamadas a funciones en JSON de un solo turno: identifica la funcion adecuada y extrae los argumentos del texto del usuario segun el esquema proporcionado.
- Salida estructurada coherente: el autor reporta 100,0 % de JSON valido y 100,0 % de parada limpia con EOS en el conjunto de test (300/300).
- Adherencia al esquema de herramientas: el esquema se pasa en texto dentro del bloque `### Tools:`, por lo que el modelo discrimina entre funciones definidas dinamicamente.
- Generacion de texto en ingles: al ser un ajuste sobre Llama 3.2 3B, conserva la capacidad generativa general del base, aunque el adaptador esta optimizado para la tarea de function calling.
- Razonamiento y codigo: no evaluados de forma especifica en la informacion disponible.
- Multilingue: no disponible; la model card declara unicamente ingles.
- Sin modo de pensamiento ni capacidades de vision, audio o agentes multi-paso documentadas. El adaptador esta explicitamente orientado a un solo turno.

## Casos de uso

- Enrutado de intenciones en asistentes conversacionales: el modelo recibe el esquema de las funciones disponibles (por ejemplo, `crear_ticket`, `consultar_pedido`, `enviar_email`) y devuelve la llamada con nombre y argumentos, lo que permite despachar la peticion a un backend sin parseo heuristico.
- Extraccion de entidades estructuradas: convertir texto libre en JSON con campos tipados, aprovechando el 97,0 % de acierto exacto de argumentos en el test del autor; adecuado para formularios, altas de clientes o registro de incidencias.
- Automatizacion de integraciones con APIs internas: definiendo cada endpoint como una funcion del esquema, el modelo actua como capa de traduccion de lenguaje natural a llamadas, ejecutables despues por un orquestador.
- Prototipado en hardware modesto: al caber con el base en 4 bits en una Tesla T4 de 14,562 GiB o en GPUs consumer de 8-12 GB, es util para validar pipelines de tool calling antes de escalar a modelos mayores.
- Clasificacion y seleccion de herramientas en pipelines RAG con acciones: dado un catalogo de herramientas, el modelo elige cual invocar y con que parametros, reduciendo la logica de seleccion manual.
- Evaluacion comparativa de tecnicas QLoRA: el proyecto incluye splits disjuntos y una ablacion reproducible (`r=8` frente a `r=16`), por lo que sirve como referencia metodologica para experimentos de SFT con mascara de completacion.
- Generacion de fixtures de prueba: producir llamadas a funciones sinteticas y validas en JSON para tests de integracion de sistemas que consumen tool calling.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test retenido (n=300), decodificacion greedy (`do_sample=False`, `max_new_tokens=256`, `eos_token_id=128001`):

| Metrica | Base sin SFT | Tras SFT (r=16, alpha=32) | Variacion |
|---|---:|---:|---:|
| JSON valido | 246/300 (82,0 %) | 300/300 (100,0 %) | +18,0 % |
| Precision del nombre de funcion | 169/300 (56,3 %) | 300/300 (100,0 %) | +43,7 % |
| Acierto exacto de argumentos | 0/300 (0,0 %) | 291/300 (97,0 %) | +97,0 % |
| Parada limpia con EOS | 209/300 (69,7 %) | 300/300 (100,0 %) | +30,3 % |

Ablacion controlada sobre validacion (n=300):

| Run | Configuracion | VRAM pico | Tiempo de entrenamiento | JSON valido | Nombre de funcion | Argumentos |
|---|---|---:|---:|---:|---:|---:|
| Run 1 | `r=8, alpha=16` | 10,280 GiB | 20,50 min (1.229,9 s) | 300/300 (100,0 %) | 300/300 (100,0 %) | 291/300 (97,0 %) |
| Run 2 (seleccionado) | `r=16, alpha=32` | 8,767 GiB | 24,27 min (1.456,2 s) | 300/300 (100,0 %) | 300/300 (100,0 %) | 292/300 (97,3 %) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM en inferencia: el adaptador ocupa 0,1 GB en disco; el consumo real lo determina el base `unsloth/Llama-3.2-3B-bnb-4bit` en 4 bits NF4. El autor documenta 8,767 GiB de pico durante el entrenamiento con `r=16`, por lo que la inferencia en 4 bits debe quedar por debajo de esa cifra, aunque no se publica una medicion especifica de inferencia.
- GPU recomendadas: el entrenamiento se completo en una unica NVIDIA Tesla T4 de 14,562 GiB. Para inferencia son adecuadas tarjetas con 8 GB o mas (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) con el base en 4 bits.
- Cabe en GPU consumer: si, siempre que se use el base cuantizado en 4 bits NF4; en precision completa (fp16) un modelo de 3B ronda los 6 GB de pesos mas overhead de KV cache, lo que exige al menos 8-10 GB.
- Opciones de despliegue: la model card proporciona un snippet con `transformers` (`AutoModelForCausalLM`), `BitsAndBytesConfig` (4 bits NF4, doble cuantizacion, computo float16) y `PeftModel.from_pretrained`. No se documentan instrucciones para vLLM, TGI, llama.cpp ni Ollama; la plantilla personalizada (`### Tools:`, `### User:`, `### Function Call:`) obliga a configurarla explicitamente en cualquier servidor compatible.
- Latencia y throughput: no disponibles. La model card solo reporta los tiempos de entrenamiento (20,50 y 24,27 minutos sobre las 3.000 muestras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahadhiab/llama-3.2-3b-sft-function-calling-qlora | 3B (base) + adaptador LoRA `r=16` | No disponible | Plantilla propia de un solo turno; 100 % JSON valido en su test | Llama 3.2 Community License | Hugging Face, adaptador PEFT (84 descargas, 4 likes) |
| Llama 3.2 3B Instruct (Meta) | 3B | 128k tokens, segun la documentacion estandar del modelo base | Tokens nativos de tool calling del chat template de Llama 3.1/3.2 | Llama 3.2 Community License | Hugging Face, pesos completos y cuantizaciones GGUF |
| unsloth/Llama-3.2-3B-bnb-4bit | 3B | No disponible en la informacion proporcionada | Sin ajuste especifico de tool calling (es el base) | Llama 3.2 Community License | Hugging Face, pesos pre-cuantizados en 4 bits |

La comparacion cuantitativa con otros adaptadores de function calling no esta disponible en la informacion proporcionada. La diferencia funcional clave frente a Llama 3.2 3B Instruct es el uso de una plantilla propia en lugar de los tokens nativos de tool calling, lo que facilita el control del formato pero rompe la compatibilidad directa con el chat template estandar.

## Limitaciones y advertencias

- Alcance de un solo turno: el adaptador esta entrenado para una llamada a funcion por peticion; no cubre conversaciones multi-turno, encadenamiento de varias llamadas ni razonamiento agentico.
- Plantilla no estandar: usa `### Tools:`, `### User:` y `### Function Call:` en lugar de los tokens nativos de Llama 3 Instruct. Usar el chat template estandar degradara la calidad de salida.
- Unicidad de idioma: los datos de entrenamiento (`glaiveai/glaive-function-calling-v2`) y la declaracion de idioma son en ingles; el rendimiento en castellano no esta evaluado y previsiblemente sera inferior.
- Acierto de argumentos no perfecto: 291/300 (97,0 %) en test y 292/300 (97,3 %) en validacion. En produccion debe validarse el JSON contra el esquema antes de ejecutar cualquier accion.
- Riesgo de alucinacion de nombres de funcion: aunque en los 300 ejemplos de test el nombre fue siempre correcto, el conjunto es reducido y proviene de una unica distribucion; con esquemas nuevos o consultas fuera de dominio el riesgo aumenta.
- Licencia heredada: los pesos y el adaptador estan sujetos a la Llama 3.2 Community License, no a Apache-2.0 (que solo cubre el codigo). Su uso comercial requiere cumplir los terminos de Meta, incluida la atribucion.
- Datos de benchmarks generales ausentes: no hay evaluacion de MMLU, HumanEval o GSM8K, por lo que no debe asumirse que el ajuste preserve intactas las capacidades generales del modelo base.
- Longitud de contexto no documentada: el autor no especifica la ventana efectiva usada en entrenamiento ni si se trunco el esquema de herramientas, lo que supone un riesgo con esquemas largos.
- Repositorio pequeno y de uso limitado (84 descargas): no hay evidencia de validacion independiente por terceros ni cuantizaciones GGUF publicadas para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahadhiab/llama-3.2-3b-sft-function-calling-qlora
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-bnb-4bit
- Dataset: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2
- Repositorio GitHub del proyecto: https://github.com/tahadeab-ai/sft-function-calling-capstone
- Notebook de Kaggle ejecutado (v5): https://www.kaggle.com/code/tahadhiab/sft-function-calling-capstone
- Registro OTA ModelOps: https://github.com/tahadeab-ai/edge-modelops-registry
- Perfil GitHub del autor: https://github.com/tahadeab-ai
- Perfil LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
