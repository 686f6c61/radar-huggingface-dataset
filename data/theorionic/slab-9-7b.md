# theorionic/slab-9.7b

## Resumen

slab-9.7b es un modelo de lenguaje preentrenado de 9.750 millones de parametros desarrollado por TheOrionic, un laboratorio de investigacion. Se trata de un modelo base (no conversacional) disenado para completar texto, con una mezcla de datos sesgada hacia codigo, texto en ingles, matematicas y texto indico. Su interes reside en una arquitectura poco convencional: combina un backbone transformer compacto de 1.290 millones de parametros con una "memoria entrenada" de 8.460 millones de parametros que sustituye el bloque feed-forward en dos de sus capas.

La memoria no almacena texto, sino parametros: en cada capa de memoria, un router selecciona 4 slabs (tablas de 4.096 filas de clave y valor entrenadas) por token, y el token atiende sobre las filas de esos slabs. En total hay 17 slabs con 7.168 filas. El modelo se entreno sobre 399.000 millones de tokens con una longitud de contexto de 4.096 tokens y un tokenizador BPE a nivel de byte de 65.536 entradas.

Es relevante como objeto de estudio arquitectonico: propone separar capacidad (memoria) de computo (backbone), y se distribuye con pesos en formato msgpack de Flax, no en safetensors, por lo que requiere un motor propio (mpengine, escrito en Rust) en lugar del ecosistema Transformers habitual. No se ha ejecutado en ese motor ni se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y capas de memoria con enrutado por slabs (sustituyen el feed-forward en 2 capas) |
| Parametros totales | 9.750 millones (1.290 M backbone + 8.460 M memoria) |
| Parametros activos | No es MoE clasico; por token se activan 4 slabs de 4.096 filas en cada capa de memoria (no se especifica el numero exacto de parametros activos) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | q8 en el flujo de conversion de mpengine; no se documentan otras |
| Idiomas soportados | Ingles e hindi (indicado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | msgpack (parametros Flax en 3 archivos, 22 GB en total); tokenizer.json |

## Arquitectura y entrenamiento

El modelo tiene 26 capas con anchura 2.048 y 16 cabezas de atencion. En dos de esas capas, el bloque feed-forward se reemplaza por una capa de memoria: un router elige 4 slabs por token y el token atiende sobre las 4.096 filas de clave y valor de cada slab elegido. Hay 17 slabs en total, con 7.168 filas. La memoria contiene parametros entrenados, no texto almacenado, de modo que funciona como una forma de capacidad parametrizada con acceso disperso. La model card menciona la opcion `--slab-rows 32` para leer solo 32 filas de cada slab, pero advierte que los pesos no se entrenaron para ello y no se ha medido la perdida en ese regimen.

El entrenamiento uso 399.000 millones de tokens de codigo, ingles, matematicas y texto indico procedentes de datasets publicos. Se eliminaron documentos que reivindican una identidad de modelo o que solapan con benchmarks conocidos de codigo y matematicas. No se menciona RLHF ni DPO: es un modelo puramente preentrenado. La perdida en held-out fue de 1,329 en el paso 94.156, aunque los pesos publicados corresponden al paso 95.130; el entrenamiento se detuvo aproximadamente a la mitad de la longitud planificada. Se uso una sola semilla y conjuntos de test pequenos. El entrenamiento conto con TPUs de Google a traves del programa TRC.

## Capacidades

- Generacion de texto por completado (modelo base, no chat): continua un prompt dado.
- Generacion y completado de codigo, dado el sesgo del corpus de entrenamiento hacia codigo.
- Razonamiento matematico basico derivado de la mezcla de datos de matematicas.
- Capacidades multilingues limitadas a ingles e hindi.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni de razonamiento multi-paso.
- No dispone de modo thinking, vision ni audio.
- No ha recibido entrenamiento de seguridad ni de alineacion conversacional.

## Casos de uso

- Autocompletado de codigo en editor: el sesgo del corpus hacia codigo y su contexto de 4.096 tokens permiten completar funciones y bloques dentro de un archivo, siempre que se integre mediante mpengine y no mediante un servidor de inferencia estandar.
- Generacion de texto tecnico en ingles: redaccion de documentacion y parrafos descriptivos por completado de prompt, adecuado por el volumen de texto ingles del entrenamiento.
- Experimentacion en arquitecturas de memoria: util como banco de pruebas para investigadores que quieran estudiar el enrutado por slabs y comparar backbone compacto frente a memoria grande.
- Generacion de texto en hindi: completado de frases y parrafos en hindi dentro de las capacidades del corpus indico, con las limitaciones propias de un modelo base.
- Generacion de enunciados y ejercicios de matematicas: el modelo puede producir problemas y soluciones por completado, util para crear material de practica (con revision humana obligatoria).
- Investigacion sobre eficiencia de inferencia: la opcion de leer solo 32 filas por slab abre una linea de estudio sobre el equilibrio entre coste de lectura y calidad, aunque sin mediciones publicadas.
- Preentrenamiento base para ajuste posterior: al ser un modelo base con licencia Apache 2.0, puede servir de punto de partida para fine-tuning en dominios concretos, asumiendo la necesidad de adaptar el pipeline a mpengine.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta perdida en held-out de 1,329 en el paso 94.156, con pesos del paso 95.130, y senala explicitamente que no se ejecuto ningun benchmark sobre el modelo.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 22 GB en precision original (formato msgpack de Flax); en q8 la huella se reduce aproximadamente a la mitad, en torno a 11-12 GB, aunque no se documenta la cifra exacta.
- GPU recomendadas: no disponibles de forma oficial; por tamano, una A100 de 40 GB o 80 GB, o una H100, cubren los pesos sin cuantizar con holgura.
- GPU de consumo: con cuantizacion q8 podria caber en una RTX 4090 (24 GB) o similar, pero no hay validacion publicada.
- Opciones de despliegue: exclusivamente mpengine (Rust), compilado con `cargo build --release`; el flujo es convertir los pesos con `mpe convert` y generar con `mpe generate`. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card indica que los pesos ni siquiera se han ejecutado en mpengine.

## Comparativa con modelos similares

No hay datos de benchmarks que permitan una comparacion de rendimiento fiable. La siguiente tabla compara solo caracteristicas estructurales con alternativas de tamano proximo.

| Modelo | Parametros | Contexto | Licencia | Formato / ecosistema |
|---|---|---|---|---|
| slab-9.7b | 9,75 B (1,29 B backbone + 8,46 B memoria) | 4.096 | Apache 2.0 | msgpack / mpengine |
| Llama 3.1 8B | 8 B | 128.000 | Llama 3.1 Community | safetensors / Transformers, vLLM, llama.cpp |
| Mistral 7B v0.3 | 7,2 B | 32.000 | Apache 2.0 | safetensors / Transformers, vLLM, llama.cpp |
| Gemma 2 9B | 9 B | 8.192 | Gemma Terms of Use | safetensors / Transformers, vLLM |

La comparacion de rendimiento no esta disponible para slab-9.7b. Frente a estas alternativas, destaca por una arquitectura experimental y un ecosistema de despliegue muy restringido, y queda por detras en longitud de contexto y en madurez de herramientas.

## Limitaciones y advertencias

- Modelo base sin alineacion: no es un modelo de chat y no ha recibido entrenamiento de seguridad ni evaluacion; las salidas pueden ser incorrectas, inseguras u ofensivas.
- Riesgo de alucinacion alto por ausencia de ajuste y por un entrenamiento detenido a la mitad de lo planificado.
- Entrenamiento con una sola semilla y conjuntos de test pequenos: la fiabilidad de las metricas reportadas es limitada.
- Contexto corto (4.096 tokens) frente a los 32.000-128.000 de modelos contemporaneos de tamano similar.
- Cobertura idiomatica reducida a ingles e hindi; no se documenta castellano.
- Ecosistema de inferencia restringido a mpengine; no hay integracion con vLLM, llama.cpp, Ollama ni TGI, lo que complica el despliegue en produccion.
- Los pesos no se han ejecutado en mpengine segun la propia model card, por lo que su funcionamiento practico no esta verificado publicamente.
- La opcion de lectura parcial de slabs (`--slab-rows 32`) no fue entrenada y su impacto en la calidad no se ha medido.
- Licencia Apache 2.0 permite uso comercial, pero deben revisarse los terminos de los datasets publicos de origen.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theorionic/slab-9.7b
- Motor de inferencia mpengine: https://github.com/theorionic/mpengine
