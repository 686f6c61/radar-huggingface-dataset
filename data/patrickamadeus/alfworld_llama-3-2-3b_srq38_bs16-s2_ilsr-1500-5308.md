# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1500.5308

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus bajo el identificador alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1500.5308. Se trata de los pesos correspondientes al paso 1.500 de un entrenamiento programado para 5.308 pasos, dentro de un experimento de investigación denominado imagined-experience (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, run srralfq38_s2). El nombre sugiere un entrenamiento orientado a tareas de tipo ALFWorld (agente en entorno textual con acciones y observaciones), aunque la model card no lo confirma explícitamente.

La relevancia de esta publicación es limitada para uso general: es un artefacto de investigación intermedio, no un modelo final ni una release estable. No incluye tarjeta descriptiva de capacidades, no declara idiomas soportados, no aporta métricas de evaluación y registra cero descargas y cero likes en el momento de la consulta. Su interés principal es la reproducibilidad de un experimento concreto de ajuste fino sobre Llama 3.2 3B Instruct.

Arquitectónicamente hereda por completo la base: un transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parámetros totales según los pesos en safetensors y un tamaño de repositorio de 7,2 GB. El contexto, la tokenización y el resto de características técnicas corresponden a los del modelo base, no documentados en este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, heredada del modelo base) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en este repositorio (corresponde a la del modelo base) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.500 de 5.308 |
| Tamano del repositorio | 7,2 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El checkpoint parte de meta-llama/Llama-3.2-3B-Instruct y conserva su arquitectura sin modificaciones: un transformer decoder-only con atención causal estándar, normalización RMSNorm y activaciones SwiGLU, propia de la familia Llama 3.2. No se introduce ninguna innovación arquitectónica en este repositorio; el interés está exclusivamente en el proceso de ajuste fino.

El entrenamiento se realizó sobre un schedule de 5.308 pasos, y este repositorio contiene los pesos del paso 1.500 (aproximadamente el 28 % del total). La model card indica que se trata de la run srralfq38_s2, brazo SRreal, rama repro/srreal del repositorio imagined-experience, con batch size 16 (bs16) según el nombre del modelo. El directorio resume/ del repositorio alberga la configuración exacta de entrenamiento, los hashes del dataset y el commit de git utilizado, lo que facilita la reproducibilidad. No se especifican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o similar; tampoco se detalla el algoritmo de ajuste más allá de las siglas del nombre (ILSR, SRq38), cuyo significado no se documenta.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct, sujetos a la posible degradación o especialización provocada por el ajuste fino parcial.
- Instrucciones y diálogo multi-turno, al partir de una variante Instruct.
- Posible especialización en tareas de agente sobre entornos textuales tipo ALFWorld, inferida del nombre del checkpoint pero no confirmada en la model card.
- Soporte de tool calling y function calling: no documentado en este repositorio; debe asumirse el del modelo base, sin garantías tras el ajuste.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: cargar el checkpoint junto con el directorio resume/ para replicar exactamente la run srralfq38_s2 y comparar el estado del paso 1.500 con el modelo base.
- Estudio de dinámica de entrenamiento: analizar cómo evolucionan los pesos y el comportamiento entre el paso 1.500 y el final del schedule de 5.308 pasos, evaluando checkpoints intermedios.
- Investigación en agentes sobre entornos textuales: si la especialización ALFWorld se confirma, usar el modelo como política de agente para tareas de manipulación de objetos descritas en lenguaje natural.
- Línea base para ablaciones: comparar este ajuste parcial frente a Llama-3.2-3B-Instruct sin ajustar en tareas de instrucciones y razonamiento, midiendo el coste de la especialización.
- Docencia y formación: ilustrar el ciclo completo de un fine-tuning con schedule largo, checkpoints intermedios y trazabilidad mediante hashes de dataset y commits.
- Prototipado interno de bajo coste: al tener 3.600 millones de parámetros, cabe en GPUs de consumo para pruebas exploratorias, siempre que se respete la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB según longitud de contexto y batch.
- Cuantización a 8 bits: alrededor de 3,6 GB de pesos; a 4 bits, alrededor de 1,8 GB, aunque este repositorio no publica versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 o H100 para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- GPU de consumo: cabe en tarjetas con 8 GB o más en fp16 con contexto corto; en 4 bits podría ejecutarse en GPUs de 6-8 GB, previa conversión manual.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, requiriendo en los dos últimos una conversión previa a GGUF, ya que el repositorio solo contiene safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B, paso 1.500) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación, sin evaluación publicada |
| meta-llama/Llama-3.2-3B-Instruct | 3.210 millones aprox. | 128.000 tokens (según model card oficial) | llama3.2 | Hugging Face, ampliamente descargado | Modelo base oficial, con evaluación publicada por Meta |
| Qwen2.5-3B-Instruct | 3.090 millones aprox. | 32.768 tokens (según model card oficial) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3.820 millones aprox. | 128.000 tokens (según model card oficial) | MIT | Hugging Face | Alternativa de tamaño similar orientada a razonamiento |

Los datos del modelo base y de las alternativas provienen de sus model cards oficiales; el checkpoint aquí descrito no aporta métricas propias que permitan una comparación de rendimiento.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.308): no representa el resultado final del entrenamiento y su calidad puede ser inferior a la del modelo base en tareas generales.
- No se han publicado evaluaciones, por lo que se desconoce si el ajuste ha degradado capacidades previas como el tool calling o el multilingüismo.
- Riesgo de alucinación: inherente a los modelos de 3.000 millones de parámetros; sin datos de evaluación no puede acotarse.
- Sesgos conocidos: no documentados en este repositorio; hereda los del modelo base, no auditados aquí.
- Idiomas soportados: no declarados; no debe asumirse un rendimiento multilingüe fiable.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, denominación "Built with Llama" y límites para entidades con más de 700 millones de usuarios mensuales).
- El autor no ofrece garantías ni soporte; el repositorio registra cero descargas y cero likes, lo que refleja una adopción nula.
- El significado de las siglas del nombre (SRq38, ILSR, SRreal) no está documentado, lo que dificulta interpretar la naturaleza exacta del ajuste sin consultar el repositorio de código.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de código del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
