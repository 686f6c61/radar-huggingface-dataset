# ThalisAI/solstice-prism-140m-t5gemma2b

## Resumen

Solstice Prism 140M es un codificador de texto (text encoder) desarrollado por ThalisAI que convierte una indicacion de texto (sprite prompt) en la condicionamiento `[64, 2304]` que consume el modelo de generacion de arte pixelado Solstice 62M. Actua como sustituto destilado del codificador de T5Gemma-2b con el que se entreno originalmente Solstice, aproximandolo con aproximadamente el 6 % de su tamano. La ficha corresponde a la version 3 (25 de diciembre de 2026), re-destilada sobre las leyendas del conjunto de entrenamiento mas reciente con un vocabulario ampliado.

El modelo parte de `google/t5gemma-b-b-prefixlm` y se afina mediante destilacion supervisada de la salida del codificador de `google/t5gemma-2b-2b-ul2`. Tras la ampliacion de la tabla de incrustaciones, cuenta con 159,26 M de parametros (321 MB en ONNX fp16) y mantiene la misma interfaz de entrada y salida que las versiones anteriores, con soporte para WebGPU y transformers.js, lo que permite ejecutarlo en el navegador sin descargas con control de acceso.

Su relevancia inmediata es practica: sustituye a un codificador de 2.000 M de parametros por uno de 159 M con una similitud coseno de 0,968 a nivel de token en 346 indicaciones de prueba no vistas, a cambio de una perdida minima frente al modelo profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma (encoder-decoder) adaptado como codificador de texto; afinado sobre `google/t5gemma-b-b-prefixlm` |
| Parametros totales | 159.263.232 (159,0 M en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX fp16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponibles; el vocabulario y los datos de entrenamiento se describen como en ingles |
| Licencia | Gemma Terms of Use (etiqueta `license: gemma`) |
| Formato de pesos | safetensors, ONNX |
| Salida | tensor de condicionamiento `[64, 2304]` |
| Tamano del vocabulario | 85.895 filas de incrustacion (v3) |
| Tamano del repositorio | 5,3 GB |
| Pipeline | feature-extraction |
| Librerias | transformers, transformers.js, WebGPU |

## Arquitectura y entrenamiento

El modelo se construye sobre el bloque T5Gemma `b-b` en configuracion prefix LM y se entrena mediante destilacion del codificador de `google/t5gemma-2b-2b-ul2`. La salida destilada es el tensor `[64, 2304]` que Solstice 62M utiliza como condicionamiento, de modo que Prism no genera texto libre: reproduce el espacio latente del profesor con unas 12,6 veces menos parametros. El checkpoint base declarado en los metadatos del Hub es `google/t5gemma-b-b-prefixlm`, con relacion `finetune`.

La version 3 amplia la tabla de incrustaciones de 57.785 a 85.895 filas, conservando las filas de la version 2 y anadiendo los tokens de las leyendas mas recientes y las 50.000 palabras inglesas mas frecuentes en minuscula y con mayuscula inicial. Las filas nuevas se inicializan a partir de las incrustaciones propias de T5Gemma y se entrenan casi por completo con un conjunto codificado por el profesor de palabras sueltas y frases cortas. Un quinto de cada lote de entrenamiento corresponde a leyendas con cambios de mayusculas o erratas, codificadas tal cual por el profesor. Se reservan los tokens `<unused0>` a `<unused31>` de Gemma como disparadores (triggers) sin significado previo, con fila propia en la tabla, destinados a LoRA y afines que quieran ensenarselos.

Los ultimos datos publicados de la version 3 comparan la similitud coseno de tokens frente a T5Gemma-2b: 0,942 en leyendas con mayusculas tal cual se escribieron (frente a 0,938 en v2), 0,954 con erratas (0,952), 0,974 en minusculas (0,975), 0,968 en las 346 indicaciones no vistas (0,966), 0,968 en leyendas retenidas con clausulas en orden de leyenda (0,962), 0,959 al desplazar el sujeto principal al final (0,953) y 0,983 en indicaciones cortas de objetos no vistos (0,983). El solapamiento de sprites con T5Gemma se mantiene en 0,906. Algunos conjuntos perdieron 0,0012 o menos.

## Capacidades

- Codificacion de indicaciones de texto en condicionamiento latente `[64, 2304]` para el generador Solstice 62M de arte pixelado.
- Destilacion de espacio latente: aproxima el codificador de T5Gemma-2b con 159 M de parametros.
- Robustez a mayusculas y erratas: entrenamiento especifico con un 20 % de leyendas alteradas.
- Cobertura de vocabulario ampliada a 85.895 filas, incluidas palabras inglesas comunes y objetos de fine-tunes nuevos.
- Tokens disparadores reservados (`<unused0>` a `<unused31>`) para fine-tuning y LoRA.
- Inferencia en navegador mediante WebGPU y transformers.js, sin descarga con control de acceso.
- Exportacion a ONNX con entradas y salidas identicas a versiones previas.
- No es un modelo generativo de texto: no produce respuestas, codigo ni razonamiento en lenguaje natural.
- Soporte de tool calling, agentes y modo pensamiento: no disponible.

## Casos de uso

- Generacion de sprites en navegador: el modelo codifica la indicacion del usuario en WebGPU y pasa el tensor a Solstice 62M, sin servidor ni descarga restringida.
- LoRA y fine-tuning de estilos: los tokens `<unused0>` a `<unused31>` permiten asociar conceptos nuevos en un LoRA sin interferir con el vocabulario existente.
- Despliegue ligero en lugar del codificador T5Gemma-2b: reduce el peso del pipeline de 2.000 M a 159 M de parametros con una similitud de token de 0,968.
- Prototipado rapido en demostraciones web: el espacio de Hugging Face incluido permite probar indicaciones en vivo sin instalar dependencias.
- Generacion de variantes controlada por indicacion: la salida de 64 tokens por 2.304 dimensiones permite alimentar pipelines de difusion con ruido compartido para comparaciones controladas.
- Evaluacion de calidad de codificacion: la similitud coseno frente a T5Gemma-2b sirve como metrica de regresion al actualizar el conjunto de captions.

## Benchmarks y rendimiento

| Conjunto de prueba | Prism 140M v2 | Prism 140M v3 |
|---|---|---|
| Leyendas con mayusculas, tal cual | 0,938 | 0,942 |
| Leyendas con erratas | 0,952 | 0,954 |
| Las mismas leyendas en minusculas | 0,975 | 0,974 |
| 346 indicaciones de prueba no vistas | 0,966 | 0,968 |
| Leyendas retenidas, clausulas en orden | 0,962 | 0,968 |
| Sujeto principal desplazado mas tarde | 0,953 | 0,959 |
| Indicaciones cortas de objetos no vistos | 0,983 | 0,983 |
| Solapamiento de sprites con T5Gemma (indicaciones no vistas) | 0,906 | 0,906 |

La metrica es la similitud coseno de tokens frente al codificador de T5Gemma-2b. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 321 MB en ONNX fp16 para los 159,0 M de parametros; el repositorio completo ocupa 5,3 GB.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090) y en cualquier GPU integrada compatible con WebGPU.
- Despliegue en navegador mediante WebGPU y transformers.js, con espacio de demostracion en Hugging Face Spaces.
- Despliegue en servidor con transformers (biblioteca principal del repo) y `trust_remote_code=True`.
- Opciones como vLLM, llama.cpp, Ollama o TGI: no documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Funcion |
|---|---|---|---|---|
| Solstice Prism 140M (v3) | 159,0 M | no disponible | Gemma Terms of Use | Codificador destilado para Solstice 62M |
| Solstice Prism 60M | 71,9 M | no disponible | Gemma Terms of Use | Version mas pequena del mismo codificador |
| T5Gemma-2b-2b-ul2 (codificador) | 2.000 M | no disponible | Gemma Terms of Use | Profesor original de la destilacion |
| T5Gemma-b-b-prefixlm | no disponible | no disponible | Gemma Terms of Use | Checkpoint de partida |

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para chat, generacion de texto, codigo ni razonamiento.
- La salida solo tiene sentido para el generador Solstice 62M; fuera de ese pipeline es un vector latente sin interpretacion directa.
- Los idiomas no estan declarados en los metadatos; los datos de entrenamiento descritos son en ingles.
- Riesgo de deriva respecto a T5Gemma-2b: las perdidas de similitud documentadas llegan a 0,0012 en varios conjuntos, y el solapamiento de sprites se mantiene en 0,906 sobre indicaciones no vistas.
- Los tokens `<unusedN>` solo funcionan correctamente con Prism; en T5Gemma-2b las filas correspondientes estan sin entrenar y son casi identicas.
- Licencia Gemma Terms of Use: uso comercial permitido sujeto a los terminos de Google.
- La interfaz de pantalla y de inferencia no se rompe entre versiones, pero si cambia el tamano de ficheros y la tabla de vocabulario, asi que hay que fijar la revision si se depende de la v2.
- El nombre del repositorio mantiene la clase de tamano v1 (140M) pese a tener 159,0 M de parametros; conviene no confundirlo.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-prism-140m-t5gemma2b
- Demo en Spaces: https://huggingface.co/spaces/ThalisAI/solstice-62m-webgpu
- Modelo de imagen Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Version pequena Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Profesor T5Gemma 2B: https://huggingface.co/google/t5gemma-2b-2b-ul2
- Checkpoint de partida: https://huggingface.co/google/t5gemma-b-b-prefixlm
- Licencia Gemma: https://ai.google.dev/gemma/terms
- Solstice LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/
- Solstice Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Solstice Prompt Library: https://thalismind.github.io/solstice-prompt-library/
