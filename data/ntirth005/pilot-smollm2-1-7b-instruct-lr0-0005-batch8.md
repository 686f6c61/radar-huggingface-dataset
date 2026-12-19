# ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005-batch8

## Resumen

`pilot-smollm2-1.7b-instruct-lr0.0005-batch8` es un adaptador LoRA publicado por el usuario ntirth005 sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` de HuggingFaceTB. Su proposito concreto es la extraccion de entidades nombradas (NER) en hindi, devolviendo la salida en formato JSON con las claves `text` y `type` (PER, ORG, LOC). No es un modelo de proposito general, sino un ajuste fino experimental orientado a una unica tarea y un unico idioma.

El adaptador se entrena con LoRA de rango 16, alpha 32 y dropout 0.05 aplicado a todas las capas lineales, sobre 4.997 filas derivadas del dataset `naamapadam-hi` (procesado). El entrenamiento se realizo en una Tesla T4 durante 46,5 minutos (50,1 minutos de GPU totales), con learning rate 0.0005, scheduler coseno, batch efectivo 8 y 625 pasos en precision mixta fp16 (pesos LoRA en fp32). El checkpoint se selecciono por perdida de validacion (0.0739), sin usar datos de test.

Su relevancia es limitada pero ilustrativa: demuestra un flujo completo de ajuste fino parametrizado eficiente (PEFT) para una tarea estructurada en un idioma de bajos recursos como el hindi, con evaluacion estricta de exact match y metricas por tipo de entidad. El repo ocupa 2,8 GB y tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base SmolLM2-1.7B-Instruct) con adaptador LoRA |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA r=16, alpha=32 sobre todas las capas lineales |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (`hi`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Biblioteca | peft |
| Modelo base | HuggingFaceTB/SmolLM2-1.7B-Instruct |
| Tamano del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.700 millones de parametros. El adaptador emplea rango 16, alpha 32 y dropout 0.05, aplicado a todas las capas lineales del modelo base. Los pesos del adaptador se mantienen en fp32 mientras el entrenamiento se ejecuta en precision mixta fp16.

El conjunto de entrenamiento consta de 4.997 filas en formato JSONL (`train_pilot_5k.jsonl`), derivadas del dataset `naamapadam-hi` procesado. Se entreno durante 625 pasos con batch efectivo 8, learning rate 0.0005, scheduler coseno y semilla 0, en una GPU Tesla T4 con un tiempo de entrenamiento de 46,5 minutos (50,1 minutos de GPU totales). El checkpoint final se selecciono por perdida de validacion (mejor valor 0.0739); los datos de test no se utilizaron en el proceso. No se menciona el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

La salida del modelo sigue el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`. El prompt exacto se documenta en la funcion `hindi_ner.build_messages` del repositorio del proyecto, no incluido en la model card.

## Capacidades

- Extraccion de entidades nombradas (NER) en hindi con salida en JSON estructurado.
- Clasificacion de entidades en tres tipos: persona (PER), organizacion (ORG) y localizacion (LOC).
- Generacion de texto en hindi como idioma principal de trabajo.
- Formato de salida estricto orientado a parseo automatico (JSON con lista de entidades).
- Hereda las capacidades conversacionales del modelo base SmolLM2-1.7B-Instruct, aunque el ajuste LoRA esta especializado en NER.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Extraccion de entidades en articulos de noticias en hindi: el modelo recibe el texto y devuelve un JSON con las entidades PER, ORG y LOC, adecuado para alimentar indices de busqueda o bases de datos estructuradas.
- Enriquecimiento de corpus para analisis de medios: procesar lotes de documentos en hindi y poblar tablas de entidades para estudios de cobertura o seguimiento de actores.
- Anonimizacion y etiquetado previo en pipelines de datos: detectar nombres de personas y organizaciones antes de aplicar reglas de privacidad o redaccion.
- Construccion de grafos de conocimiento: extraer relaciones implicitas a partir de las entidades detectadas para alimentar un grafo con nodos de tipo PER, ORG y LOC.
- Prototipado de asistentes de consulta documental en hindi: combinar la extraccion de entidades con un motor de busqueda para responder preguntas sobre documentos.
- Evaluacion comparativa de tecnicas PEFT: el adaptador sirve como referencia reproducible (semilla 0, hiperparametros documentados, 625 pasos) para comparar configuraciones de LoRA en tareas NER de bajos recursos.
- Filtrado y clasificacion de menciones en redes sociales o foros en hindi: detectar organizaciones y localizaciones para segmentar conversaciones por tema o region.

## Benchmarks y rendimiento

Resultados de validacion sobre 300 frases etiquetadas por maquina, con exact match estricto; tasa de JSON invalido del 1,7 %:

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,619 | 0,609 | 0,614 |
| ORG | 0,459 | 0,478 | 0,468 |
| LOC | 0,658 | 0,602 | 0,628 |
| Global | 0,571 | 0,559 | 0,565 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia, el modelo base de 1.700 millones de parametros en fp16 requiere aproximadamente 3,4 GB solo para pesos, mas overhead de activaciones y contexto.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4, lo que indica que el ajuste LoRA cabe en GPUs de gama media con 16 GB de VRAM. Para inferencia, cualquier GPU con al menos 4-8 GB de VRAM deberia ser suficiente.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, aunque no se documenta una medicion concreta.
- Opciones de despliegue: al ser un adaptador PEFT sobre SmolLM2, puede cargarse con la biblioteca `peft` de Hugging Face; el modelo base es compatible con frameworks estandar de inferencia (transformers, vLLM, llama.cpp, Ollama, TGI) segun la informacion disponible del modelo base, aunque el adaptador no se ha validado en todos ellos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-smollm2-1.7b-instruct-lr0.0005-batch8 | 1.700 M (base) + LoRA r=16 | no disponible | NER en hindi (JSON) | apache-2.0 | Hugging Face, 0 descargas |
| SmolLM2-1.7B-Instruct | 1.700 M | no disponible | Generacion general | apache-2.0 | Hugging Face, ampliamente usado |
| Adaptadores NER en hindi sobre modelos multilingues | no disponible | no disponible | NER en hindi | variable | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa de rendimiento no puede establecerse con cifras.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en NER en hindi; fuera de esa tarea su comportamiento no esta documentado y probablemente degrade respecto al modelo base.
- Las metricas de validacion son moderadas (F1 global 0,565) y se obtuvieron sobre datos etiquetados por maquina, no por anotadores humanos, lo que introduce incertidumbre en la calidad real de las etiquetas.
- La tasa de JSON invalido del 1,7 % implica que en produccion sera necesario un mecanismo de validacion y reintento del parseo.
- El conjunto de entrenamiento es pequeno (4.997 filas) y proviene de un unico dataset (`naamapadam-hi`), lo que limita la generalizacion a dominios y estilos no representados.
- El modelo solo declara soporte de hindi; no hay evaluacion multilingue.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el dataset de origen pueden tener sus propias condiciones que conviene verificar.
- El repositorio presenta 0 descargas y 0 likes, y fue creado y actualizado en la misma fecha; no hay evidencia de uso o validacion por parte de la comunidad.
- No se documenta el prompt de inferencia en la model card (remite a una funcion externa del repositorio del proyecto), lo que dificulta reproducir los resultados sin acceso a ese codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005-batch8
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset `naamapadam-hi`: no se proporciona enlace en la informacion disponible
- Repositorio del proyecto con `hindi_ner.build_messages`: no se proporciona enlace en la informacion disponible
