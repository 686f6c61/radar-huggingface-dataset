# SLM-Records/GODELEV__Ant-10M

## Resumen

Ant-10M es un modelo de lenguaje causal de tipo decoder-only con arquitectura estilo Llama, desarrollado por SLM-Records (GODELEV) como banco de pruebas de ingenieria para explorar los limites empiricos de las leyes de escalado en modelos de lenguaje pequenos (SLM). Cuenta con 9,90 millones de parametros (9.902.464 segun el Hub) y fue entrenado desde cero sobre aproximadamente 3.000 millones de tokens con una unica GPU NVIDIA T4 de 16 GB en unas 9,63 horas.

El modelo es la continuacion tecnica de Ant-5M, su predecesor, y aplica cambios estructurales para corregir el colapso arquitectonico que sufria este ultimo. Su diseno se centra en validar la estabilidad de un bucle de entrenamiento en hardware muy restringido, con tecnicas como Grouped-Query Attention (GQA) con ratio 2:1, RoPE, SwiGLU y weight tying.

Es relevante ahora por su caracter de registro matematico de un experimento de convergencia: el autor advierte explicitamente que el modelo produce texto sin coherencia semantica, gramatica ni capacidad conversacional. Su valor reside en la documentacion detallada de dinamicas de entrenamiento y en la evaluacion critica de un vocabulario extremadamente comprimido (4.096 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama (GQA, RoPE, SwiGLU, weight tying) |
| Parametros totales | 9.902.464 (9,90 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (`max_position_embeddings`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

Detalles adicionales de la arquitectura:

| Parametro | Valor |
|---|---|
| Capas (`num_hidden_layers`) | 12 |
| Tamano oculto (`hidden_size`) | 256 |
| Tamano intermedio (`intermediate_size`) | 704 |
| Cabezas de atencion (`num_attention_heads`) | 4 |
| Cabezas KV (`num_key_value_heads`) | 2 |
| Dimension por cabeza (`head_dim`) | 64 |
| Vocabulario (`vocab_size`) | 4.096 (tokenizer BPE propio) |
| Funcion de activacion | SiLU (variante SwiGLU sin sesgos lineales) |
| Embeddings posicionales | RoPE con frecuencia base 10.000,0 |
| Weight tying | `tie_word_embeddings: true` |
| Dataset de entrenamiento | GODELEV/Archaea-5M-T |

## Arquitectura y entrenamiento

Ant-10M es un transformer causal decoder-only de 12 capas con una anchura oculta de 256, tamano intermedio de 704 y 4 cabezas de atencion con 2 cabezas KV (ratio GQA 2:1). Usa RoPE con base 10.000,0 y SwiGLU como activacion, y comparte la matriz de embedding de entrada y la proyeccion final (`tie_word_embeddings`). El autor describe un diseno de ratio anchura-profundidad equilibrado para maximizar la velocidad de procesamiento de tokens en sistemas de gama consumidor.

El preentrenamiento se realizo en una sesion continua de 9,63 horas sobre 1 GPU NVIDIA T4 (16 GB) en Kaggle Compute Engine, con precision `torch.float16` (AMP), optimizador AdamW, decaimiento de learning rate coseno y warmup lineal con pico en el paso 200 (4,0 x 10^-4). Se procesaron 2.979.215.382 tokens (unos 3.000 millones) a una velocidad sostenida de 81.520 a 83.000 tokens por segundo. No se menciona uso de RLHF, DPO ni datasets adicionales. El vocabulario de 4.096 tokens actua como restriccion extrema que fragmenta el texto ingles en unidades muy pequenas.

## Capacidades

- Generacion de texto autoregresiva (causal-lm), con la advertencia del autor de que la salida carece de coherencia semantica.
- Razonamiento y matematicas: sin capacidad funcional documentada; el propio autor indica que el modelo "no posee capacidad de razonamiento factual".
- Codigo: no documentado.
- Tool calling / function calling: no soportado.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo `en` (ingles), con tokenizacion muy fragmentada.
- Capacidades especiales: n/a; no es un modo pensamiento ni un asistente conversacional.

## Casos de uso

- Estudio de leyes de escalado en modelos pequenos: sirve como punto de datos empirico para analizar la relacion entre parametros (9,90 M), tokens (3.000 M) y perdida de validacion (2.5314) en un SLM entrenado desde cero.
- Investigacion sobre tokenizacion extrema: permite evaluar como un vocabulario de 4.096 tokens afecta al entrenamiento y a la perplejidad, comparando perplejidad por token frente a perplejidad por palabra.
- Validacion de recetas de entrenamiento en hardware consumidor: la sesion de 9,63 h en una T4 con throughput de ~82k tokens/s sirve de referencia reproducible para entornos Kaggle.
- Docencia y divulgacion sobre dinamicas de entrenamiento: las curvas de perdida (pasos 80, 200, 600 y 1200) y la norma del gradiente (2,0964 a 0,3189) ilustran convergencia estable sin explosiones.
- Referencia base para fine-tuning de SLMs: la licencia apache-2.0 y el formato safetensors permiten usarlo como punto de partida experimental en pipelines de adaptacion.
- Comparacion estructural entre iteraciones: facilita el analisis post-mortem frente a Ant-5M, que colapsaba en bucles degenerados, mostrando que los cambios de anchura y profundidad eliminan esos bucles.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de entrenamiento y un benchmark parcial frente a Ant-5M. El autor incluye una comparativa de benchmarks estandar, pero la tabla queda truncada en la model card (el valor de ARC-Easy de Ant-10M no esta disponible en la informacion proporcionada).

### Dynamicas de entrenamiento

| Metrica | Paso 80 (inicializacion) | Paso 200 (pico de warmup) | Paso 600 (intermedio) | Paso 1200 (convergencia final) |
|---|---|---|---|---|
| Perdida de entrenamiento | 5,0837 | 3,8214 | 2,7231 | 2,5303 |
| Perdida de validacion | no disponible | 3,8174 | 2,7217 | 2,5314 |
| Perplejidad por token | 161,37 | 45,49 | 15,22 | 12,57 |
| Learning rate | 2,46 x 10^-4 | 4,00 x 10^-4 | 2,31 x 10^-4 | 4,29 x 10^-5 |
| Norma del gradiente | 2,0964 | 0,8142 | 0,4431 | 0,3189 |

### Comparativa de benchmarks (parcial)

| Dataset | Metrica | Ant-5M | Ant-10M |
|---|---|---|---|
| ARC-Challenge | `acc_norm` | 0,2442 (por debajo del azar) | 0,2747 (por encima del azar) |
| ARC-Easy | `acc_norm` | no disponible | no disponible (tabla truncada) |

Nota sobre perplejidad: el autor advierte de una "trampa de interpretacion". La perplejidad de validacion de 12,57 es por token/byte, no por palabra; en evaluaciones estandar como WikiText-2 los marcos de evaluacion registran valores de perplejidad de 88.520.100,69 porque intentan calcular probabilidades sobre fronteras de palabra que no existen en el diccionario comprimido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 9,90 M de parametros en float16 el peso ocupa aproximadamente 20 MB, por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: no hay recomendacion publicada; el entrenamiento se hizo en 1 NVIDIA T4 (16 GB). El autor indica que la arquitectura esta pensada para "sistemas de gama consumidor".
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 4090, RTX 3060, etc.), dado su tamano inferior a 10 M de parametros.
- Opciones de despliegue: el repo contiene pesos en formato safetensors con arquitectura Llama, compatible con frameworks estandar (transformers, vLLM, llama.cpp/Ollama tras conversion a GGUF). No se documentan configuraciones probadas.
- Latencia y throughput estimados: no disponibles para inferencia; solo se publica el throughput de entrenamiento de 81.520 a 83.000 tokens por segundo en una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ant-10M | 9,90 M | 1.024 | ARC-Challenge 0,2747; perplejidad por token 12,57 | apache-2.0 | Hub (0 descargas, 0 likes) |
| Ant-5M (GODELEV) | no disponible en la informacion | no disponible | ARC-Challenge 0,2442; colapso en bucles degenerados | no disponible en la informacion | Hub (enlazado desde la model card) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

Ant-5M es el unico modelo comparable identificado en la informacion proporcionada; es el predecesor directo y sirve de linea base del experimento.

## Limitaciones y advertencias

- El autor declara explicitamente que Ant-10M "produce absoluta basura y no posee coherencia semantica, capacidad conversacional, gramatica estructural ni razonamiento factual".
- No debe usarse como asistente funcional: es un registro matematico de un experimento de optimizacion y convergencia.
- La perplejidad baja (12,57) es por token/byte, no por palabra; las evaluaciones estandar muestran perplejidades desbordadas (88.520.100,69 en WikiText-2).
- Vocabulario restringido a 4.096 tokens: fragmenta agresivamente el ingles en unidades micro y penaliza evaluaciones basadas en palabras completas.
- Solo cubre ingles (`en`).
- Contexto limitado a 1.024 tokens.
- Riesgo de alucinacion: irrelevante en la practica dado que no hay generacion semantica util; no obstante, cualquier salida debe tratarse como ruido.
- Licencia apache-2.0: uso comercial y modificaciones permitidos con atribucion; no obstante, la salida del modelo no tiene calidad util para produccion.
- Modelo recien creado (2026-12-31) con 0 descargas y 0 likes en el Hub: sin validacion externa ni mantenedores adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/GODELEV__Ant-10M
- Predecesor Ant-5M: https://huggingface.co/GODELEV/Ant-5M
- Dataset de entrenamiento: https://huggingface.co/datasets/GODELEV/Archaea-5M-T
- No se han encontrado papers, blogs, repos adicionales ni demos en la informacion proporcionada.
