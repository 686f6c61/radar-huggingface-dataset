# seneca-lm/SENECA-mini-preview

## Resumen

SENECA-mini-preview es un checkpoint de pesos abiertos de un transformer con bucles (Looped Transformer, variante LoopedLM v4) de 455,7 millones de parametros, desarrollado por el proyecto seneca-lm. Su particularidad no es tanto la arquitectura como el proceso: se entrena de forma completamente abierta y descentralizada mediante Semi-Async DiLoCo, con un optimizador Moonlight-Muon y una defensa bizantina de 4 capas, y publica telemetria por ronda en un panel en vivo. En el momento de la ultima actualizacion (9 de diciembre de 2026, ronda 204) llevaba consumidos 5.393 millones de tokens de un objetivo de 25.000 millones, es decir, un 21,57 % del total previsto.

El modelo emplea una estructura de nucleo recurrente: 4 capas de entrada, un nucleo que se repite k veces (14 capas por iteracion) y 4 capas de salida, lo que da 36 capas efectivas con k=2 y hasta 78 con k=5. Usa atencion GQA con proporcion 20:4, atencion de ventana deslizante de 2048 tokens combinada con atencion global, Value Residuals y Loop-Index FiLM, sobre un tokenizador BPE de 49.000 entradas para ingles, aleman y codigo.

Es relevante ahora porque ejemplifica una tendencia concreta: el entrenamiento distribuido entre voluntarios con pesos publicados en abierto y validacion por telemetria, frente al modelo cerrado entrenado en un solo cluster. Aun asi, conviene leerlo como lo que es: un preview en fase temprana de entrenamiento, con una perplejidad de validacion de 20,56 y un rendimiento en benchmarks de zero-shot que todavia no es competitivo frente a modelos del mismo tamano ya finalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (LoopedLM v4): 4 capas de entrada + 14 x k capas de nucleo recurrente + 4 capas de salida; GQA 20:4; SWA 2048 + atencion global; Value Residuals; Loop-Index FiLM |
| Parametros totales | 455.726.362 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens mas atencion global; longitud maxima de contexto no especificada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bfloat16/float32; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Ingles (en), aleman (de); tokenizador de 49k entradas que incluye codigo |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) + tokenizer.json |
| Capas efectivas | 36 con k=2; hasta 78 con k=5 |
| Dimension del modelo (d_model) | 1280 |
| Tokens entrenados (ronda 204) | 5.393.416.192 de 25.000 millones (21,57 %) |
| Perplejidad de validacion (holdout) | 20,56 (ronda 204) |
| Tamano del repositorio | 46,5 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles: las mismas capas del nucleo se aplican de forma iterativa k veces, de modo que el numero de capas efectivas varia en tiempo de inferencia sin aumentar el numero de parametros. Con k=2 se obtienen 36 capas efectivas y con k=5 hasta 78. El nucleo combina atencion de ventana deslizante de 2048 tokens con atencion global, usa GQA con 20 cabezas de consulta y 4 de clave/valor, incorpora Value Residuals y modula cada iteracion del bucle mediante Loop-Index FiLM. El tokenizador es un BPE de 49.000 entradas entrenado sobre ingles, aleman y codigo. La funcion de construccion del modelo expone parametros como deep_supervision y run_mtp, lo que sugiere supervision profunda por iteracion y prediccion multi-token, aunque la model card no detalla su uso en inferencia.

El entrenamiento es el elemento diferencial. Se realiza de forma descentralizada con Semi-Async DiLoCo: los nodos voluntarios calculan actualizaciones locales y un optimizador exterior (OuterNesterovOptimizer) las agrega periodicamente. El optimizador interno es Moonlight-Muon y se aplica una defensa bizantina de 4 capas para tolerar nodos con comportamiento anomalo o malicioso. No se documenta en la informacion disponible el volumen de RLHF o DPO aplicado, ni la composicion exacta del dataset mas alla de la mezcla de idiomas y codigo. El proyecto publica telemetria completa por ronda (perdida, perplejidad de validacion, tokens y throughput) en CSV y JSONL, ademas de instantaneas de generacion y resultados historicos de benchmarks.

## Capacidades

- Generacion de texto en ingles y aleman, con calidad limitada por el estado temprano del entrenamiento.
- Generacion de codigo basica: el tokenizador incluye codigo y hay muestras de generacion de funciones Python, aunque los ejemplos publicados muestran duplicacion y cuerpo incompleto.
- Razonamiento de sentido comun y conocimiento general de nivel basico, segun los benchmarks zero-shot disponibles.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-step: no disponible.
- Capacidades multilingues limitadas a ingles y aleman.
- Modo thinking o etiquetas think: no disponible.
- Vision y audio: no disponible.
- Ajuste del numero de iteraciones del bucle en inferencia (k), lo que permite intercambiar coste computacional por capacidad sin cambiar los pesos.
- Inferencia local en CPU o GPU mediante el paquete propio seneca-lm y la funcion build_model.

## Casos de uso

