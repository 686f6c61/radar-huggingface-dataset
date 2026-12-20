# Thuul/Decider-0.8B-web-2-4bit

## Resumen

Decider-0.8B-web-2-4bit es una cuantizacion en 2 y 4 bits del modelo Mapika/decider-0.8b, publicada por el usuario Thuul para su ejecucion en navegador mediante Transformers.js y WebGPU. No es un modelo conversacional: es un modelo de decision que recibe un contexto (texto o JSON), una pregunta y una lista de entre 2 y 255 opciones, y devuelve una probabilidad por opcion en un unico forward pass. La arquitectura subyacente es Qwen3.5 (etiqueta `qwen3_5`), con un cabezal de salida limitado a 255 filas de etiquetas.

El interes de esta build es la relacion tamano/precision: los ficheros ONNX ocupan 399,4 MB frente a los 2.014,0 MB de la version de 16 bits, es decir, 5,0 veces menos descarga, con una precision equivalente dentro del ruido estadistico (84,2 % con el loader opcional y 84,4 % tal cual, frente al 84,0 % del modelo de 16 bits sobre un test privado de 480 decisiones). Esta pensado para clasificacion de texto y toma de decisiones tipadas en el cliente, sin enviar datos a un servidor.

La ficha se basa exclusivamente en la informacion publicada en Hugging Face; los datos no disponibles se indican como tales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5`), transformer con cabezal de clasificacion de 255 etiquetas; no disponible el detalle de capas y dimensiones |
| Parametros totales | 0,8B (segun el nombre del modelo base Mapika/decider-0.8b) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2-bit y 4-bit (ONNX cuantizado, con loader opcional para 2-bit) |
| Idiomas soportados | en, de, fr, it |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (Transformers.js / WebGPU); existe una variante MLX en Thuul/Decider-0.8B-mlx-2-4bit |

## Arquitectura y entrenamiento

El modelo base es Mapika/decider-0.8b, un modelo de 0,8B parametros de la familia Qwen3.5 adaptado como modelo de decision. En lugar de generar texto, el modelo puntua las etiquetas de las opciones en la ultima posicion del prompt y devuelve las probabilidades correspondientes a los logits de esas etiquetas. Para preguntas de eleccion y si/no basta un forward pass; las preguntas de puntuacion (score questions, con 2 a 10 niveles) requieren una fila corta de si/no por nivel, siguiendo el formato del paquete upstream. El cabezal de salida conserva solo 255 filas de etiquetas, lo que fija el maximo de opciones por pregunta.

El dataset asociado es LocalLLaMA/typed-decisions. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre si se aplico RLHF o DPO. La cuantizacion se selecciono entre 57 builds evaluados (16 ejecutados en Chrome y 41 simulados en PyTorch, unas 45 variantes distintas). La build incluye un loader opcional para el kernel de 2 bits de onnxruntime-web, que iguala la velocidad de la version de 16 bits mientras ese kernel no incorpore la correccion correspondiente.

## Capacidades

- Clasificacion de texto y toma de decisiones tipadas: devuelve una probabilidad por opcion para entre 2 y 255 opciones.
- Preguntas de eleccion y si/no en un unico forward pass.
- Preguntas de puntuacion (score questions) con 2 a 10 niveles, mediante una fila si/no por nivel.
- Entrada de contexto en texto o en JSON.
- Multilingue en ingles, aleman, frances e italiano.
- Ejecucion en navegador con WebGPU via Transformers.js.
- No es un modelo de chat: no soporta generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de tickets de soporte en el cliente: el modelo recibe el texto del ticket y una lista de categorias (facturacion, incidencias, devoluciones, etc.) y devuelve la probabilidad de cada una, todo en el navegador del usuario sin enviar datos a un servidor.
- Enrutado de formularios y flujos de decision: dado un estado en JSON y una pregunta, selecciona la siguiente accion entre opciones predefinidas, adecuado para asistentes guiados con arboles de decision.
- Moderacion y etiquetado de contenido en el borde: clasificacion multilingue (en, de, fr, it) de comentarios o mensajes en categorias definidas por la aplicacion, con la ventaja de que los datos no salen del dispositivo.
- Encuestas y evaluaciones con escala: las preguntas de puntuacion de 2 a 10 niveles permiten convertir respuestas abiertas en puntuaciones ordinales mediante filas si/no por nivel.
- Filtrado previo en pipelines de agentes: usar el modelo como primer nivel de decision (por ejemplo, elegir entre herramientas o rutas) antes de invocar un modelo generativo mayor, reduciendo coste y latencia.
- Aplicaciones web offline o con privacidad reforzada: al ejecutarse con WebGPU y Transformers.js, puede integrarse en aplicaciones que no pueden depender de una API remota, con una descarga de unos 420 MB.

## Benchmarks y rendimiento

Los datos disponibles provienen de un test privado de 480 decisiones del autor, con una ejecucion por build en Chrome/WebGPU sobre un Apple M4 Max. La precision del modelo se selecciono sobre el mismo conjunto de 480 items, por lo que su puntuacion es optimista.

| Modelo / build | Tamano | Precision (480 decisiones) | Notas |
|---|---|---|---|
| Decider-0.8B-web-2-4bit (con loader) | 399,4 MB | 84,2 % (404/480) | p = 1,0 frente a 16 bits |
| Decider-0.8B-web-2-4bit (tal cual) | 399,4 MB | 84,4 % (405/480) | p = 0,84 frente a 16 bits |
| Decider-0.8B 16-bit | 2.014,0 MB | 84,0 % (403/480) | Referencia |
| Laya typed-decisions fp16 | 847 MB listados | 51,0 % | Modelo de otro equipo; resultado de su archivo de benchmark (Chrome 158, Apple M5); 76,6 % en su card sobre el benchmark publico en ingles |
| Laya multilingual q4f16 | 190 MB | 47,1 % | Modelo de otro equipo |

En el cuarto en ingles del test, este modelo obtiene 83,3 % frente al 65,8 % de Laya. El error estandar de una precision sobre 480 items es de aproximadamente 1,7 puntos. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Descarga: unos 420 MB (399,4 MB de ficheros ONNX mas unos 20 MB de tokenizer y configuraciones).
- Memoria del navegador tras la carga: aproximadamente 2,0 GiB.
- Ejecucion medida en Chrome con WebGPU sobre un Apple M4 Max; no se han probado otras GPU.
- Latencia por decision: 114,5 ms de mediana con el loader opcional, frente a 111,3 ms de la build de 16 bits; 191,5 ms sin el loader hasta que onnxruntime-web publique la correccion del kernel de 2 bits.
- En un ejemplo corto (prompt breve, 10 llamadas tras 3 de calentamiento), una llamada a `decide` tardo unos 44 ms tal cual y unos 36 ms con el loader.
- Despliegue: Transformers.js 4.3.2 con WebGPU en navegador (modulo ES servido por http/https, no desde `file://`); existe una variante MLX para motores nativos. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision (test 480) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider-0.8B-web-2-4bit | 0,8B | no disponible | 84,2-84,4 % | apache-2.0 | Hugging Face (ONNX, Transformers.js) |
| Mapika/decider-0.8b (16-bit) | 0,8B | no disponible | 84,0 % | no disponible | Hugging Face |
| Laya typed-decisions fp16 | no disponible | no disponible | 51,0 % (test privado); 76,6 % en su card (benchmark publico en ingles) | no disponible | Hugging Face |
| Laya multilingual q4f16 | no disponible | no disponible | 47,1 % | no disponible | Hugging Face |

