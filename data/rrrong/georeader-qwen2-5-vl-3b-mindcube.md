# RRRong/GeoReader-Qwen2.5-VL-3B-MindCube

## Resumen

GeoReader-Qwen2.5-VL-3B-MindCube es un ajuste fino del modelo vision-lenguaje Qwen2.5-VL-3B-Instruct desarrollado por RRRong (Rong Li y colaboradores) para razonamiento espacial y geometria en imagenes. El modelo forma parte del proyecto GeoReader, que introduce un componente de geometria latente (denominado DA3) combinado con el VLM base para mejorar tareas de razonamiento espacial que los modelos vision-lenguaje genericos resuelven con dificultad.

El modelo se evalua sobre el benchmark MindCube-Tiny, orientado a preguntas de rotacion, posicion relativa ("among") y disposicion espacial ("around") de objetos en escenas. Segun la model card, alcanza un 87,14% de acierto global (915/1.050), frente al 68,57% de un SFT vanilla del mismo modelo base con los mismos datos, lo que supone una mejora de 18,57 puntos porcentuales.

El checkpoint incluye el VLM, el modulo Reader y el inyector de geometria, junto con su configuracion y ficheros de procesador. Esta pensado para cargarse a traves de los entrypoints de GeoReader, no como un modelo Qwen2.5-VL estandar, y su licencia es qwen-research, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen2.5-VL-3B) con modulo Reader e inyector de geometria DA3 |
| Parametros totales | 3B en el VLM base; total del checkpoint no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | qwen-research (license: other) |
| Formato de pesos | no disponible (repo de 8,7 GB en PyTorch; probablemente safetensors, no confirmado) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer vision-lenguaje, y le anade un componente de geometria latente denominado DA3 junto con un modulo Reader y un inyector que integran informacion geometrica en el proceso de razonamiento del VLM. El checkpoint publicado incluye el VLM, el Reader y el inyector, con su configuracion y ficheros de procesador asociados.

El entrenamiento de la etapa 2 (stage 2) se realiza sobre el paquete de datos MindCube: 10.000 pares de pregunta-respuesta oficiales con respuestas de tipo answer-only, durante 10 epocas, con una sola GPU, batch size 1, learning rate 2e-5 y 100 pasos de warmup. El modelo vanilla SFT de comparacion se entrena con los mismos 10.000 QA y los mismos ajustes, pero sin el componente de geometria, lo que permite aislar la contribucion del modulo DA3. No se detalla en la informacion disponible la composicion completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Razonamiento espacial sobre imagenes: rotacion mental de objetos, relaciones de posicion ("among") y disposicion espacial ("around").
- Comprension de imagen y texto (image-text-to-text) heredada de Qwen2.5-VL-3B-Instruct.
- Generacion de respuestas conversacionales de tipo answer-only para preguntas de benchmark espacial.
- Integracion de geometria latente mediante el modulo DA3 para mejorar la precision en tareas espaciales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales (thinking mode, vision, audio): vision si; thinking mode y audio no disponibles.

## Casos de uso

- Evaluacion de razonamiento espacial en investigacion: el modelo sirve como referencia para medir la mejora de un VLM con geometria latente frente a un SFT vanilla en el benchmark MindCube-Tiny, con categorias Rotation, Among y Around.
- Robotica y manipulacion: para interpretar la disposicion relativa de objetos en una escena ("among", "around") antes de planificar una accion, aprovechando la mejora de mas de 20 puntos en esas categorias.
- Navegacion asistida y comprension de escenas: responder preguntas sobre donde esta un objeto respecto a otro o como cambia su posicion al rotar el punto de vista.
- Analisis de imagenes en entornos controlados: tareas de inspeccion donde la relacion espacial entre elementos es critica y el vocabulario esta en ingles.
- Reproduccion de experimentos: el checkpoint y el dataset permiten replicar los resultados publicados mediante `evaluate.py` con la receta `mindcube_da3_qwen25_3b`.
- Prototipado de pipelines vision-lenguaje con modulos de geometria: sirve como base para experimentar con el inyector DA3 en otras tareas espaciales.

## Benchmarks y rendimiento

Resultados en MindCube-Tiny (precision en %), comparando GeoReader con un SFT vanilla entrenado con los mismos datos y ajustes:

| Categoria | Vanilla SFT | GeoReader | Ganancia |
|:--|:--:|:--:|:--:|
| Rotation | 58,50 | 60,50 | +2,00 |
| Among | 71,67 | 93,83 | +22,16 |
| Around | 69,20 | 92,40 | +23,20 |
| Global | 68,57 | 87,14 | +18,57 |

El resultado global corresponde a 915 aciertos sobre 1.050 preguntas. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 8,7 GB, por lo que en fp16 el VLM de 3B mas los modulos adicionales requeriran probablemente mas de 8 GB.
- GPU recomendadas: el entrenamiento se realizo con una sola GPU; no se especifica el modelo. Para inferencia se puede usar una GPU con al menos 16 GB de VRAM como referencia orientativa, aunque no esta confirmado.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB, sujeto a verificacion; no confirmado.
- Opciones de despliegue: carga mediante los entrypoints de GeoReader y `evaluate.py`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MindCube-Tiny global | Licencia | Disponibilidad |
|:--|:--:|:--:|:--:|:--|:--|
| GeoReader-Qwen2.5-VL-3B-MindCube | 3B (VLM base) | no disponible | 87,14% | qwen-research | Hugging Face |
| Qwen2.5-VL-3B-Instruct (SFT vanilla, mismos datos) | 3B | no disponible | 68,57% | qwen-research | Hugging Face |
| Qwen2.5-VL-3B-Instruct (base sin ajuste) | 3B | no disponible | no disponible | qwen-research | Hugging Face |

La comparativa con otros modelos de razonamiento espacial de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al heredar Qwen2.5-VL-3B-Instruct puede arrastrar sesgos del modelo base.
- Riesgo de alucinacion: inherente a los modelos vision-lenguaje; no se han publicado tasas de alucinacion.
- Limitaciones de contexto o idioma: solo se declara soporte de ingles; la longitud de contexto no esta disponible.
- Restricciones de licencia: licencia qwen-research, que restringe el uso comercial; los componentes de modelo y dataset conservan sus licencias de origen.
- El checkpoint no es un Qwen2.5-VL estandar: debe cargarse mediante los entrypoints de GeoReader, no con el pipeline habitual de transformers.
- Los resultados reportados se limitan a MindCube-Tiny; no hay evidencia publicada de generalizacion a otros benchmarks.
- Para evaluar es necesario descargar y extraer el dataset enlazado previamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RRRong/GeoReader-Qwen2.5-VL-3B-MindCube
- Dataset: https://huggingface.co/datasets/RRRong/GeoReader-MindCube
- Codigo: https://github.com/iris0329/GeoReader
- Paper: https://arxiv.org/abs/2610.18694
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
