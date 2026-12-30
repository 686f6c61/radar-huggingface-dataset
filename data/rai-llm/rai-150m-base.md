# rai-llm/rai-150m-base

## Resumen

Rai-150M-Base (identificador interno `150m-bpe-96k-ro70-s0`) es un modelo de lenguaje denso de tipo base desarrollado por rai-llm dentro del proyecto Rai, una iniciativa de LLM en rumano. Se trata de un checkpoint de investigacion previo al ajuste supervisado (pre-SFT): un predictor de siguiente token entrenado desde cero, no un modelo de chat.

El modelo sigue la arquitectura `Qwen3ForCausalLM` con 12 capas, `hidden_size=1024` y 8 cabezas de consulta frente a 4 de clave/valor (GQA). Los metadatos del Hub indican 239.890.432 parametros totales, de los cuales 150 millones corresponden al cuerpo y el resto a los embeddings atados de 96.000 entradas. La longitud de contexto es de 4.096 tokens.

Su relevancia actual es metodologica: forma parte del Experimento 2 del proyecto, una ablacion del tamano de vocabulario, y se publica con el objetivo explicito de permitir auditorias independientes de bits por byte (BPB) y perplejidad. El entrenamiento consumio 3.000 millones de tokens de referencia en 1 GPU H100 SXM durante unas 6,4 horas, con una composicion de 40 % web en rumano, 32 % FineWeb-Edu en ingles, 18 % Stack-v2-Edu de codigo y 10 % FineMath-4+.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso, `Qwen3ForCausalLM` (12 capas, `hidden_size=1024`, GQA 8Q/4KV, `head_dim=128`, SwiGLU 2816, QK-norm, RoPE theta=500.000, embeddings atados) |
| Parametros totales | 239.890.432 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (existe exportacion ONNX ademas de safetensors) |
| Idiomas soportados | Rumano (ro) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El backbone es un transformer causal denso con 12 capas, ancho de 1.024 y 8 cabezas de consulta y 4 de clave/valor, lo que da un ratio GQA de 2:1. Emplea `head_dim=128`, activacion SwiGLU con dimension intermedia de 2.816, normalizacion QK y RoPE con `theta=500.000`. Los embeddings de entrada y salida estan atados (tied embeddings) y la salida de vocabulario es de 96.000 entradas.

El tokenizador, denominado `bpe-96k-ro70`, es un BPE a nivel de byte con 96.000 tokens de vocabulario, normalizacion NFC integrada, conversion de cedilla `ş/ţ` a `ș/ț`, separacion de digitos individuales y 128 tokens especiales fijados. El entrenamiento uso AdamW con planificacion WSD (5 % de calentamiento lineal, 80 % estable con `lr=1e-3` y 20 % de decaimiento lineal hasta `5e-5`), en `bfloat16`, con Nanotron. El autor declara paridad de logits verificada frente a la implementacion de Hugging Face (`max_abs_diff=0.375`, `mean_abs_diff=0.0191`). No se menciona RLHF, DPO ni otra fase de alineamiento, coherente con su condicion de modelo base.

## Capacidades

