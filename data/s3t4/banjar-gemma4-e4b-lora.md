# s3t4/banjar-gemma4-e4b-lora

## Resumen

Banjar-LLM Gemma 4 E4B es un adaptador QLoRA de 4 bits entrenado por el usuario s3t4 sobre el modelo base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`, que a su vez deriva de `google/gemma-4-E4B-it`. Su proposito es la traduccion automatica bidireccional entre banjar (`bjn`) e indonesio (`id`), la consulta lexica bidireccional y la explicacion de refranes banjareses. Se distribuye como adaptador PEFT (pesos LoRA) y no como modelo completo, por lo que requiere cargar el modelo base cuantizado para su uso.

El modelo aborda un problema de bajos recursos: el banjar es una lengua austronesia hablada en Kalimantan del Sur (Indonesia) con escasez de recursos paralelos de calidad. El autor entrena sobre 20.634 registros de instrucciones y evalua con decodificacion greedy determinista sobre particiones estrictamente reservadas, reportando mejoras sustanciales frente a una linea base de copia de la fuente (por ejemplo, BLEU 56,79 en `bjn → id` sobre NusaX frente a 12,33 de la linea base).

La relevancia actual reside en que demuestra que un adaptador ligero (r=16, repo de 0,2 GB) sobre un modelo Gemma 4 de clase E4B puede obtener resultados utiles en traduccion de lenguas de bajos recursos, con un dataset abierto parcial publicado en Creative Commons y una comparativa directa con un adaptador hermano sobre Qwen 3.5-4B entrenado con las mismas particiones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA de 4 bits) sobre transformer Gemma 4 E4B; PEFT |
| Parametros totales | No disponible (adaptador LoRA con r=16, lora_alpha=16; el modelo base Gemma 4 E4B no publica recuento en la informacion disponible) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el ejemplo de quickstart usa `max_seq_length=1024`) |
| Tipos de cuantizacion | Entrenamiento en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors; cuantizaciones adicionales del adaptador no disponibles |
| Idiomas soportados | Banjar (`bjn`) e indonesio (`id`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base en formato compatible con Unsloth/Transformers |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 (`lora_alpha=16`, `lora_dropout=0`) entrenado con QLoRA de 4 bits sobre `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit`. Se emplea `train_on_responses_only`, de modo que la perdida se calcula unicamente sobre las respuestas del asistente y no sobre el prompt. El entrenamiento se realizo con las librerias Unsloth, TRL y Transformers, y el adaptador se publica como artefacto PEFT.

El conjunto de entrenamiento consta de 20.634 registros de instrucciones (`sft_train`) y 877 de validacion (`sft_valid`). El subconjunto abierto en Creative Commons (13.545 de entrenamiento, 513 de validacion y 1.350 de test) procede de Mendeley Banjarese Hulu, NusaX-MT, Banjarese Wikiquote y Tatoeba, y se publica en `s3t4/banjar-indonesian-sft`; los textos lexicos y literarios de terceros se excluyen de la redistribucion por derechos de autor. El modelo usa la plantilla de chat `gemma-4` con `enable_thinking=False`, es decir, sin modo de razonamiento explicito.

## Capacidades

- Traduccion automatica bidireccional banjar ↔ indonesio mediante instrucciones en plantilla fija.
- Consulta lexica bidireccional: significado de palabras banjaresas en indonesio y equivalente banjar de palabras indonesias.
- Explicacion de refranes banjareses (`pepatah`).
- Generacion de texto conversacional en formato de chat (pipeline `text-generation`).
- Soporte de plantilla de chat `gemma-4` con control de modo thinking (desactivado en los ejemplos).
- Capacidades multilingues limitadas a los dos idiomas de entrenamiento (`bjn`, `id`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Traduccion banjar → indonesio en servicios publicos: el modelo traduce textos administrativos o informativos del banjar al indonesio con BLEU 56,79 y chrF++ 75,30 en NusaX, adecuado para digitalizar contenido local.
- Traduccion indonesio → banjar en medios locales: permite generar versiones en banjar de noticias o comunicados, con BLEU 42,88 y chrF++ 68,43 en NusaX.
- Diccionario y glosario interactivo: la consulta lexica bidireccional sirve para construir herramientas de consulta de vocabulario, aunque con exactitud limitada (17,6% exact match en `bjn → id`).
- Preservacion del patrimonio oral: la explicacion de refranes (chrF++ 39,79) apoya la documentacion y divulgacion de literatura tradicional banjaresa.
- Asistente educativo para aprendizaje de lengua: conversaciones multi-turno en banjar e indonesio para practicar traduccion y vocabulario.
- Investigacion en lenguas de bajos recursos: el adaptador y el dataset abierto permiten reproducir experimentos y comparar con el adaptador hermano sobre Qwen 3.5-4B.
- Prototipado rapido en local: al ser un adaptador de 0,2 GB sobre un base de 4 bits, se puede desplegar en entornos con recursos moderados para pruebas de traduccion.

## Benchmarks y rendimiento

Evaluacion con decodificacion greedy determinista (`do_sample=False`) sobre particiones reservadas sin solapamiento con entrenamiento.

Traduccion automatica (650 pares reservados):

| Subconjunto | Direccion | Linea base copia (BLEU / chrF++) | BLEU del modelo | chrF++ del modelo |
|---|---|---|---|---|
| Mendeley Banjarese Hulu (250 pares) | `bjn → id` | 2,26 / 23,74 | 28,91 | 52,26 |
| Mendeley Banjarese Hulu (250 pares) | `id → bjn` | 2,10 / 25,65 | 24,28 | 53,64 |
| NusaX test oficial (400 pares) | `id → bjn` | 12,33 / 44,50 | 42,88 | 68,43 |
| NusaX test oficial (400 pares) | `bjn → id` | 12,33 / 44,17 | 56,79 | 75,30 |

Lexico y refranes (reservado):

| Tarea | Tamano test | Metricas | Resultado |
|---|---|---|---|
| Diccionario banjar → indonesio (`leksikon`) | 267 entradas | Substring / Exact / Token-F1 | 18,7% / 17,6% / 0,219 |
| Diccionario indonesio → banjar (`leksikon_id2bjn`) | 267 entradas | Substring / Exact / Token-F1 | 17,6% / 16,1% / 0,164 |
| Refranes banjareses (`pepatah`) | 50 entradas | chrF++ | 39,79 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al cargar el base en 4 bits (`load_in_4bit=True`) el consumo es el del modelo Gemma 4 E4B cuantizado mas el adaptador (0,2 GB).
- GPU recomendadas: no disponibles en la informacion; el quickstart usa `cuda` sin especificar modelo de GPU.
- Compatibilidad con GPU de consumo: probable con el base en 4 bits, pero no confirmada en la informacion disponible.
- Opciones de despliegue: Unsloth (documentado en el quickstart), Transformers + PEFT y TRL; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Banjar-LLM Gemma 4 E4B (este) | Adaptador LoRA r=16 sobre Gemma 4 E4B | No disponible | QLoRA 4 bits | CC BY-SA 4.0 | Hugging Face (68 descargas) |
| `s3t4/banjar-qwen3.5-4b-lora` | Adaptador LoRA 16 bits sobre Qwen 3.5-4B | No disponible | LoRA 16 bits | No disponible | Hugging Face |
| Gemma 4 E4B base (`google/gemma-4-E4B-it`) | No disponible | No disponible | Modelo completo | No disponible | Hugging Face |

El adaptador hermano sobre Qwen 3.5-4B se entreno y evaluo sobre las mismas particiones, lo que permite una comparacion directa; sin embargo, los resultados numericos de ese adaptador no se incluyen en la informacion proporcionada.

## Limitaciones y advertencias

- El exact match en consulta lexica es bajo (17,6% y 16,1%), por lo que no es fiable como diccionario de precision.
- El rendimiento en traduccion cae en el subconjunto Mendeley (BLEU 24,28 en `id → bjn`) frente a NusaX, lo que sugiere sensibilidad al dominio y al registro.
- Riesgo de alucinacion en terminos, refranes y traducciones fuera del dominio de entrenamiento.
- Solo cubre banjar e indonesio; no se documenta comportamiento en otros idiomas.
- Licencia CC BY-SA 4.0: impone atribucion y compartir bajo la misma licencia, lo que condiciona el uso comercial y la distribucion de derivados.
- Parte del corpus de entrenamiento (textos lexicos y literarios de terceros) no se redistribuye, lo que limita la reproducibilidad completa.
- Es un adaptador, no un modelo autonomo: requiere el base `unsloth/gemma-4-E4B-it-unsloth-bnb-4bit` y su licencia correspondiente.
- El modo thinking esta desactivado en los ejemplos; no se documenta su comportamiento con thinking activado.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/s3t4/banjar-gemma4-e4b-lora
- Modelo base (Unsloth): https://huggingface.co/unsloth/gemma-4-E4B-it-unsloth-bnb-4bit
- Dataset: https://huggingface.co/datasets/s3t4/banjar-indonesian-sft
- Adaptador hermano Qwen 3.5-4B: https://huggingface.co/s3t4/banjar-qwen3.5-4b-lora
