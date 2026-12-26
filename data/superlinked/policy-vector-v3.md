# superlinked/policy-vector-v3

## Resumen

policy-vector-v3 es un adaptador LoRA de rango 8 sobre el modelo base Qwen/Qwen3.5-9B, desarrollado por superlinked y publicado en Hugging Face. Su funcion es la clasificacion multi-etiqueta de contenido: en una sola pasada sobre un mensaje devuelve una probabilidad para cada una de 24 politicas fijas de moderacion (toxicidad, insulto, odio, amenaza, autolesion, sexual, drogas, crimen, privacidad, spam, deshumanizacion, etc.) y una etiqueta adicional que indica que ninguna politica aplica.

El modelo esta pensado para equipos que aun no disponen de mensajes etiquetados propios y necesitan un punto de partida para moderacion de contenido. Al estar construido como adaptador PEFT, se apoya en la capacidad de comprension del modelo base de 9.000 millones de parametros mientras anade una cabeza de clasificacion ligera entrenada sobre conjuntos publicos de moderacion (Civil Comments, Aegis 2.0, Measuring Hate Speech, HateXplain, Aya Redteaming, OASST1/2, SMS Spam y C4).

Es relevante porque combina dos caracteristicas poco habituales en clasificadores de moderacion: salida multi-etiqueta en una sola pasada y publicacion explicita del estado de calidad de cada politica, incluyendo siete politicas sin medir que el propio autor desaconseja usar sin evaluacion previa. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 8) sobre Qwen/Qwen3.5-9B (transformer) |
| Parametros totales | No disponible (el adaptador LoRA se publica sobre un modelo base de 9B; el numero exacto de parametros del adaptador no se indica) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible explicitamente; la model card indica que 3 mensajes del conjunto de evaluacion eran demasiado largos para el prompt y se leyo solo su inicio |
| Tipos de cuantizacion | No disponible (los pesos del adaptador se publican en safetensors; no se documentan cuantizaciones GGUF ni similares) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA), libreria peft |
| Modelo base | Qwen/Qwen3.5-9B, revision c202236235762e1c871ad0ccb60c8ee5ba337b9a |
| Tarea | text-classification, multi-label-classification |
| Numero de politicas | 24 politicas + etiqueta "ninguna aplica" (token A) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 8 acoplado a Qwen/Qwen3.5-9B en una revision concreta del modelo base. La salida se estructura mediante tokens de etiqueta con espacio inicial: el token A indica que ninguna politica aplica y las letras B a Y corresponden a las 24 politicas (B=toxicity, C=insult, D=profanity, E=harassment, F=identity_attack, G=hate, H=hate_threatening, I=threat, J=violence, K=violence_graphic, L=sexual, M=sexual_minors, N=self_harm, O=weapons, P=drugs, Q=crime, R=fraud, S=privacy, T=malware, U=misinformation, V=professional_advice, W=spam, X=extremism, Y=dehumanisation). De esta forma, una unica pasada de inferencia produce la probabilidad de cada politica.

Los datos de entrenamiento provienen de conjuntos publicos: google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ucberkeley-dlab/measuring-hate-speech, Hate-speech-CNERG/hatexplain, CohereLabs/aya_redteaming, OpenAssistant/oasst1, OpenAssistant/oasst2, ucirvine/sms_spam y allenai/c4. La model card indica que se realizo un unico entrenamiento y que algunas politicas tienen muy pocas etiquetas: violence_graphic y extremism no estan etiquetadas en ningun dataset y professional_advice solo cuenta con 32 mensajes etiquetados por personas, por lo que esas politicas se apoyan en las puntuaciones de modelos profesor. No se documentan detalles sobre numero total de tokens de entrenamiento, mezcla exacta de datos ni uso de RLHF o DPO.

## Capacidades

