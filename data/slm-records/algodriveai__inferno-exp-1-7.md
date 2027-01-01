# SLM-Records/AlgoDriveAI__Inferno-Exp-1.7

## Resumen

Inferno-Exp-1.7 es un modelo de lenguaje base decoder-only de 393.610.240 parametros desarrollado por AlgoDriveAI (publicado bajo el espacio SLM-Records), orientado de forma explicita a tareas matematicas y de continuacion de texto. Se trata de un small language model con arquitectura transformer densa, atencion GQA de 16 cabezas de consulta por 4 de clave-valor, 32 capas de ancho 1024 y un contexto maximo de 4.096 tokens. No es un modelo instructivo: no incorpora plantilla de chat ni ajuste por instrucciones, por lo que su uso natural es la continuacion de texto y la puntuacion de candidatos por log-probabilidad.

La relevancia de esta version radica en que publica el checkpoint `32_indx.pt` en el paso de entrenamiento 275.000, con mejoras de 2,60 a 4,59 puntos frente a Inferno-Exp-1.6 en los cinco benchmarks declarados, y alcanza un 85,70 % de precision normalizada en ArithMark 3.0, un conjunto de problemas aritmeticos en forma de continuacion textual. Con licencia Apache 2.0 y pesos en safetensors float32 (1,6 GB de repositorio), el modelo permite evaluacion y despliegue local sin restricciones comerciales, aunque su implementacion requiere `trust_remote_code=True` y no dispone de cache KV.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con GQA (16 cabezas query / 4 KV), head dimension 64, RoPE half-split de base 10000, SwiGLU con ancho interno 2816 |
| Parametros totales | 393.610.240 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No se distribuyen pesos cuantizados; el checkpoint publicado es float32 y la model card no documenta variantes GGUF, INT8 o INT4 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (float32), con codigo personalizado de Transformers |

Detalles adicionales de la model card: 32 capas de ancho 1024, vocabulario de 32.064 tokens con tokenizador Mistral ampliado con tokens de entrenamiento y padding, embeddings de entrada y salida atados (`tie_word_embeddings`). El desglose de parametros es 32.833.536 de embedding atado, 360.775.680 en los 32 bloques y 1.024 de normalizacion final.

## Arquitectura y entrenamiento

El modelo es un transformer autoregresivo denso estandar en su forma externa, con 32 bloques, atencion por grupos de cabezas y SwiGLU. La codificacion posicional es RoPE con split a mitad de cabeza sobre el total de dimensiones de cabeza y base 10000. El checkpoint proviene de la linea de entrenamiento Deep400M y se corresponde con el paso 275.000 del indice de epoch 1 del fichero fuente `32_indx.pt`. El dataset de entrenamiento declarado es `AlgoDriveAI/SLM_v6`.

La model card no detalla la composicion del corpus, el numero de tokens procesados ni si se aplicaron fases de RLHF, DPO o SFT; tampoco describe innovaciones tecnicas mas alla de las configurables de la arquitectura. Si documenta el procedimiento de exportacion: comprobacion de carga estricta de tensores, comparacion de logits contra el script de entrenamiento del autor, recarga del safetensors guardado y puntuacion del modelo exportado sobre ArithMark. Un punto tecnico relevante es que la generacion relee el contexto completo en cada paso y no implementa cache KV, lo que penaliza el rendimiento en decodificacion larga. El codigo personalizado se reutiliza de la version 1.6 con la configuracion de 4.096 tokens y los nuevos pesos, y la dependencia fijada es `transformers==4.57.6`.

## Capacidades

- Continuacion de texto autoregresiva en ingles sin plantilla de chat.
- Resolucion de problemas aritmeticos expresados como texto: es la especialidad declarada del modelo, con 85,70 % en ArithMark 3.0.
- Continuacion de sentido comun y comprension de frases evaluada por log-probabilidad en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Redaccion abierta: la model card afirma que la generacion libre es a menudo mas coherente e inventiva de lo que sugiere su tamano, sin aportar metricas adicionales.
- Puntuacion de candidatos y ranking de continuaciones (`acc` y `acc_norm`), util para evaluacion comparativa y seleccion de salidas.
- No dispone de soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso estructurado, modo thinking, vision, audio ni capacidades multilingues mas alla del ingles.
- No es un modelo instructivo: no sigue instrucciones ni formatos conversacionales de forma fiable.

