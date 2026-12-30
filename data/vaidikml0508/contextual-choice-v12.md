# VaidikML0508/contextual-choice-v12

## Resumen

Contextual Choice Prediction V12 es un conjunto de cabezas de prediccion (prediction heads) de 989.820 parametros escalares entrenables, desarrollado por el usuario VaidikML0508, disenado para predecir cual de dos o cuatro respuestas elegira un participante dado un contexto de hechos previos. No es un modelo de lenguaje completo, sino un modulo de re-ranking y personalizacion que se apoya en dos encoders congelados y publicos: Qwen/Qwen3-Reranker-0.6B y sentence-transformers/all-MiniLM-L6-v2.

El modelo se libera como el ganador de una comparacion interna entre 13 versiones, con la mayor precision agregada del estudio. Sin embargo, la mejora sobre una eleccion uniforme es modesta (51,80% frente a 43,68% en el conjunto agregado), y las cabezas solo son utiles dentro del pipeline completo de inferencia; cargar el archivo `v12.safetensors` como modelo de lenguaje independiente fallara.

Es relevante como ejemplo de investigacion reproducible en personalizacion y re-ranking ligero: separa el modelo base congelado de las cabezas entrenables, documenta fusibles cruzados (cross-validation) y publica los parametros de calibracion para cinco folds. El repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas de prediccion (proyeccion, scorer, prior y red de enrutamiento) sobre encoders congelados Qwen/Qwen3-Reranker-0.6B y sentence-transformers/all-MiniLM-L6-v2 |
| Parametros totales | 989.820 parametros escalares entrenables en las cabezas; los encoders base no se incluyen en el repo |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el demo usa un reranker cuantizado compatible con navegador, pero no se especifica el tipo) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (210 tensores float32 en v12.safetensors) y JSON (temperatures.json) |

## Arquitectura y entrenamiento

El sistema combina dos componentes: MiniLM recupera hasta tres pistas (clues) del contexto, y el reranker Qwen3 evalua cada opcion con cero pistas, una pista y pares de pistas. Cada cabeza de prediccion consume la diferencia de logit si/no centrada y los features finales ocultos normalizados, y una red de enrutamiento aprendida mezcla los pronosticos. Las predicciones finales se obtienen promediando seis semillas antes de aplicar la temperatura calibrada del fold.

El entrenamiento se realizo sobre 81 episodios divididos en cinco folds; para cada pregunta registrada solo puntuo el fold mantenido al margen. La version inicial con GRPO acerto 398 preguntas y la V12 final 447, una mejora de 5,68 puntos porcentuales que cubre multiples cambios de modelado. El control emparejado de V12 acerto 446. No se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO adicional. Los logs de entrenamiento y los registros individuales no se han publicado.

## Capacidades

- Prediccion de eleccion entre dos o cuatro opciones de respuesta en funcion de un contexto de hechos.
- Re-ranking de opciones candidatas usando un encoder tipo reranker (Qwen3-Reranker-0.6B) y un recuperador de pistas (MiniLM).
- Personalizacion ligera: la puntuacion puede desplazarse en ambos sentidos segun las pistas personales proporcionadas.
- Enrutamiento aprendido que mezcla pronosticos de distintas combinaciones de pistas.
- Calibracion por fold y por numero de opciones mediante temperaturas especificas.
- Soporte multilingue: solo ingles.
- Tool calling, agentes, vision, audio y modo de razonamiento explicito: no disponibles.

## Casos de uso

- Encuestas y cuestionarios adaptativos: el modelo puede predecir la opcion mas probable de un participante para priorizar preguntas o detectar respuestas atipicas, siempre que se le aporten pistas contextuales (hasta tres) recuperadas por MiniLM.
- Sistemas de recomendacion de encuestas/formularios: usar las cabezas para re-rankear opciones de respuesta segun el perfil del usuario, aprovechando la mezcla de enrutamiento entre combinaciones de pistas.
- Investigacion academica en personalizacion: replicar el benchmark de 81 episodios y cinco folds para estudiar el efecto de diferentes combinaciones de pistas, dado que el autor publica los modelos ganadores y las temperaturas de calibracion.
- Analisis de sesgos de eleccion: comparar las predicciones del modelo con las respuestas reales de participantes en estudios de comportamiento para cuantificar desviaciones; la precision documentada (51,80% agregado) sirve como linea base.
- Prototipos interactivos en navegador: el demo de Hugging Face Spaces integra el reranker cuantizado y permite explorar el comportamiento con entradas nuevas, aunque sin precision medida en ese despliegue.
- Ingenieria de prompts para sistemas de seleccion: usar el pipeline MiniLM + Qwen3-Reranker como componente de re-ranking en tareas de eleccion multiple donde el contexto contenga hechos previos verificables.
- Educacion y evaluacion: como ejemplo didactico de fine-tuning de cabezas sobre modelos congelados y validacion cruzada en cinco folds, representando un caso real de investigacion con trazabilidad de resultados.