- Investigacion sobre transformers con bucles: el modelo permite estudiar como escala el rendimiento al aumentar k (de 36 a 78 capas efectivas) con un numero fijo de parametros, un experimento dificil de replicar en arquitecturas convencionales.
- Estudio de entrenamiento descentralizado: sirve como referencia reproducible de DiLoCo semi-asincrono con defensa bizantina, con telemetria por ronda publicada para analizar convergencia y estabilidad.
- Experimentos de agregacion de actualizaciones: los checkpoints intermedios y las curvas permiten evaluar variantes de optimizadores exteriores y estrategias de tolerancia a fallos sin entrenar desde cero.
- Generacion de texto en aleman e ingles para prototipos internos: con 5.393 millones de tokens vistos, puede usarse para validar pipelines de inferencia y tokenizacion antes de pasar a un modelo finalizado.
- Fine-tuning ligero sobre dominio especifico: sus 455 millones de parametros y licencia Apache 2.0 permiten ajustar el modelo en una sola GPU consumer para tareas acotadas de clasificacion o generacion.
- Docencia y divulgacion: las muestras de generacion y las curvas de entrenamiento publicadas facilitan explicar de forma tangible que significa un modelo a mitad de entrenamiento y por que los benchmarks tempranos no predicen el rendimiento final.
- Pruebas de infraestructura de inferencia: su tamano reducido permite validar despliegues, cuantizaciones propias y mediciones de latencia antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluaciones zero-shot automatizadas con n=200 por benchmark, actualizadas cada 4 horas. Se muestran las rondas representativas; la tabla completa esta en metrics/benchmarks.json.

| Ronda | Tokens | Val-PPL | LAMBADA | HellaSwag | PIQA | ARC-Easy | WinoGrande | MMLU | Media 6 suites |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 54 | 2,00 B | 47,96 | 18,5 % | 39,0 % | 56,5 % | 40,0 % | 57,0 % | 30,5 % | 40,25 % |
| 106 | 3,51 B | 41,74 | 22,0 % | 40,5 % | 59,0 % | 43,0 % | 51,5 % | 30,5 % | 41,08 % |
| 155 | 4,34 B | 41,19 | 21,5 % | 39,0 % | 58,0 % | 45,5 % | 54,5 % | 34,5 % | 42,17 % |
| 177 | 4,83 B | 36,82 | 18,0 % | 40,5 % | 59,0 % | 44,5 % | 53,0 % | 31,0 % | 41,00 % |
| 195 | 5,20 B | 20,16 | 20,5 % | 40,0 % | 59,5 % | 43,0 % | 50,0 % | 31,5 % | 40,75 % |
| 204 | 5,39 B | 20,56 | 21,5 % | 38,5 % | 60,5 % | 42,5 % | 53,0 % | 30,5 % | 41,08 % |

La mejora de perplejidad de validacion entre las rondas 186 y 195 (de 36,06 a 20,16) no se traduce en una mejora equivalente en los benchmarks, que oscilan en torno al 41 % de media. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 455,7 millones de parametros ocupan aproximadamente 0,9 GB de pesos; con cache KV y overhead de ejecucion, el consumo realista se situa entre 2 y 4 GB.
- En float32, los pesos ocupan unos 1,8 GB; el consumo total estimado ronda los 3 a 5 GB.
- Cabe en cualquier GPU consumer con 6 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) y en CPU, ya que el codigo de ejemplo contempla el dispositivo cpu con float32.
- GPU recomendadas para entrenamiento o ajuste fino: A100 o H100 para el entrenamiento completo; una RTX 4090 es suficiente para fine-tuning ligero del modelo completo.
- Opciones de despliegue: el paquete propio seneca-lm (build_model y OuterNesterovOptimizer); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponible. El modelo ejecuta un bucle de capas que multiplica el coste por k, por lo que la latencia crece con el numero de iteraciones.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas por el autor. A modo de referencia por tamano y categoria, se puede contrastar con modelos de ~0,5B ya finalizados, aunque las cifras de estos ultimos no forman parte de la informacion proporcionada y deben verificarse en sus respectivas model cards.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| SENECA-mini-preview | 455,7 M | SWA 2048 + global | Apache 2.0 | Preview, 21,57 % entrenado |
| Qwen2.5-0.5B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Finalizado |
| SmolLM2-360M | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Finalizado |
| Llama-3.2-1B | no disponible en esta ficha | no disponible en esta ficha | no disponible en esta ficha | Finalizado |

La comparacion de rendimiento con estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio: solo ha visto el 21,57 % de los 25.000 millones de tokens previstos, por lo que su calidad no representa el resultado final del proyecto.
- Las muestras de generacion publicadas contienen errores factuales evidentes (atribuciones historicas incorrectas) y duplicacion de codigo; no es apto para produccion sin validacion humana.
- Riesgo alto de alucinacion en conocimiento factual, coherente con un MMLU en torno al 30-34 %.
- Cobertura linguistica limitada a ingles y aleman; el espanol no esta soportado de forma explicita.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento extendido.
- No se publican pesos cuantizados ni integracion con frameworks de inferencia estandar, lo que obliga a usar el paquete propio del proyecto.
- El entrenamiento descentralizado con nodos voluntarios y defensa bizantina introduce incertidumbre sobre la calidad y procedencia de los datos; la model card no detalla la composicion del dataset ni los filtros aplicados.
- La licencia Apache 2.0 permite uso comercial, pero al tratarse de un preview conviene revisar las condiciones del proyecto y el estado de los checkpoints posteriores antes de integrarlo.
- El repositorio ocupa 46,5 GB, muy por encima de lo que sugiere el tamano de los pesos, probablemente por checkpoints y telemetria acumulados; conviene descargar solo los ficheros necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seneca-lm/SENECA-mini-preview
- Panel de entrenamiento en vivo: https://seneca-lm.net
- Codigo fuente y guia para unirse: https://github.com/seneca-lm/seneca-lm
- Telemetria por ronda (CSV): https://huggingface.co/seneca-lm/SENECA-mini-preview/blob/main/metrics/rounds.csv
- Telemetria por ronda (JSONL): https://huggingface.co/seneca-lm/SENECA-mini-preview/blob/main/metrics/rounds.jsonl
- Benchmarks historicos: https://huggingface.co/seneca-lm/SENECA-mini-preview/blob/main/metrics/benchmarks.json
- Muestras de generacion: https://huggingface.co/seneca-lm/SENECA-mini-preview/blob/main/metrics/samples.json