## Casos de uso

- Evaluacion comparativa de modelos pequenos en aritmetica: el modelo sirve como referencia de base para medir cuanto puede resolver un transformer de 393 M en problemas aritmeticos escritos, usando ArithMark o un conjunto propio con puntuacion por continuacion.
- Generacion de explicaciones paso a paso para problemas de primaria: dado un enunciado en formato de continuacion, el modelo completa el razonamiento y la respuesta, aprovechando su especializacion en este dominio.
- Puntuacion y reordenacion de candidatos en pipelines de generacion: al ser un modelo base, puede calcular log-probabilidades de continuaciones propuestas por otro sistema y elegir la mas probable, con la precision observada en los benchmarks de continuacion.
- Prototipado de modelos de lenguaje en entornos docentes: su tamano permite entrenar y evaluar variantes en una sola GPU de gama media, y su licencia Apache 2.0 facilita su uso en aulas y laboratorios.
- Estudio de arquitecturas GQA y RoPE en modelos pequenos: la configuracion concreta (16/4 cabezas, head dimension 64, RoPE half-split base 10000) permite reproducir ablaciones de atencion agrupada y codificacion posicional sin grandes presupuestos de computo.
- Generacion creativa controlada en ingles: la model card reporta una redaccion abierta mas coherente de lo esperado para su escala, lo que lo hace adecuado para pruebas de continuacion de relatos o textos breves con decodificacion determinista (`do_sample=False`).
- Experimentos de destilacion o inicializacion de modelos: al ser un checkpoint intermedio con pesos y codigo accesibles, puede usarse como punto de partida para ajuste o para comparar el efecto del paso de entrenamiento en tareas especificas.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card. Ninguna metrica esta marcada como verificada en el Hub salvo la de ArithMark, que la model card indica fue verificada durante la exportacion.

| Benchmark | Metrica | Inferno-Exp-1.6 | Inferno-Exp-1.7 | Cambio (puntos) |
|---|---:|---:|---:|---:|
| ArithMark 3.0 (test) | acc_norm | 83,10 % | 85,70 % | +2,60 |
| ArithMark 3.0 (test) | acc (continuacion cruda) | no disponible | 85,60 % | no disponible |
| HellaSwag (validation) | acc_norm 0-shot | 29,80 % | 33,68 % | +3,88 |
| ARC-Easy (test) | acc_norm 0-shot | 47,01 % | 51,60 % | +4,59 |
| ARC-Challenge (test) | acc_norm 0-shot | 30,12 % | 34,04 % | +3,92 |
| PIQA (validation) | acc_norm 0-shot | 60,45 % | 64,47 % | +4,02 |