## Benchmarks y rendimiento

El autor publica los siguientes resultados sobre el conjunto mantenido al margen en cada fold:

| Tarea mantenida al margen | Preguntas | Correctas | Precision | Adivinar uniformemente |
|---|---:|---:|---:|---:|
| Cuatro opciones | 218 | 74 | 33,94% | 25,00% |
| Dos opciones | 645 | 373 | 57,83% | 50,00% |
| Agregado (pooled) | 863 | 447 | 51,80% | 43,68% |

Nota: el control emparejado de V12 acerto 446 de las mismas preguntas; la version inicial con GRPO acerto 398. La mejora de 5,68 puntos porcentuales respecto a la version inicial cubre multiples cambios de modelado. No hay resultados de MMLU, HumanEval, GSM8K ni otros benchmarks publicados. Ademas, la precision del despliegue en el Space no esta medida independientemente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del reranker base (Qwen3-Reranker-0.6B) y de MiniLM; el reranker de 0,6B en cuantizacion de 4 bits cabe en uso razonable de memoria de GPU consumer, pero no se confirma.
- GPU recomendadas: no disponible.
- Si cabe en GPU consumer: no disponible de forma explicita; existe un demo web con reranker cuantizado para navegador, orientado a entornos de baja capacidad.
- Opciones de despliegue: el autor indica que la implementacion del demo sirve para inferencia en navegador, y que cargar `v12.safetensors` como modelo de lenguaje independiente fallara. No menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: el autor no compara con modelos publicos de la misma tarea (prediccion de eleccion personalizada con re-ranking ligero). Los unicos puntos de referencia son las 13 versiones internas del propio proyecto, de las que V12 obtuvo la mayor precision agregada, y la linea base de adivinanza uniforme (51,80% frente a 43,68%).

## Limitaciones y advertencias

- Precision agregada modesta: 51,80% en el conjunto de evaluacion original, apenas 8,12 puntos porcentuales por encima de adivinar uniformemente; no debe usarse como sistema de decision autonomo.
- Las cabezas no son un modelo de lenguaje: fallaran si se cargan de forma independiente; dependen de los dos encoders congelados.
- Los folds se utilizaron durante el desarrollo, por lo que las cifras publicadas corresponden a una evaluacion mantenida al margen interna y no a un benchmark externo independiente.
- El despliegue del Space usa un reranker cuantizado compatible con navegador y no tiene precision medida; los resultados pueden diferir de los publicados.
- Las pistas personales pueden desplazar la puntuacion en cualquier direccion y la respuesta mas probable puede ser incorrecta. El autor recomienda uso exploratorio y no incluir informacion sensible en ejemplos.
- Licencia no disponible: no se conoce si se permite uso comercial; requisito imprescindible antes de integrar en produccion.
- Solo soporta ingles.
- Sesgos conocidos: no disponibles, pero el modelo aprende de datos de participantes con sesgos de eleccion, y su precision difiere notablemente entre tareas de dos y cuatro opciones (57,83% frente a 33,94%).
- Los control heads, logs de entrenamiento y registros individuales no se han publicado, lo que limita la audibilidad completa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VaidikML0508/contextual-choice-v12
- Demo interactivo: https://huggingface.co/spaces/VaidikML0508/contextual-choice-demo
- Informe de investigacion: https://huggingface.co/VaidikML0508/contextual-choice-prediction
- Codigo de inferencia del demo: https://huggingface.co/spaces/VaidikML0508/contextual-choice-demo/tree/main
- Pesos: https://huggingface.co/VaidikML0508/contextual-choice-v12/resolve/main/v12.safetensors
- Temperaturas de calibracion: https://huggingface.co/VaidikML0508/contextual-choice-v12/resolve/main/temperatures.json
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
