# rabiskrl/gemma-3-270m-rk-kod-20tok

## Resumen

`rabiskrl/gemma-3-270m-rk-kod-20tok` es un ajuste fino experimental del modelo base `google/gemma-3-270m` desarrollado por el usuario rabiskrl en el marco de una tarea denominada "Magibu Görev 04". El objetivo concreto no es mejorar las capacidades generales del modelo, sino demostrar que es posible ensenar a un modelo de lenguaje pequeno un conjunto de 20 tokens nuevos correspondientes a palabras frecuentes del turco en el dominio de la programacion, que el tokenizador original de Gemma fragmentaba en varios subwords. Se trata, por tanto, de un experimento de extension de vocabulario y ajuste selectivo de embeddings.

El modelo conserva la arquitectura y el tamano del Gemma 3 270M original (268.113.536 parametros) y anade 23 entradas al vocabulario (de 262.145 a 262.168 identificadores), correspondientes a 20 palabras turcas mas los merges asociados. Durante el entrenamiento se congelaron todos los parametros del modelo salvo las tarjetas de embedding de los tokens nuevos, que se inicializaron con la media de los embeddings de sus fragmentos constituyentes (FVT) y se entrenaron durante 800 pasos en una GPU T4 durante aproximadamente 5 minutos.

Es relevante ahora porque documenta de forma cuantitativa y reproducible una tecnica de bajo coste para adaptar tokenizadores a dominios o idiomas concretos sin reentrenar el modelo completo, con mediciones de uso de los nuevos tokens (94 % de acierto en la escritura de las palabras objetivo) y de degradacion en otras tareas (inferior al 1 % en codigo, ingles y turco general). No obstante, al ser un modelo base sin SFT, no es un asistente conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3, variante de texto `gemma3_text`) |
| Parametros totales | 268.113.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Gemma 3 270M base) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Gemma (terminos de uso de Google Gemma) |
| Formato de pesos | safetensors |
| Vocabulario | 262.168 tokens (262.145 originales + 23 entradas nuevas) |
| Tamano del repositorio | 1,1 GB |
| Modelo base | google/gemma-3-270m |
| Dataset de ajuste | berhaan/Turkish-CodeAlpaca-20k |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m`, un transformer decoder-only de la familia Gemma 3 en su variante de texto (`gemma3_text`), con 268 millones de parametros. Sobre esa base, el autor realizo una extension del tokenizador: selecciono automaticamente las 20 palabras del turco mas frecuentes en las preguntas del dataset `berhaan/Turkish-CodeAlpaca-20k` que el tokenizador de Gemma fragmentaba en al menos dos piezas, y las anadio al vocabulario mediante pasos de merge. La lista completa es: `oluşturun, yazın, Verilen, Aşağıdaki, sorgusu, programı, dize, döndüren, bulmak, fonksiyonu, sayının, yazdıran, yazdırmak, tamsayı, oluşturmak, dizeyi, verildiğinde, sayısını, tasarlayın, toplamını`. El vocabulario paso de 262.145 a 262.168 identificadores, sin colisiones de ID y manteniendo la segmentacion original para ingles y codigo.

El entrenamiento consistio en congelar el modelo completo y ajustar unicamente las tarjetas de embedding de los tokens nuevos, inicializadas con la media de los embeddings de sus fragmentos (FVT). Se ejecutaron 800 pasos en una GPU T4 (aproximadamente 5 minutos) sobre el dataset Turkish-CodeAlpaca-20k, del que se reservaron 300 preguntas como conjunto de evaluacion no visto. El autor verifico que ninguna tarjeta de embedding preexistente cambio. No se aplico SFT ni RLHF/DPO: el modelo sigue siendo un modelo base que continua texto, no un asistente que responde preguntas.

## Capacidades

- Continuacion de texto en turco e ingles, con especial atencion al dominio de programacion en turco.
- Generacion de los 20 tokens nuevos como piezas unicas: tras el ajuste, el modelo los emplea en el 94 % de las ocasiones en que escribe la palabra objetivo (203 de 217 apariciones en el conjunto de evaluacion).
- Escritura de codigo en el contexto de preguntas de programacion en turco (el dataset de ajuste empareja preguntas en turco con respuestas en codigo).
- Capacidad multilingue limitada a turco e ingles, heredada del modelo base.
- No soporta tool calling ni function calling de forma nativa (no se documenta en la model card).
- No soporta modo agente ni razonamiento multi-paso estructurado (es un modelo base sin SFT).
- No dispone de modo thinking, vision ni audio (variante exclusivamente de texto).
- No es un modelo conversacional: no mantiene dialogos multi-turno ni sigue instrucciones de sistema.

## Casos de uso

- Investigacion sobre extension de tokenizadores: el modelo sirve como referencia reproducible para estudiar como afecta la adicion de tokens de dominio a un modelo pequeno, con mediciones de uso por token y de degradacion en tareas ajenas.
- Preprocesamiento y prototipado de pipelines de codigo en turco: puede emplearse para continuar fragmentos de preguntas tecnicas en turco y generar esqueletos de codigo, aprovechando que las palabras clave del dominio se emiten como tokens unicos y reducen la longitud de salida.
- Experimentos de eficiencia de tokenizacion: al convertir palabras frecuentes en un solo token, se reduce el numero de tokens generados para el mismo texto, lo que permite medir el impacto en latencia y coste en tareas de continuacion en turco.
- Generacion de documentacion tecnica en turco: el modelo puede continuar descripciones de funciones o enunciados de ejercicios de programacion, aunque requiere revision humana por su tamano reducido.
- Base para ajustes posteriores (SFT): al conservar intactos los pesos originales salvo los embeddings nuevos, es un punto de partida adecuado para quien quiera aplicar SFT sobre Gemma 3 270M con un tokenizador adaptado al turco tecnico.
- Evaluacion de tecnicas de inicializacion de embeddings (FVT): util en entornos academicos para comparar estrategias de inicializacion de tokens nuevos frente a alternativas como la inicializacion aleatoria o la media ponderada.
- Pruebas de regresion de tokenizadores: permite verificar que la extension de vocabulario no rompe la segmentacion de codigo o de ingles en pipelines existentes.

## Benchmarks y rendimiento

Los datos disponibles son mediciones internas del autor, no benchmarks estandarizados (MMLU, HumanEval, GSM8K). Se presentan tal cual:

| Medicion | Antes del entrenamiento | Despues del entrenamiento |
|---|---|---|
| Palabra objetivo escrita | 50 | 217 |
| Escrita con el token nuevo | 2 | 203 |
| Ratio de uso del token nuevo | 4 % | 94 % |

Uso por palabra tras el entrenamiento (seleccion de las mas relevantes):

| Palabra | Apariciones en el examen | Escrita por el modelo | Con token nuevo | Ratio |
|---|---|---|---|---|
| oluşturun | 88 | 55 | 53 | 96 % |
| yazın | 84 | 41 | 39 | 95 % |
| sorgusu | 21 | 15 | 15 | 100 % |
| döndüren | 14 | 15 | 15 | 100 % |
| bulmak | 19 | 20 | 19 | 95 % |
| toplamını | 8 | 22 | 20 | 91 % |
| sayının | 10 | 7 | 1 | 14 % |
| Verilen | 35 | 0 | 0 | no aplica |
| Aşağıdaki | 35 | 0 | 0 | no aplica |
| programı | 10 | 0 | 0 | no aplica |
| fonksiyonu | 9 | 0 | 0 | no aplica |
| tasarlayın | 10 | 0 | 0 | no aplica |

Degradacion en otras tareas (bits por caracter; positivo indica empeoramiento):

| Texto | Cambio |
|---|---|
| Codigo puro | +0,14 % |
| Ingles | +0,01 % |
| Turco general | +0,39 % |
| Preguntas de codigo en turco | -11 % (mejora) |

Prueba cualitativa con 18 entradas (longitud 60 tokens, decodificacion greedy): en 10 ejemplos normales se uso el token nuevo 29 veces (en 9 de los 10 ejemplos); en 4 ejemplos de mayusculas/minusculas, 7 veces; en 4 ejemplos trampa (texto no relacionado con codigo), 1 vez.

## Requisitos de hardware

- VRAM estimada para inferencia: con 268 millones de parametros, en fp16 requiere aproximadamente 0,6 GB solo para pesos; en fp32, unos 1,1 GB. Con cache KV y overhead, menos de 2 GB en la mayoria de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor entreno en una NVIDIA T4. Una RTX 3060, RTX 4060, RTX 4090 o incluso una GTX 1650 con 4 GB pueden ejecutar el modelo.
- Cabe holgadamente en GPU consumer y en CPU (inferencia en CPU viable por el reducido tamano).
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), y conversiones a GGUF para llama.cpp u Ollama no documentadas pero tecnicamente posibles.
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento de 800 pasos en T4 duro aproximadamente 5 minutos, lo que da una idea del reducido coste computacional, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| rabiskrl/gemma-3-270m-rk-kod-20tok | 268 M | no disponible | tr, en | Gemma | Modelo base con 20 tokens turcos anadidos; sin SFT |
| google/gemma-3-270m | 270 M | no disponible en la informacion | multilingue (familia Gemma 3) | Gemma | Modelo base original; tokenizador sin los 20 tokens turcos |
| Qwen2.5-0.5B | 0,5 B | 32.768 tokens (segun documentacion publica de Qwen) | multilingue | Apache 2.0 | Alternativa de tamano similar con mejor soporte multilingue y licencia permisiva |
| SmolLM2-360M | 360 M | 8.192 tokens (segun documentacion publica) | principalmente ingles | Apache 2.0 | Alternativa de tamano comparable orientada a ingles |

La comparacion con Qwen2.5-0.5B y SmolLM2-360M se basa en caracteristicas publicas de esos modelos; no se dispone de comparaciones de rendimiento directas con el modelo de rabiskrl en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin SFT: no responde preguntas de forma fiable, no mantiene dialogos ni sigue instrucciones; solo continua texto. Los ejemplos de la model card se generan iniciando la entrada con "Soru: ...".
- Tamano muy reducido (268 M): capacidad limitada de razonamiento, matematicas y generacion de codigo complejo; propenso a errores factuales y de sintaxis.
- Alucinacion: como todo modelo de lenguaje, puede generar contenido incorrecto; el riesgo es mayor por su reducido tamano y la ausencia de ajuste por instrucciones.
- Cobertura desigual de los tokens nuevos: algunas palabras apenas se emiten con el token nuevo (`sayının` solo en el 14 % de las apariciones) y otras no se generan nunca (`Verilen`, `Aşağıdaki`, `programı`, `fonksiyonu`, `tasarlayın`).
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada; el dataset de ajuste (Turkish-CodeAlpaca-20k) puede introducir sesgos de dominio y de estilo.
- Limitaciones de idioma: el ajuste se centra en turco tecnico; el rendimiento en otros dominios o idiomas no se ha evaluado mas alla de las pruebas de degradacion.
- Restricciones de licencia: la licencia Gemma impone condiciones de uso comercial y de redistribucion que deben revisarse antes de un despliegue en produccion.
- El modelo no ha sido validado en produccion; las mediciones son internas del autor, con conjuntos de evaluacion pequenos (150 preguntas, 18 entradas cualitativas) y sin comparacion con benchmarks estandarizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rabiskrl/gemma-3-270m-rk-kod-20tok
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Dataset de ajuste: https://huggingface.co/datasets/berhaan/Turkish-CodeAlpaca-20k
