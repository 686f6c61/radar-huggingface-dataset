# ntirth005/pilot-gemma-3-1b-it-lr0.0005-dropout10

## Resumen

`pilot-gemma-3-1b-it-lr0.0005-dropout10` es un adaptador LoRA publicado por el usuario `ntirth005` sobre el modelo base `google/gemma-3-1b-it`. Su proposito es realizar reconocimiento de entidades nombradas (NER) en hindi y devolver el resultado como JSON estructurado con entidades de tipo PER (persona), ORG (organizacion) y LOC (localizacion). El adaptador se ha entrenado sobre un subconjunto de 5.000 filas del dataset `naamapadam-hi` procesado.

La relevancia de esta ficha es limitada: se trata de un experimento piloto con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado y con una evaluacion basada en etiquetado automatico sobre 300 frases de validacion. Aun asi, documenta un caso concreto de ajuste fino con PEFT sobre un modelo de 1.000 millones de parametros, con hiperparametros y metricas explicitos, lo que permite evaluar su viabilidad tecnica como punto de partida para tareas de extraccion de informacion en hindi.

El adaptador ocupa 1,1 GB en el repositorio y se distribuye en formato safetensors bajo licencia Apache 2.0. No se proporcionan datos sobre la longitud de contexto efectiva tras el ajuste, ni sobre el rendimiento en conjuntos de test independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 3 1B instructivo) con adaptador LoRA sobre todas las capas lineales |
| Parametros totales | No disponible (el modelo base Gemma 3 1B tiene aproximadamente 1.000 millones; el adaptador LoRA con r=16 y alpha=32 anade un numero no especificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (`hi`) para la tarea de NER; el modelo base soporta multiples idiomas, pero el adaptador solo se ha entrenado en hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3. El ajuste se realiza mediante LoRA con rango 16, alpha 32, dropout 0,1 y aplicado a todas las capas lineales. El entrenamiento uso 5.000 filas del dataset `naamapadam-hi` procesado, con una tasa de aprendizaje de 0,0005, scheduler coseno, batch efectivo de 16, 313 pasos, semilla 0 y precision fp32 sobre una GPU Tesla T4. El tiempo de entrenamiento fue de 50,0 minutos (53,0 minutos de GPU totales).

El checkpoint se selecciono por perdida de validacion (mejor valor 0,1289) y no se uso datos de test. La evaluacion de validacion se realizo con etiquetado automatico sobre 300 frases y coincidencia exacta estricta. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. La innovacion tecnica principal es el formato de salida: el modelo genera un JSON con la estructura `{"entities": [{"text": ..., "type": "PER|ORG|LOC"}]}`, lo que facilita su integracion en pipelines de extraccion de informacion.

## Capacidades

- Reconocimiento de entidades nombradas en hindi con tres tipos: PER (persona), ORG (organizacion) y LOC (localizacion).
- Generacion de salida en JSON estructurado, con una tasa de JSON invalido del 0,3 % en validacion.
- Extraccion de entidades a partir de texto en hindi, orientada a tareas de procesamiento de lenguaje natural.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue limitada al hindi para esta tarea concreta; el modelo base podria soportar otros idiomas, pero el adaptador no se ha evaluado en ellos.

## Casos de uso

- Extraccion de entidades en documentos en hindi: el modelo puede procesar textos en hindi y devolver un JSON con personas, organizaciones y localizaciones, adecuado para pipelines de indexacion o analisis documental.
- Enriquecimiento de bases de datos: integrar el adaptador en un flujo que lea registros en hindi y popule campos estructurados de entidades nombradas.
- Preprocesamiento para sistemas de busqueda: generar metadatos de entidades a partir de articulos o noticias en hindi para mejorar la recuperacion de informacion.
- Analisis de redes de entidades: extraer relaciones implicitas entre personas, organizaciones y lugares en corpus en hindi para construir grafos de conocimiento.
- Filtrado y clasificacion de contenido: detectar menciones a organizaciones o localizaciones en textos en hindi para tareas de moderacion o segmentacion tematica.
- Prototipado de asistentes de extraccion de informacion: usar el adaptador como componente de un sistema mayor que necesite identificar entidades en hindi antes de aplicar reglas o modelos adicionales.
- Evaluacion comparativa de tecnicas de ajuste fino: servir como referencia reproducible (hiperparametros, semilla, tiempo de entrenamiento) para experimentos con LoRA sobre modelos de 1B en tareas de NER.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de validacion proporcionadas por el autor, obtenidas con etiquetado automatico sobre 300 frases y coincidencia exacta estricta:

| Tipo | Precision | Recall | F1 |
|---|---|---|---|
| PER | 0,671 | 0,706 | 0,688 |
| ORG | 0,494 | 0,543 | 0,517 |
| LOC | 0,669 | 0,756 | 0,710 |
| Global | 0,607 | 0,665 | 0,635 |

Tasa de JSON invalido: 0,3 %. Perdida de validacion: 0,1289. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No hay datos de test independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Gemma 3 1B en fp16 requiere aproximadamente 2-3 GB de VRAM; el adaptador LoRA anade una cantidad marginal. En cuantizacion de 4 bits podria caber en menos de 1 GB, aunque no se documentan cuantizaciones soportadas.
- GPU recomendadas: el entrenamiento se realizo en una Tesla T4, lo que indica que el ajuste es viable en GPUs de gama media. Para inferencia, cualquier GPU con al menos 4 GB de VRAM deberia ser suficiente.
- Cabe en GPU consumer: si, previsiblemente en GPUs como RTX 3060, RTX 4060 o superiores, aunque no se proporcionan medidas concretas.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base `google/gemma-3-1b-it` y aplicar el adaptador. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La libreria declarada es `peft`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (NER en hindi con salida JSON sobre modelos de 1B). Se indica "no disponible".

## Limitaciones y advertencias

- Evaluacion basada en etiquetado automatico sobre solo 300 frases de validacion; no hay evaluacion en test independiente ni en conjuntos de referencia publicos.
- El rendimiento en la entidad ORG es bajo (F1 0,517), lo que sugiere dificultades para reconocer organizaciones.
- El adaptador solo se ha entrenado en hindi; no hay evidencia de generalizacion a otros idiomas.
- No se documenta la longitud de contexto efectiva tras el ajuste ni el comportamiento con textos largos.
- Riesgo de alucinacion en la generacion de entidades no presentes en el texto, no cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Gemma 3 tiene sus propias condiciones que deben verificarse.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado; es un experimento piloto sin validacion comunitaria.
- No se especifican sesgos conocidos ni limitaciones de dominio del dataset `naamapadam-hi`.
- La salida JSON puede contener un 0,3 % de casos invalidos, lo que requiere manejo de errores en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ntirth005/pilot-gemma-3-1b-it-lr0.0005-dropout10
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset mencionado: `naamapadam-hi` (no se proporciona enlace directo en la informacion)
- Repositorio del proyecto con `hindi_ner.build_messages`: no disponible como enlace en la informacion
