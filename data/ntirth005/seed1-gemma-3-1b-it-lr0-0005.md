# ntirth005/seed1-gemma-3-1b-it-lr0.0005

## Resumen

`ntirth005/seed1-gemma-3-1b-it-lr0.0005` es un adaptador LoRA sobre el modelo base `google/gemma-3-1b-it` de Google, entrenado para la tarea de reconocimiento de entidades nombradas (NER) en hindi, con salida estructurada en formato JSON. Lo publica el usuario `ntirth005` y se distribuye bajo licencia Apache 2.0 a traves de la libreria PEFT.

El adaptador resuelve la extraccion de entidades de tres tipos (PER, ORG y LOC) a partir de texto en hindi, devolviendo un objeto JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`. Se entreno sobre 30.000 filas del dataset procesado naamapadam-hi, con LoRA de rango 16 y alpha 32 aplicado a todas las capas lineales, durante 1.875 pasos en una GPU Tesla T4.

Su relevancia es acotada pero concreta: demuestra un flujo de ajuste fino ligero (PEFT) sobre Gemma 3 1B para una tarea de extraccion de informacion en un idioma de bajos recursos como el hindi, con validacion estricta por coincidencia exacta y una tasa de JSON invalido del 0,7 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder `google/gemma-3-1b-it` |
| Parametros totales | No disponible (adaptador LoRA r=16, alpha=32, dropout=0,05 sobre todas las capas lineales; el modelo base tiene ~1B parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (`hi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT), repositorio de 1,6 GB |
| Libreria | PEFT |
| Modelo base | `google/gemma-3-1b-it` |
| Tarea | NER en hindi con salida JSON (etiquetas PER, ORG, LOC) |
| Dataset de entrenamiento | 30.000 filas de `train_rules_30k.jsonl` (naamapadam-hi procesado) |
| Hiperparametros | lr 0,0005, cosine, batch efectivo 16, 1.875 pasos, seed 1, precision fp32 |
| Hardware de entrenamiento | GPU Tesla T4, 228,8 min de entrenamiento (232,5 min totales) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a todas las capas lineales del modelo base `google/gemma-3-1b-it`, un transformer decoder de aproximadamente 1.000 millones de parametros. No se modifica la arquitectura del modelo base; el adaptador anade matrices de bajo rango para especializar la generacion hacia la tarea de NER.

El entrenamiento se realizo sobre 30.000 filas del archivo `train_rules_30k.jsonl`, derivado del dataset procesado naamapadam-hi. Se uso una tasa de aprendizaje de 0,0005 con planificador coseno, batch efectivo de 16 y 1.875 pasos en precision fp32 sobre una Tesla T4, con un tiempo total de 232,5 minutos. El checkpoint se selecciono por perdida de validacion (mejor valor 0,1099) y los datos de test no se usaron durante el ajuste. No se documenta el uso de RLHF, DPO ni otras tecnicas de alineacion adicionales.

## Capacidades

- Extraccion de entidades nombradas en hindi con las etiquetas PER (persona), ORG (organizacion) y LOC (ubicacion).
- Generacion de salida estructurada en JSON con el esquema `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`.
- Seguimiento de instrucciones heredado del modelo base ajustado para instrucciones (`gemma-3-1b-it`).
- Capacidad de generacion de texto general limitada al comportamiento del modelo base; el adaptador esta especializado en NER.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue: la ficha declara unicamente hindi (`hi`) como idioma soportado.

## Casos de uso

