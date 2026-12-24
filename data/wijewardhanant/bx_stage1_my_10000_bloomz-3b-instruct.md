# WijewardhanaNT/bx_stage1_my_10000_BLOOMZ-3B-instruct

## Resumen

`WijewardhanaNT/bx_stage1_my_10000_BLOOMZ-3B-instruct` es un adaptador LoRA publicado por el usuario WijewardhanaNT sobre el modelo base `bigscience/bloomz-3b`, un transformer causal de 3.000 millones de parámetros desarrollado por BigScience. El repositorio se presenta con la librería PEFT y pesos en formato safetensors, y la pipeline declarada es `text-generation`.

El interés de esta ficha es limitado: se trata de un checkpoint experimental de autor individual, con cero descargas y cero "likes" en el momento de la consulta, y con una model card que mantiene intactas todas las plantillas del generador de Hugging Face ("More Information Needed"). No hay información publicada sobre datos de entrenamiento, hiperparámetros, licencia ni evaluación.

El único dato operativo relevante es el identificador del nombre (`stage1_my_10000`), que sugiere un ajuste de la primera etapa con 10.000 ejemplos propios, aunque el autor no lo confirma en ninguna parte. Cualquier uso en producción debería partir del modelo base `bloomz-3b`, cuya documentación sí es completa. El tamaño del repositorio (12,3 GB) indica que se han subido también los pesos completos del modelo base junto con el adaptador, no solo los ficheros LoRA.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (BLOOMZ-3B como base) con adaptador LoRA |
| Parametros totales | 3.000 millones en el modelo base; rango y tamaño del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (valor estándar de BLOOM/BLOOMZ; no confirmado en la model card) |
| Tipos de cuantizacion | No especificados por el autor; el base es compatible con 8-bit y 4-bit vía bitsandbytes y con GGUF mediante conversión |
| Idiomas soportados | No disponibles en la model card; el base bloomz-3b cubre 46 idiomas naturales y 13 lenguajes de programación |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT); el repositorio incluye además pesos del modelo base |
| Libreria | peft (adaptador LoRA) |
| Modelo base | bigscience/bloomz-3b |
| Version de PEFT declarada | 0.21.0 |
| Tamano del repositorio | 12,3 GB |

## Arquitectura y entrenamiento

El modelo base `bigscience/bloomz-3b` es un transformer causal decoder-only de 3.000 millones de parámetros con 30 capas, 32 cabezas de atención y una dimensión de embedding de 2.560, entrenado por BigScience con el corpus ROOTS y ajustado con instrucciones multilingües mediante el conjunto de tareas xP3 (flan). Emplea embeddings de tokens ALiBi en lugar de embeddings posicionales absolutos, lo que le permite extrapolar más allá de la ventana de entrenamiento original, y usa atención causal multilingüe estándar.

Sobre ese base, el autor aplica un adaptador LoRA (Low-Rank Adaptation) que congela los pesos originales y entrena matrices de bajo rango. La model card no documenta ni el rango, ni el alpha, ni los módulos objetivo, ni la tasa de aprendizaje, ni el número real de pasos. Tampoco indica si hubo RLHF o DPO; la etiqueta `instruct` del nombre sugiere ajuste por instrucciones, pero el base ya viene instruido, de modo que no puede distinguirse si el adaptador añade capacidad instruccional nueva o simplemente especializa el comportamiento existente. No hay ninguna innovación técnica documentada.

## Capacidades

- Generación de texto en modo instrucción heredada del base `bloomz-3b`.
- Capacidad multilingüe del base (46 idiomas naturales); la especialización del adaptador en este aspecto no está documentada.
- Generación de código y matemáticas básicas, con el rendimiento propio de un modelo de 3.000 millones de parámetros de 2022.
- Soporte de tool calling y function calling: no documentado.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Modo "thinking" (etiquetas think) o decodificación extendida: no disponible.
- Visión, audio y multimodalidad: no soportado.

## Casos de uso

- Prototipado rápido de ajuste de instrucciones: el adaptador sirve como ejemplo de cómo especializar un modelo multilingüe con LoRA sobre PEFT; útil para equipos que quieran replicar la metodología antes de escalar a un dataset propio.
- Investigación sobre el efecto de un número concreto de ejemplos (10.000, según el nombre) en el rendimiento de un adaptador LoRA; sin embargo, al no publicarse métricas de evaluación, debe reproducirse la evaluación íntegramente.
- Experimentos de cuantización y despliegue comparando el adaptador fusionado con el base en formatos de 8 y 4 bits, para medir degradación de calidad y ahorro de memoria en tarjetas consumer.
- Generación de texto multilingüe en entornos de bajos recursos: con 3.000 millones de parámetros y 2.048 tokens de contexto, puede ejecutarse en una sola GPU de 24 GB en cuantización de 8 bits para tareas de resumen, reescritura o generación de descripciones cortas en varios idiomas.
- Base para transferencia a dominios específicos: al ser un LoRA pequeño sobre un modelo consolidado, es razonable usarlo como checkpoint inicial en pipelines PEFT posteriores (por ejemplo, ajuste sobre datos legales o técnicos del idioma de destino).
- Evaluación comparativa en laboratorio: sirviendo de control negativo o positivo frente a otros adaptadores del mismo base para estudiar varianza en el ajuste.
- No se recomienda ningún caso de uso en producción sin una evaluación previa propia, dado que no existen métricas ni información de licencia publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye la sección de evaluación cumplimentada. Los únicos datos potencialmente consultables son los del modelo base `bigscience/bloomz-3b`, cuya documentación pública incluye resultados en tareas xP3 y MMLU, pero no son de este adaptador ni informan sobre sus cambios de calidad.

