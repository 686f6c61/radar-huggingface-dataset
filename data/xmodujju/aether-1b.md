# xmodujju/aether-1b

## Resumen

Aether-1B es un adaptador LoRA publicado por el usuario `xmodujju` bajo el repositorio `xmodujju/aether-1b`, entrenado sobre el modelo base `cognitivecomputations/Dolphin3.0-Llama3.2-1B` (una variante afinada de Llama 3.2 1B). Se trata de un adaptador de parametros eficientes en formato PEFT, no de un modelo completo con pesos propios: el repositorio ocupa aproximadamente 0,1 GB y contiene unicamente los pesos del adaptador en safetensors, por lo que requiere cargar el modelo base para funcionar.

El modelo esta orientado a generacion de texto conversacional (`pipeline_tag: text-generation`, tag `conversational`) y hereda la arquitectura y el tokenizador de Llama 3.2 1B, un transformer denso de aproximadamente 1.200 millones de parametros disenado para ejecucion en dispositivos con recursos limitados. La relevancia de este checkpoint es limitada: la model card es una plantilla sin rellenar, el repositorio no registra descargas ni likes en el momento de la consulta y no se publican datos de entrenamiento, evaluacion ni licencia.

La informacion disponible procede exclusivamente de los metadatos de Hugging Face y de las etiquetas del autor. Cualquier afirmacion sobre calidad, capacidades o rendimiento debe considerarse no verificada hasta que el autor publique documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 1B) con adaptador LoRA/PEFT sobre el modelo base |
| Parametros totales | ~1.200 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (se hereda del modelo base, pero no se especifica en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA (Low-Rank Adaptation) cargado mediante la libreria PEFT version 0.22.0 y pensado para aplicarse sobre `cognitivecomputations/Dolphin3.0-Llama3.2-1B`. La arquitectura subyacente corresponde a Llama 3.2 1B, un transformer decoder-only denso con atencion causal estandar, sin mezcla de expertos ni mecanismos de estado recurrente. El entrenamiento del adaptador modifica un subconjunto de matrices de pesos del modelo base mediante factorizacion de bajo rango, lo que reduce el coste de ajuste y el tamano del artefacto publicado (~0,1 GB).

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens utilizados, las hiperparametros del ajuste (rango LoRA, alpha, tasa de aprendizaje), la composicion del corpus ni si se aplicaron tecnicas de alineacion como RLHF, DPO o SFT supervisado. Tampoco se documenta si el adaptador se entreno para una tarea concreta o de forma generica. La model card incluye secciones vacias con marcadores de "More Information Needed" en todos los apartados tecnicos.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation`, con tag `conversational`, por lo que el uso previsto es el dialogo multi-turno.
- Herencia de capacidades del modelo base: al ser un adaptador sobre Dolphin 3.0 Llama 3.2 1B, las capacidades lingüisticas, de codigo o de razonamiento dependen del modelo base y del ajuste aplicado, sin datos que las cuantifiquen.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponibles.
- Las etiquetas de think no aparecen mencionadas en la model card.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: al ser un adaptador pequeno sobre un modelo de 1B, puede cargarse en cualquier portatil con GPU consumer y usarse para pruebas de flujo conversacional antes de escalar a un modelo mayor.
- Experimentacion en ajuste de parametros eficientes: sirve como referencia de como empaquetar un adaptador LoRA sobre Dolphin 3.0 y evaluar el efecto del ajuste frente al modelo base sin modificar los pesos originales.
- Despliegue en entornos con memoria muy limitada: el adaptador suma unos 0,1 GB al modelo base, lo que permite cargar la configuracion completa en GPU de 6-8 GB o incluso CPU con cuantizacion del modelo base.
- Educacion y formacion: util como ejemplo practico de estructura de repositorio PEFT (configuracion `adapter_config.json` y pesos `adapter_model.safetensors`) para ensenar el ciclo de ajuste y carga de adaptadores.
- Investigacion comparativa de adaptadores: permite contrastar el comportamiento de un LoRA comunitario frente al modelo base en tareas de dialogo, siempre que se establezca una evaluacion propia.
- Integracion en pipelines de `transformers`: el modelo se carga con `PeftModel` y puede integrarse en cadenas de generacion existentes, aunque no hay metricas que respalden su calidad para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B requiere aproximadamente 2,5-3 GB en FP16/BF16, mas el pequeno overhead del adaptador (~0,1 GB). En cuantizacion de 4 bits del modelo base se situaria en torno a 1 GB, aunque no se documentan cuantizaciones oficiales del adaptador.
- GPU recomendadas: cualquier GPU consumer con 6 GB o mas (RTX 2060, RTX 3060, RTX 4060). Para produccion de baja latencia, una A10G, L4 o RTX 4090 son opciones razonables, aunque no hay datos de rendimiento publicados.
- Cabe en consumer GPU: si, en la mayoria de GPU con 6-8 GB de VRAM, y en CPU con el modelo base cuantizado.
- Opciones de despliegue: `transformers` con `peft` para carga directa; `vLLM` y `TGI` requieren convertir el adaptador al formato esperado o fusionar pesos con el modelo base; `llama.cpp`/`Ollama` no soportan adaptadores PEFT directamente y exigen fusionar los pesos antes de convertir a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| xmodujju/aether-1b | ~1,2B (base) + adaptador | No disponible | No disponible | Hugging Face | Adaptador PEFT comunitario sin documentacion |
| cognitivecomputations/Dolphin3.0-Llama3.2-1B | ~1,2B | Heredado de Llama 3.2 (hasta 128k segun el modelo base, no verificado aqui) | No disponible en esta consulta | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Llama 3.2 1B Instruct (Meta) | ~1,2B | 128k en la version original | Llama 3.2 Community License | Hugging Face, meta | Modelo denso de referencia, ampliamente documentado |
| Qwen2.5-1.5B-Instruct | ~1,5B | 32k | Apache 2.0 | Hugging Face | Alternativa de tamano similar con licencia permisiva |

## Limitaciones y advertencias

- La model card no esta completada: todas las secciones tecnicas aparecen con marcadores "More Information Needed", por lo que no hay documentacion sobre datos, hiperparametros, evaluacion ni uso previsto.
- No se declara licencia en el repositorio. Esto impide asumir derechos de uso comercial y es un bloqueo para cualquier despliegue en produccion.
- El modelo es un adaptador LoRA y no puede ejecutarse sin descargar el modelo base `cognitivecomputations/Dolphin3.0-Llama3.2-1B`; los terminos de uso del modelo base y de Llama 3.2 se siguen aplicando.
- No hay informacion sobre sesgos, riesgos de alucinacion, idiomas soportados ni seguridad del ajuste. Un adaptador comunitario sobre un modelo de 1B puede presentar alucinacion elevada en tareas de conocimiento factual.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, sin autores verificados ni vinculos a documentacion externa.
- Para usar con vLLM, TGI o llama.cpp es necesario fusionar los pesos del adaptador con el modelo base, ya que el formato PEFT no se carga directamente en esos servidores.
- No se ha publicado ningun resultado de evaluacion que permita comparar la calidad del adaptador frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/xmodujju/aether-1b
- Modelo base: https://huggingface.co/cognitivecomputations/Dolphin3.0-Llama3.2-1B
- Referencia al paper citado en la card (Lacoste et al., 2019, impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact#compute
