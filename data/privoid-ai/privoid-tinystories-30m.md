# Privoid-ai/Privoid-TinyStories-30M

## Resumen

Privoid-TinyStories-30M es un modelo de lenguaje pequeno (SLM) de 29,9 millones de parametros entrenado completamente desde cero por Privoid-ai. No parte de pesos preentrenados de terceros: el autor desarrollo su propio tokenizador BPE de 8k vocabulario, su propio codigo de modelo con arquitectura Llama y su propio bucle de entrenamiento, partiendo de pesos aleatorios hasta obtener un generador de cuentos en 140 minutos sobre una unica GPU NVIDIA L4. El objetivo es demostrar que un modelo diminuto, entrenado con recursos minimos, puede igualar en calidad de modelado de lenguaje a los modelos TinyStories de Microsoft Research con menos de la mitad de parametros.

El modelo se especializa en generar cuentos cortos y simples en ingles, del tipo que puede leer un nino pequeno, siguiendo la estela del trabajo TinyStories de Microsoft. Su relevancia actual radica en que sirve como referencia reproducible de entrenamiento from-scratch a bajo coste, como banco de pruebas para tecnicas de tokenizacion y arquitectura, y como modelo desplegable en practicamente cualquier hardware, incluidos dispositivos de bajos recursos, gracias a su tamano de repositorio de 0,1 GB y a la disponibilidad de cuantizaciones GGUF desde 32 MB.

La arquitectura es un transformer decoder-only con esquema Llama, contexto corto y licencia Apache 2.0, lo que permite uso comercial sin restricciones. Su rendimiento declarado en bits por byte (0,4768 en la validacion V1 de TinyStories y 0,3759 en la V2 con historias de GPT-4) lo situa a la altura del modelo TinyStories-33M de Microsoft en el split mas estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, esquema Llama (codigo propio, from-scratch) |
| Parametros totales | 29.893.120 (29,9M, incluyendo embeddings) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF disponible (desde 32 MB); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only con esquema Llama, implementada desde cero por el autor sin reutilizar pesos ni codigo de modelos existentes. Incluye un tokenizador SentencePiece/BPE propio con vocabulario de 8k tokens, tambien entrenado desde cero, lo que hace que las comparaciones de perplejidad entre modelos sean menos fiables y que el autor opte por bits por byte como metrica principal, ya que es justa entre tokenizadores distintos.

El entrenamiento se realizo sobre el dataset TinyStories de roneneldan, concretamente sobre la version V2 (solo historias generadas por GPT-4), partiendo de pesos aleatorios. El proceso completo duro 140 minutos en una unica GPU NVIDIA L4. Se eliminaron del conjunto de entrenamiento las historias que aparecian en cualquiera de los dos conjuntos de validacion. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion posteriores al preentrenamiento; se trata de un modelo puramente preentrenado para modelado de lenguaje. Tampoco se detalla el numero total de tokens de entrenamiento ni la composicion exacta del dataset mas alla de la fuente TinyStories V2.

## Capacidades

- Generacion de texto narrativo corto en ingles: cuentos infantiles simples con estructura de principio, desarrollo y desenlace.
- Modelado de lenguaje autoregresivo: predice el siguiente token, lo que permite continuar prompts arbitrarios en el dominio de historias simples.
- Coherencia local a corto plazo: mantiene personajes y objetos dentro de una misma historia breve.
- Generacion con muestreo configurable: la model card demuestra el uso con temperatura 0,7 y top-k 40.
- Compatibilidad con el ecosistema Llama: funciona en transformers, llama.cpp y Ollama.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito.
- Multilingue: solo ingles.

## Casos de uso

