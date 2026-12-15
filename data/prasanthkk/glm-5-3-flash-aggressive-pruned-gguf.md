# PrasanthKK/GLM-5.3-Flash-Aggressive-Pruned-GGUF

## Resumen

GLM-5.3-Flash-Aggressive-Pruned-GGUF es una coleccion de tres builds GGUF podados de forma agresiva del modelo base zai-org/GLM-5.3-Flash, un transformer de tipo mixture-of-experts (MoE) con 161.099.129.758 parametros totales en sus pesos completos. La publica el usuario PrasanthKK bajo licencia MIT, con fecha de creacion 15 de diciembre de 2026, y esta orientada a ejecucion local mediante llama-cpp y Project Maya.

El objetivo de la ficha es reducir el peso en disco de un MoE de gran tamano manteniendo un subconjunto de expertos por bloque: los tres ficheros conservan 8 expertos enrutados activos por token en cada uno de los 42 bloques MoE, pero recortan el numero de expertos disponibles por bloque de 288 a 275, 152 o 144 segun la variante. Los tamanos resultantes son 68,74 GB (E275), 40,56 GB (E152) y 38,72 GB (E144) en GB decimales, lo que permite ejecutar el modelo en un Mac con 24 GB de memoria unificada usando una cache de expertos en memoria y lectura desde SSD.

Es relevante ahora porque demuestra una via practica de llevar un MoE de 161B a hardware de consumo mediante poda estructurada de expertos y cuantizacion Maya-XS, aunque las pruebas de correccion publicadas por el autor muestran fallos claros en aritmetica y codigo con el modo de razonamiento desactivado, por lo que debe tratarse como un experimento y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), 42 bloques MoE, 8 expertos enrutados activos por token por bloque |
| Parametros totales | 161.099.129.758 (pesos completos del modelo base segun metadatos del Hub); el numero de parametros tras la poda no esta disponible |
| Parametros activos | 8 expertos enrutados por token en cada uno de los 42 bloques MoE; el total de parametros activos no esta disponible |
| Longitud de contexto | 4.096 tokens en las pruebas publicadas (configuracion de ejecucion); la longitud maxima nativa del modelo base no esta disponible |
| Tipos de cuantizacion | Maya-XS (variante de cuantizacion experimental preservada en los tres builds); no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama-cpp) |

Variantes publicadas:

| Fichero | Seleccion | Expertos por bloque | Tamano |
|---|---|---:|---:|
| glm-5.3-flash-E275-pruned.gguf | Consenso capa a capa | 275 / 288 | 68,74 GB |
| glm-5.3-flash-E152-pruned.gguf | RCO152 | 152 / 288 | 40,56 GB |
| glm-5.3-flash-E144-pruned.gguf | REAP144 | 144 / 288 | 38,72 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts: 42 bloques MoE, cada uno con 288 expertos enrutados en el original, de los que se activan 8 por token. Los builds publicados aplican poda estructurada de expertos con tres criterios distintos: seleccion por consenso capa a capa (E275, la mas conservadora), RCO152 (E152) y REAP144 (E144, la mas agresiva). Ninguno de los tres incluye la cabeza de borrador MTP (multi-token prediction), por lo que la decodificacion especulativa nativa del modelo base no esta disponible en estos ficheros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por RLHF o DPO. Tampoco se detalla el metodo exacto de cuantizacion Maya-XS mas alla de que es una cuantizacion experimental preservada en los builds. La innovacion principal de esta publicacion no es de entrenamiento, sino de despliegue: Project Maya mantiene una cache de expertos enrutados en memoria unificada y lee del SSD los pesos de expertos ausentes, lo que permite ejecutar el fichero E275 de 68,74 GB en un equipo con 24 GB de memoria, siempre que el GGUF completo quepa en disco.

## Capacidades

- Generacion de texto conversacional en modo texto (los builds eliminan la configuracion de vision del modelo base).
- Razonamiento con modo thinking configurable: el autor usa etiquetas think y parametros como thinking_budget (1024 en el ejemplo) y reasoning_effort ("low" en el ejemplo).
- Instrucciones cortas y directas: los tres modelos respondieron correctamente a una instruccion de una palabra con salida esperada "READY".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision: no incluida en estos builds (se elimina la seccion vision de la configuracion).
- Audio: no disponible.

## Casos de uso

- Experimentacion con poda de MoE en local: utilizar las tres variantes (E275, E152, E144) para comparar el impacto de distintos criterios de seleccion de expertos (consenso capa a capa, RCO152, REAP144) sobre la calidad de generacion en un mismo prompt y con temperatura 0.
- Evaluacion de despliegue de modelos de 161B en hardware de consumo: probar el mecanismo de cache de expertos en memoria unificada con lectura desde SSD de Project Maya en un Apple Silicon de 24 GB, midiendo el efecto de la tasa de aciertos de cache y de la velocidad del SSD en tokens/s.
- Generacion de texto interactiva en terminal o interfaz web local: levantar el servidor de Project Maya en 127.0.0.1:8080 y usar el chat local para conversaciones de hasta 4.096 tokens de contexto con un presupuesto de razonamiento acotado.
- Banco de pruebas de cuantizacion Maya-XS: comparar el comportamiento de la cuantizacion Maya-XS entre variantes podadas y frente a los releases E256 estandar y MTP del mismo autor.
- Investigacion sobre degradacion por poda: usar los smoke tests publicados (multiplicacion 17 x 23, list comprehension en Python) como base para disenar baterias de evaluacion mas amplias que midan la perdida de capacidad aritmetica y de codigo tras la poda.
- Integracion en pipelines de llama-cpp: cargar los GGUF con llama-cpp para tareas de generacion de texto sin requisitos de calidad estrictos, como prototipado de prompts o generacion de texto de relleno en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor solo publica pruebas de humo y velocidades de generacion.

Pruebas de correccion (mismo hardware, contexto 4.096, temperatura 0, limite de 64 tokens de salida, thinking desactivado, una ejecucion por prompt y modelo):

| Prompt | Esperado | E275 | E152 | E144 |
|---|---|---|---|---|
| Seguir una instruccion de una palabra | READY | READY | READY | READY |
| Multiplicar 17 x 23 | 391 | 289 | 289 | Repitio 17 x 23 hasta el limite de tokens |
| Evaluar list comprehension de Python | [0, 4, 16] | [0, 4, 4, 16, 16] | [0, 4, 8, 16] | [0, 2, 4] |

La expresion Python evaluada fue `[x*x for x in range(5) if x%2 == 0]`. El autor advierte que estas pruebas no permiten establecer una clasificacion de calidad ni aislar el efecto de la poda.

Velocidad de generacion interactiva (Project Maya 1.2.16, Apple M5 Pro con 24 GB de memoria unificada, contexto 4.096, microbatch 256, MTP desactivado):

| Variante Maya-XS | Tokens generados | Velocidad de generacion |
|---|---:|---:|
| E275 | 473 | 6,1 tokens/s |
| E152 | 450 | 7,3 tokens/s |
| E144 | 514 | 7,3 tokens/s |

La ejecucion de E275 se interrumpio con SIGINT tras 473 tokens, por lo que su tasa refleja la generacion hasta ese punto. Son tasas de generacion sin procesamiento de prompt, con prompts y longitudes de salida no estandarizados; la velocidad varia con el rendimiento del SSD, los aciertos de cache, la presion de memoria y la longitud de contexto.

## Requisitos de hardware