No se dispone de datos de contexto ni de parametros de las alternativas de Laya. Las cifras de Laya proceden de su archivo de resultados del benchmark (Chrome 158, Apple M5) y de sus README, no de una reejecucion del autor.

## Limitaciones y advertencias

- No es un modelo de chat: no usar `pipeline()` ni `generate()`; el cabezal de salida solo conserva 255 filas de etiquetas.
- Maximo de 255 opciones por pregunta; las preguntas de puntuacion requieren una fila si/no por nivel.
- La precision del 84,2-84,4 % es optimista porque la build se selecciono sobre el mismo test de 480 items; el error estandar es de unos 1,7 puntos.
- Solo se ha medido en Chrome con WebGPU sobre un Apple M4 Max; el rendimiento en otras GPU y navegadores no esta verificado.
- La carga desde el Hub no esta probada; el codigo usa internals (`model.sessions`) de Transformers.js 4.3.2 que pueden cambiar en versiones posteriores.
- Sin el loader opcional, la latencia es de 191,5 ms por decision hasta que onnxruntime-web corrija el kernel de 2 bits.
- Idiomas limitados a en, de, fr, it; no se indica cobertura de espanol.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el de clasificacion erronea: las probabilidades no deben interpretarse como certeza sin calibracion en el dominio de uso.
- No se dispone de informacion sobre sesgos del modelo base ni sobre restricciones adicionales de la licencia apache-2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thuul/Decider-0.8B-web-2-4bit
- Modelo base: https://huggingface.co/Mapika/decider-0.8b
- Variante MLX: https://huggingface.co/Thuul/Decider-0.8B-mlx-2-4bit
- Dataset: LocalLLaMA/typed-decisions (referenciado en la model card; sin URL directa en la informacion disponible)
