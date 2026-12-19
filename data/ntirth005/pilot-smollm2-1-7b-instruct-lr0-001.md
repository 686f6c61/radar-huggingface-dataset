# ntirth005/pilot-smollm2-1.7b-instruct-lr0.001

## Resumen

`pilot-smollm2-1.7b-instruct-lr0.001` es un adaptador LoRA publicado por el usuario ntirth005 sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` de Hugging Face. Su proposito es la extraccion de entidades nombradas (NER) en hindi con salida en formato JSON, cubriendo las categorias PER (persona), ORG (organizacion) y LOC (localizacion). Se trata de un experimento piloto de ajuste fino supervisado, no de un modelo fundacional nuevo.

El adaptador se entreno con PEFT sobre el dataset procesado naamapadam-hi, concretamente sobre un subconjunto de 4997 filas, con rango LoRA r=16, alpha=32 y dropout 0.05 aplicado a todas las capas lineales. El modelo base SmolLM2-1.7B-Instruct es un transformer decoder-only de 1.7 mil millones de parametros con ventana de contexto de 8192 tokens, lo que permite procesar frases y parrafos largos en hindi sin truncamiento agresivo.

Su relevancia es limitada pero clara: sirve como referencia reproducible de un pipeline de NER en hindi con salida estructurada, entrenado en una unica Tesla T4 en unos 35 minutos. Los resultados de validacion (F1 global 0.541) indican que es un punto de partida experimental, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) con adaptador LoRA |
| Parametros totales | 1.7B (modelo base) + adaptador LoRA (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (heredada de SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en fp32; base en fp16 durante entrenamiento) |
| Idiomas soportados | hindi (hi) para la tarea NER; el modelo base soporta multiples idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de bajo rango (r=16, alpha=32, dropout=0.05) insertado en todas las capas lineales del transformer decoder-only SmolLM2-1.7B-Instruct. El entrenamiento se realizo sobre 4997 filas del dataset naamapadam-hi procesado, con tasa de aprendizaje 0.001, scheduler coseno, batch efectivo de 16 y 313 pasos, semilla 0. Se uso precision mixta fp16 con pesos LoRA en fp32 sobre una GPU Tesla T4, con un tiempo de entrenamiento de 35.2 minutos (39.1 minutos de GPU total).

El checkpoint se selecciono por perdida de validacion (mejor valor 0.0754) sin usar datos de test. La tarea aprendida es generar un objeto JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}` a partir de una frase en hindi. El prompt exacto esta definido en `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Extraccion de entidades nombradas en hindi en las categorias PER, ORG y LOC.
- Generacion de salida estructurada en JSON con el esquema `entities` (texto y tipo).
- Razonamiento y generacion de texto general heredados del modelo base SmolLM2-1.7B-Instruct.
- Soporte multilingue limitado al del modelo base; la tarea afinada es exclusivamente en hindi.
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Extraccion de nombres de personas, organizaciones y lugares en articulos de prensa en hindi: el adaptador recibe una frase y devuelve un JSON con las entidades detectadas, util para pipelines de indexacion y busqueda semantica.
- Enriquecimiento de bases de datos documentales: procesar lotes de textos en hindi y poblar campos estructurados de entidades para sistemas de gestion documental.
- Preprocesamiento para analitica de opinion: identificar marcas (ORG) y localizaciones (LOC) en resenas o redes sociales en hindi antes de agregar sentimiento por entidad.
- Prototipado rapido de sistemas NER para idiomas de bajos recursos: el adaptador sirve como linea base reproducible para comparar con modelos multilingues como XLM-R o mBERT.
- Filtrado de contenido en plataformas: detectar menciones a organizaciones o personas en textos hindi para moderacion o trazabilidad.
- Investigacion academica en NLP para hindi: punto de partida para estudiar el efecto de hiperparametros LoRA (lr, rango, alpha) en tareas de extraccion estructurada.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (300 frases etiquetadas por maquina, coincidencia exacta estricta, 1.3% de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0.544 | 0.563 | 0.554 |
| ORG | 0.429 | 0.453 | 0.441 |
| LOC | 0.665 | 0.614 | 0.638 |
| Global | 0.540 | 0.542 | 0.541 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3.5-4 GB en fp16 para el modelo base de 1.7B, mas el adaptador LoRA (pesos en fp32, unos pocos MB). En cuantizacion de 4 bits, alrededor de 1.2-1.5 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM en fp16; Tesla T4, RTX 3060, RTX 4060 o superiores son suficientes. El entrenamiento se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, en RTX 3060 (12 GB), RTX 4060 (8 GB), RTX 4090 (24 GB) y GPUs integradas con cuantizacion 4 bits.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF; vLLM y TGI para servir el modelo fusionado en produccion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-smollm2-1.7b-instruct-lr0.001 | 1.7B + LoRA | 8192 | NER hindi (JSON) | Apache 2.0 | Hugging Face (0 descargas) |
| SmolLM2-1.7B-Instruct (base) | 1.7B | 8192 | Generacion general | Apache 2.0 | Hugging Face |
| XLM-RoBERTa-base (NER multilingue) | 278M | 512 | NER multilingue | MIT | Hugging Face |
| mBERT (NER multilingue) | 178M | 512 | NER multilingue | Apache 2.0 | Hugging Face |

El adaptador se distingue por su salida JSON estructurada y su especializacion en hindi, pero su F1 global (0.541) es inferior al de modelos NER multilingues clasicos como XLM-R o mBERT, que suelen superar 0.85 en hindi con datasets comparables. Su ventaja es la simplicidad del pipeline y el bajo coste de entrenamiento.

## Limitaciones y advertencias

- F1 global de 0.541: precision y recall moderados, insuficiente para produccion sin revision humana.
- 1.3% de salidas con JSON invalido en validacion; requiere validacion y reintentos en pipelines automatizados.
- Entrenado sobre solo 4997 filas y 313 pasos: riesgo de sobreajuste y baja generalizacion a dominios distintos del dataset naamapadam-hi.
- Sesgos conocidos: no documentados en la informacion disponible; al estar entrenado con un dataset etiquetado por maquina, puede heredar sesgos de anotacion.
- Riesgo de alucinacion: el modelo base SmolLM2 puede generar entidades inexistentes; el adaptador no elimina ese riesgo.
- Limitacion de idioma: la tarea afinada es exclusivamente en hindi; el rendimiento en otros idiomas no esta garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset naamapadam-hi tienen sus propias condiciones que deben verificarse.
- No apto para uso en produccion sin evaluacion adicional en el dominio objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntirth005/pilot-smollm2-1.7b-instruct-lr0.001
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset naamapadam-hi: no disponible en la informacion proporcionada
- Repositorio del proyecto (referenciado como `hindi_ner.build_messages`): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada
