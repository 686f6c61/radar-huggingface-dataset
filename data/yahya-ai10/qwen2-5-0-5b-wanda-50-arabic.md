# yahya-ai10/Qwen2.5-0.5B-wanda-50-arabic

## Resumen

Qwen2.5-0.5B-wanda-50-arabic es una version podada del modelo Qwen2.5-0.5B de Alibaba, publicada por el autor independiente Yahya Majrashi (yahya-ai10) como proyecto de fin de curso del diploma Generative AI, Data Science and AI Diploma de Tuwaiq Academy. El modelo aplica la tecnica de poda Wanda sobre las capas lineales del decodificador, dejando a cero el 50 % de los pesos de cada una de ellas, con calibracion realizada sobre 64 articulos de Wikipedia en arabe. No ha habido reentrenamiento posterior a la poda.

El objetivo del modelo es demostrar que la poda estructurada no supervisada con criterio de magnitud ponderada por norma de activacion (Wanda) conserva buena parte de la calidad del modelo original en un idioma distinto del de preentrenamiento, y que lo hace con una degradacion mucho menor que la poda por magnitud pura. Segun la model card, la perplexidad en Wikipedia en arabe pasa de 13,88 en el modelo denso a 29,92 con Wanda al 50 %, frente a 294,11 con poda por magnitud al mismo nivel.

Se trata de un modelo de 494.032.768 parametros (0,5B) con licencia Apache 2.0, orientado a investigacion y experimentacion con tecnicas de compresion, no a produccion. La relevancia actual reside en su valor como referencia reproducible de un pipeline de poda (Wanda) aplicado a un modelo pequeno y multilingue, con una tabla de perplexidad publicada que permite comparar metodos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), podado al 50 % de sparsity no estructurada en capas lineales |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | arabe (ar); el modelo base es multilingue, pero la calibracion y evaluacion se limitan al arabe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (los ceros se almacenan de forma densa, el tamano del fichero es identico al del modelo original) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B, un transformer decoder-only de la familia Qwen2.5 con 494 millones de parametros. Sobre el se aplica Wanda (Weights and Activations pruning), un metodo de poda no estructurada que asigna a cada peso una puntuacion igual al producto del valor absoluto del peso por la norma L2 de la activacion de entrada correspondiente, calculada sobre un conjunto de calibracion. En este caso se usa un 50 % de sparsity en cada capa Linear del decodificador y se calibra con 64 articulos de Wikipedia en arabe.

No hay reentrenamiento ni ajuste fino posterior a la poda: los pesos podados se guardan de forma densa (los ceros ocupan espacio en disco), por lo que el repositorio mantiene el mismo tamano que el modelo original (2,0 GB). La innovacion tecnica es, por tanto, metodologica: demuestra que Wanda supera ampliamente a la poda por magnitud en un idioma de bajos recursos como el arabe, con una perplexidad de 29,92 frente a 294,11 en el mismo nivel de sparsity. No se documentan datos de entrenamiento adicionales, RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en arabe, heredada del modelo base Qwen2.5-0.5B.
- Razonamiento basico y respuesta a preguntas, con calidad degradada respecto al modelo denso por efecto de la poda.
- Generacion de codigo y matematicas: el modelo base las soporta, pero la model card no evalua su rendimiento tras la poda.
- Tool calling y function calling: no documentado para esta version podada.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: el modelo base es multilingue, pero esta version solo se ha calibrado y evaluado en arabe.
- Capacidad especial: ninguna adicional; es un modelo de investigacion sobre compresion.

## Casos de uso

- Investigacion en compresion de modelos: sirve como punto de comparacion reproducible entre Wanda y poda por magnitud al 50 % sobre un mismo modelo base, con perplexidad en arabe publicada.
- Experimentos academicos de poda: util para cursos y proyectos que necesiten un checkpoint ya podado y con metricas de referencia para validar pipelines propios.
- Evaluacion de metodos de poda en idiomas de bajos recursos: permite estudiar como afecta la calibracion en arabe a un modelo preentrenado principalmente en ingles y chino.
- Prototipado de bajo coste en arabe: para demos o pruebas de concepto donde el tamano del modelo (0,5B) y la licencia Apache 2.0 permiten despliegue en CPU o GPU modesta, asumiendo la perdida de calidad.
- Estudio de la degradacion por sparsity: util para medir el impacto de distintos niveles de poda sobre tareas concretas en arabe antes de aplicar la tecnica a modelos mayores.
- Base para experimentos de recuperacion de calidad: punto de partida para probar ajuste fino ligero o destilacion que recupere parte de la perplexidad perdida tras la poda.

## Benchmarks y rendimiento

La unica metrica publicada en la model card es la perplexidad en Wikipedia en arabe:

| Modelo | Perplexidad (Wikipedia en arabe) |
|---|---|
| Qwen2.5-0.5B denso | 13,88 |
| Poda por magnitud al 50 % | 294,11 |
| Wanda al 50 % (este modelo) | 29,92 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (494 M de parametros), alrededor de 0,5 GB en int8 y 0,25 GB en int4, aunque no se publican variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas de VRAM es suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, etc.).
- Opciones de despliegue: transformers con safetensors; vLLM, llama.cpp, Ollama y TGI no tienen variantes publicadas para este checkpoint, pero podrian generarse a partir de los pesos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad en arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-wanda-50-arabic | 494 M (50 % sparsity) | no disponible | 29,92 | Apache 2.0 | Hugging Face |
| Qwen2.5-0.5B (denso) | 494 M | no disponible | 13,88 | Apache 2.0 | Hugging Face |
| Poda por magnitud al 50 % (mismo base) | 494 M (50 % sparsity) | no disponible | 294,11 | Apache 2.0 | no disponible como checkpoint publico |

No se dispone de datos de otros modelos podados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Calidad degradada: la perplexidad en arabe se multiplica por mas de dos respecto al modelo denso (29,92 frente a 13,88), lo que se traduce en peor coherencia y mas errores en generacion.
- Sin reentrenamiento: no hay ajuste fino posterior a la poda, por lo que la recuperacion de calidad es nula.
- Almacenamiento denso: los ceros ocupan espacio en disco; el repositorio pesa 2,0 GB, igual que el modelo original, y no se aprovecha el ahorro de memoria de la sparsity.
- Idiomas: solo se ha calibrado y evaluado en arabe; el rendimiento en otros idiomas no esta documentado y probablemente sea peor.
- Sesgos: no documentados, pero heredados del modelo base Qwen2.5-0.5B.
- Riesgo de alucinacion: alto en un modelo de 0,5B y podado, especialmente en tareas de conocimiento factual.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al ser un proyecto de estudiante sin evaluacion exhaustiva no se recomienda para produccion.
- Sin benchmarks estandar: no hay datos de MMLU, HumanEval ni GSM8K, por lo que la evaluacion de capacidades es incompleta.
- Proyecto de curso: creado en diciembre de 2026 como capstone, sin mantenimiento ni soporte documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahya-ai10/Qwen2.5-0.5B-wanda-50-arabic
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Paper de Wanda: https://arxiv.org/abs/2306.11695
- LinkedIn del autor: https://www.linkedin.com/in/yahya-majrashi-756974291/