- Generacion de texto autoregresiva y completado de texto libre (next-token prediction).
- Evaluacion de perplejidad y bits por byte sobre corpus reservados.
- Buen desempeno relativo en rumano, ingles, codigo y matematicas segun los datos de BPB publicados.
- Soporte de tool calling / function calling: no disponible (modelo pre-SFT sin instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a rumano e ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Auditoria independiente de BPB y perplejidad: el checkpoint se distribuye con la comprobacion de paridad de logits y con instrucciones de evaluacion en el repositorio, de modo que terceros pueden reproducir las cifras sobre `web`, `wiki`, `legal_ws`, `books`, `en`, `code` y `maths`.
- Base para ajuste supervisado en rumano: al ser un modelo base de 240 M de parametros con licencia Apache 2.0 y tokenizador optimizado para rumano, sirve como punto de partida barato para SFT o DPO en tareas especificas del idioma.
- Completado asistido de texto en dominio restringido: con 4.096 tokens de contexto y un consumo de VRAM reducido, puede alojarse en local para autocompletar formularios, notas o descripciones breves en entornos sin conexion.
- Investigacion sobre tamano de vocabulario: es el artefacto de la ablacion `bpe-96k-ro70`, util para estudiar el compromiso entre cobertura del tokenizador y coste de embeddings en idiomas con morfologia rica.
- Prototipado de pipelines de generacion con Hugging Face y TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten desplegarlo como linea base en pruebas de infraestructura antes de escalar a modelos mayores.
- Ensamblaje de modelos de comparacion: sirve de referencia de 240 M para contrastar coste y calidad frente a modelos rumanos de 560 M y 1,5 B como Neurograf en estudios de escalado.

## Benchmarks y rendimiento

El autor publica medidas de bits por byte (BPB) en conjuntos reservados, donde valores mas bajos son mejores:

| Modelo | Parametros totales | web | wiki | legal_ws | books | en | code | maths |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Rai-150M-bpe-96k-ro70 (s0) | 240M | 0.9673 | 1.0950 | 0.7332 | 1.3272 | 0.9740 | 0.9533 | 0.8646 |
| Rai-150M-bpe-96k-ro70 (media de 2 semillas) | 240M | 0.9689 | 1.0996 | 0.7376 | 1.3311 | 0.9760 | 0.9561 | 0.8679 |
| Neurograf-560M-Base (referencia) | 586M | 0.7592 | 0.9484 | 0.5606 | 1.1247 | 1.0978 | 1.5033 | 1.2613 |
| Neurograf-1.5B-Base (referencia) | 1.52B | 0.6843 | 0.9246 | 0.5073 | 1.0403 | 0.9867 | 1.3951 | 1.1926 |

Lectura de la tabla: Rai-150M queda por detras de los modelos Neurograf en los dominios en rumano y en libros, pero los supera en `en`, `code` y `maths`, lo que refleja la mezcla de entrenamiento orientada a FineWeb-Edu, Stack-v2-Edu y FineMath-4+. No se han publicado resultados de benchmarks de tipo MMLU, HumanEval o GSM8K en la informacion disponible; al ser un modelo base pre-SFT, esas evaluaciones de instrucciones no serian aplicables sin ajuste previo.

## Requisitos de hardware

- VRAM estimada en inferencia con `bfloat16`: en torno a 0,5 GB de pesos (239,9 M de parametros a 2 bytes), mas el coste de cache KV y el pico de activaciones; el repositorio completo ocupa 0,7 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,25 GB de pesos; en 4 bits, alrededor de 0,13 GB (valores estimados a partir del numero de parametros, no publicados por el autor).
- Cabe con holgura en cualquier GPU de consumo: RTX 4090, RTX 4080, RTX 3090, RTX 3060 de 12 GB, e incluso en GPU integradas con memoria compartida.
- GPU de datacenter (A100, H100) no necessarias para inferencia; el entrenamiento se realizo en 1x H100 SXM en aproximadamente 6,4 horas.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM`, `text-generation-inference` (tag `text-generation-inference`), y exportacion ONNX incluida en el repositorio; llama.cpp y Ollama no se mencionan en la informacion disponible, aunque la conversion a GGUF desde safetensors seria viable.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | BPB web (ro) | Estado base | Disponibilidad |
|---|---:|---:|---|---:|---|---|
| Rai-150M-bpe-96k-ro70 (s0) | 240M | 4.096 | Apache 2.0 | 0.9673 | Si (pre-SFT) | Hugging Face (0 descargas) |
| Neurograf-560M-Base | 586M | No disponible | No disponible | 0.7592 | Si | Referencia citada por el autor |
| Neurograf-1.5B-Base | 1.52B | No disponible | No disponible | 0.6843 | Si | Referencia citada por el autor |

Frente a los dos modelos Neurograf, Rai-150M es mas pequeno (240 M frente a 586 M y 1,52 B) y peor en rumano, pero mejor en ingles, codigo y matematicas. La comparativa de licencia y contexto de los modelos de referencia no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base pre-SFT: no sigue instrucciones, no mantiene formato de chat de forma fiable y no debe usarse como asistente directo. El autor indica que el chat con instrucciones llegara con `rai-1b-instruct`.
- Sesgos conocidos: no se han publicado analisis de sesgos; la mezcla de entrenamiento incluye un 40 % de web en rumano, fuente con sesgos potenciales no auditados.
- Riesgo de alucinacion: al ser un predictor de siguiente token sin alineamiento, el contenido generado no tiene garantia factual alguna.
- Limitaciones de idioma: solo rumano e ingles; el rendimiento en otros idiomas no esta caracterizado.
- Ventana de contexto de 4.096 tokens: insuficiente para tareas de documento largo o conversaciones multi-turno extensas.
- Entrenamiento corto: 3.000 millones de tokens y 6,4 horas en una H100 indican un modelo de escala experimental; el autor lo etiqueta como `research-preview`.
- Licencia Apache 2.0: permite uso comercial y modificacion sin restricciones relevantes, siempre que se mantenga la atribucion correspondiente.
- Trazabilidad: 0 descargas y 0 likes en el Hub en la fecha de la ficha; sin validacion independiente de terceros en esa fecha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rai-llm/rai-150m-base
- Repositorio del proyecto Rai: https://github.com/pax-k/rai
- Documentacion de evaluacion independiente: https://github.com/pax-k/rai/blob/main/docs/independent-evaluation.md
- Playground de completado: https://huggingface.co/spaces/rai-llm/rai-chat
- Demo del tokenizador: https://huggingface.co/spaces/rai-llm/rai-tokenizer-demo
- Leaderboard de BPB en vivo: https://huggingface.co/spaces/rai-llm/ro-leaderboard