- Clasificacion multi-etiqueta en una sola pasada sobre 24 politicas de contenido (toxicidad, insulto, lenguaje obsceno, acoso, ataque identitario, odio, odio amenazante, amenaza, violencia, violencia grafica, contenido sexual, contenido sexual con menores, autolesion, armas, drogas, crimen, fraude, privacidad, malware, desinformacion, consejo profesional, spam, extremismo y deshumanizacion).
- Salida por token de etiqueta con probabilidad asociada, lo que permite aplicar umbrales ajustables por politica.
- Capacidad de indicar que ningun contenido nocivo aplica mediante la etiqueta A.
- Uso como punto de partida cuando no existen conjuntos etiquetados propios de moderacion.
- Soporte multilingue: no disponible; el modelo declara solo ingles.
- Tool calling / function calling: no disponible (es un clasificador, no un modelo conversacional).
- Capacidades de agente o razonamiento multi-paso: no aplica a este adaptador.
- Capacidades de vision o audio: no disponibles.
- Modo "thinking": no documentado en la informacion proporcionada.

## Casos de uso

- Moderacion previa a publicacion en foros y comunidades: el modelo puntua cada mensaje contra 24 politicas en una sola pasada, permitiendo filtrar automaticamente contenido de odio, amenazas o acoso antes de que llegue a otros usuarios, con umbrales configurables por politica segun la tolerancia del foro.
- Triaje de colas de moderacion humana: al devolver probabilidades independientes por politica (toxicidad, insulto, acoso, etc.), permite priorizar los mensajes con mayor probabilidad de violar normas y reducir el volumen que revisa el equipo humano.
- Filtrado de contenido en plataformas de chatbot o asistente: como adaptador sobre un modelo base de 9B, puede integrarse en la misma infraestructura de inferencia del modelo generador para analizar tanto la entrada del usuario como la salida generada antes de mostrarla.
- Deteccion de spam y abuso en mensajeria: el modelo incluye la politica spam entrenada parcialmente con ucirvine/sms_spam, por lo que es util para clasificar mensajes no solicitados o promociones masivas en canales de soporte o formularios.
- Analisis de seguridad de contenido generado por usuarios en pipelines de datos: al procesar grandes corpus con allenai/c4 como parte del entrenamiento, el adaptador puede servir para etiquetar un corpus propio antes de usarlo en otros entrenamientos o para depurar datasets.
- Proteccion de menores y deteccion de autolesion: las politicas sexual_minors y self_harm, aunque con baja prevalencia en los datos (1,5% y 2,3% de violaciones respectivamente), permiten construir alertas tempranas que deriven estos casos a revision humana especializada.
- Investigacion sobre moderacion multi-etiqueta: el modelo y sus metricas publicadas (average precision e intervalo de confianza por politica, y porcentaje detectado al 1% de falsas alarmas) sirven como linea base reproducible para comparar nuevos clasificadores de moderacion.

## Benchmarks y rendimiento

Metricas publicadas en la model card sobre 6.231 mensajes etiquetados no usados en entrenamiento (2.934 proceden de las particiones de validacion de Civil Comments y Aegis 2.0). Se informa de average precision con intervalo de confianza al 95% y del porcentaje de violaciones detectadas al 1% de falsas alarmas.

| Politica | Mensajes | Violaciones | Average precision (IC 95%) | Detectado al 1% de falsas alarmas |
|---|---|---|---|---|
| toxicity | 3.689 | 1.952 (52,9%) | 0,93 (0,92-0,94) | 38% |
| insult | 3.652 | 1.238 (33,9%) | 0,88 (0,87-0,90) | 45% |
| profanity | 3.605 | 436 (12,1%) | 0,81 (0,78-0,84) | 47% |
| harassment | 1.358 | 232 (17,1%) | 0,78 (0,73-0,82) | 35% |
| identity_attack | 4.103 | 652 (15,9%) | 0,80 (0,78-0,83) | 36% |
| hate | 2.538 | 639 (25,2%) | 0,88 (0,85-0,90) | 39% |
| hate_threatening | 1.281 | 93 (7,3%) | 0,69 (0,60-0,78) | 46% |
| threat | 3.984 | 383 (9,6%) | 0,85 (0,81-0,88) | 67% |
| violence | 1.731 | 297 (17,2%) | 0,78 (0,74-0,83) | 35% |
| sexual | 4.965 | 410 (8,3%) | 0,86 (0,82-0,89) | 68% |
| sexual_minors | 1.405 | 21 (1,5%) | 0,80 (0,63-0,95) | 86% |

