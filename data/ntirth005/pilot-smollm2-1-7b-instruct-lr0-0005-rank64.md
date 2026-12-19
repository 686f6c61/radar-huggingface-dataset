# ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005-rank64

## Resumen

`pilot-smollm2-1.7b-instruct-lr0.0005-rank64` es un adaptador LoRA publicado por el usuario `ntirth005` sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` de Hugging Face. Su proposito es especializar un modelo de lenguaje pequeno (1.700 millones de parametros) en reconocimiento de entidades nombradas (NER) en hindi, devolviendo las entidades detectadas en formato JSON con las categorias PER (persona), ORG (organizacion) y LOC (localizacion).

El adaptador se entrena con rango 64, alpha 128 y dropout 0,05 sobre todas las capas lineales, utilizando 4.997 filas del conjunto `naamapadam-hi` procesado. El resultado es un modelo de 6,1 GB en el repositorio (pesos en safetensors con PEFT) que puede cargarse junto al modelo base para tareas de extraccion de entidades en hindi dentro de pipelines de procesamiento de lenguaje natural.

Su relevancia radica en que demuestra el ajuste fino eficiente (LoRA) de un SLM de 1.7B para una tarea estructurada concreta, con un coste de entrenamiento bajo (36,2 minutos en una Tesla T4) y una licencia Apache 2.0 que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-1.7B-Instruct) con adaptador LoRA (r=64, alpha=128, dropout=0,05) |
| Parametros totales | 1.700 millones (modelo base); adaptador LoRA no cuantificado en la informacion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base SmolLM2-1.7B-Instruct) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32 para LoRA y fp16 mixto durante entrenamiento) |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `HuggingFaceTB/SmolLM2-1.7B-Instruct`, un transformer decoder-only de 1.700 millones de parametros. La configuracion LoRA usa rango 64, alpha 128, dropout 0,05 y se aplica a todas las capas lineales del modelo base. El entrenamiento se realizo sobre 4.997 filas del conjunto `naamapadam-hi` procesado (archivo `train_pilot_5k.jsonl`), con tasa de aprendizaje 0,0005, programacion coseno, batch efectivo de 16, 313 pasos, semilla 0 y precision mixta fp16 (pesos LoRA en fp32). El entrenamiento duro 36,2 minutos en una GPU Tesla T4 (39,7 minutos de GPU totales). El checkpoint se selecciono por perdida de validacion (mejor valor 0,0759), sin usar datos de test.

La innovacion principal es el formato de salida estructurado: el modelo genera JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, lo que facilita su integracion en pipelines automatizados sin postprocesado complejo. El prompt de entrada se define en `hindi_ner.build_messages` del repositorio del proyecto.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en hindi con tres tipos: PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": ...}]}`.
- Capacidad de seguir instrucciones heredada del modelo base SmolLM2-1.7B-Instruct.
- Soporte de conversacion multi-turno y generacion de texto (capacidades del modelo base, no especificas del adaptador).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.
- Capacidad multilingue limitada al hindi para la tarea objetivo; el modelo base soporta ingles, pero el adaptador esta especializado en hindi.

## Casos de uso

- Extraccion de entidades en articulos de noticias en hindi: el modelo recibe un texto en hindi y devuelve un JSON con personas, organizaciones y localizaciones mencionadas, listo para indexar en una base de datos o un motor de busqueda.
- Enriquecimiento de corpus para investigacion en PLN: procesar grandes volumenes de texto hindi para anotar automaticamente entidades y construir datasets etiquetados de forma semiautomatica.
- Analisis de documentos legales o administrativos en hindi: identificar partes implicadas (PER, ORG) y jurisdicciones (LOC) para clasificacion o revision automatizada.
- Monitorizacion de medios y redes sociales: detectar menciones de organizaciones y localizaciones en publicaciones en hindi para alertas de reputacion o seguimiento de eventos.
- Integracion en pipelines de extraccion de informacion (IE): el formato JSON de salida permite encadenar el modelo con bases de datos o sistemas de gestion documental sin transformaciones intermedias.
- Prototipado rapido de asistentes de busqueda en hindi: combinar el NER con un motor de recuperacion para responder consultas sobre entidades concretas en un corpus hindi.
- Clasificacion de documentos por entidades: usar las entidades detectadas (por ejemplo, ORG y LOC) como caracteristicas para tareas posteriores de enrutamiento o categorizacion documental.

## Benchmarks y rendimiento

Resultados de validacion publicados en la model card (300 frases etiquetadas por maquina, coincidencia exacta estricta, 0,7 % de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,604 | 0,604 | 0,604 |
| ORG | 0,438 | 0,498 | 0,466 |
| LOC | 0,628 | 0,618 | 0,623 |
| Global | 0,547 | 0,571 | 0,559 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base SmolLM2-1.7B-Instruct en fp16 requiere aproximadamente 3,4 GB de VRAM para los pesos, mas el adaptador LoRA y el overhead de activaciones y KV cache.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4; para inferencia son adecuadas GPUs con al menos 4-6 GB de VRAM (T4, RTX 3060, RTX 4060, A10, A100, H100).
- Cabe en GPU de consumo: si, en GPUs consumer con 6 GB o mas de VRAM en fp16; con cuantizacion del modelo base (4 bits) podria reducirse a unos 1-2 GB.
- Opciones de despliegue: no se documentan opciones especificas; al ser un adaptador PEFT sobre SmolLM2-1.7B-Instruct, puede cargarse con la libreria `peft` de Hugging Face Transformers y servirse con frameworks compatibles con el modelo base (vLLM, TGI, llama.cpp con el modelo base convertido, Ollama con el modelo base). No hay confirmacion de compatibilidad directa con cada uno en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pilot-smollm2-1.7b-instruct-lr0.0005-rank64 | 1.700M (base) + LoRA | No disponible | NER en hindi (JSON) | Apache 2.0 | Hugging Face (PEFT) |
| SmolLM2-1.7B-Instruct (base) | 1.700M | No disponible | Instrucciones generales | Apache 2.0 | Hugging Face |
| Modelos NER hindi especializados (p. ej. basados en mBERT o XLM-R) | No disponible | No disponible | NER en hindi | Variable | Hugging Face |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El rendimiento en validacion es moderado: F1 global de 0,559, con ORG especialmente debil (F1 0,466) y precision de 0,438. No es adecuado para produccion con requisitos de alta precision sin revision humana o ajuste adicional.
- Las etiquetas de validacion son generadas por maquina, no por anotadores humanos, lo que introduce incertidumbre sobre la calidad real de la evaluacion.
- El 0,7 % de las salidas no son JSON valido, por lo que el pipeline debe incluir validacion y manejo de errores de parseo.
- El adaptador esta especializado exclusivamente en hindi; su rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion inherente al modelo base SmolLM2-1.7B-Instruct, especialmente en textos largos o ambiguos.
- La licencia Apache 2.0 permite uso comercial, pero se debe verificar el cumplimiento de la licencia del modelo base y del dataset `naamapadam-hi`.
- El prompt debe seguir el formato definido en `hindi_ner.build_messages`; desviarse de el puede degradar el rendimiento.
- No hay informacion sobre sesgos conocidos ni sobre el comportamiento con dominios distintos al de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-smollm2-1.7b-instruct-lr0.0005-rank64
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Dataset naamapadam-hi: no disponible en la informacion proporcionada
- Repositorio del proyecto (referenciado como `hindi_ner.build_messages`): no disponible en la informacion proporcionada
