# voodooquant/Eval-Tech2wild-Inkling-2-Mini-W4A16

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha concreta, publicada por el usuario voodooquant bajo el identificador `voodooquant/Eval-Tech2wild-Inkling-2-Mini-W4A16`, es una copia de evaluacion que fija los pesos cuantizados del publisher Tech2wild para una comparacion experimental (PTQR). No se trata de un modelo nuevo, sino de una reempaquetado de pesos ya cuantizados a W4A16.

El checkpoint contiene 26.579.744.256 parametros (aproximadamente 26,6 mil millones) almacenados en cuatro ficheros safetensors que suman 17,1 GB en el repositorio, lo que es coherente con una cuantizacion de 4 bits en los expertos enrutados con activaciones en 16 bits. La arquitectura interna se etiqueta como `inkling2_loop`, un identificador propio del ecosistema del modelo base que no se detalla en la informacion disponible.

La relevancia de esta publicacion es acotada: se trata de una copia de evaluacion con cero descargas y cero likes, creada el 5 de diciembre de 2026. Su interes practico reside en que permite reproducir un experimento de comparacion de cuantizacion (RTN con busqueda de escala por MSE, simetrica, W4A16 en expertos enrutados) sobre los pesos del modelo original de Thinking Machines Lab, bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (identificador del modelo base; detalles no disponibles) |
| Parametros totales | 26.579.744.256 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (expertos enrutados simetricos, RTN con busqueda de escala por MSE); `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (4 shards) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla del identificador `inkling2_loop` asociado al modelo base. La referencia a "expertos enrutados" (routed experts) en la model card sugiere una estructura de mezcla de expertos (MoE), aunque no se confirma el numero de expertos, el ratio de activacion ni el mecanismo de enrutamiento. Tampoco se detalla si incorpora atencion lineal, decodificacion especulativa u otras innovaciones.

Respecto al entrenamiento, esta ficha no aporta datos: no se indica el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO. Lo unico documentado es el proceso de cuantizacion post-entrenamiento aplicado por Tech2wild: cuantizacion RTN (round-to-nearest) con busqueda de escala basada en error cuadratico medio (MSE), simetrica, en formato W4A16 para los expertos enrutados. Los nombres de fichero y el contenido del checkpoint se preservan respecto al release original.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag `conversational`).
- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`), lo que implica entrada visual ademas de textual.
- Capacidades de razonamiento y generacion no verificadas de forma independiente en esta copia.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta poblado).
- Modo thinking, vision o audio adicionales: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el proposito declarado de esta copia es servir de referencia fija para comparar el metodo RTN con busqueda de escala por MSE frente a otras estrategias (por ejemplo PTQR) sobre los mismos pesos. Se usaria cargando el checkpoint y midiendo perplejidad o exactitud en tareas de referencia.
- Reproducibilidad de experimentos: al fijar los pesos en un commit concreto del publisher, permite repetir resultados de evaluacion de forma determinista en pipelines de investigacion.
- Despliegue de un modelo multimodal de ~26,6B en 4 bits: los 17,1 GB del repositorio permiten servir image-text-to-text en una sola GPU de 24 GB con margen para el contexto, algo inviable con los pesos en FP16.
- Prototipado de asistentes que combinan imagen y texto: descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas, siempre que se valide la calidad del checkpoint cuantizado.
- Integracion en pipelines de investigacion con `compressed-tensors`: el formato permite cargar los pesos en frameworks compatibles con cuantizacion comprimida para experimentar con latencia y memoria.
- Base para comparativas de modelos multimodales de tamano medio: util en estudios que necesiten un punto de referencia cuantizado a 4 bits frente a alternativas en FP16 o 8 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 17,1 GB solo para pesos; con overhead de activaciones y cache KV, se recomienda un minimo de 24 GB para contextos moderados.
- GPU recomendadas: A100 40/80 GB, H100, L40S; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) como minimo.
- Cabe en GPU consumer de 24 GB, con margen limitado para contextos largos; en GPUs de 16 GB no cabria sin cuantizacion adicional del resto de componentes.
- Opciones de despliegue: frameworks compatibles con `compressed-tensors` (por ejemplo vLLM o TGI si soportan el esquema W4A16); llama.cpp u Ollama requeririan conversion a GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voodooquant/Eval-Tech2wild-Inkling-2-Mini-W4A16 | 26,6B | no disponible | W4A16 | Apache 2.0 | Hugging Face (copia de evaluacion) |
| Tech2wild/Inkling-2-Mini-W4A16 | 26,6B (presumiblemente) | no disponible | W4A16 | Apache 2.0 | Hugging Face (publisher) |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | pesos originales | Apache 2.0 | Hugging Face (original) |

No se dispone de datos de rendimiento ni de especificaciones de contexto para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es una copia de evaluacion, no un release oficial: cero descargas y cero likes; no debe tratarse como la version canonica del modelo.
- La cuantizacion W4A16 puede degradar la calidad respecto a los pesos originales en FP16/BF16; no se aportan metricas de esa perdida.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad para esta copia.
- El campo de idiomas no esta poblado, por lo que no se puede garantizar cobertura multilingue.
- La licencia Apache 2.0 se hereda del modelo original, pero se indica que tambien aplica la politica de uso aceptable de Thinking Machines Lab; conviene revisarla antes de un uso comercial.
- Los detalles de arquitectura, contexto y entrenamiento no estan documentados en esta ficha; para produccion debe consultarse la model card del publisher y del modelo original.
- Al ser un checkpoint cuantizado con `compressed-tensors`, requiere frameworks con soporte especifico; no es cargable directamente en todas las herramientas de inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/voodooquant/Eval-Tech2wild-Inkling-2-Mini-W4A16
- Model card del publisher: https://huggingface.co/Tech2wild/Inkling-2-Mini-W4A16/blob/88dbe19ae2f9db291c78ba29db9476f7274de7ac/README.md
- Ficheros originales en el commit 88dbe19ae2: https://huggingface.co/Tech2wild/Inkling-2-Mini-W4A16/tree/88dbe19ae2f9db291c78ba29db9476f7274de7ac
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