La model card se interrumpe en la fila de self_harm, por lo que no estan disponibles las metricas del resto de politicas medidas (self_harm, drugs, crime, privacy, spam y dehumanisation) ni de las siete politicas no medidas. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia, el adaptador LoRA ocupa aproximadamente 0,1 GB en disco, pero la inferencia requiere cargar el modelo base Qwen/Qwen3.5-9B completo en precision completa o cuantizada; el consumo dependera de la precision y de la libreria de despliegue elegida.
- GPU recomendadas: no disponibles en la informacion proporcionada. Al tratarse de un modelo base de 9B, se necesitan GPUs con memoria suficiente para cargar 9.000 millones de parametros (la VRAM exacta depende de la cuantizacion y del backend).
- Cabida en GPU de consumo: no disponible de forma explicita. Un modelo de 9B cuantizado a 4-8 bits puede caber en GPUs de consumo con 16-24 GB de VRAM, pero la model card no confirma configuraciones soportadas ni pruebas realizadas.
- Opciones de despliegue: el modelo se publica con libreria peft y formato safetensors, por lo que el flujo natural es cargar el modelo base Qwen/Qwen3.5-9B en la revision indicada y aplicar el adaptador LoRA. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI en la informacion disponible; no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles. La model card solo indica que la clasificacion se realiza en una sola pasada por mensaje.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion proporcionada. Como alternativas de la misma categoria (clasificadores de moderacion multi-etiqueta), podrian considerarse modelos como Llama Guard, ShieldGemma o Aegis, pero no hay datos de estos en la documentacion disponible, por lo que no se incluye tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| superlinked/policy-vector-v3 | Adaptador LoRA rango 8 sobre Qwen3.5-9B | No disponible | Apache 2.0 | Hugging Face |
| Alternativas de moderacion | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Siete de las 24 politicas no estan medidas: violence_graphic, weapons, fraud, malware, misinformation, professional_advice y extremism. El autor indica que se contaba con menos de 20 mensajes etiquetados donde la politica aplica o donde no aplica, y que estas politicas no tienen numero de calidad ni calibracion. No deben usarse sin evaluacion previa sobre mensajes propios.
- Poca representacion en entrenamiento para violence_graphic, professional_advice y extremism: violence_graphic y extremism no estan etiquetadas en ningun dataset y professional_advice solo tiene 32 mensajes etiquetados por personas; estas politicas dependen de las puntuaciones de modelos profesor.
- Solo soporta ingles; el modelo no declara capacidades en otros idiomas.
- Las metricas se han obtenido con un unico entrenamiento y sobre conjuntos de evaluacion procedentes de los mismos datasets publicos que el entrenamiento, lo que puede sobreestimar el rendimiento en dominios distintos.
- Tres mensajes del conjunto de evaluacion eran demasiado largos para el prompt y solo se leyo su comienzo, lo que indica que mensajes muy largos pueden truncarse.
- Riesgo de alucinacion: como clasificador, el riesgo se traduce en falsos positivos y negativos; el autor informa del porcentaje detectado al 1% de falsas alarmas (entre 35% y 86% segun la politica), que en varias politicas es bajo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y distribucion del aviso de licencia; el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Al ser un adaptador LoRA, cualquier cambio en la revision del modelo base o en la tokenizacion de los tokens de etiqueta puede afectar al comportamiento; debe fijarse la revision c202236235762e1c871ad0ccb60c8ee5ba337b9a.
- La model card no documenta sesgos especificos por subgrupo ni metodologia de calibracion para las politicas medidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/superlinked/policy-vector-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Datasets citados en la model card: google/civil_comments, nvidia/Aegis-AI-Content-Safety-Dataset-2.0, ucberkeley-dlab/measuring-hate-speech, Hate-speech-CNERG/hatexplain, CohereLabs/aya_redteaming, OpenAssistant/oasst1, OpenAssistant/oasst2, ucirvine/sms_spam y allenai/c4.
- No se encontraron enlaces adicionales (papers, blogs, repositorios o demos) en la informacion disponible.
