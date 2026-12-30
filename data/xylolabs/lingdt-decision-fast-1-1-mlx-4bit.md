# Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit

## Resumen

LingDT-Decision-Fast-1.1-MLX-4bit es una cuantizacion en 4 bits para MLX del modelo antdigital-ai/LingDT-Decision-Fast-1.1, publicada por Xylolabs. No es un modelo generativo de chat: es un "decision model" especializado en elegir entre opciones (seleccion simple o multiple) y en extraer fragmentos nombrados (spans) de texto en ingles y chino. El modelo base usa la arquitectura `bailing_moe_v3` y se distribuye bajo licencia Apache 2.0.

La relevancia de esta ficha radica en que antdigital-ai ha cerrado sus repositorios de la version 1.1, por lo que esta cuantizacion de terceros es una de las pocas vias para ejecutar el modelo en local. La cuantizacion 4-bit reduce el peso del repositorio a 5.42 GB y permite inferencia sobre hardware de Apple (MLX) o Linux con la build de CPU de MLX, con una degradacion medida frente a los pesos BF16 en FP32.

El autor proporciona metricas de fidelidad frente al modelo original (KL, acuerdo en seleccion y F1 sobre spans), lo que facilita evaluar el coste de la cuantizacion antes de adoptarla en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `bailing_moe_v3` (MoE, segun el tag del modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (formato MLX); el autor ofrece tambien GGUF, MLX 8-bit y NVFP4 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4-bit) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura `bailing_moe_v3`, una variante de mezcla de expertos (MoE) indicada por los tags del repositorio. Esta cuantizacion concreta se deriva del archivo BF16 GGUF publicado por antdigital-ai y se ha convertido a 4 bits para MLX. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el propio proceso de cuantizacion a 4 bits con evaluacion de fidelidad frente a los pesos originales en FP32: el autor reporta una divergencia KL de 0.0212 en tareas single y 0.0095 en tareas multi, con un acuerdo del 96.75% y 80.00% respectivamente, y un F1 de caracter del 94.78%. El modelo incluye codigo personalizado (`custom_code`) necesario para su carga.

## Capacidades

- Seleccion simple: elegir una opcion entre una lista numerada desde 0.
- Seleccion multiple: elegir un subconjunto de opciones entre las proporcionadas.
- Extraccion de spans: identificar y devolver fragmentos de texto (offsets de caracteres, con fin exclusivo) a partir de definiciones de campos, opcionalmente con descripcion.
- Soporte bilingue: ingles y chino.
- Interfaz mediante solicitudes JSONL: una peticion JSON por linea, una respuesta JSON por linea.
- No dispone de modo chat ni de generacion de texto libre.
- No se indica soporte de tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Clasificacion de tickets de soporte: el modelo recibe el texto del ticket y una lista de categorias y devuelve el indice de la categoria correcta, con la latencia de un modelo de decision pequeno.
- Enrutamiento de consultas en un chatbot: ante la pregunta del usuario, se le ofrecen las intenciones disponibles y el modelo selecciona una o varias para dirigir la conversacion al flujo adecuado.
- Extraccion de entidades en formularios: usando la tarea `extract` con campos como `city`, `date` o `amount`, se obtienen los offsets exactos del texto que rellenan cada campo, utiles para preanotacion en pipelines de ingesta.
- Anonimizacion selectiva: extraer nombres, direcciones o identificadores de documentos antes de almacenarlos, devolviendo los spans para aplicar mascaras.
- Filtrado de contenido en moderacion: presentar al modelo el texto y un conjunto de etiquetas de riesgo para seleccion multiple y priorizar manualmente los casos marcados.
- Evaluacion de calidad en anotacion: comparar la seleccion del modelo frente a anotaciones humanas en tareas de opcion multiple, aprovechando las metricas de acuerdo reportadas para calibrar umbrales.
- Procesamiento local en equipos Apple: al estar en formato MLX 4-bit y pesar 5.42 GB, puede ejecutarse en portatiles con chip Apple Silicon para tareas de extraccion sin salida a red.

## Benchmarks y rendimiento

Las metricas publicadas corresponden a la evaluacion de fidelidad frente a los pesos BF16 en FP32 de antdigital-ai, sobre 1.200 prompts (400 por tarea, mitad en ingles y mitad en chino). KL es menor cuando mejor; el acuerdo y el F1 son porcentajes.

| Archivo | Tamano | Single KL | Multi KL | Acuerdo single | Acuerdo multi | F1 caracter | F1 span exacto |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0 | 8.64 GB | 0.0035 | 0.0016 | 99.00% | 93.50% | 97.95% | 84.83% |
| antdigital-ai Q8_0 | 8.64 GB | 0.0042 | 0.0019 | 99.00% | 94.75% | 97.66% | 83.96% |
| Xylolabs Q5_K_M | 5.96 GB | 0.0085 | 0.0032 | 97.75% | 92.00% | 97.06% | 79.59% |
| antdigital-ai Q5_K_M | 5.96 GB | 0.0130 | 0.0055 | 98.25% | 87.75% | 96.29% | 74.31% |
| Xylolabs 5.18GB | 5.18 GB | 0.0148 | 0.0053 | 98.00% | 87.75% | 95.97% | 73.08% |
| antdigital-ai Q4_K_M | 5.18 GB | 0.0269 | 0.0108 | 96.00% | 83.00% | 94.80% | 67.65% |
| Xylolabs MLX 4-bit | 5.42 GB | 0.0212 | 0.0095 | 96.75% | 80.00% | 94.78% | 66.47% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `BENCHMARKS.md` para la tasa de respuestas correctas, que no se ha incluido en la model card.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 5.42 GB en 4-bit, por lo que cabe en GPUs consumer con 8 GB o mas en teoria; la model card no confirma pruebas en GPU NVIDIA y la tabla solo atestigua ejecucion en la build de CPU de MLX para Linux.
- GPU recomendadas: Apple Silicon (el formato nativo MLX esta pensado para estos chips); no se indican modelos concretos como A100, H100 ni RTX 4090.
- Consumer GPU: si, previsiblemente cualquier GPU con al menos 8 GB de memoria, aunque no hay validacion publicada en el README.
- Despliegue: MLX (`mlx-lm==0.32.2` y `mlx==0.33.0`), con script `lingdt_request.py` incluido. El autor ofrece equivalentes en GGUF (compatible con llama.cpp), MLX 8-bit y NVFP4.
- Latencia y throughput: no disponibles.
- Nota de ejecucion: probado con una unica peticion por tarea sobre la build de CPU de MLX para Linux; aun no se ha ejecutado en Mac segun el autor.

## Comparativa con modelos similares

| Modelo | Formato/Tamano | Acuerdo single | Acuerdo multi | F1 span exacto | Licencia |
|---|---|---:|---:|---:|---|
| Xylolabs MLX 4-bit | MLX 4-bit / 5.42 GB | 96.75% | 80.00% | 66.47% | Apache 2.0 |
| Xylolabs GGUF 5.18GB | GGUF / 5.18 GB | 98.00% | 87.75% | 73.08% | Apache 2.0 |
| Xylolabs Q8_0 | GGUF 8-bit / 8.64 GB | 99.00% | 93.50% | 84.83% | Apache 2.0 |
| antdigital-ai Q8_0 | GGUF 8-bit / 8.64 GB | 99.00% | 94.75% | 83.96% | Apache 2.0 |

No se dispone de comparacion con modelos de decision/extraccion de terceras partes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no tiene modo chat: solo responde a peticiones estructuradas de seleccion o extraccion. No debe usarse como generador de texto.
- El acuerdo en seleccion multiple de la version MLX 4-bit baja hasta el 80.00%, 13.5 puntos por debajo de la variante Q8_0, lo que puede ser insuficiente en tareas donde la seleccion multiple sea critica.
- El F1 de span exacto del 66.47% implica que un tercio de las extracciones no coincide exactamente; conviene validar con postprocesado o usar una cuantizacion mayor si la precision es exigente.
- Solo soporta ingles y chino; el rendimiento en otros idiomas no esta documentado.
- Solo se ha probado en la build de CPU de MLX para Linux y no en Mac, pese a estar orientado a MLX.
- La longitud de contexto no esta publicada, por lo que no se puede asumir un limite concreto para textos largos.
- El modelo base de antdigital-ai ha cerrado sus repositorios de la version 1.1; la disponibilidad futura depende de mirrors como los de Xylolabs.
- Los sesgos y el riesgo de alucinacion no estan documentados en la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-4bit
- Modelo base: https://huggingface.co/antdigital-ai/LingDT-Decision-Fast-1.1
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lingdt-decision-fast-1.1-mlx-4bit/
- Variante GGUF: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-GGUF
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-MLX-8bit
- Variante NVFP4: https://huggingface.co/Xylolabs/LingDT-Decision-Fast-1.1-NVFP4