- Extraccion de entidades en documentos administrativos en hindi: el adaptador convierte texto libre en una lista JSON de personas, organizaciones y ubicaciones, apta para ingestion en bases de datos o pipelines de indexacion.
- Enriquecimiento de corpus para busqueda y recuperacion: al etiquetar entidades de forma estructurada, se pueden construir indices por entidad sobre articulos de prensa o registros publicos en hindi.
- Preprocesado para analitica de noticias: deteccion de organizaciones y localizaciones mencionadas en textos periodisticos para agregacion y seguimiento de temas.
- Anonimizacion o seudonimizacion parcial: la deteccion de entidades PER permite localizar nombres de personas antes de aplicar reglas de redaccion en flujos de tratamiento de datos.
- Generacion de conjuntos de datos etiquetados asistida: el modelo puede proponer etiquetas JSON que luego se revisan manualmente, acelerando la creacion de corpus NER en hindi.
- Integracion en pipelines de extraccion de informacion: al devolver JSON con una tasa de salida invalida del 0,7 %, el resultado puede validarse con un parser estandar antes de consumirse aguas abajo.
- Prototipado de sistemas de preguntas y respuestas sobre documentos: las entidades extraidas alimentan modulos de resolucion de entidades y enlazado con bases de conocimiento.

## Benchmarks y rendimiento

Resultados de validacion publicados en la ficha del modelo (300 frases etiquetadas por maquina, coincidencia exacta estricta; JSON invalido: 0,7 %):

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,729 | 0,751 | 0,740 |
| ORG | 0,588 | 0,571 | 0,579 |
| LOC | 0,764 | 0,805 | 0,784 |
| Global | 0,694 | 0,706 | 0,700 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 1,6 GB y el modelo base es de ~1B parametros, por lo que la inferencia en fp16/bf16 requiere del orden de 2-3 GB de VRAM mas el adaptador, y menos con cuantizacion de 4 u 8 bits.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para el modelo base en precision reducida; el entrenamiento del adaptador se realizo en una Tesla T4.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se disponga de suficiente VRAM para el modelo base y el adaptador.
- Opciones de despliegue: carga mediante la libreria PEFT sobre el modelo base; el modelo base puede servirse con vLLM, TGI, llama.cpp u Ollama si se dispone de una version compatible, aunque la ficha no documenta configuraciones de despliegue concretas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ntirth005/seed1-gemma-3-1b-it-lr0.0005` | Adaptador sobre ~1B | No disponible | NER en hindi (JSON) | Apache 2.0 | Hugging Face, 0 descargas |
| `google/gemma-3-1b-it` | ~1B | No disponible | Modelo base de proposito general | Gemma Terms of Use | Hugging Face |
| Adaptadores NER sobre modelos multilingues (p. ej. basados en XLM-R o mBERT) | Variable | No disponible | NER multilingue | Variable segun modelo | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad. El adaptador esta especializado en hindi y en un esquema JSON concreto, lo que lo diferencia de los modelos NER multilingues genericos.

## Limitaciones y advertencias

- El rendimiento en ORG es notablemente inferior al de PER y LOC (F1 de 0,579 frente a 0,740 y 0,784), lo que indica dificultades para reconocer organizaciones.
- La validacion se realizo sobre 300 frases etiquetadas por maquina, no por anotadores humanos, lo que puede sobreestimar o sesgar las metricas.
- La tasa de JSON invalido del 0,7 % implica que un pequeno porcentaje de salidas no es parseable; en produccion conviene validar y reintentar.
- El modelo esta entrenado y declarado unicamente para hindi; su uso en otros idiomas no esta respaldado por la ficha.
- Al ser un adaptador LoRA, requiere cargar el modelo base `google/gemma-3-1b-it` y aplicar el adaptador; no es un modelo autonomo.
- La licencia del adaptador es Apache 2.0, pero el uso del modelo base esta sujeto a los terminos de Gemma de Google, que deben revisarse antes de un uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a dominios distintos del dataset naamapadam-hi.
- El repositorio registra 0 descargas y 0 likes, por lo que no existe evidencia de uso comunitario ni de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/seed1-gemma-3-1b-it-lr0.0005
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset naamapadam-hi: no disponible en la informacion proporcionada
- Repositorio del proyecto (referenciado como `hindi_ner.build_messages`): no disponible en la informacion proporcionada