## Requisitos de hardware

- VRAM estimada en fp16/bf16 para el modelo base: entre 6,5 y 8 GB para pesos, más 2–4 GB adicionales de memoria para el KV cache y buffers según longitud de contexto y tamaño de batch.
- VRAM en cuantización de 8 bits: aproximadamente 4–5 GB; en 4 bits, aproximadamente 2,5–3,5 GB. El adaptador LoRA añade unos pocos cientos de megabytes.
- GPU recomendadas: H100, A100 (40 y 80 GB) y L40S para despliegue en producción con batch concurrente; RTX 4090 o RTX 3090 (24 GB) para inferencia con holgura y batching moderado.
- Compatibilidad con GPU consumer: sí, cabe con holgura en RTX 4090, 3090 y también en tarjetas de 16 GB con cuantización de 8 bits (por ejemplo, RTX 4060 Ti de 16 GB o Tesla T4). En 4 bits es viable en GPUs de 8–12 GB.
- Opciones de despliegue: directamente con `transformers` y `peft` (fusionando el adaptador con el base antes de servir); para producción, vLLM si se despliega un checkpooint fusionado (el adaptador PEFT sin fusionar no es directamente compatible con todos los backends); llama.cpp u Ollama requieren conversión a GGUF tras fusionar el adaptador.
- Latencia y throughput: no disponibles. Como referencia cualitativa del base de 3.000 millones, esperar del orden de decenas de tokens por segundo en una RTX 4090 en fp16 con batch 1, cifra que debe medirse en el entorno real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado del repositorio |
|---|---|---|---|---|
| WijewardhanaNT/bx_stage1_my_10000_BLOOMZ-3B-instruct | 3B (LoRA sobre bloomz-3b) | 2.048 | No disponible | Experimental, sin métricas, 0 descargas |
| bigscience/bloomz-3b | 3B | 2.048 | BigScience Open RAIL-M | Descontinuado, ampliamente documentado |
| bigscience/bloomz-1b7 | 1,7B | 2.048 | BigScience Open RAIL-M | Activo, documentado |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Activo, con benchmarks publicados |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 (configurado; 8.192 en el modelo original) | Llama 3.2 Community License | Activo, con benchmarks publicados |

Frente a los modelos de 3B contemporáneos, este adaptador no ofrece ventajas documentadas: el contexto de 2.048 tokens es mucho menor y no hay informes de evaluación. Su único valor es experimental.

## Limitaciones y advertencias

- Ausencia total de información en la model card: no se documentan datos de entrenamiento, hiperparámetros, licencia ni evaluación. Del autor solo se conoce el identificador de usuario.
- Licencia no disponible: no puede asumirse uso comercial. El modelo base BLOOMZ está bajo BigScience Open RAIL-M, con restricciones de uso; cualquier reempaquetado "instruct" sería probablemente una derivada con las mismas restricciones, pero el autor no lo declara.
- Riesgo de alucinación alto: el base bloomz-3b es un modelo de 2022 con capacidad de razonamiento limitada, y el adaptador no mejora este aspecto según la evidencia disponible.
- Sesgos e idiomas: el base BLOOM fue criticado por sesgos de género y estereotipos en varias lenguas; sin evaluación no hay medida del impacto del ajuste.
- Contexto limitado (2.048 tokens), lo que descarta casos de uso que dependan de ventanas largas.
- Es un exponente experimental, sin versiones ni mantenimiento; los responsables de un proyecto en producción deberían priorizar el modelo base o un 3B activo con licencia y benchmarks públicos.
- El nombre del repositorio no sigue ninguna convención pública (prefijo `bx_stage1`); no es verificable el significado de los tokens `stage1` ni `my_10000`.
- El repositorio incluye pesos completos (12,3 GB) más el adaptador; descargarlo tiene un coste de almacenamiento incompatible con su valor informativo.

## Enlaces

- [Hugging Face: WijewardhanaNT/bx_stage1_my_10000_BLOOMZ-3B-instruct](https://huggingface.co/WijewardhanaNT/bx_stage1_my_10000_BLOOMZ-3B-instruct)
- [Modelo base: bigscience/bloomz-3b](https://huggingface.co/bigscience/bloomz-3b)
- [Modelo original BLOOM-3B](https://huggingface.co/bigscience/bloom-3b)
- [Paper de BLOOM (BigScience, 2022)](https://arxiv.org/abs/2211.05100)
- [Paper de BLOOMZ / xP3](https://arxiv.org/abs/2211.01786)
- [Paper de LoRA (Hu et al., 2021)](https://arxiv.org/abs/2106.09685)
- [Calculadora de impacto ML (Lacoste et al., 2019) citada en la model card](https://mlco2.github.io/impact)
