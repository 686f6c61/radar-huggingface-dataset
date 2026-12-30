# SurviveANDcraft/tinystories-11m-v0.1

## Resumen

tinystories-11m-v0.1 es un modelo de lenguaje de 10,75 millones de parametros entrenado desde cero por el usuario SurviveANDcraft sobre el dataset TinyStories (relatos infantiles sencillos en ingles generados con GPT-3.5 y GPT-4). Es la primera version publica de una serie de modelos pequenos cuyo objetivo declarado es maximizar la eficiencia por parametro: el modelo obtiene 0,5229 bits por byte limpios, mejor que 7 de los 9 modelos TinyStories publicos con los que se compara, incluidos modelos entre 1,4 y 6,4 veces mas grandes.

Arquitectonicamente es un transformer decoder-only de 12 capas, anchura 256, 8 cabezas de atencion, MLP SwiGLU, RoPE y embeddings de entrada y salida atados, con un tokenizador BPE a nivel de byte de 4.096 tokens y una ventana de contexto de 512 tokens. Incorpora varias modificaciones propias sometidas a ablaciones: una cabeza de copia, QK-norm, residual de valores, XSA y una puerta de salida de atencion por cabeza.

Su relevancia es academica y experimental, no de producto: sirve como referencia reproducible de entrenamiento de bajo coste (70 minutos en una H100, unos 4,4e17 FLOPs) y como banco de pruebas para tecnicas de arquitectura en modelos de escala minima. No es un chatbot ni un modelo de instrucciones, y su dominio se limita al estilo y vocabulario de cuentos infantiles en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (12 capas, anchura 256, 8 cabezas, SwiGLU, RoPE, embeddings atados) |
| Parametros totales | 10.747.353 (1.048.576 en el embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; los pesos se publican en safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 (pesos y codigo); el dataset TinyStories es CDLA-Sharing-1.0 |
| Formato de pesos | safetensors (repo con PyTorch, 0,0 GB segun metadatos del Hub) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 12 capas, dimension de modelo 256, 8 cabezas de atencion, MLP SwiGLU, embeddings posicionales rotatorios (RoPE) y pesos de embedding de entrada y salida compartidos. Sobre la base añade cinco componentes propios, cada uno validado mediante ablaciones segun la model card: una cabeza de copia que realiza una pequena atencion sobre la historia previa para copiar tokens ya usados (a menudo nombres propios) y la mezcla con la prediccion normal del siguiente token; QK-norm; un residual de valores por el que cada capa tambien ve los valores de atencion de la primera capa; XSA, que elimina de la salida de atencion la parte que solo repite el valor del propio token; y una puerta de salida de atencion por cabeza. El tokenizador es BPE a nivel de byte con 4.096 tokens, entrenado sobre los cuentos de entrenamiento.

El entrenamiento utilizo los ficheros de entrenamiento de TinyStories (version original y version solo GPT-4), con duplicados exactos eliminados y todas las historias de validacion o casi copias (solapamiento de 13-gramas) retiradas: 3,57 millones de historias y 713 millones de tokens. El modelo vio 6.000 millones de tokens, aproximadamente 8,4 pasadas sobre los datos, con lotes de 65.536 tokens en secuencias de 512 y la atencion confinada a cada historia. El optimizador fue Muon (learning rate 0,01, weight decay 0,03) para las matrices de pesos y AdamW (0,03) para embeddings y gains, con un calentamiento corto, learning rate constante y una decaida raiz cuadrada al 20 % hasta cero. El computo total fue de unos 4,4e17 FLOPs, 70 minutos en una NVIDIA H100 en Modal.

## Capacidades

- Generacion de texto en ingles: produce historias cortas y sencillas con vocabulario propio de un nino pequeno y el estilo de TinyStories.
- Continuacion de historias a partir de un prompt, con decodificacion por temperatura (el ejemplo de la model card usa temperatura 0,7).
- Modelado de lenguaje autoregresivo con ventana de 512 tokens.
- Cabeza de copia que favorece la coherencia onomastica (reutilizacion de nombres ya mencionados).
- No soporta tool calling ni function calling.
- No es un modelo de instrucciones ni un chatbot: no sigue ordenes ni mantiene conversaciones.
- Multilingue: no; solo ingles.
- No dispone de modo de razonamiento, vision, audio ni capacidades de agente.

## Casos de uso

- Investigacion sobre eficiencia de parametros: reproducir o comparar tecnicas de arquitectura (QK-norm, XSA, residual de valores, puerta de atencion) en una escala de 10M parametros con un coste de entrenamiento de 70 minutos en H100.
- Banco de pruebas de tokenizadores: al evaluar en bits por byte, permite comparar tokenizadores de distinto tamano de vocabulario de forma justa sobre el mismo conjunto de historias.
- Educacion y divulgacion de LLM: sirve para explicar el ciclo completo de entrenamiento (datos, optimizador Muon + AdamW, schedule, evaluacion) con un modelo que se ejecuta en la CPU de un portatil.
- Generacion de texto sintetico de juguete: producir textos infantiles en ingles para pruebas de pipelines de datos o de inferencia a bajo coste.
- Validacion de infraestructura de despliegue: al ser un modelo de safetensors sin dependencias exotica, se puede usar para pruebas de humo de sistemas de serving antes de pasar a modelos mayores.
- Estudio de sesgos heredados: analizar como se transmiten el estilo y los sesgos de GPT-3.5/4 a traves de un dataset generado sinteticamente.

## Benchmarks y rendimiento

Evaluacion en 2.148 historias de TinyStories reservadas (dev y test separados, eliminando de entrenamiento cualquier historia de validacion o casi copia). Metrica: bits por byte limpios (menor es mejor), puntuando cada historia de forma independiente desde el token de inicio. Intervalos del 95 % obtenidos por remuestreo de historias (4.000 remuestreos).

| Modelo | Autor | Parametros (x el nuestro) | Bits por byte limpios | Diferencia vs. el nuestro [IC 95 %] | Veredicto |
|---|---|---|---|---|---|
| tinystories-11m-v0.1 | SurviveANDcraft | 10,75M | 0,5229 | - | - |
| llama2.c stories110M | Karpathy | 109,5M (10,2x) | 0,4808 | +8,77 % [+8,50; +9,05] | mejor el suyo |
| llama2.c stories42M | Karpathy | 41,7M (3,9x) | 0,5179 | +0,96 % [+0,76; +1,15] | mejor el suyo |
| TinyStories-30M | Privoid | 29,9M (2,8x) | 0,5539 | -5,60 % [-5,78; -5,43] | mejor el nuestro |
| TinyStories-33M | Microsoft | 68,5M (6,4x) | 0,5721 | -8,59 % [-8,82; -8,37] | mejor el nuestro |
| llama2.c stories15M | Karpathy | 15,2M (1,4x) | 0,5774 | -9,44 % [-9,62; -9,25] | mejor el nuestro |
| TinyStories-28M | Microsoft | 52,0M (4,8x) | 0,5794 | -9,75 % [-9,98; -9,52] | mejor el nuestro |
| llama2-25.6m | delphi-suite | 25,3M (2,4x) | 0,5862 | -10,80 % [-12,40; -9,27] | mejor el nuestro |
| llama2-12.8m | delphi-suite | 14,6M (1,4x) | 0,5988 | -12,68 % [-14,11; -11,31] | mejor el nuestro |
| TinyStories-8M | Microsoft | 19,7M (1,8x) | 0,6515 | -19,74 % [-19,97; -19,49] | mejor el nuestro |

Notas de la evaluacion: en la mitad dev completa (que incluye historias vistas por los modelos comparados) la comparacion no es justa; por ejemplo, llama2.c 42M obtiene 0,3955 y este modelo 0,4295. El resultado corresponde a una unica ejecucion de entrenamiento (semilla 0); el ruido entre ejecuciones a esta escala se estimo en torno al 0,05 % en las pruebas del autor. No se publican resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: unos 43 MB para los pesos (10,75M parametros x 4 bytes) mas el estado de la cache KV para 512 tokens; el modelo cabe sobradamente en cualquier GPU consumer.
- VRAM en fp16/bf16: unos 21,5 MB de pesos mas cache KV.
- GPU recomendadas: no requiere GPU. La model card indica que funciona comodamente en la CPU de un portatil; en GPU basta cualquier tarjeta, incluida una RTX 3050 o integrada. Una H100 solo aparece documentada para el entrenamiento.
- Cabe en GPU consumer: si, en todas (GTX/RTX, Quadro, etc.).
- Opciones de despliegue: el repositorio incluye `inference.py` con `load()` y `generate()` (Torch + safetensors + tokenizers). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos GGUF.
- Latencia y throughput: no disponibles mediante datos publicados. Por tamano, la inferencia en CPU deberia ser interactiva; sin cifras verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Bits por byte limpios | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tinystories-11m-v0.1 | 10,75M | 512 | 0,5229 | Apache-2.0 | Hugging Face (SurviveANDcraft) |
| llama2.c stories110M (Karpathy) | 109,5M | no disponible | 0,4808 | no disponible en la informacion | llama2.c |
| llama2.c stories42M (Karpathy) | 41,7M | no disponible | 0,5179 | no disponible en la informacion | llama2.c |
| TinyStories-30M (Privoid) | 29,9M | no disponible | 0,5539 | no disponible en la informacion | Hugging Face |
| TinyStories-33M (Microsoft) | 68,5M (30M segun nombre) | no disponible | 0,5721 | no disponible en la informacion | Hugging Face |
| llama2-12.8m (delphi-suite) | 14,6M | no disponible | 0,5988 | no disponible en la informacion | Hugging Face |

El modelo se situa como la referencia mas eficiente por parametro entre los modelos TinyStories publicos evaluados, solo superado por los dos modelos mayores de Karpathy (42M y 110M), que tienen 3,9 y 10,2 veces mas parametros. En cuanto a contexto, la model card no ofrece informacion de contexto de los modelos comparados.

## Limitaciones y advertencias

- Es un modelo de generacion de cuentos, no un asistente: no sigue instrucciones, no responde preguntas y no mantiene conversaciones.
- Conocimiento nulo fuera del dominio: no sabe nada mas alla de las historias infantiles de TinyStories.
- Coherencia limitada: puede perder el hilo, repetirse o contradecirse, incluso con el mecanismo de cabeza de copia.
- Solo ingles; ventana de contexto de 512 tokens.
- Sesgos inherentes: TinyStories fue generado por GPT-3.5 y GPT-4, por lo que el modelo hereda su estilo y sus sesgos.
- Entrenamiento sobre una unica semilla (seed 0), con ruido estimado del orden del 0,05 %; las diferencias inferiores a ese margen no son significativas.
- Fecha de creacion y actualizacion en diciembre de 2026, 0 descargas y 0 likes en el momento de la consulta; sin validacion de terceros.
- Licencia Apache-2.0 para pesos y codigo, lo que permite uso comercial del modelo; el dataset TinyStories esta bajo CDLA-Sharing-1.0, condicion que conviene revisar si se redistribuyen datos derivados.
- Riesgo de alucinacion: elevado en el sentido de que el modelo produce texto plausible sin base factica; no debe usarse para tareas de conocimiento.

## Enlaces

- Hugging Face: https://huggingface.co/SurviveANDcraft/tinystories-11m-v0.1
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Articulo TinyStories (Eldan y Li, 2023): no disponible en la informacion proporcionada (se cita en la model card sin enlace)
- Repositorio llama2.c (modelos comparados de Karpathy): no disponible como enlace en la informacion proporcionada
- Optimizador Muon (Keller Jordan y colaboradores): no disponible como enlace en la informacion proporcionada
