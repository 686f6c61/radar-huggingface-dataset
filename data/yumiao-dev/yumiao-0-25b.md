# yumiao-dev/yumiao-0.25b

## Resumen

Yumiao-0.25B es un modelo de lenguaje bilingue (chino-ingles) de 244 millones de parametros, desarrollado por yumiao-dev y entrenado integramente desde cero en un unico nodo con una GPU AMD MI300X. El objetivo del proyecto es educativo y de reproducibilidad: tokenizer, arquitectura, bucle de preentrenamiento, SFT y evaluacion se construyen y ejecutan en el mismo repositorio, sin pesos ni logits destilados de un modelo profesor.

La arquitectura es un decoder estilo Llama de 24 capas con d_model 896, atencion GQA (14 cabezas de consulta y 2 de clave/valor), FFN SwiGLU de 2.432 unidades y RoPE con theta 10.000. La longitud de contexto es de solo 2.048 tokens, sin extrapolacion de longitud. El vocabulario es un BPE de 48.000 tokens entrenado desde cero sobre chino e ingles.

Su relevancia no reside en el rendimiento, sino en la transparencia: el autor documenta que el 63,4 % del corpus de preentrenamiento es texto generado por otros modelos grandes (Cosmopedia, Ultra-FineWeb-L3 QA, trazas de DeepSeek-R1) y que cerca del 90 % del mix de SFT es sintetico. Esto lo convierte en un caso de destilacion a nivel de datos, util para estudiar el coste real de entrenar un modelo pequeno y las limitaciones de un presupuesto de 6.000 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder transformer estilo Llama: 24 bloques (RMSNorm, GQA, RMSNorm, SwiGLU), pre-norm, sin sesgos, sin dropout |
| Parametros totales | 243.985.280 (286.993.280 segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 2.048 tokens, sin extrapolacion de longitud |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache-2.0 para pesos y codigo; la linea de datos de SFT procede de CC BY-NC 4.0 |
| Formato de pesos | safetensors, bfloat16, archivo unico de 548 MB (repo de 1,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue un stack decoder pre-norm con dos residuales por bloque. La atencion usa GQA con 14 cabezas de consulta y 2 de clave/valor (relacion 7:1), head_dim 64, RoPE con theta 10.000 y SDPA causal. El FFN es SwiGLU de 896 a 2.432 a 896, con un ancho de 2.432 (19 x 128) elegido para mantener la alineacion de 128 elementos en tensor cores. La matriz de embedding (48.000 x 896) esta atada a la cabeza LM. Los 200.977.280 parametros no de embedding se desglosan exactamente: 24 bloques de 8.374.016 parametros mas las dos normas por bloque y la norma final.

El preentrenamiento consumio 6.000 millones de tokens en 14.648 pasos, durante 42,7 horas en una MI300X con ROCm. El post-entrenamiento consistio en 203.193 instrucciones (version v2, con contaminacion de personaje eliminada), 2 epocas y 2.032 pasos, con una perdida de validacion de 1,3740. El autor declara explicitamente que el 63,4 % del corpus de preentrenamiento procede de texto escrito por otros modelos grandes y que cerca del 90 % del mix de SFT es generado por maquina (corpus publico producido con Xiaomi mimo-v2.6-flash, QA generado con Qwen3 y aritmetica por plantilla). No se menciona RLHF ni DPO.

La eleccion de forma es deliberada: el backbone es identico al de Qwen2.5-0.5B (misma profundidad, anchura y distribucion de cabezas) para aislar el efecto de los datos y del ancho del FFN. Las diferencias son un FFN a la mitad (2.432 frente a 4.864), un vocabulario de 48.000 frente a 151.936 y un contexto de 2.048 frente a 32.768, lo que reduce los parametros totales a la mitad.

## Capacidades

- Generacion de texto bilingue chino-ingles en conversaciones cortas.
- Identidad y chit-chat breve en chino e ingles.
- Aritmetica de un digito.
- Capacidad de seguir instrucciones muy limitada, procedente del SFT con 203.193 ejemplos.
- No dispone de tool calling ni function calling documentado.
- No dispone de soporte de agentes ni de razonamiento multi-paso.
- No dispone de modo de pensamiento, vision ni audio.
- No dispone de capacidades multilingues fuera de chino e ingles.

## Casos de uso

- Docencia y formacion en LLM: el repositorio permite reproducir de principio a fin el entrenamiento de un modelo de 244 M de parametros en un solo nodo, con cada cifra de parametros y perdida verificable, lo que lo hace adecuado para cursos de preentrenamiento y SFT.
- Estudio de destilacion a nivel de datos: al documentarse que el 63,4 % del corpus de preentrenamiento y cerca del 90 % del SFT son sinteticos, el modelo sirve como caso controlado para medir cuanto rendimiento aporta realmente el texto generado por modelos mayores.
- Experimentos de arquitectura con presupuesto minimo: al compartir backbone con Qwen2.5-0.5B, permite comparar el efecto de reducir el FFN y el vocabulario manteniendo profundidad y anchura, con un coste de entrenamiento de 42,7 horas en una sola GPU.
- Pruebas de infraestructura de inferencia: su tamano (548 MB en bfloat16) permite validar pipelines de despliegue, tokenizacion y servidores de generacion en entornos con recursos muy limitados antes de pasar a modelos mayores.
- Generacion de respuestas cortas de identidad o plantilla: puede usarse en demos de chat donde solo se requieran saludos, presentaciones y respuestas de menos de 60 tokens, siempre que no se espere correccion factual.
- Banco de pruebas de evaluacion: sus resultados en C-Eval (24,96) y CMMLU (24,93) frente a la linea aleatoria de 25,00 lo convierten en un ejemplo util para calibrar metricas de conocimiento en modelos pequenos y detectar evaluaciones mal disenadas.

## Benchmarks y rendimiento

| Benchmark | Yumiao-0.25B | Linea aleatoria (4 opciones) |
|---|---|---|
| C-Eval | 24,96 | 25,00 |
| CMMLU | 24,93 | 25,00 |

Los resultados corresponden a los pesos v1 segun la model card. El propio autor senala que el conocimiento factual en preguntas de opcion multiple equivale a adivinar al azar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,55 GB en bfloat16 para los pesos, mas la cache KV. Con GQA 14Q/2KV, la cache ocupa unos 24 MiB (25,2 MB) para 2.048 tokens de contexto y 24 capas en bf16, frente a 168 MiB con MHA.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento se realizo en una AMD MI300X con ROCm.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: la model card no documenta integraciones concretas; al ser un modelo PyTorch con pesos safetensors de arquitectura Llama estandar, es compatible con frameworks de inferencia habituales, aunque no se ha verificado su soporte en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | No embedding | Contexto | Vocabulario | Licencia |
|---|---:|---:|---:|---:|---|
| Yumiao-0.25B | 244,0 M | 201,0 M | 2.048 | 48.000 | Apache-2.0 |
| Qwen2.5-0.5B | 494,0 M | 357,9 M | 32.768 | 151.936 | Apache-2.0 (segun el modelo original) |

La comparacion con Qwen2.5-0.5B es la unica disponible en la informacion proporcionada: comparten 24 capas, d_model 896, 14 cabezas de consulta, 2 de clave/valor y head_dim 64, y difieren en el ancho del FFN (2.432 frente a 4.864), el vocabulario (48.000 frente a 151.936) y el contexto (2.048 frente a 32.768). No se dispone de datos de rendimiento comparativos entre ambos en la informacion disponible.

## Limitaciones y advertencias

- Conocimiento factual practicamente nulo: C-Eval (24,96) y CMMLU (24,93) estan en la linea aleatoria de 25,00.
- No puede realizar QA factual ni razonamiento multi-paso.
- Degrada con repeticiones en generaciones de mas de aproximadamente 60 tokens.
- Contexto muy corto (2.048 tokens) y sin extrapolacion de longitud, lo que impide tareas de documento largo o conversaciones extensas.
- Solo soporta chino e ingles.
- Riesgo alto de alucinacion fuera de los dominios de identidad, chit-chat breve y aritmetica de un digito.
- Restriccion de licencia: aunque los pesos y el codigo son Apache-2.0, la linea de datos de SFT procede de un corpus CC BY-NC 4.0, lo que puede limitar el uso comercial del modelo resultante.
- El 63,4 % del preentrenamiento y cerca del 90 % del SFT son datos sinteticos generados por otros modelos, con las implicaciones de sesgo y de licencias que ello conlleva.
- No es adecuado para produccion en tareas que requieran correccion factual o generaciones largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yumiao-dev/yumiao-0.25b
