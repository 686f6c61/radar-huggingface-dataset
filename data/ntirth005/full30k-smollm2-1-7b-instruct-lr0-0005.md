# ntirth005/full30k-smollm2-1.7b-instruct-lr0.0005

## Resumen

`full30k-smollm2-1.7b-instruct-lr0.0005` es un adaptador LoRA entrenado sobre el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct` para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en JSON. Lo publica el usuario `ntirth005` en Hugging Face y deriva del conjunto de datos `naamapadam-hi`, un corpus de NER en hindi ampliamente utilizado en la investigacion de PLN para lenguas indoarias.

El adaptador se ha entrenado con LoRA de rango 16 sobre todas las capas lineales del transformer, con un conjunto de 29 986 filas y una duracion total de entrenamiento de aproximadamente 190 minutos en una GPU Tesla T4. El modelo resultante ocupa 2,2 GB en el repositorio y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que demuestra que un modelo pequeno (1,7 mil millones de parametros) puede ajustarse con LoRA para una tarea especializada de extraccion de entidades en un idioma de bajos recursos como el hindi, manteniendo la licencia permisiva del modelo base y un coste de inferencia reducido, apto para despliegues en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2-1.7B-Instruct) con adaptador LoRA |
| Parametros totales | 1,7 mil millones (modelo base); adaptador LoRA de rango 16 sobre capas lineales |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-1.7B-Instruct, un transformer decoder-only de 1,7 mil millones de parametros desarrollado por HuggingFaceTB. Sobre el se ha aplicado un adaptador LoRA con rango r=16, alpha=32, dropout=0,05 y aplicado a todas las capas lineales. El entrenamiento se realizo con precision mixta fp16 (pesos LoRA en fp32), tasa de aprendizaje 0,0005, programacion coseno, batch efectivo de 16 y 1875 pasos, con semilla 0.

Los datos de entrenamiento proceden de `/kaggle/working/data/train_rules_30k.jsonl` (29 986 filas) extraidos del conjunto procesado `naamapadam-hi`. El checkpoint se selecciono por perdida de validacion (mejor valor 0,0586) sin utilizar datos de test. El entrenamiento completo duro 190,2 minutos en una Tesla T4 (199,6 minutos de tiempo total de GPU). La salida esperada del modelo es un objeto JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.

## Capacidades

- Reconocimiento de entidades nombradas en hindi con tres tipos: persona (PER), organizacion (ORG) y localizacion (LOC).
- Generacion de salida estructurada en JSON con el formato `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.
- Instrucciones de prompt definidas en la funcion `hindi_ner.build_messages` del repositorio del proyecto.
- Capacidad de generacion de texto y razonamiento heredada del modelo base SmolLM2-1.7B-Instruct (aunque el ajuste se ha orientado a NER).
- Soporte multilingue limitado al hindi para la tarea ajustada; el modelo base tiene capacidades multilingues mas amplias pero no se han evaluado tras el ajuste.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Extraccion de entidades en articulos de prensa en hindi: el modelo procesa texto en hindi y devuelve un JSON con las entidades PER, ORG y LOC identificadas, util para sistemas de indexacion y busqueda semantica en medios de comunicacion.
- Analisis de documentos legales o administrativos en hindi: permite extraer nombres de personas, organismos y localizaciones de contratos o resoluciones para alimentar bases de datos estructuradas.
- Enriquecimiento de corpus para investigacion en PLN: investigadores que trabajan con lenguas de bajos recursos pueden usar el adaptador para anotar automaticamente conjuntos de datos en hindi y reducir el coste de etiquetado manual.
- Construccion de grafos de conocimiento en hindi: las entidades extraidas (PER, ORG, LOC) pueden integrarse en pipelines de extraccion de relaciones para generar grafos de conocimiento de dominio especifico.
- Moderacion y clasificacion de contenido en hindi: identificar entidades sensibles en comentarios o publicaciones para sistemas de moderacion que requieran trazabilidad de nombres y organizaciones.
- Sistemas de atencion al cliente en hindi: extraer nombres de clientes, empresas y ubicaciones de conversaciones multi-turno para enrutar tickets o completar formularios automaticamente.
- Procesamiento por lotes en hardware modesto: al ser un adaptador sobre un modelo de 1,7B, puede desplegarse en GPUs consumer (por ejemplo, T4 o RTX 3060 en cuantizacion) para tareas de extraccion masiva de entidades sin requerir infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados de validacion proporcionados por el autor (300 frases etiquetadas automaticamente, coincidencia exacta estricta, 1,7 % de JSON invalido):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,709 | 0,716 | 0,712 |
| ORG | 0,582 | 0,547 | 0,564 |
| LOC | 0,695 | 0,675 | 0,685 |
| Global | 0,660 | 0,641 | 0,650 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1,7B en fp16 requiere aproximadamente 3,4 GB de VRAM; en cuantizacion de 8 bits, alrededor de 1,7 GB; en 4 bits, aproximadamente 1 GB (estimaciones orientativas, no confirmadas en la informacion proporcionada).
- GPU recomendadas: Tesla T4 (utilizada en el entrenamiento), NVIDIA RTX 3060, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU consumer: si, en tarjetas con al menos 4 GB de VRAM en fp16 o 2 GB en cuantizacion de 4 bits.
- Opciones de despliegue: al ser un adaptador PEFT sobre SmolLM2-1.7B-Instruct, puede cargarse con la libreria `peft` de Hugging Face; el modelo base es compatible con vLLM, llama.cpp, Ollama y TGI (siempre que se combine el adaptador con el modelo base).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| full30k-smollm2-1.7b-instruct-lr0.0005 | 1,7B (base) + LoRA | No disponible | NER en hindi | Apache 2.0 | Hugging Face (adaptador PEFT) |
| SmolLM2-1.7B-Instruct (base) | 1,7B | No disponible | Generacion de texto general | Apache 2.0 | Hugging Face |
| Modelos NER hindi basados en BERT/mBERT | No disponible | No disponible | NER en hindi | Variable segun modelo | Hugging Face / bibliotecas NLP |

No se dispone de datos comparativos de rendimiento con alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta ajustado exclusivamente para hindi; su rendimiento en otros idiomas no esta evaluado.
- Las metricas de validacion son modestas (F1 global 0,650), especialmente para la clase ORG (F1 0,564), lo que limita su uso en escenarios que requieran alta precision.
- La validacion se realizo sobre 300 frases etiquetadas automaticamente, no sobre anotacion humana, por lo que las metricas pueden estar sesgadas.
- Un 1,7 % de las salidas fueron JSON invalido, lo que exige validacion y manejo de errores en produccion.
- Riesgo de alucinacion inherente al modelo base de 1,7B, especialmente en textos largos o ambiguos.
- El adaptador debe combinarse con el modelo base `HuggingFaceTB/SmolLM2-1.7B-Instruct`; no es un modelo autonomo.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones del conjunto de datos `naamapadam-hi` para el uso de los datos subyacentes.
- No se han publicado datos sobre sesgos, contexto maximo efectivo ni comportamiento en dominios fuera del corpus de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/full30k-smollm2-1.7b-instruct-lr0.0005
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Conjunto de datos naamapadam (referencia): no disponible en la informacion proporcionada
- Repositorio del proyecto (mencionado en la model card como `hindi_ner.build_messages`): no disponible en la informacion proporcionada