- VRAM / memoria estimada: los tamanos en disco son 68,74 GB (E275), 40,56 GB (E152) y 38,72 GB (E144). El consumo real depende del runtime, el contexto y la cache de expertos; el autor no publica cifras de memoria pico.
- GPU recomendadas: no disponible. El unico hardware documentado es un Apple M5 Pro con 24 GB de memoria unificada.
- Cabe en GPU de consumo: si, segun el autor, los tres GGUF se ejecutaron en un Mac con 24 GB de memoria unificada mediante cache de expertos en memoria y lectura desde SSD; el fichero completo debe caber en disco y se recomienda SSD rapido. No se documenta ejecucion en RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: llama-cpp (libreria declarada) y Project Maya con backend Metal experimental en Apple Silicon; el ejemplo del autor levanta `serve/server.py --engine maya` en 127.0.0.1:8080. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: 6,1 tokens/s (E275) y 7,3 tokens/s (E152 y E144) en generacion interactiva sobre Apple M5 Pro de 24 GB, contexto 4.096, microbatch 256 y MTP desactivado. La latencia de procesamiento de prompt no esta disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Aggressive-Pruned-GGUF (E275/E152/E144) | 161.099.129.758 en el base; podado a 275, 152 o 144 expertos por bloque | 4.096 en pruebas | 6,1-7,3 tokens/s en M5 Pro 24 GB; fallos en aritmetica y codigo en smoke tests | MIT | GGUF en Hugging Face |
| GLM-5.3-Flash-Pruned-GGUF (E256 estandar y MTP, mismo autor) | Base de 161B; 256 expertos por bloque | no disponible | no disponible | MIT (segun el release enlazado) | GGUF en Hugging Face |
| zai-org/GLM-5.3-Flash (modelo base) | 161.099.129.758 | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los tres modelos fallaron las dos preguntas de aritmetica y Python de las pruebas de humo con el modo thinking desactivado: E275 y E152 devolvieron 289 en lugar de 391, y E144 entro en bucle repitiendo la operacion hasta el limite de tokens; en la list comprehension ninguno devolvio el resultado correcto.
- La poda agresiva de expertos puede degradar capacidades de razonamiento y codigo; el autor indica que las pruebas realizadas no permiten aislar el efecto de la poda ni ordenar la calidad de las variantes.
- Los builds son solo texto: la configuracion de vision del modelo base se elimina.
- No incluyen la cabeza de borrador MTP, por lo que no hay decodificacion especulativa nativa.
- El contexto probado es de 4.096 tokens; la longitud maxima soportada no esta documentada.
- El rendimiento en Apple M5 Pro depende del SSD, de los aciertos de cache y de la presion de memoria; con el fichero E275 de 68,74 GB es necesario que el GGUF completo quepa en disco.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, aunque los fallos aritmeticos observados sugieren respuestas poco fiables en tareas de calculo.
- Idiomas soportados: no disponible.
- Restricciones de licencia: licencia MIT, sin restricciones de uso comercial documentadas en la informacion disponible.
- Etiquetado como experimental por el autor; no se recomienda su uso en produccion sin evaluaciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrasanthKK/GLM-5.3-Flash-Aggressive-Pruned-GGUF
- Fichero E275: https://huggingface.co/PrasanthKK/GLM-5.3-Flash-Aggressive-Pruned-GGUF/resolve/main/glm-5.3-flash-E275-pruned.gguf?download=true
- Fichero E152: https://huggingface.co/PrasanthKK/GLM-5.3-Flash-Aggressive-Pruned-GGUF/resolve/main/glm-5.3-flash-E152-pruned.gguf?download=true
- Fichero E144: https://huggingface.co/PrasanthKK/GLM-5.3-Flash-Aggressive-Pruned-GGUF/resolve/main/glm-5.3-flash-E144-pruned.gguf?download=true
- Release E256 estandar y MTP: https://huggingface.co/PrasanthKK/GLM-5.3-Flash-Pruned-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Project Maya: https://github.com/mw00/project-maya
- Documentacion del backend Metal de Project Maya: https://github.com/mw00/project-maya/blob/main/docs/METAL.md
- Pruebas de humo del autor: https://huggingface.co/PrasanthKK/GLM-5.3-Flash-Aggressive-Pruned-GGUF/blob/main/smoke-tests.json
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
