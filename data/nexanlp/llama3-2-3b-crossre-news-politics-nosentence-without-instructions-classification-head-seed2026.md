# NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026

## Resumen

El modelo `NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026` es un ajuste fino completo (full fine-tuning) de `meta-llama/Llama-3.2-3B-Instruct` publicado por NexaNLP el 24 de diciembre de 2026. Su proposito es la clasificacion de relaciones (relation extraction, RE) en el dominio de noticias y politica, usando el conjunto de datos `fahmidiqbal/crossre_without_instructions_news-politics` de la coleccion CrossRE, en su version sin el prefijo `Sentence:` ni instrucciones.

La variante se entrenó con la semilla 2026 y con una cabeza de clasificacion (classification head) sobre el modelo base. El repositorio guarda ademas las diez condiciones de evaluacion en el directorio `evaluation/`. Es un modelo de investigacion de 3.212.765.184 parametros de pesos, con un repositorio de 6,4 GB en formato safetensors.

Su relevancia es acotada: se trata de un artefacto experimental para reproducir una configuracion concreta de la suite CrossRE (dominio news-politics, inputs sin instrucciones ni prefijo `Sentence:`), no de un modelo de proposito general. La model card es minima y no documenta licencia, idiomas ni resultados cuantitativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Llama 3.2 (Llama-3.2-3B-Instruct); modelo base `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3.212.765.184 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la del modelo base Llama 3.2 3B no se documenta en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible (la model card remite a la licencia del modelo base) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, una arquitectura transformer decoder-only con 3,2 mil millones de parametros. El ajuste realizado es un full fine-tuning (no LoRA ni adaptadores) sobre el conjunto `fahmidiqbal/crossre_without_instructions_news-politics` del benchmark CrossRE, una tarea de extraccion de relaciones en el ambito de noticias y politica.

La model card indica que el entrenamiento se hizo «sin instrucciones» (`without_instruction_cls`) y sin el prefijo `Sentence:`, es decir, los ejemplos de entrada llegan tal cual, sin plantilla conversacional ni marca de oracion. Para la clasificacion se anadio una classification head sobre el modelo base. El run corresponde a la semilla 2026 (seed 2026) y se guardan diez condiciones de evaluacion en el directorio `evaluation/`. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion posteriores al modelo base.

## Capacidades

- Clasificacion de relaciones (relation extraction) en el dominio de noticias y politica, en el formato sin instrucciones ni prefijo `Sentence:`.
- Inferencia de texto sobre entradas en formato raw, tal como se describe en la model card.
- Capacidades heredadas del modelo base `Llama-3.2-3B-Instruct` (generacion de texto, seguir instrucciones, tool calling en su formato nativo) de forma no documentada en esta model card; la cabeza de clasificacion y el ajuste pueden alterar estas habilidades.
- Soporte de tool calling / function calling: no documentado para esta variante.
- Soporte de agentes y multi-step reasoning: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidad especial: las diez condiciones de evaluacion del benchmark CrossRE se conservan en `evaluation/`.

## Casos de uso

- Evaluacion academica de extraccion de relaciones: reproducir la condicion `news-politics` de CrossRE sin instrucciones ni prefijo `Sentence:` y comparar la semilla 2026 con otras semillas o configuraciones. Es adecuado porque el repo incluye las diez condiciones de evaluacion.
- Analisis de corredes noticiosos sobre entidades politicas: procesar noticias ya segmentadas en entidades para obtener la relacion entre pares, siempre que los datos se formateen tal como se entrenó (sin instrucciones).
- Pipeline de analitica documental sobre corpus politicos historicos: extraer relatos de relacion en bases de noticias como corpus de investigacion, aprovechando que el modelo es especifico de dominio.
- Laboratorio de comparacion de metodos de entrenamiento: comparar esta variante con las versiones con instrucciones y con el prefijo `Sentence:` del mismo autor o de la suite CrossRE, para medir el impacto del formato de entrada.
- Base para experimentos de ajuste posterior: al ser un fine-tuning completo sobre Llama 3.2 3B con la cabeza de clasificacion, puede servir como inicializacion para otras tareas de RE en dominios relacionados.
- Validacion de metodologia en extraccion de relaciones con LLM pequeños: el tamano de 3,2B y el formato safetensors permiten ejecutar el modelo en una sola GPU de consumo para validar extremo a extremo antes de escalar a tamaños mayores.
- Estudio de reproducibilidad: la semilla fija 2026 y los artefactos de evaluacion permiten comprobar la variabilidad entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las diez condiciones de evaluacion estan guardadas en el directorio `evaluation/`, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,5-7 GB solo para pesos (3,21B parametros x 2 bytes), mas KV cache y overhead; en la practica, 8 GB no bastan con margen y se recomienda 16-24 GB en fp16.
- Cuantizacion en 8 bits: unos 3,5-4 GB de pesos; 4 bits: unos 2 GB de pesos. No hay GGUF ni cuantizaciones precomputadas en el repo; habria que generarlas.
- GPU recomendadas: NVIDIA A100 40/80 GB, H100 80 GB para entrenamiento o lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en fp16 con comodidad; RTX 4080/4070 Ti (16 GB) en fp16 con margen ajustado.
- Cabe en consumer GPU: si, en modelos con 16 GB o mas en fp16, y en GPUs de 8 GB si se cuantiza a 4 u 8 bits.
- Opciones de despliegue: transformers (entorno nativo del repo, con la classification head), vLLM y TGI solo si se exporta el modelo de lenguaje base y se gestiona la cabeza por separado; llama.cpp/Ollama requeriria conversion a GGUF y no esta garantizado por la cabeza de clasificacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia documentada | Disponibilidad |
|---|---|---|---|---|---|
| `NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026` | 3.212.765.184 | no disponible | Clasificacion RE, dominio news-politics, sin instrucciones | no disponible (remite a la del modelo base) | Hugging Face, 0 descargas y 0 likes en la informacion disponible |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21B | no documentado en la informacion disponible | LLM instructivo generalista | Llama 3.2 Community License (segun el modelo base; verificar) | Hugging Face (modelo base oficial) |
| Otras variantes de la suite CrossRE de NexaNLP | no disponible | no disponible | Variantes con instrucciones y con prefijo `Sentence:` | no disponible | no disponible en la informacion proporcionada |

No hay modelos comparables con datos de rendimiento en la informacion disponible; la comparativa se limita a parametros y enfoque.

## Limitaciones y advertencias

- Modelo de investigacion especializado: la model card no documenta licencia, idiomas ni uso comercial. Debe verificarse la licencia del modelo base `meta-llama/Llama-3.2-3B-Instruct` antes de cualquier uso en produccion.
- Entrada sin instrucciones: el modelo se entrenó con entradas raw sin instrucciones ni prefijo `Sentence:`. Alimentarlo con plantilla conversacional o con ese prefijo puede degradar la precision de forma no cuantificada.
- Anadio una classification head: las capacidades generativas del modelo base (chat, tool calling, seguimiento de instrucciones) pueden haberse degradado; no hay evaluacion que lo documente.
- Riesgo de alucinacion: como derivado de un LLM, puede producir etiquetas o relaciones espurias fuera del conjunto de relaciones de CrossRE.
- Sesgos conocidos: no documentados. Hereda los del modelo base y los del dataset de noticias y politica.
- Limitaciones de contexto e idioma: no documentadas.
- Sin resultados de benchmarks publicados en el modelo: no es posible validar el rendimiento declarando cifras.
- Cero descargas y cero likes en la informacion del Hub: no hay evidencia de uso ni validacion independiente.
- Repositorio de 6,4 GB para 3,21B parametros: el exceso sobre el tamaño de pesos en fp16 indica artefactos adicionales; conviene revisar el contenedor antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NexaNLP/llama3.2-3b-crossre-news-politics-nosentence-without-instructions-classification-head-seed2026
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset: https://huggingface.co/datasets/fahmidiqbal/crossre_without_instructions_news-politics
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