- Generacion de cuentos infantiles a demanda: el modelo produce historias cortas y simples en ingles adecuadas para lectores jovenes, con vocabulario controlado y estructura narrativa basica, gracias a su entrenamiento especifico en el corpus TinyStories.
- Prototipado educativo de modelos de lenguaje: sirve para ensenar el ciclo completo de entrenamiento (tokenizador, arquitectura, bucle de entrenamiento) con un coste de computo de 140 minutos en una sola GPU L4.
- Banco de pruebas de tokenizadores: al tener un tokenizador BPE propio de 8k, permite experimentar con decisiones de vocabulario y medir su impacto en bits por byte frente a modelos con tokenizadores distintos.
- Inferencia en dispositivos de bajos recursos: con cuantizaciones GGUF desde 32 MB, puede ejecutarse en moviles, Raspberry Pi o navegadores mediante llama.cpp, para demos de generacion de texto offline.
- Generacion de datos sinteticos simples: puede producir grandes volumenes de historias cortas para aumentar datasets de entrenamiento de modelos mayores o para pruebas de pipelines de NLP.
- Evaluacion comparativa de modelos pequenos: sirve como baseline reproducible en benchmarks de modelado de lenguaje con bits por byte, especialmente en el dominio de historias simples.
- Aplicaciones de juguete y demos interactivas: su latencia baja y su huella minima lo hacen adecuado para demos en vivo, chatbots narrativos simples o instalaciones artisticas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (model-index). Metrica: bits por byte (menor es mejor), sobre 5.000 historias retenidas de cada conjunto de validacion, puntuadas desde su inicio.

| Modelo | Parametros totales | TinyStories V1 validation (split de Microsoft) | TinyStories V2 validation (historias GPT-4) |
|---|---|---|---|
| Privoid-TinyStories-30M | 29,9M | 0,4768 | 0,3759 |
| Microsoft TinyStories-33M | 68,5M | 0,4772 | 0,4389 |
| Microsoft TinyStories-28M | 52,0M | 0,4846 | 0,4392 |
| Microsoft TinyStories-8M | 19,7M | 0,5562 | 0,5113 |

Nota del autor: el modelo se entreno sobre TinyStories V2 (solo GPT-4), mientras que los modelos de Microsoft se entrenaron sobre V1 (mezcla de GPT-3.5 y GPT-4), por lo que la validacion V2 favorece al modelo de Privoid. La validacion V1 es la prueba mas estricta y justa. Los recuentos de parametros son totales, incluyendo embeddings, contados desde los pesos publicados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (29,9M parametros); en torno a 32 MB en las cuantizaciones GGUF mas agresivas.
- GPU recomendadas: cualquier GPU moderna es suficiente; el entrenamiento se realizo en una unica NVIDIA L4. Para inferencia basta con GPU integradas o incluso CPU.
- Cabe en cualquier GPU de consumo: RTX 4090, RTX 3060, GTX 1650, e incluso en GPUs integradas y dispositivos moviles.
- Opciones de despliegue: transformers, llama.cpp, Ollama, text-generation-inference (el modelo declara compatibilidad con endpoints), y cualquier runtime compatible con Llama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera latencia de milisegundos por token en hardware moderno, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits por byte V1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Privoid-TinyStories-30M | 29,9M | no disponible | 0,4768 | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Microsoft TinyStories-33M | 68,5M | no disponible | 0,4772 | no disponible en la informacion | Hugging Face |
| Microsoft TinyStories-28M | 52,0M | no disponible | 0,4846 | no disponible en la informacion | Hugging Face |
| Microsoft TinyStories-8M | 19,7M | no disponible | 0,5562 | no disponible en la informacion | Hugging Face |

El modelo de Privoid iguala al TinyStories-33M de Microsoft en el split V1 con menos de la mitad de parametros y supera a los modelos de 28M y 8M. En el split V2 obtiene el mejor resultado de los cuatro, aunque con la ventaja de haberse entrenado sobre esa misma distribucion.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera cuentos infantiles simples en ingles; no es util para codigo, matematicas, razonamiento complejo ni conversacion general.
- Solo ingles: no soporta castellano ni otros idiomas.
- Riesgo de alucinacion y perdida de coherencia: al ser un modelo de 30M, las historias largas pueden desviarse, repetir frases o introducir elementos incongruentes, como se observa en los ejemplos de la model card.
- Contexto limitado: la longitud de contexto no esta documentada, pero por el diseno del entrenamiento en historias cortas se espera una ventana reducida.
- Sin alineacion: no consta RLHF ni DPO, por lo que no hay garantias de filtrado de contenido inapropiado.
- Sesgos: al entrenarse solo con historias sinteticas de GPT-4 del corpus TinyStories, puede heredar sesgos de ese generador y del estilo narrativo occidental infantil.
- Caveat de evaluacion: la ventaja en la validacion V2 se debe en parte a que el modelo se entreno sobre esa distribucion; la comparacion justa es la V1.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero el modelo no esta pensado para produccion en tareas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-TinyStories-30M
- Repositorio GGUF: https://huggingface.co/Privoid-ai/Privoid-TinyStories-30M-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper TinyStories (Microsoft Research): no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada
