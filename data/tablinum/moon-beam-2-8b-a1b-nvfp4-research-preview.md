# tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview

## Resumen

Moon-Beam 2 8B-A1B Research NVFP4 es una cuantizacion experimental en formato NVFP4 de 4 bits de NVIDIA del modelo Moon-Beam 2 8B-A1B, desarrollado por el usuario tablinum. Se publica como un unico archivo GGUF de 5,48 GB con una ventana de contexto de 131.072 tokens y 7.893.392.800 parametros totales (aproximadamente 1.000 millones activos, al tratarse de una arquitectura MoE). Reproduce las pesos del primer experimento de Moon-Beam 2, en el que se entreno un adaptador pequeno sobre Moon-Beam 1 (0,29 % de sus parametros, 14 millones de tokens) para que las capas intermedias se ejecutaran dos veces.

El modelo es relevante como prueba de concepto de cuantizacion NVFP4 en llama.cpp y como referencia reproducible del primer bucle de capas de la familia Moon-Beam. El propio autor advierte de que no supera a Moon-Beam 1 y de que existe una version final NVFP4 con ventana de 3,1 millones de tokens. Esta ficha documenta unicamente el build Research Preview.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos); capas 1-19 con expertos enrutados en NVFP4 y capas 20-23 mas atencion en Q8_0 |
| Parametros totales | 7.893.392.800 |
| Parametros activos | Aproximadamente 1.000 millones (denominacion A1B) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | NVFP4 (4 bits) para expertos enrutados de capas 1-19; Q8_0 para expertos de capas 20-23 y capas de atencion |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (archivo unico de 5,48 GB) |

## Arquitectura y entrenamiento

Arquitectura transformer con mezcla de expertos: 8B parametros totales y en torno a 1B activos por token. El build NVFP4 cuantiza los expertos enrutados de las capas 1 a 19 a 4 bits (formato NVFP4 de NVIDIA) y mantiene los expertos de las capas 20 a 23 y las capas de atencion en Q8_0. El archivo final ocupa 5,48 GB.

El proceso de entrenamiento parte de Moon-Beam 1. El primer experimento consistio en un adaptador de 0,29 % de parametros entrenado sobre 14 millones de tokens, con el objetivo de que el modelo ejecutara sus capas intermedias dos veces. Este archivo representa ese experimento sin el doble paso (una sola pasada). El autor documenta que entrenamiento adicional sobre todas las 8B parametros con el bucle activo (2.278 pasos, unos 300 millones de tokens) y una fase de contexto largo con secuencias de 384.000 tokens dieron lugar a las versiones posteriores. No se detallan en la informacion disponibles datos sobre composicion del dataset, RLHF ni DPO.

Fidelidad de la cuantizacion frente a los pesos BF16 del experimento de investigacion: 97,02 % de mismo siguiente token y divergencia KL de 0,0100 en chat, codigo y matematicas; 92,85 % de mismo siguiente token y divergencia KL de 0,0249 en WikiText.

## Capacidades

- Generacion de texto en ingles conversacional (pipeline text-generation, etiqueta conversational).
- Razonamiento en modo pensamiento ("thinking on"), con recomendacion de reservar al menos 32.000 tokens de salida para problemas dificiles.
- Razonamiento matematico y resolucion de problemas de tipo aritmetico (benchmark GSM8K reportado en el adaptador).
- Conocimiento general y preguntas de opcion multiple (ARC-Challenge y MMLU reportados en el adaptador).
- Generacion de codigo (evaluado en la comparacion de fidelidad de cuantizacion junto con chat y matematicas).
- Ventana de contexto larga de 131.072 tokens, util para conversaciones y documentos extensos.
- No se documentan soporte explicito de tool calling, function calling, uso de agentes o capacidades multimodales en la informacion disponible.

## Casos de uso

- Procesamiento de documentos largos en ingles: con 131.072 tokens de contexto, el modelo puede ingerir informes o manuales extensos y responder preguntas sobre ellos en una sola pasada, lo que encaja con su ventana de 131K.
- Reproduccion del experimento de doble bucle: esta version una-pasada sirve como linea base para quienes quieran repetir el experimento de Moon-Beam 2 descrito por el autor y comparar con el adaptador de investigacion.
- Investigacion sobre cuantizacion NVFP4: permite medir en llama.cpp la fidelidad de NVFP4 frente a BF16 en un MoE de 8B con los datos publicados (97,02 % de mismo siguiente token en chat, codigo y matematicas).
- Evaluacion de despliegue en GPU pequenas: el archivo de 5,48 GB cabe en GPU de consumo de 8 GB o 12 GB, util para probar latencias de un MoE con aproximadamente 1B activos en entornos locales.
- Clasificacion y respuesta a preguntas de conocimiento general (estilo ARC-Challenge y MMLU): adecuado para tareas de opcion multiple en ingles sin requisitos de baja latencia.
- Generacion de codigo asistida en local: el modelo se compara favorablemente en fidelidad cuantizada en tareas de codigo, aunque conviene limitar su uso a entornos experimentales dada la advertencia del autor de no superar a Moon-Beam 1.
- Punto de partida para ajuste fino o adaptadores: al estar en licencia MIT y en GGUF, puede servir como base cuantizada para pruebas de adaptacion, aunque la version recomendada para uso diario es el build NVFP4 final.