Notas metodologicas de la model card: las cuatro puntuaciones de lenguaje son evaluaciones completas de entrenamiento registradas en el paso 275.000, no una nueva ejecucion de arnes posterior a la exportacion; la version 1.6 reporta batch size 16 y estas evaluaciones usan batch size 8. Aplicando la formula del indice de inteligencia del script de entrenamiento del autor sobre estas puntuaciones redondeadas se obtiene 32,02, un calculo local y no un puesto o envio oficial a un leaderboard.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,6 GB para los pesos mas los estados de activacion; dado que no hay cache KV y la generacion relee el contexto en cada paso, la memoria de activacion y el coste computacional crecen con la longitud de secuencia, hasta 4.096 tokens.
- GPU recomendadas: una GPU consumer con 8 GB o mas de VRAM es suficiente; la model card sugiere T4 en Google Colab y tambien confirma que funciona en CPU, con generacion mas lenta.
- Cabe en GPU de consumo: si, por ejemplo RTX 3060 12 GB, RTX 4070 o RTX 4090, con amplio margen en float32. En GPU de 4-6 GB es necesario cuantizar o reducir el batch.
- Opciones de despliegue: la ruta documentada es Transformers (`transformers==4.57.6`, `torch`, `sentencepiece`, `protobuf`, `safetensors`) con `trust_remote_code=True`. La model card ofrece una demo Gradio en Colab con caja de prompt, controles de muestreo, streaming, boton de parada y medicion de tokens por segundo. No se documentan soporte de vLLM, llama.cpp, Ollama ni TGI, y la ausencia de cache KV limita el beneficio de servidores optimizados para decodificacion.
- Latencia y throughput estimados: no disponible; no se publican cifras de tokens por segundo en la informacion proporcionada. La ausencia de cache KV implica un coste por token proporcional al contexto, por lo que las secuencias largas son notablemente mas lentas que las cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Inferno-Exp-1.7 (AlgoDriveAI) | 393,6 M | 4.096 | ArithMark 3.0: 85,70 % acc_norm; HellaSwag 33,68 %; PIQA 64,47 % | Apache 2.0 | Hugging Face, pesos safetensors float32 |
| Inferno-Exp-1.6 (AlgoDriveAI) | no disponible | no disponible | ArithMark 3.0: 83,10 %; HellaSwag 29,80 %; PIQA 60,45 % | Apache 2.0 | Hugging Face |
| Otros modelos comparables de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa documentada en la informacion disponible es frente a la version anterior de la misma linea, que mejora entre 2,60 y 4,59 puntos en todos los benchmarks reportados. No hay datos en la informacion proporcionada para comparar con modelos de terceros del mismo rango de parametros, ni cifras de terceros para el mismo conjunto ArithMark 3.0 que permitan contextualizar el 85,70 % en un ranking externo.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo ni plantilla de chat: no debe usarse como asistente conversacional ni para seguimiento fiable de instrucciones sin ajuste previo.
- Solo soporta ingles de forma declarada; no hay evaluacion multilingue documentada.
- Contexto limitado a 4.096 tokens, muy por debajo de los modelos actuales de rango similar; ademas, sin cache KV, la generacion en secuencias largas es costosa en tiempo.
- Riesgo de alucinacion alto en conocimiento factual: las puntuaciones de sentido comun y conocimiento general son bajas (HellaSwag 33,68 %, ARC-Challenge 34,04 %), propias de un modelo de 393 M especializado en aritmetica.
- Las metricas de lenguaje son evaluaciones de entrenamiento del autor, con batch size 8, no una ejecucion post-exportacion con un arnes independiente; deben interpretarse con cautela comparativa.
- El 85,70 % de ArithMark 3.0 corresponde a un conjunto de la consultora AxiomicLabs cuyos detalles de construccion no se describen en la informacion disponible; no hay resultados de terceros en ese mismo conjunto.
- La carga requiere `trust_remote_code=True` y una version fijada de Transformers (4.57.6), lo que implica ejecutar codigo personalizado del autor y revisar su contenido antes de desplegarlo en produccion.
- Licencia Apache 2.0 sin restricciones comerciales documentadas, pero sin garantias de idoneidad; no se documentan sesgos especificos del dataset `AlgoDriveAI/SLM_v6`.
- No hay versiones cuantizadas ni herramientas de despliegue estandar (GGUF, Ollama) publicadas en la informacion disponible, lo que limita su integracion en entornos de produccion ya estandarizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/AlgoDriveAI__Inferno-Exp-1.7
- Modelo en Hugging Face (repositorio referenciado en la model card): https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.7
- Version anterior: https://huggingface.co/AlgoDriveAI/Inferno-Exp-1.6
- Dataset de entrenamiento: https://huggingface.co/datasets/AlgoDriveAI/SLM_v6
- Dataset de benchmark ArithMark 3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Dataset HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- Dataset ARC: https://huggingface.co/datasets/allenai/ai2_arc
- Dataset PIQA: https://huggingface.co/datasets/ybisk/piqa
- Entorno de demo sugerido por el autor: https://colab.research.google.com/
