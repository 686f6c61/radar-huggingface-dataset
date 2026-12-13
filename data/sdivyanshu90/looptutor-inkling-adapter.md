# sdivyanshu90/looptutor-inkling-adapter

## Resumen

LoopTutor-inkling-adapter es un adaptador LoRA de rango 16 desarrollado por el usuario sdivyanshu90 sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo de lenguaje independiente, sino un ajuste fino especializado en una tarea muy concreta: la actualizacion incremental de inventarios sobre una hoja de calculo sintetica de seis celdas. Dado un estado inicial y una edicion de entrada, el modelo recibe una pregunta por campo y debe responder con un unico digito para escribir un valor o con la letra X para dejar ese campo intacto.

El adaptador fue entrenado para la White Circle Halo Competition utilizando el framework Halo 1.3.1 sobre una unica GPU H200, con 1.944 pasos, batch size de dos y una tasa de aprendizaje de 0,00018, lo que equivale a una pasada completa sobre 3.888 preguntas de entrenamiento. El conjunto de datos asociado es sdivyanshu90/looptutor-inkling-cases y el entrenamiento incluye tres ordenes de formula distintos.

Su relevancia es acotada y experimental: se trata de un benchmark de next-token restringido sobre un grafo de dependencias sintetico y fijo con valores de un solo digito. El propio autor advierte que un interprete de formulas resolveria estas hojas de forma exacta y que no puede establecerse transferencia a formulas arbitrarias ni a libros de trabajo de produccion. La licencia es Apache 2.0 y el repositorio ocupa 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador PEFT) sobre thinkingmachines/Inkling-2-Mini |
| Parametros totales | no disponible (adaptador LoRA de rango 16; el modelo base no detalla parametros) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo base thinkingmachines/Inkling-2-Mini, en la revision fcd43a42. No se especifica la arquitectura interna del modelo base (transformer, MoE u otra) en la informacion disponible. El entrenamiento se realizo con Halo 1.3.1 sobre una GPU H200, con semilla 73, learning rate de 0,00018, 1.944 pasos y batch size de dos, lo que da una pasada sobre 3.888 preguntas de entrenamiento. Se incluyen tres ordenes de formula distintos en el conjunto de entrenamiento.

La tarea es un benchmark de next-token restringido: el modelo recibe una pregunta por cada uno de los seis campos de la hoja y debe emitir un unico digito (escritura) o la letra X (no modificar). El sistema ensambla las seis salidas como un parche y las aplica sin correccion; un estado final correcto no es suficiente si el parche escribio algun campo que no debia cambiar. El conjunto de test principal excluye todos los estados numericos iniciales y finales usados en entrenamiento, desarrollo y evaluacion preliminar. No se detalla si hubo RLHF o DPO.

## Capacidades

- Generacion de un unico token restringido a un digito o a la letra X por campo, en el contexto de una hoja de calculo sintetica de seis celdas.
- Razonamiento de dependencias sobre un grafo de formulas fijo y sintetico con valores de un solo digito.
- Aplicacion de actualizaciones incrementales de inventario mediante parches de seis salidas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso general.
- Capacidades multilingues: no disponibles.
- No se documentan capacidades especiales como modo thinking, vision o audio.

## Casos de uso

- Evaluacion de investigacion sobre actualizacion incremental de hojas de calculo: el adaptador permite medir si un modelo puede emitir parches correctos campo a campo sobre un grafo de dependencias sintetico, comparandoting against un interprete de formulas exacto.
- Benchmark de next-token restringido: util para estudiar el comportamiento de modelos pequenos en tareas de salida de un solo token con restricciones estrictas de no escritura.
- Reproduccion de experimentos de la White Circle Halo Competition: el adaptador y su dataset permiten replicar el entrenamiento con Halo 1.3.1 y validar los resultados publicados.
- Estudio de generalizacion en grafos sinteticos: el test principal excluye estados usados en entrenamiento, lo que permite analizar la capacidad de generalizacion a estados no vistos dentro del mismo grafo fijo.
- Docencia sobre ajuste fino con PEFT: sirve como ejemplo concreto de entrenamiento LoRA de rango 16 sobre un modelo base pequeno con hiperparametros documentados.
- Comparacion de estrategias de parcheo: permite contrastar la aproximacion de escribir campo a campo (con X para no modificar) frente a un interprete de formulas determinista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos en la informacion disponible. La model card describe el protocolo de evaluacion (test principal con estados iniciales y finales excluidos de entrenamiento, desarrollo y evaluacion preliminar) pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base thinkingmachines/Inkling-2-Mini, cuyos parametros no se detallan.
- GPU recomendadas: el entrenamiento se realizo en una unica H200; para inferencia no se especifica.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: el adaptador es compatible con la libreria peft; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA para actualizacion incremental de hojas de calculo sinteticas).

## Limitaciones y advertencias

- El propio autor advierte que se trata de un benchmark de next-token restringido sobre un grafo de dependencias sintetico y fijo con valores de un solo digito.
- Un interprete de formulas puede resolver estas hojas de forma exacta; el adaptador no supera a un metodo determinista en esta tarea.
- No puede establecerse transferencia a formulas arbitrarias ni a libros de trabajo de produccion.
- Un estado final correcto es insuficiente si el parche escribio algun campo que no debia cambiar; el modelo debe respetar la restriccion de no escritura.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no documentado, pero relevante dado que la salida esta restringida a un digito o a la letra X.
- Limitaciones de contexto o idioma: no disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial segun los terminos de dicha licencia, aunque el autor no garantiza su idoneidad para produccion.
- El repositorio ocupa 0.0 GB y registra 19 descargas y 1 like en el momento de la consulta.
- Existe una revision anterior con un estudio de opcion multiple disponible en el historial del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdivyanshu90/looptutor-inkling-adapter
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base usada en entrenamiento: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/fcd43a4241eb71e9f56f5f4d4bb125438cc613d9
- Dataset de entrenamiento: https://huggingface.co/datasets/sdivyanshu90/looptutor-inkling-cases
- Worksheet interactivo: https://huggingface.co/spaces/sdivyanshu90/looptutor-inkling-halo
- Implementacion en GitHub: https://github.com/sdivyanshu90/halo/tree/looptutor-inkling/projects/posttraining
- Revision anterior con estudio de opcion multiple: https://huggingface.co/sdivyanshu90/looptutor-inkling-adapter/tree/290992b0cd2aba5a4ee1847cf1f8c556b218f604