## Benchmarks y rendimiento

Los resultados disponibles corresponden al adaptador de investigacion (no a este archivo NVFP4), segun la propia model card:

| Benchmark | Moon-Beam 1 | Research, una pasada | Research, dos pasadas |
|---|---:|---:|---:|
| ARC-Challenge | 90,7 % | 90,7 % | 91,3 % |
| MMLU | 66,6 % | 67,8 % | 66,6 % |
| GSM8K | 89,0 % | 87,0 % | 87,0 % |

Fidelidad de la cuantizacion NVFP4 frente a BF16 (medida en este archivo):

| Texto | Mismo siguiente token | Divergencia KL |
|---|---:|---:|
| Chat, codigo y matematicas | 97,02 % | 0,0100 |
| WikiText | 92,85 % | 0,0249 |

## Requisitos de hardware

- Almacenamiento: archivo GGUF unico de 5,48 GB.
- VRAM estimada para inferencia: en torno a 5,5 a 6 GB para los pesos; con contexto de 131.072 tokens la cache KV y los buffers cabe esperar que eleven el consumo por encima de los 8 GB.
- GPU recomendadas: se mencionan explicitamente GPU NVIDIA como destino del formato NVFP4; el autor no publica listado de modelos concretos.
- GPU de consumo: el tamano de pesos (5,48 GB) permite teoricamente ejecutarlo en RTX 3060 de 12 GB, RTX 3080/4070 de 10-12 GB o RTX 4090 de 24 GB; no se aportan mediciones en estos modelos.
- Despliegue: llama.cpp mediante `llama-server`, con build que lea NVFP4 (el autor referencia `mbloop-b2`). Parametros sugeridos: `-c 131072 -ngl 99 -fa on --temp 1.0 --top-p 0.95 --top-k 20`.
- Latencia y throughput: no disponible.
- Nota importante del autor: no emplear decodificacion greedy ni temperatura baja, porque pueden causar bucles de repeticion en razonamiento largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Moon-Beam 2 8B-A1B NVFP4 Research Preview (este) | 7,89B totales, aprox. 1B activos | 131.072 | No supera a Moon-Beam 1 (MMLU 67,8 % en adaptador una pasada) | MIT | Hugging Face, GGUF NVFP4 |
| Moon-Beam 2 8B-A1B NVFP4 (build final) | 7,89B totales, aprox. 1B activos | 3,1M | No disponible | MIT | Hugging Face, mismo tamano 5,48 GB |
| Moon-Beam 1 | 8B-A1B | 131K | ARC-Challenge 90,7 %, MMLU 66,6 %, GSM8K 89,0 % | no disponible en la informacion | Hugging Face, archivo minimo 2,14 GB |
| Moon-Beam 3 35B-A3B | 35B-A3B | 1M a 10M | No disponible | no disponible en la informacion | Hugging Face, archivo minimo 21,3 GB |

## Limitaciones y advertencias

- El autor indica explicitamente que este build no supera a Moon-Beam 1; es un experimento reproducible, no una mejora.
- Ventana de contexto limitada a 131.072 tokens frente a los 3,1 millones del build NVFP4 final.
- Solo soporta ingles.
- Recomendacion obligada de evitar decodificacion greedy y temperaturas bajas por riesgo de bucles de repeticion en razonamiento largo; usar temperatura 1,0, top-p 0,95 y top-k 20.
- Requiere un build de llama.cpp especifico que lea NVFP4; el soporte en herramientas estandar puede ser limitado.
- Riesgo de alucinacion no medido en la informacion disponible; al ser un build experimental con Gobierno de adaptador, el conocimiento factual puede verse afectado.
- Sesgos: no se documentan sesgos conocidos.
- Licencia MIT, por lo que el uso comercial esta permitido segun los terminos de esa licencia; no obstante, al ser una "research preview" conviene evaluar su idoneidad antes de produccion.
- Existe una version final NVFP4 del mismo tamano recomendada por el autor para uso diario.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4-Research-Preview
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-Research
- Build NVFP4 final: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NVFP4
- GGUF de Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF
- GGUF del adaptador de investigacion: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Research
- Pesos completos de Moon-Beam 2: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B
- Build NPU Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-NPU-Research-Preview
- MLX 4-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-Research-Preview
- MLX 8-bit Research Preview: https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-MLX-8bit-Research-Preview
- Checkpoint 1 (GGUF): https://huggingface.co/tablinum/Moon-Beam-2-8B-A1B-GGUF-Preview-Checkpoint-1
- Moon-Beam 1 (GGUF): https://huggingface.co/tablinum/Moon-Beam-8B-A1B-GGUF
- Moon-Beam 3 (35B-A3B, GGUF): https://huggingface.co/tablinum/Moon-Beam-3-35B-A3B-GGUF
- Build de llama.cpp con soporte NVFP4 (mbloop-b2): https://github.com/chadstthomas-svg/llama.cpp/releases/tag/mbloop-b2
